# Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-aff es un contenedor cuantizado en formato `affinity` (2.875 bits por peso, esquema `q2p875q4`) del checkpoint `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, a su vez derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario Muoniolalusta y no es una release oficial de DeepSeek. El modelo es un transformer MoE multimodal (image-text-to-text) de 40 capas, 384 expertos enrutados, dimension oculta 5120 e intermedia 2304, con una cabeza de vision ViT incluida en el repositorio como `vision.safetensors` (925,6 MiB, 266 tensores BF16).

Su relevancia es fundamentalmente de nicho: el contenedor esta disenado y calibrado para dos GPU AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4, tensor parallel = 2) mediante un motor propio en Rust con kernels HIP, y solo carga en ese motor (`affinity` v6.11.0 o superior, recomendado v6.12.0). No es compatible con llama.cpp, vLLM ni SGLang. El repositorio pesa 417,4 GB y se distribuye en 5 partes de 40 GiB para respetar el limite de 50 GiB por fichero de Hugging Face.

La variante "UNCENSORED" procede del fine-tune base sin filtros de rechazo, y la cuantizacion a 2.875 bpw busca reducir el peso del modelo lo suficiente para caber en un nodo de dos GPU de gama profesional RDNA 4, a costa de una perdida de calidad medible (perplejidad de 1.9636 en el calibrado `1214-v2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con ViT de vision; 40 capas, 384 expertos enrutados |
| Parametros totales | No disponible de forma explicita; dimension oculta 5120 e intermedia 2304, con 384 expertos enrutados |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q2p875q4` (2.875 bpw en expertos enrutados, imatrix nativa `1214-v2`); 925 tensores densos en FP8 E4M3; variante `mxfp4mix` mencionada para otros checkpoints |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `affinity` (`.aff`, `.dspark.aff`, `.engram`) en 5 partes de 40 GiB; `vision.safetensors` en BF16 |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` y `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` |
| Libreria / pipeline | `affinity` / `image-text-to-text` |
| Tamano del repositorio | 417,4 GB (191,32 GiB en las 5 partes de pesos) |

## Arquitectura y entrenamiento

El checkpoint base es un modelo MoE de 40 capas con 384 expertos enrutados, dimension oculta de 5120 y dimension intermedia de 2304. La rama de vision es un ViT de DeepSeek con 266 tensores BF16 extraidos de los shards `00001..00034` del checkpoint `1214` y empaquetados de forma independiente en `vision.safetensors`, lo que evita descargar 221,2 GiB de shards FP8 del repositorio base. El contenedor incluye ademas tablas Engram (`model-uc-1214.engram`), cuyo fichero de lookup MXFP8 de 188,8 GiB reside en los shards `00047` y `00048` del checkpoint `OpenUncensored`.

La cuantizacion se realizo con imatrix nativa de GPU sobre el checkpoint `1214` (`imatrix-1214-native.gguf`, 512 x 512 = 262.144 tokens nativos a 166,0 tok/s), cubriendo 15.360 de 15.360 hashes unicos de experto, con codebook `uc1214-cb.raw` (hash `32df6b1ce20a1419`). Los 925 tensores densos se mantienen en FP8 E4M3. No hay informacion disponible sobre el numero total de tokens de preentrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. El fine-tune "UNCENSORED" elimina los mecanismos de rechazo del checkpoint original; no se documenta la metodologia concreta de ese proceso.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`): la rama ViT permite entrada de imagenes, con soporte de multi-imagen mediante `role == "tool"` a partir de `v6.11.1`.
- Cache de prefijo de vision con LRU por SHA-256 (aciertos de 0,0 ms) y cache de prefijo de texto.
- Capacidad de codigo y matematicas heredada del modelo base (el ecosistema incluye variantes como `1017-MoonMath`), aunque no hay benchmarks publicados para este contenedor.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita en la informacion disponible.
- Tool calling / function calling: no documentado de forma explicita; existe integracion de imagenes en mensajes con `role == "tool"`.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": el fine-tune elimina las politicas de rechazo del modelo original, lo que amplia el rango de respuestas generadas.
- Guarda de control de tokens (`AFF_LITERAL_USER_TOKENS=1`) en el motor v6.12.0.

## Casos de uso

