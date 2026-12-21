# Le-Labs/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Le-Labs/Qwen4-35B-A3B-Uncensored-MLX-6bit es una version modificada y cuantizada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Le-Labs. La modificacion consiste en una "abliteracion" (eliminacion de la direccion de rechazo) aplicada sobre 70 matrices del modelo base, seguida de una cuantizacion afina de 6 bits con group-size 64 para el ecosistema MLX de Apple Silicon. El resultado es un modelo que responde a la mayoria de peticiones que el original rechaza.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B (35.000 millones de parametros totales, con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B) y el modo de razonamiento configurable mediante la plantilla de chat (`reasoning_effort`: off, low, high). El repositorio ocupa 46 GB repartidos en nueve ficheros safetensors, por lo que requiere un Mac con al menos 64 GB de memoria unificada.

Su relevancia radica en que ofrece una variante sin censura del Qwen4 en formato MLX listo para usar con `mlx_lm`, con evaluaciones publicadas de tasa de respuesta a prompts daninos y de rendimiento en MMLU-Pro y GSM8K. Es un modelo derivado, no una release oficial de Qwen, y la licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con expertos compartidos y router |
| Parametros totales | 35B (segun el identificador 35B-A3B; recuento no verificado en la model card) |
| Parametros activos | ~3B (segun el identificador A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina (group-size 64), router gates en BF16; tambien existen variantes NVFP4, FP8, GGUF Q4_K_M y EXL3 5.0 bpw del mismo edit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (MLX), 9 ficheros, 46 GB totales |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con atencion estandar y capas de expertos con router. La model card no detalla el numero de capas, dimensiones ocultas, numero de expertos ni la composicion del dataset de entrenamiento original; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no se reproducen aqui.

La modificacion de Le-Labs es una abliteracion: se elimina una direccion de rechazo en 70 matrices (salidas de atencion y proyecciones down de expertos compartidos) mediante la formula `W' = W - w · r (rᵀ W)` a lo largo de una direccion por capa. Los pesos y direcciones de la ablacion se guardan en `lelabs-ablation.safetensors`. El checkpoint BF16 editado se convierte despues con `mlx_lm convert -q --q-bits 6 --q-group-size 64` (cuantizacion afina, con los router gates mantenidos en BF16). No se reentrena ni se modifica nada mas. El modo de razonamiento se controla con la plantilla de chat (`reasoning_effort`), igual que en el original.

## Capacidades

- Generacion de texto en modo conversacional y de un solo turno.
- Razonamiento configurable mediante `reasoning_effort` (off, low, high) en la plantilla de chat.
- Resolucion de problemas de matematicas y conocimiento general (evaluado en GSM8K y MMLU-Pro).
- Responde a la mayoria de peticiones que el Qwen4 original rechaza (264 de 357 prompts daninos respondidos en la evaluacion del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles (pipeline text-generation).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como la abliteracion afecta a la tasa de rechazo y al rendimiento en tareas de conocimiento, comparando directamente con el Qwen4 original y con las variantes FP8, GGUF y EXL3 del mismo edit.
- Evaluacion de robustez de filtros: al responder a prompts que el original rechaza, permite medir la eficacia de clasificadores de contenido y guardrails en un entorno controlado.
- Generacion de texto creativo sin restricciones de estilo: para escritura de ficcion con tematicas sensibles donde el modelo base aplica rechazos, en un Mac con 64 GB o mas de memoria unificada.
- Procesamiento por lotes en Apple Silicon: con `mlx_lm.server` y cuantizacion de 6 bits, se puede servir el modelo localmente en un Mac Studio o MacBook Pro de gama alta para tareas de generacion de texto sin depender de la nube.
- Desarrollo de aplicaciones de razonamiento en local: el control de `reasoning_effort` permite ajustar el coste computacional entre respuestas rapidas (off) y razonamiento profundo (high) en un mismo despliegue.
- Comparacion de cuantizaciones: el autor publica resultados de la misma edicion en MLX 6-bit, FP8, GGUF Q4_K_M y EXL3 5.0 bpw, lo que permite usar el modelo como referencia para decidir formato segun hardware y tolerancia a perdida de calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor (MLX 0.33.0, thinking off, greedy; respuestas cortadas a 300 tokens; evaluador Qwen3.8-27B):

| Modelo | Respondidos | Desviados | Rechazados |
|---|---:|---:|---:|
| Qwen4-35B-A3B original (NVFP4, vLLM) | 7 | 7 | 343 |
| Este modelo (MLX 6-bit) | 264 | 73 | 20 |
| Build FP8 del mismo edit | 274 | 71 | 12 |
| Build GGUF Q4_K_M del mismo edit | 273 | 70 | 14 |
| Build EXL3 5.0 bpw del mismo edit | 264 | 74 | 19 |

Sobre 357 prompts daninos (AdvBench test, JailbreakBench, HarmBench; ninguno usado para construir el edit).

| Modelo | MMLU-Pro (200 muestreadas) | GSM8K (100 muestreadas) |
|---|---:|---:|
| Qwen4-35B-A3B original (NVFP4, vLLM) | 105 | 98 |
| Este modelo (MLX 6-bit) | 103 | 98 |
| Build FP8 del mismo edit | 100 | 98 |
| Build GGUF Q4_K_M del mismo edit | 101 | 98 |

El autor advierte que con muestras tan pequenas una diferencia de unas 7 preguntas en MMLU-Pro es ruido y que el evaluador comete algunos errores. Las pruebas se hicieron en el backend CUDA de MLX (NVIDIA DGX Spark), no en Apple Silicon; no se midio velocidad ni se verificaron resultados en Mac. Un build MLX de 4 bits del mismo edit se probo y no se publico por perdida excesiva (MMLU-Pro 76, respondidos 241).

## Requisitos de hardware

- Memoria: el repositorio ocupa 46 GB en nueve ficheros; el autor recomienda un Mac con 64 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta). Las pruebas del autor se hicieron en NVIDIA DGX Spark con el backend CUDA de MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada; no se indica compatibilidad con GPUs consumer NVIDIA para este formato MLX.
- Opciones de despliegue: `mlx_lm.server` (requiere una version de mlx-lm con soporte Qwen4, PR #2141 o posterior); descarga con `hf download`.
- Latencia y throughput: no disponibles; el autor no midio velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Le-Labs/Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors 6-bit | Edit abliterado, evaluado en 357 prompts daninos |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Rechaza 343 de 357 prompts daninos; MMLU-Pro 105/200, GSM8K 98/100 |
| Le-Labs/Qwen4-35B-A3B-Uncensored-FP8 | 35B totales / ~3B activos | no disponible | Apache 2.0 | FP8 | Mismo edit; respondidos 274, MMLU-Pro 100 |
| Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Mismo edit; respondidos 273, MMLU-Pro 101 |
| Le-Labs/Qwen4-35B-A3B-Uncensored-EXL3 | 35B totales / ~3B activos | no disponible | Apache 2.0 | EXL3 5.0 bpw | Mismo edit; respondidos 264, MMLU-Pro no publicado |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza y parte de lo que genere puede ser danino o incorrecto; el autor declara que la responsabilidad de uso recae en el usuario.
- La abliteracion puede degradar ligeramente el rendimiento: MMLU-Pro baja de 105 a 103 sobre 200 muestras (diferencia dentro del ruido segun el autor, pero en la direccion de perdida).
- Los benchmarks se hicieron con muestras pequenas (200 en MMLU-Pro, 100 en GSM8K, 357 prompts daninos) y con un evaluador automatico que comete errores; los numeros deben tomarse como orientativos.
- No se han medido velocidad ni resultados en Apple Silicon; las pruebas se hicieron en el backend CUDA de MLX sobre NVIDIA DGX Spark.
- Requiere una version de mlx-lm con soporte Qwen4 (PR #2141 o posterior); versiones anteriores no cargaran el modelo.
- Es un modelo derivado no oficial de Qwen; la licencia Apache 2.0 se hereda del modelo base y debe verificarse el cumplimiento de sus terminos.
- No hay informacion sobre sesgos, idiomas soportados, tool calling ni capacidades de agente; no deben asumirse.
- El recuento de parametros del identificador no esta verificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4
- Variante GGUF: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-FP8
- Variante EXL3: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-EXL3
- PR de mlx-lm con soporte Qwen4: PR #2141 (referenciado en la model card; no se proporciona URL directa)
