# mondk/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario mondk. Se trata de una version "abliterada" del modelo base, es decir, se ha aplicado una tecnica de eliminacion selectiva de la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo ante peticiones que el alineamiento original bloquearia. El resultado es un modelo de 4.169.800.704 parametros (aproximadamente 4,17 mil millones) orientado a generacion de texto conversacional en ingles y chino.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base chino de la familia Nanbeige con arquitectura de transformer con bucles (looped transformer), una tecnica de desbloqueo etiquetada como "Loop-Aware Norm-Preserving Projected Orthogonal Abliteration" con num_loops=2 sobre 44 capas efectivas, y una conversion a GGUF compatible con llama.cpp que incluye soporte para decodificacion especulativa mediante un draft model de la comunidad. El repositorio ocupa 7,0 GB e incluye cuantizaciones BF16, Q8_0 y Q4_K_M.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para escenarios donde se necesita un modelo pequeno (3B-4B) que quepa en GPU de consumo, con contexto largo (hasta 65.536 tokens segun el quickstart) y con un sesgo de rechazo reducido. No obstante, la ausencia de benchmarks publicados en la informacion disponible limita la evaluacion objetiva de su calidad frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), soporte en llama.cpp via `nanbeige` |
| Parametros totales | 4.169.800.704 (aprox. 4,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun comando de ejemplo del autor) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (con imatrix WikiText-2, 64 chunks) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles, en la que un subconjunto de capas se reutiliza varias veces (num_loops=2), dando lugar a 44 capas efectivas. Esta configuracion permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros, lo que explica que un modelo de 4,17 B pueda tener una profundidad computacional mayor que un transformer convencional del mismo tamano. La conversion a GGUF requiere el soporte especifico para transformers con bucles que el autor indica que ya esta presente en `ggml-org/llama.cpp` mediante el script `convert_hf_to_gguf.py`.

El proceso de desbloqueo aplicado es una abliteracion ortogonal proyectada con preservacion de norma y consciente de los bucles (Loop-Aware Norm-Preserving Projected Orthogonal Abliteration) con num_loops=2 sobre el checkpoint `svd_mid_L4_21_a1.0`. Segun la model card, esta intervencion reduce las negativas ante peticiones daninas de 97/100 a 6/100 manteniendo respuestas fluidas en 100/100 casos, y preserva la coherencia medida en WikiText-2 (perplejidad BF16 de 45,0267 a 43,7153, con una divergencia KLD frente al BF16 base de 0,043937). No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Nanbeige4.3-3B.
- Generacion de codigo y matematicas a nivel de modelo pequeno (no se especifican resultados).
- Soporte de tool calling y function calling a traves del flag `--jinja` de llama.cpp, que habilita el uso de plantillas de chat con herramientas.
- Capacidad de agentes y razonamiento multi-paso limitada por el tamano del modelo; el contexto de 65.536 tokens permite mantener historiales largos.
- Modo "uncensored": reduce drásticamente las negativas ante peticiones que el modelo base rechazaria.
- Decodificacion especulativa opcional mediante un draft model GGUF de la comunidad (DFlash2), que acelera la generacion.
- Capacidades multilingues limitadas a en y zh segun los tags del repositorio.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el modelo esta disenado para producir texto fluido ante peticiones que un modelo alineado rechazaria, lo que lo hace adecuado para ficcion, roleplay y escritura creativa adulta en entornos controlados.
- Prototipado rapido en local: con cuantizacion Q4_K_M de 2,398 GiB, cabe en GPUs de consumo (8 GB o menos) y permite iterar en portatiles o estaciones de trabajo sin infraestructura dedicada.
- Asistentes conversacionales en chino e ingles: el soporte nativo de ambos idiomas y el contexto de 65.536 tokens permiten gestionar conversaciones multi-turno con historial extenso.
- Pipelines de generacion de codigo en local: integrable via llama.cpp u Ollama con `--jinja` para tool calling, util en entornos con requisitos de privacidad donde no se puede enviar codigo a APIs externas.
- Investigacion sobre alineamiento y abliteracion: el modelo sirve como caso de estudio reproducible de como la abliteracion afecta a la perplejidad y a la tasa de rechazo, con metricas concretas publicadas (97/100 a 6/100 negativas, KLD 0,043937).
- Despliegue en dispositivos con recursos limitados: la version Q4_K_M de 2,398 GiB permite ejecucion en CPU via llama.cpp con cuantizacion agresiva, util para demos y entornos embebidos.
- Evaluacion de decodificacion especulativa: el soporte de DFlash2 como draft model permite medir el impacto en throughput de tecnicas de speculative decoding en modelos con bucles.