- Inferencia multimodal en hardware AMD RDNA 4: el caso principal es desplegar un MoE de gran tamano con vision en dos Radeon AI PRO R9700 usando el motor `affinity`, aprovechando la cuantizacion a 2.875 bpw para reducir la huella de memoria frente al checkpoint FP8 original.
- Analisis de imagenes en local con requisitos de privacidad: la rama ViT y la cache de prefijo de vision permiten procesar imagenes repetidas sin recalcular el encoder, util en flujos donde las imagenes no pueden salir de la infraestructura propia.
- Investigacion sobre cuantizacion extrema de MoE: el contenedor documenta imatrix nativa, codebook y hashes de experto, lo que lo convierte en un caso de estudio reproducible para medir el impacto de 2.875 bpw en perplejidad (1.9636) y calidad de salida.
- Evaluacion de modelos sin filtros de rechazo: util para estudiar comportamiento de modelos "uncensored" en tareas de red teaming, analisis de sesgos y evaluacion de seguridad, siempre en entornos controlados.
- Procesamiento de documentos con imagenes y texto: pipelines que combinan OCR visual y generacion de texto en un solo modelo, con multi-imagen en mensajes de herramienta a partir de `v6.11.1`.
- Despliegue en nodos con VRAM limitada: frente a los 221,2 GiB de shards FP8 del checkpoint base para la parte de vision, el `vision.safetensors` de 925,6 MiB reduce drasticamente el almacenamiento necesario.
- Experimentacion con motores de inferencia alternativos: el repositorio companion en GitHub incluye kernels HIP, Dockerfiles, benchmarks y manifiestos de despliegue, util para quien quiera reproducir o extender el motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perplejidad del calibrado: 1.9636 PPL para la cuantizacion `q2p875q4` con imatrix nativa `1214-v2`. El motor reporta 166,0 tok/s durante la generacion de la imatrix (262.144 tokens nativos) en la configuracion de dos R9700, y una carga de `vision.safetensors` de 0,7 ms.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos ocupan 191,32 GiB en 5 partes de 40 GiB, mas las tablas Engram de 188,8 GiB en shards `00047`/`00048` del checkpoint base y el `vision.safetensors` de 925,6 MiB. El despliegue de referencia usa dos GPU con tensor parallel = 2.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4) es la configuracion objetivo y calibrada. No hay soporte documentado para NVIDIA A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo; el contenedor esta disenado para GPU profesionales AMD RDNA 4 en pareja.
- Opciones de despliegue: exclusivamente el motor `affinity` (Rust, kernels HIP) del repositorio `drwolfen/deepseek-v4.1-flash-r9700-affinity`, version v6.11.0 o superior (v6.12.0 recomendada). No carga en llama.cpp, vLLM ni SGLang.
- Ficheros base requeridos: `tokenizer.json`, `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del checkpoint correspondiente, mas `vision.safetensors` para la rama de vision.
- Latencia y throughput: 166,0 tok/s reportados durante la calibracion de la imatrix; no hay datos de throughput de inferencia en produccion.
- Ajustes recomendados en v6.12.0: `--placement-hysteresis 2.2 --placement-min-gain 4.5` (reduce el churn de colocacion del 97 % al 59-62 %) y directorios separados de cache de prefijo y guardado de colocacion por perfil de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-aff (este) | MoE 40 capas, 384 expertos, 2.875 bpw | No disponible | PPL 1.9636 (calibrado) | MIT | Hugging Face, 417,4 GB, solo motor affinity |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | Mismo checkpoint base en formato original | No disponible | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Mismo checkpoint base oficial | No disponible | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017-MoonMath-aff | Variante MoonMath del mismo linaje, `q2p875q4` + `mxfp4mix` | No disponible | No disponible | MIT (segun el repositorio) | Hugging Face, mismo motor affinity |

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo carga en el motor `affinity` v6.11.0+ sobre GPU AMD RDNA 4; no funciona en llama.cpp, vLLM ni SGLang, lo que descarta practicamente cualquier stack de inferencia estandar.
- Cuantizacion agresiva a 2.875 bpw: aunque la imatrix nativa mitiga la perdida, la perplejidad de 1.9636 indica degradacion respecto al checkpoint FP8 original; no hay evaluaciones de calidad por tarea.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base es un MoE cuantizado y el fine-tune "uncensored" elimina los filtros de rechazo, lo que puede aumentar la generacion de contenido no verificado o inapropiado.
- Regla de emparejamiento estricta: nunca mezclar `.aff`, `.dspark.aff`, `.engram`, tablas Engram `00047`/`00048` ni shards ViT entre revisiones (`1214`, `1017-MoonMath`, `1017-UNCENSORED`, `0925`); mezclarlos produce fallos de carga o resultados incorrectos.
- Dependencia de ficheros externos: requiere `tokenizer.json` y los shards `00047`/`00048` del checkpoint base, ademas de las tablas Engram de 188,8 GiB, por lo que el despliegue completo supera ampliamente el tamano del repositorio.
- Licencia MIT declarada, pero el modelo base y el fine-tune intermedio no documentan sus terminos en la informacion disponible; verificar antes de uso comercial.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni resultados de terceros.
- No es una release oficial de DeepSeek; el autor del contenedor es un usuario individual y el proyecto depende de un unico repositorio companion en GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff
- Modelo base (fine-tune): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor (GitHub): https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity
- Release v6.12.0: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.12.0
- Release v6.11.1: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.11.1
- Release v6.11.0: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.11.0
- Variante 1017-MoonMath: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff
- Variante 1017-UNCENSORED: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw
- Variante 0925: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw
