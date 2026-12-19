# infosave/Aion-1.0-Instruct-2.3B-cmf

## Resumen

Aion-1.0-Instruct-2.3B-cmf es una version cuantizada del modelo Aion-1.0-Instruct-2.3B de Microsoft, un modelo de 2.3B parametros disenado para ejecucion en dispositivo (on-device) y orientado a tareas de resumen, reescritura y chat en ocho idiomas con una ventana de contexto de 32 768 tokens. La version que nos ocupa la publica el usuario infosave y se distribuye en el formato CMF (Cortiq Model Format), un contenedor de pesos pensado para el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning.

El modelo base es un transformer denso de 2.3B parametros. La contribucion de esta ficha es la cuantizacion: se ofrecen dos ficheros, uno de 8 bits (2.31 GB) y otro de 4 bits GPTQ con embeddings en 8 bits (1.41 GB), frente a los 4.58 GB del modelo en bf16. La relevancia actual radica en que permite ejecutar un modelo de chat multilingue de calidad razonable en GPU de consumo, portatiles con Apple Silicon e incluso CPU, con backend CUDA, Vulkan, DX12 o Metal.

La licencia es MIT, lo que facilita el uso comercial, y el modelo declara soporte para ingles, aleman, espanol, portugues, italiano, frances, chino y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: microsoft/Aion-1.0-Instruct-2.3B) |
| Parametros totales | 2.3B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (ventana deslizante de 2048 tokens segun la model card) |
| Tipos de cuantizacion | 8-bit (q8_2f, por defecto) y 4-bit GPTQ con embeddings 8-bit (q4tp) |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | CMF (Cortiq Model Format); el modelo base original esta en safetensors |

## Arquitectura y entrenamiento

El modelo base, Aion-1.0-Instruct-2.3B de Microsoft, es un transformer denso de 2.3B parametros con una ventana de contexto de 32 768 tokens y una ventana deslizante interna de 2048 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion y el formato de empaquetado. El fichero de 4 bits se obtiene mediante GPTQ sobre 4096 tokens de WikiText-2, codigo y respuestas del propio modelo en su plantilla de chat, con escalas por canal y un refinamiento posterior. El fichero de 8 bits es el valor por defecto y reproduce de forma exacta las respuestas greedy del modelo en bf16 ejecutado con Transformers, segun la model card. El motor `cortiq` renderiza la plantilla de chat del modelo y parsea sus llamadas a herramientas.

## Capacidades

- Generacion de texto en modo chat con plantilla de conversacion propia.
- Resumen (summarization) y reescritura (rewriting), tareas para las que el modelo esta explicitamente orientado.
- Razonamiento y matematicas basicas: la model card reporta GSM8K de 71.57 en la version 8-bit.
- Seguimiento de instrucciones: IFEval de 81.36 en la version 8-bit.
- Soporte de tool calling / function calling: el motor `cortiq` parsea las llamadas a herramientas del modelo.
- Capacidades multilingues en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ejecucion en multiples backends: CUDA, Vulkan, DX12, Metal y CPU.
- No se menciona soporte de vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Resumen de documentos largos: con 32 768 tokens de contexto, el modelo puede resumir informes, articulos o hilos de conversacion extensos en una sola pasada, tarea para la que esta explicitamente entrenado.
- Reescritura y correccion de texto: util para normalizar tono, estilo o gramatica en contenidos editoriales o de marketing en cualquiera de los ocho idiomas soportados.
- Chat de atencion al cliente en dispositivo: al ejecutarse en portatiles y GPU de consumo con 1.4-2.3 GB de pesos, permite desplegar un asistente conversacional local sin depender de la nube.
- Asistente integrado en aplicaciones de escritorio: el motor `cortiq` en Rust, sin Python, facilita incrustar el modelo en aplicaciones nativas para Linux, macOS y Windows.
- Traduccion y adaptacion multilingue: el soporte de ocho idiomas permite tareas de traduccion y localizacion de contenidos breves.
- Procesamiento por lotes en CPU: con 40.2 tok/s en CPU de un MacBook Air M4 para el fichero de 4 bits, es viable procesar volumenes moderados de texto sin GPU.
- Prototipado de pipelines con tool calling: el parseo de llamadas a herramientas permite construir agentes sencillos que invocan funciones externas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con lm-evaluation-harness 0.4.13, plantilla de chat del modelo con fecha fija y decodificacion greedy, sobre NVIDIA L4 (24 GB):

| Benchmark | Setting | Tarjeta de Microsoft | Transformers bf16 | q8_2f | q4tp |
|---|---|---:|---:|---:|---:|
| MMLU | 0-shot | 55.15 | 54.87 | 55.14 | 54.55 |
| MMLU-Pro | 5-shot | 33.35 | 32.27 | 32.46 | 31.24 |
| GSM8K | 5-shot como turnos de chat | 74.91 | 71.95 | 71.57 | 68.99 |
| IFEval | 0-shot, chat | 83.90 | 81.73 | 81.36 | 79.50 |

