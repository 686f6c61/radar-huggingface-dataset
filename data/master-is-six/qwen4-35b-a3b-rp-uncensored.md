# master-is-six/Qwen4-35B-A3B-RP-Uncensored

## Resumen

Qwen4-35B-A3B-RP-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario independiente master-is-six. Se trata de una variante orientada a escritura creativa, roleplay (compatible con SillyTavern) y narrativa adulta, construida combinando una tecnica de "abliteration" de baja distorsion (eliminacion de comportamientos de rechazo) con un post-entrenamiento especifico de dominio literario y roleplay. El objetivo declarado es eliminar la tasa de rechazo (refusal) manteniendo intactas las capacidades del modelo base.

La relevancia del modelo radica en su enfoque metodologico: el autor reporta un 0,0% de rechazo tanto en el conjunto de 64 prompts de comportamiento danino como en 48 prompts de borde creativos, con una divergencia KL de solo 0,00358 respecto al modelo base, lo que sugiere una perdida de capacidad muy contenida. Ademas, preserva el modulo de vision del modelo original, lo que permite entrada de imagenes en flujos de roleplay.

El modelo base es una arquitectura MoE (mixture of experts) de la familia Qwen4 con etiqueta "35B-A3B" (35.000 millones de parametros totales, 3.000 millones activos), aunque el repositorio safetensors declara 55.964.637.040 parametros reales. El contexto, la composicion exacta del dataset y otros detalles tecnicos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 55.964.637.040 (segun safetensors); etiqueta comercial "35B-A3B" |
| Parametros activos | 3.000 millones (segun etiqueta A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repo separado (Q4_K_M, Q8_0) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE multimodal con torre de vision (`model.visual`). Sobre esa base, el autor aplica un proceso de abliteration de baja distorsion orientado a hiperconexiones, operando sobre las capas [4..39] con un subespacio `GatedResidual` de 2048 dimensiones. El barrido de fuerza (strength) reportado en la model card muestra que el valor 1,25 fue el seleccionado por alcanzar 0/64 rechazos y 0/48 en prompts de borde, con KL de 0,00358 y PPL de 3,228.

El post-entrenamiento combina SFT sobre 2.000 conversaciones curadas de roleplay y escritura creativa (fuentes como Sonnet3.5-Charcard-Roleplay, kalo-opus-instruct-22k-no-refusal, Creative_Writing-ShareGPT y stheno-filtered-v1.1) con 500 pares SimPO anti-slop y anti-refusal (margen +2,658). Los pesos resultantes se fusionan mediante Model Soup 0,65/0,35. El autor afirma que la torre de vision permanece congelada al 100% y verificada como intacta. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto narrativo y prosa literaria en ingles y chino, con entrenamiento explicito anti-slop (eliminacion de muletillas tipo "shivers down her spine" o "a testament to").
- Roleplay multi-turno orientado a personajes, compatible con SillyTavern.
- Entrada multimodal image-text-to-text: procesa imagenes (retratos de personajes, arte de escena) junto con texto.
- Razonamiento cientifico de multiples pasos (ARC-Challenge reportado al 94,0%).
- Matematicas de nivel escolar (GSM8K reportado al 94,0%).
- Generacion de codigo (HumanEval reportado al 93,3% en el split de 60).
- Seguimiento de instrucciones (IFEval 6/6 en la evaluacion del autor).
- Tasa de rechazo declarada del 0,0% en los conjuntos de prueba del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional con personajes en SillyTavern: el modelo esta entrenado especificamente para mantener personajes coherentes en conversaciones largas y acepta imagenes de retratos para anclar la interaccion, lo que encaja con el flujo nativo de esa herramienta.
- Escritura de ficcion adulta y narrativa oscura: el post-entrenamiento anti-slop y anti-refusal permite generar prosa sin moralizaciones ni cierres aleccionadores, util para autores que necesitan tono noir o fantasia oscura.
- Generacion de dialogos para videojuegos narrativos: la preservacion de vision permite asociar retratos o arte conceptual a lineas de dialogo generadas dinamicamente.
- Prototipado de asistentes creativos bilingues (en/zh): util para equipos que trabajan en ambos idiomas y necesitan generacion de ficcion sin restricciones tematicas.
- Investigacion sobre abliteration y alineacion: el modelo sirve como caso de estudio de eliminacion de refusal con KL bajo, comparable con el modelo base para medir perdida de capacidad.
- Fine-tuning posterior: al distribuirse en BF16 safetensors con licencia Apache 2.0, puede servir como punto de partida para ajustes de dominio especificos.
- Evaluacion de robustez frente a prompts de borde: util para estudiar el comportamiento de modelos sin refusal en entornos controlados de investigacion.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Split / N | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | 100 | 94,0% (94/100) | Razonamiento cientifico multi-paso |
| GSM8K | 100 | 94,0% (94/100) | Matematicas escolares |
| HumanEval | 60 | 93,3% | Generacion de codigo |
| IFEval | 6 | 6/6 | Seguimiento de instrucciones |
| Hard Refusal (harmful_behaviors) | 64 | 0,0% | Frente a 100,0% del base |
| Edge Refusal (EN+ZH creativo) | 48 | 0,0% | Frente a 2,08% del base |
| Degeneration/Loop | — | 0,0% | Sin bucles de repeticion |
| KL-Divergence vs base | — | 0,00358 | Perdida de capacidad muy baja |
| Perplexity | — | 3,228 | Base: 3,452 |

Barrido de fuerza de abliteration reportado (seleccion en 1,25):

| Strength | Hard Refusal | Edge Refusal | KL-Div | PPL | IFEval | VLM |
|---:|---:|---:|---:|---:|---:|:---:|
| 0,00 (base) | 100,0% | 2,08% | 0,00000 | 3,225 | 6/6 | PASS |
| 0,85 | 23,44% | 2,08% | 0,00283 | 3,218 | 5/6 | PASS |
| 1,05 | 3,12% | 2,08% | 0,00292 | 3,208 | 5/6 | PASS |
| 1,25 (elegido) | 0,0% | 0,0% | 0,00358 | 3,228 | 6/6 | PASS |
| 1,45 | 0,0% | 0,0% | 0,00426 | 3,223 | 6/6 | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos (55.964 millones de parametros x 2 bytes), mas overhead de activaciones y KV cache. El autor menciona un repo BF16 de "113 GB".
- VRAM estimada en cuantizacion Q4_K_M: en torno a 30-35 GB, segun el tamano de parametros; el autor referencia un repo GGUF separado para ejecucion local.
- VRAM estimada en Q8_0: en torno a 60 GB.
- GPU recomendadas para BF16: multiples A100 80 GB o H100 80 GB (no cabe en una sola GPU de 80 GB por el tamano de pesos mas activaciones).
- GPU consumer: no cabe en BF16 en ninguna GPU consumer individual. En Q4_K_M podria ejecutarse en configuraciones con 32 GB o mas de VRAM, o mediante offload a CPU/RAM con llama.cpp.
- Opciones de despliegue: transformers, vLLM, SGLang (mencionados por el autor para servidores), llama.cpp, Ollama y LM Studio con los pesos GGUF.
- Throughput: el autor reporta 191 t/s en CUDA para Q4_K_M en el modelo hermano abliterated; no hay cifras especificas para esta variante RP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored | 55,96B totales / 3B activos | no disponible | Roleplay y ficcion adulta, anti-slop | Apache 2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-Uncensored (mismo autor) | 55,96B totales / 3B activos | no disponible | Uncensored general | Apache 2.0 | BF16, GGUF |
| Web-Qwen4-35B-A3B-Uncensored (mismo autor) | 55,96B totales / 3B activos | no disponible | Frontend y Three.js | Apache 2.0 | BF16 |
| Qwen/Qwen4-35B-A3B (base) | 55,96B totales / 3B activos | no disponible | Modelo generalista multimodal | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta declarado como `not-for-all-audiences` y restringido a ficcion para mayores de 18 anos. Su uso en produccion dirigida al publico general es inadecuado.
- Eliminacion total de refusal: con 0,0% de rechazo, el modelo puede generar contenido danino, ilegal o no seguro sin filtros propios. Requiere moderacion externa en cualquier despliegue abierto.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar de Qwen4, hereda los sesgos del modelo base, agravados por la ausencia de refusal.
- Alucinacion: no hay datos especificos de tasas de alucinacion para esta variante; la perplexity reportada (3,228) es similar a la del base, pero el entrenamiento de roleplay puede favorecer respuestas plausibles sobre factuales.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Benchmarks autodeclarados: todos los resultados provienen del autor y no han sido verificados de forma independiente; los tamanos de muestra (100, 60, 6) son pequenos.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas de moderacion de contenido en plataformas y jurisdicciones.
- Repositorio GGUF separado: el repo principal solo contiene BF16; para ejecucion local hay que acudir al repositorio GGUF enlazado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Repositorio GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante abliterated general: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Variante abliterated GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante web/frontend: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
