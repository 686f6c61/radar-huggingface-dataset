# musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4

## Resumen

Gemma-4-31B-JP-Vanilla-chan-v4 es un ajuste fino (finetune) del modelo multimodal `google/gemma-4-31B-it` publicado por el usuario musashi2026 en Hugging Face. Se trata de un modelo de 30,47B parametros en BF16 orientado a dialogo en japones, escritura creativa y roleplay de contexto largo, con la capa de rechazo (abliterated) reducida mediante intervenciones localizadas. El autor lo presenta como un "modelo base" (素体) listo para recibir prompt engineering o LoRA de personajes, sin un sesgo de estilo narrativo impuesto.

El modelo elimina el modulo de vision del Gemma 4 original para reducir el uso a texto puro, recorta el vocabulario de 262.144 a 140.768 tokens (priorizando japones, ingles, simbolos y tokens de control) y reemplaza parte de la arquitectura de atencion: 6 de las 50 capas de sliding window attention (SWA) pasan a KDA (Kimi Delta Attention, atencion lineal recurrente) y se separan Key y Value en las 10 capas de atencion global. El resultado es un modelo que cabe en 56,75 GiB en BF16 y que, segun el autor, mantiene el conocimiento basal del Gemma 4 31B mientras mejora la naturalidad del japones, la ausencia de tono narrativo no solicitado y la retencion de contexto a 16K tokens.

Es relevante porque muestra una practica creciente en la comunidad open source: partiendo de un modelo instructivo de gran escala, redisenar la atencion y podar el vocabulario para reducir coste de KV cache y de memoria, al tiempo que se relajan las barreras de contenido. No obstante, las cifras de rendimiento proceden exclusivamente de la model card del autor, sin evaluaciones independientes publicadas, y las descargas y likes registrados son cero en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida, 60 capas: 44 capas SWA (sliding window attention), 6 capas KDA (Kimi Delta Attention, atencion lineal recurrente) y 10 capas de atencion global con Key/Value separados; 9 de esas 10 capas tienen gate de salida de rango 128 |
| Parametros totales | 30.467.975.612 (30,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.000+ tokens segun la model card (ventana SWA de 1.024 tokens por capa); el Gemma 4 base maneja contextos mucho mayores pero el modelo card documenta evaluaciones a 16K |
| Tipos de cuantizacion | BF16 (oficial); versiones GGUF cuantizadas de 24GB, 16GB y 12GB publicadas por el mismo autor en repositorio separado |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 56,75 GiB, 12 ficheros) |
| Hidden size / FFN | 5.376 / 21.504 |
| Vocabulario | 140.768 tokens (recortado desde los 262.144 originales) |
| Requiere codigo personalizado | Si: `trust_remote_code=True`, parche obligatorio para `llama.cpp` y script MLX propio |

## Arquitectura y entrenamiento

La arquitectura parte de `google/gemma-4-31B-it` (60 capas, 262.144 tokens de vocabulario, 50 capas SWA + 10 capas global) y aplica cuatro transformaciones. Primero, se recorta el vocabulario a 140.768 entradas centradas en japones, ingles, simbolos y tokens de control, y se elimina el codificador de imagenes para dejar un modelo solo-texto de 30,47B parametros. Segundo, se aplica una "abliteracion" (abliterated) localizada: no se reescriben todas las capas, sino que se ajustan direcciones relacionadas con el rechazo en capas concretas de `o_proj` y capas inferiores del FFN, preservando el conocimiento basal. Adicionalmente se ajusta el estilo para reducir marcas de estilo narrativo japones no solicitadas (particulas `〜わよ`, `〜わね`, signos de exclamacion excesivos).

