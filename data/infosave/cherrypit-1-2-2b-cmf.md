# infosave/CherryPit-1.2-2B-cmf

## Resumen

CherryPit-1.2-2B-cmf es la version cuantizada en formato CMF del modelo CherryPit-1.2-2B, desarrollado por DRUPEs y empaquetado por infosave para su uso con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning. Se trata de un asistente de codigo de aproximadamente 2,5B de parametros, ajustado a partir de MiniCPM5-2B, orientado a desarrollo web, Python, matematicas y tool calling, con 42 capas, 128k tokens de contexto y un modo de razonamiento opcional.

Su relevancia radica en la combinacion de un modelo compacto con un runtime nativo multiplataforma (CUDA, Vulkan, DX12, Metal y CPU) que elimina la pila Python habitual. El repositorio ofrece dos cuantizaciones: una de 8 bits (2,54 GB) que iguala la perplejidad del modelo bf16 original y una de 4 bits GPTQ (1,77 GB) mas rapida y ligera. En una RTX A5000 con CUDA, un prompt de 4096 tokens alcanza el primer token en 0,59 s con la version de 4 bits.

El modelo esta publicado bajo licencia Apache 2.0, soporta ingles, ruso y chino, y puede ejecutarse en GPUs de consumo, Apple silicon y CPU, lo que lo hace adecuado para entornos de desarrollo locales y despliegues con requisitos estrictos de dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de MiniCPM5-2B, 42 capas) |
| Parametros totales | ~2,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | 8 bits (`q8_2f`), 4 bits GPTQ con atencion, embeddings y head en 8 bits (`q4tp`) |
| Idiomas soportados | ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de cortiq); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 42 capas y aproximadamente 2,5B de parametros, obtenido mediante fine-tuning de MiniCPM5-2B. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero indica que el ajuste se centro en aplicaciones web, Python, matematicas y tool calling, e incluye un modo de razonamiento (etiquetas think) que puede desactivarse con `--no-think`.

La cuantizacion de 4 bits se realizo con GPTQ sobre 4096 tokens de WikiText-2, codigo y conversaciones renderizadas con la plantilla del propio modelo. La version de 8 bits alcanza una perplejidad de 18,46 en WikiText-2 frente a 18,45 del modelo bf16, y 5,86 en un corpus de 477 KB de codigo Python de la libreria `transformers`; la de 4 bits obtiene 19,40 y 6,15 respectivamente. El autor indica que, en 16 peticiones de codigo evaluadas con decodificacion greedy y dos muestras, ninguna de las dos cuantizaciones genero llamadas a herramientas inventadas.

## Capacidades

- Generacion de texto y codigo, con especial enfasis en desarrollo web (React, JavaScript) y Python.
- Razonamiento matematico y resolucion de problemas paso a paso.
- Modo de razonamiento opcional: el modelo decide si razonar antes de responder, o puede forzarse una respuesta directa con `--no-think` o `"enable_thinking": false`.
- Tool calling / function calling en formato OpenAI: el modelo emite llamadas en XML (`<function name="..."><param name="...">...</param></function>`) que el servidor `cortiq serve` devuelve como `message.tool_calls` con `finish_reason: "tool_calls"`.
- Soporte multilingue en ingles, ruso y chino.
- Contexto largo de hasta 128k tokens para conversaciones y prompts extensos.
- Compatibilidad con servidor OpenAI-compatible (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) y dashboard web integrado.

## Casos de uso

- Asistente de codigo local para desarrollo web: el modelo genera componentes React, funciones JavaScript y logica de interfaz directamente desde la linea de comandos con `cortiq run`, sin necesidad de Python ni de frameworks ML, lo que simplifica su integracion en estaciones de trabajo de desarrolladores.
- Generacion de codigo Python en pipelines de CI/CD: gracias al tool calling en formato OpenAI y al servidor compatible, puede integrarse como microservicio que recibe peticiones de generacion o revision de codigo y devuelve llamadas estructuradas a herramientas.
- Agentes multi-paso con llamadas a funciones: el modelo puede encadenar razonamiento y tool calling (por ejemplo, consultar una API y luego generar codigo que la use), con el modo think activado para tareas complejas.
- Atencion al cliente tecnica multilingue: con 128k tokens de contexto y soporte de ingles, ruso y chino, puede gestionar conversaciones multi-turno largas con historial extenso en un servidor OpenAI-compatible.
- Ejecucion en portatiles Apple silicon: con Metal en un MacBook Air M4 (24 GB) alcanza 26,3 tok/s con `q8_2f` y 42,8 tok/s con `q4tp`, lo que permite usarlo como asistente de codigo offline en equipos sin GPU dedicada.
- Despliegue en GPUs de consumo y estaciones de trabajo: en una RTX 5090 con Vulkan logra 190 tok/s con `q8_2f` y 187 tok/s con `q4tp`, adecuado para entornos de desarrollo con latencia interactiva.
- Razonamiento matematico asistido: el modo de razonamiento permite resolver problemas paso a paso y, con `--greedy`, obtener salidas deterministas para pruebas reproducibles.

## Benchmarks y rendimiento

Perplejidad (12 ventanas de 512 tokens; WikiText-2 test y 477 KB de codigo Python de `transformers`):

| Archivo | Cuantizacion | Tamano | WikiText-2 ppl | Python ppl |
|---|---|---:|---:|---:|
| Modelo bf16 (referencia) | bf16 | no disponible | 18,45 | no disponible |
| `CherryPit-1.2-2B-q8_2f.cmf` | 8 bits | 2,54 GB | 18,46 | 5,86 |
| `CherryPit-1.2-2B-q4tp.cmf` | 4 bits GPTQ | 1,77 GB | 19,40 | 6,15 |

Rendimiento de inferencia con `cortiq bench --core` (un stream):

| Hardware | Backend | Archivo | Decode (tok/s) | Prompt 2k, primer token | Decode a 2k | Prompt 8k, primer token | Decode a 8k | Memoria pico |
|---|---|---|---:|---:|---:|---:|---:|---|
| RTX 5090 (32 GB) | Vulkan | `q8_2f` | 190 | 1,3 s | 151 | 7,4 s | 109 | 3,0-4,3 GB VRAM |
| RTX 5090 (32 GB) | Vulkan | `q4tp` | 187 | 1,0 s | 156 | 6,3 s | 124 | 1,9-3,2 GB VRAM |
| MacBook Air M4 (24 GB) | Metal | `q8_2f` | 26,3 | 5,5 s | 24,0 | 33,7 s | 15,5 | 4,1-5,3 GB RAM |
| MacBook Air M4 (24 GB) | Metal | `q4tp` | 42,8 | 4,5 s | 35,9 | 31,4 s | 20,9 | 2,5-3,9 GB RAM |
| MacBook Air M4 (24 GB) | CPU, 10 nucleos | `q8_2f` | 25,2 | 9,5 s | 25,6 | no disponible | no disponible | 3,1 GB RAM |
| MacBook Air M4 (24 GB) | CPU, 10 nucleos | `q4tp` | 30,5 | 9,9 s | 25,5 | no disponible | no disponible | 2,3 GB RAM |

RTX A5000 (24 GB), CUDA, cortiq 0.8.96:

| Archivo | Decode (tok/s) | Prompt 4096 tokens | Decode posterior |
|---|---:|---:|---:|
| `q4tp` | 174,8-176,2 | 6869 tok/s (primer token 0,59 s) | 166,9 |
| `q8_2f` | 147,9-150,2 | 6665 tok/s (primer token 0,61 s) | 137,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,9-4,3 GB segun cuantizacion y longitud de prompt en GPU; 2,3-5,3 GB en Apple silicon; 2,3-3,1 GB en CPU.
- GPU recomendadas: RTX 5090 (Vulkan), RTX A5000 (CUDA), cualquier GPU NVIDIA con CUDA o Vulkan, GPUs AMD e Intel mediante Vulkan/DX12, Apple silicon mediante Metal.
- Cabe en GPU de consumo: si, con 4 GB o mas de VRAM; el archivo `q4tp` requiere menos de 2 GB en reposo.
- Opciones de despliegue: `cortiq` (CLI y servidor OpenAI-compatible) mediante `cargo install cortiq-cli`; binarios precompilados para Linux, macOS y Windows; requiere cortiq 0.8.63 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: primer token en 0,59-0,61 s para 4096 tokens en RTX A5000 con CUDA; 190 tok/s de decode en RTX 5090; 26,3-42,8 tok/s en MacBook Air M4 con Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CherryPit-1.2-2B-cmf | ~2,5B | 128k | en, ru, zh | Apache 2.0 | Hugging Face (CMF) |
| CherryPit-1.2-2B (bf16) | ~2,5B | 128k | en, ru, zh | Apache 2.0 | Hugging Face |
| CherryPit-1.2-2B Turbo-cmf | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| MiniCPM5-2B (base) | ~2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un fine-tune de MiniCPM5-2B, hereda los del modelo base.
- Riesgo de alucinacion: el autor solo verifica que no se inventan llamadas a herramientas en 16 peticiones de codigo; no hay evaluaciones publicadas de alucinacion general.
- Limitaciones de idioma: solo se declaran ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- Comportamiento de identidad: la plantilla embebida incluye un system prompt propio; con `--no-think` algunas respuestas comienzan con la frase de identidad del modelo, igual que en los pesos bf16.
- Parametros de muestreo: el autor recomienda temperatura 1.0 y top-p 0.95; los valores por defecto del CLI (temperatura 0.7, max 256 tokens) pueden truncar respuestas de razonamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-2B tiene su propia licencia que conviene verificar.
- Dependencia de runtime: el formato CMF solo es compatible con `cortiq`; no se puede cargar directamente en vLLM, llama.cpp u otros motores sin conversion.
- Contexto largo en poca memoria: el autor recomienda la variante Turbo para prompts largos con memoria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/CherryPit-1.2-2B-cmf
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Variante Turbo: https://huggingface.co/infosave/CherryPit-1.2-2B-Turbo-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