Perplejidad en WikiText-2 (12 ventanas de 512 tokens):

| Fichero | Cuantizacion | Tamano | WikiText-2 ppl | Rust ppl | Python ppl |
|---|---|---:|---:|---:|---:|
| q8_2f | 8-bit | 2.31 GB | 14.25 | 7.66 | 7.26 |
| q4tp | 4-bit GPTQ | 1.41 GB | 14.61 | 7.83 | 7.43 |
| Referencia | Transformers bf16 | 4.58 GB | 14.24 | 7.66 | 7.26 |

Sobre 4 ventanas de 4096 tokens (mas alla de la ventana deslizante de 2048): q8_2f 9.47, bf16 9.46, q4tp 9.70.

Rendimiento medido con `cortiq bench --core` en NVIDIA L4 (24 GB) por CUDA:

| Prompt (tokens) | Primer token, s (q4tp) | Primer token, s (q8_2f) | Decode, tok/s (q4tp) | Decode, tok/s (q8_2f) | Memoria pico, GB (q4tp) | Memoria pico, GB (q8_2f) |
|---:|---:|---:|---:|---:|---:|---:|
| 2 048 | 0.32 | 0.34 | 116.9 | 80.4 | 2.2 | 3.3 |
| 8 192 | 1.72 | 1.79 | 106.3 | 75.2 | 2.5 | 3.6 |
| 16 384 | 4.15 | 4.31 | 95.7 | 69.8 | 2.9 | 4.0 |
| 30 000 | 9.92 | 10.1 | 79.7 | 61.0 | 3.5 | 4.7 |

Sin prompt: 129.1 tok/s (q4tp) y 86.3 tok/s (q8_2f) por CUDA; 110.0 y 78.6 tok/s por Vulkan. En MacBook Air M4 (24 GB): 59.6 y 38.6 tok/s por Metal, 40.2 y 28.2 tok/s en CPU.

## Requisitos de hardware

- VRAM estimada: 2.2-3.5 GB para el fichero de 4 bits y 3.3-4.7 GB para el de 8 bits, segun la longitud del prompt (medido en NVIDIA L4).
- GPU recomendadas: NVIDIA L4 (medida), RTX 3060 (usada para MMLU-Pro con q4tp), cualquier GPU NVIDIA con CUDA o Vulkan, GPU AMD e Intel via Vulkan/DX12, Apple Silicon via Metal.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 6 GB o mas; el fichero de 4 bits ocupa 1.41 GB en disco.
- Opciones de despliegue: motor `cortiq` (Rust) con `cortiq run` y `cortiq serve`; binarios precompilados para Linux, macOS y Windows; instalacion via `cargo install cortiq-cli` con `--features cuda` para el backend CUDA.
- Latencia y throughput: primer token de 0.32 s para 2048 tokens y 9.92 s para 30 000 tokens (q4tp, CUDA, L4); decode de 129.1 tok/s sin prompt (q4tp, CUDA). En CPU de MacBook Air M4, 40.2 tok/s (q4tp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---:|---:|---|---|---|
| Aion-1.0-Instruct-2.3B-cmf (q8_2f) | 2.3B | 32 768 | MIT | CMF | MMLU 55.14, GSM8K 71.57, IFEval 81.36 |
| Aion-1.0-Instruct-2.3B (bf16) | 2.3B | 32 768 | no disponible en la informacion | safetensors | MMLU 54.87, GSM8K 71.95, IFEval 81.73 |
| Aion-1.0-Instruct-2.3B Turbo-cmf | 2.3B | 32 768 | no disponible en la informacion | CMF | no disponible |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; al tratarse de un modelo pequeno (2.3B), es esperable una tasa de alucinacion superior a la de modelos de mayor tamano, aunque no se cuantifica.
- El rendimiento en tareas complejas de razonamiento es limitado: MMLU-Pro de 32.46 y GSM8K de 71.57 en la version 8-bit.
- La cuantizacion de 4 bits (q4tp) pierde hasta 3 puntos frente a bf16 en el conjunto de benchmarks de Microsoft; el fichero de 8 bits se mantiene a 0.4 puntos.
- La ventana deslizante interna de 2048 tokens implica que el comportamiento mas alla de esa longitud depende del mecanismo de atencion del modelo base; la perplejidad empeora ligeramente en ventanas de 4096 tokens.
- El formato CMF solo es utilizable con el motor `cortiq` (version 0.9.9 o superior); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base de Microsoft.
- El modelo esta orientado a resumen, reescritura y chat; no se declaran capacidades de vision, audio ni agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Aion-1.0-Instruct-2.3B-cmf
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Scripts de evaluacion: https://github.com/infosave2007/cmf/pull/220
- Version Turbo: https://huggingface.co/infosave/Aion-1.0-Instruct-2.3B-Turbo-cmf
- Perfil del autor: https://huggingface.co/infosave