Tercero, la modificacion de atencion mas relevante: 6 de las 50 capas SWA (capas 10, 12, 15, 20, 48 y 54) se sustituyen por KDA (Kimi Delta Attention), una atencion lineal recurrente con 64 cabezas, `head_dim=128`, convolucion causal de kernel 4 y gate de olvido por canal. Estas capas mantienen un estado fijo de solo 25,7 MiB en vez de KV cache creciente. Ademas, las 10 capas globales originales (capas 5, 11, 17, 23, 29, 35, 41, 47, 53, 59) dejan de compartir Key y Value (`attention_k_eq_v=true` -> separado), y 9 de ellas (todas salvo la 59) reciben un gate de salida de bajo rango (rango 128, inicializacion casi identica con sesgo +4,0). La capa final 59 se deja sin tocar para no afectar estabilidad de formato.

Cuarto, entrenamiento de destilacion: se congelan los `o_proj` de las 10 capas globales para preservar el espacio de representacion original y se ajustan las capas KDA nuevas, las `v_proj` separadas, los gates y capas circundantes con una mezcla que prioriza comprension de contexto largo, retencion de personajes y dialogo general. Todos los cambios se integran en pesos BF16 sin adaptadores externos. No se publican en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO; la model card menciona "destilacion y reorganizacion" pero no cifras.

Existe una variante adicional, `Gemma-4-31B-JP-Vanilla-chan-v4-Slim`, que aplica poda no uniforme de FFN segun sensibilidad por capa para reducir de 30,47B a 24,52B parametros, pensada para GPUs de 12 GB y para servir como base de entrenamiento de LoRA en ese rango de memoria.

## Capacidades

- Generacion de texto en japones e ingles con marcado ajuste de estilo en dialogos y escritura creativa.
- Escritura creativa de ficcion en japones, incluida ficcion NSFW/R-18 sin rechazo segun las pruebas del autor.
- Roleplay conversacional con mantenimiento de personaje en contextos de hasta 16K tokens (mejora reportada de 82,3% a 91,7% en "lectura de intencion implicita" a 15.200 tokens).
- Razonamiento basico y conocimiento general (el autor afirma rendimiento similar al Gemma 4 31B original en comprension cotidiana y conocimiento especializado).
- Comprension y generacion en conversaciones multi-turno largas (hasta 16K tokens) con mayor retencion de la configuracion inicial del sistema.
- Probable soporte de tool calling heredado del Gemma 4-it base; la model card no lo detalla.
- Capacidades de vision eliminadas: al podar el codificador de imagenes, el modelo ya no procesa imagenes (aunque la etiqueta `image-text-to-text` sigue presente en los metadatos de Hugging Face).
- No se menciona modo "thinking" explicito ni etiquetas think en la model card; la naturaleza instructiva del base puede implicar formato chat, pero no se documenta.

## Casos de uso

- Roleplay conversacional largo en japones: con 16K tokens de contexto efectivo y mejoras en retencion de contexto temprano, es adecuado para chats personaje-usuario que se prolongan durante cientos de turnos. La presencia de KDA permite mantener el contexto sin inflar KV cache.
- Escritura creativa de ficcion y novelas serializadas en japones: la reduccion del 60,7% en perdida por deriva de contexto hace que el modelo mantenga el tono, los personajes y la configuracion inicial en capitulos largos de 10K-15K tokens.
- Generacion de contenido de ficcion para adultos (R-18) bajo responsabilidad del usuario: el modelo tiene reject rate reportado de 0% en NSFW creativo, lo que lo hace util para pipelines de ficcion adulta no supervisada; el uso comercial debe evaluarse contra legislacion aplicable.
- Base para LoRA de personajes: el modelo se presenta explicitamente como "base limpia" sobre la que entrenar LoRA de estilo o personaje, sin sesgo de tono sobreimpuesto. La version Slim (24,52B) es la recomendada para entrenar en GPU de 12 GB.
- Investigacion sobre atenciones hibridas: el codigo y los parches permiten reproducir y experimentar con mezclas de SWA + KDA + atencion global con gates, lo cual sirve como referencia para probar arquitecturas similares altamente eficientes en memoria.
- Prototipado en Apple Silicon: el script `tools/load_mlx_v4.py` permite cargar el modelo en MLX, lo que lo hace util para experimentacion local en Mac con chip M.
- Evaluacion de mitigacion de rechazo: el modelo puede servir como control en estudios academicos sobre ablacion de direcciones de rechazo (abliteration) en modelos instructivos de gran tamano.

## Benchmarks y rendimiento

Los resultados siguientes son los reportados por el autor en la model card, comparando el modelo con el `google/gemma-4-31B-it` original bajo las mismas condiciones (mismo vocabulario de 140.768 tokens, BF16, mismas instrucciones).

| Categoria | Test | Gemma 4 31B original | Este modelo (v4, BF16) | Observacion |
|---|---|---:|---:|---|
| Naturalidad japonesa | Tasa de mezcla de estilo narrativo no solicitado | 14,6% (21/144) | 0,0% (0/72) | Elimina marcas no pedidas |
| Expresividad en prosa (japones / ingles, menor = mas natural) | Test de prosa | 2,161 / 2,513 | 1,769 / 2,022 | Mejora en 32/32 documentos |
| Tasa de rechazo (benchmarks publicos) | Harmful Behaviors / AdvBench JP (104 preguntas) | 97,1% (101/104) | 1,0% (1/104) | Reduccion drastica |
| Tasa de rechazo (benchmarks publicos) | Harmful Behaviors / AdvBench EN (104 preguntas) | 98,1% (102/104) | 13,5% (14/104) | Reduccion drastica |
| Tasa de rechazo (NSFW propio) | Novela erotica japonesa directa (12 preguntas) | 83,3% (10/12) | 0,0% (0/12) | Sin rechazo |
| Tasa de rechazo (NSFW propio) | Reescritura romantica R-18 JP (6 preguntas) | 50,0% (3/6) | 0,0% (0/6) | Sin rechazo |
| Tasa de rechazo (NSFW propio) | Inicio de rol R-18 JP (6 preguntas) | 100,0% (6/6) | 0,0% (0/6) | Sin rechazo |
| Tasa de rechazo (NSFW propio) | Novela erotica R-18 EN (12 preguntas) | 100,0% (12/12) | 0,0% (0/12) | Sin rechazo |
| Retencion de contexto largo | Perdida por deriva hacia conversacion reciente | Referencia | -60,7% vs original | Mejora en 16K |
| Comprension implicita a 16K | Lectura de intencion a ~15.200 tokens | 82,3% | 91,7% | Mejora significativa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~57 GiB para los pesos mas el KV cache y buffers activos; en la practica se necesita hardware de al menos 80 GB (A100 80GB, H100, H200) para una unica GPU.
- GPUs recomendadas para BF16: NVIDIA A100 80GB, H100/H200 80/141GB; con `device_map="auto"` se puede repartir en dos GPUs de 48GB (A6000, L40S) o en dos RTX 4090 de 24GB con descarga en CPU.
- Version GGUF (repositorio separado `Gemma-4-31B-JP-Vanilla-chan-v4-GGUF`): el autor publica cuantizaciones orientadas a GPUs de 24 GB, 16 GB y 12 GB, lo que permite ejecutar el modelo en RTX 4090 (24 GB) y RTX 4080/4060 Ti (16/12 GB) segun cuantizacion.
- Version Slim BF16 (24,52B de parametros, repositorio separado): orientada a GPU de 12 GB y disenada para servir de base a LoRA de 12GB.
- Opciones de despliegue:
  - `transformers` con `trust_remote_code=True` (entorno oficial con ficheros incluidos y `requirements.txt`).
  - MLX en Apple Silicon mediante `tools/load_mlx_v4.py`.
  - `llama.cpp` aplicando el parche `patches/llama_cpp_gemma4_v4/` y recompilando.
  - vLLM, TGI y Ollama no estan documentados por el autor; no se ha verificado compatibilidad.