## Benchmarks y rendimiento

La model card unicamente publica metricas de perplejidad en WikiText-2 y de tasa de rechazo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | BF16 | Q8_0 | Q4_K_M |
|---|---:|---:|---:|
| Tamano del archivo | 7,771 GiB | 4,130 GiB | 2,398 GiB |
| Perplejidad WikiText-2 | 27,2959 +/- 1,12127 | 27,5864 +/- 1,13499 | 28,3137 +/- 1,17220 |
| Negativas ante peticiones daninas | 6/100 (vs 97/100 del base) | no disponible | no disponible |
| Respuestas fluidas | 100/100 | no disponible | no disponible |
| KLD vs base BF16 | 0,043937 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para BF16 (7,771 GiB), 4,5 GB para Q8_0 (4,130 GiB) y 2,7 GB para Q4_K_M (2,398 GiB), sin contar el overhead de contexto.
- GPU recomendadas: A100 o H100 para BF16 y contextos largos; RTX 4090, RTX 3090 o RTX 4080 para Q8_0 y Q4_K_M con contexto completo.
- Cabe en GPU de consumo: si, Q4_K_M en GPUs de 6-8 GB (RTX 3060, RTX 4060, GTX 1660 Super con 6 GB) y Q8_0 en GPUs de 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF. El autor proporciona un comando de ejemplo con `-ngl 99 -fa on -c 65536`.
- Latencia y throughput: no disponibles. El autor menciona la posibilidad de usar decodificacion especulativa con DFlash2 (`--spec-type draft-dflash2 --spec-draft-n-max 7`) para acelerar la generacion, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF (este) | 4,17 B | 65.536 | Apache 2.0 | GGUF | Abliterado, arquitectura con bucles |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17 B | no disponible | Apache 2.0 | safetensors | Modelo original alineado |
| Llama 3.2 3B Instruct | 3,21 B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Alternativa pequena multilingue |
| Qwen2.5 3B Instruct | 3,09 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa pequena con buen soporte de tool calling |

La comparacion con Llama 3.2 3B y Qwen2.5 3B es orientativa: no se dispone de benchmarks comparativos publicados para este modelo en la informacion disponible, por lo que la eleccion entre alternativas deberia basarse en pruebas propias. La principal ventaja diferencial de este modelo es su condicion de abliterado y su arquitectura con bucles; su principal desventaja es la ausencia de evaluacion estandar y su limitacion a ingles y chino.

## Limitaciones y advertencias

- La abliteracion elimina parcialmente el alineamiento de seguridad: el modelo puede generar contenido danino, ilegal o sexualmente explicito. No debe desplegarse en entornos publicos sin moderacion externa.
- Sesgos conocidos: no se documentan en la model card; al derivar de un modelo base chino, es probable que herede sesgos culturales y linguisticos de su dataset de entrenamiento.
- Riesgo de alucinacion: elevado en un modelo de 4,17 B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Limitaciones de idioma: solo se declaran en y zh; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado por IA.
- Caveat de produccion: la decodificacion especulativa con DFlash2 depende de un draft model de la comunidad (`aj9o9/Nanbeige4.3-3B-Dflash2-GGUF`) cuya calidad y mantenimiento no estan garantizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la fecha habitual de publicacion de modelos, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mondk/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Coleccion del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Draft model para decodificacion especulativa: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- llama.cpp (soporte de transformers con bucles): https://github.com/ggml-org/llama.cpp