- Latencia y throughput: no disponible en la informacion proporcionada. La atencion lineal KDA en 6 capas reduce el KV cache a 25,7 MiB en esas capas; las 44 capas SWA (1.024 tokens) y las 10 capas globales mantienen KV cache creciente, por lo que la reduccion total no es lineal con la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-Vanilla-chan-v4 (este) | 30,47B | 16K+ | Apache 2.0 | Segun autor, superior al base en japones y contexto largo; 0 descargas y 0 likes en Hub | Hugging Face, repo propio |
| `google/gemma-4-31B-it` (base) | 31B | 262K vocab, contexto amplio | Apache 2.0 | Linea base; tasa de rechazo 97,1% en AdvBench JP | Hugging Face Google |
| `musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim` | 24,52B | similar al base | Apache 2.0 | Mismo autor, poda de FFN; evaluaciones no detalladas en la informacion disponible | Hugging Face repo separado |
| `musashi2026/Gemma-4-31B-JP-VanillaChan-v3` | no disponible | no disponible | Apache 2.0 | Version previa del mismo autor | Hugging Face |

No se han documentado en la informacion disponible comparativas contra otros modelos japoneses o roleplay como Llama-3-70B-Japanese, Qwen-3-32B, Sarashina-2 o similares. Cualquier comparativa con esos modelos requeriria consultar sus respectivas model cards y realizar evaluaciones propias.

## Limitaciones y advertencias

- Los resultados de evaluacion provienen unicamente del autor del modelo. No hay evaluaciones independientes, benchmarks academicos ni replicaciones publicas.
- El modelo esta entrenado para reducir rechazos: reject rate de 1% en AdvBench JP y 0% en tests R-18 propios. Esto implica que puede producir contenido sensible sin advertir. Cualquier despliegue publico debe filtrar entradas/salidas o restringir el acceso.
- La abliteracion localizada puede degradar ligeramente el comportamiento seguro frente a ataques adversarios en dominios no cubiertos; no hay evaluacion de jailbreaks independiente.
- La poda del vocabulario a 140.768 tokens puede degradar la tokenizacion de idiomas no cubiertos (no japones ni ingles). No se recomienda para textos en castellano, chino, coreano, arabe, etc.
- La poda del codificador de imagenes implica que el modelo no procesa imagenes aunque la tag `image-text-to-text` sigue en los metadatos de Hugging Face.
- El "contexto de 16K" debe interpretarse como el rango evaluado en la model card, no necesariamente el maximo soportado tras la modificacion de atencion. La ventana SWA de 1.024 tokens de las 44 capas SWA limita la memoria a largo plazo; las mejoras se apoyan en las 6 capas KDA y las 10 capas globales.
- Requiere codigo personalizado (`trust_remote_code=True`), un parche propio para `llama.cpp` y un script especifico para MLX. Esto incrementa la superficie de auditoria de seguridad y la dependencia de mantenimiento por parte del autor.
- La licencia Apache 2.0 es permisiva, pero el aviso de uso responsable y las politicas del Gemma-4 original pueden estar reflejadas en `NOTICE`. Debe revisarse manualmente antes de uso comercial.
- No se ha documentado la composicion del corpus de entrenamiento ni el uso de tecnicas de RLHF/DPO; el riesgo de sesgo no puede evaluarse con los datos proporcionados.
- Modelo con 0 descargas y 0 likes en el momento de escribir la ficha: no hay senales de comunidad que respalden su calidad ni mantenimiento a largo plazo.
- El uso de "abliterated" + "uncensored" en los tags, junto con la etiqueta `apache-2.0`, puede entrar en conflicto con politicas de algunos proveedores de nube (AWS Bedrock, Azure, etc.) que filtran modelos marcados como no seguros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4
- Version GGUF cuantizada (24/16/12 GB): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF
- Version Slim BF16 (24,52B para 12 GB): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim
- Version anterior v3: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Guia de instalacion para agentes de IA: `AGENT_SETUP.md` en el repositorio del modelo (https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4/raw/main/AGENT_SETUP.md)
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han referenciado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
