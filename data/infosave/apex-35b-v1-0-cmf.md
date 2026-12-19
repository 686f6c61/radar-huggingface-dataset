# infosave/Apex-35B-V1.0-cmf

## Resumen

Apex-35B-V1.0-cmf es una cuantización en formato CMF del modelo Apex-35B-V1.0 de Apexintelligence-AI, un modelo de mezcla de expertos (MoE) de 35.500 millones de parámetros con unos 3.000 millones activos por token, afinado a partir de Qwen3.6-35B-A3B para tareas agénticas de investigación, programación y razonamiento. La versión CMF la publica el usuario infosave y está pensada para ejecutarse con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de aprendizaje automático, con soporte para GPU NVIDIA, AMD e Intel vía Vulkan/DX12, Apple Silicon vía Metal y CPU.

El modelo conserva una ventana de contexto de 262.144 tokens, modo de razonamiento dinámico (el propio modelo decide en cada turno si pensar y cuánto), soporte de tool calling y una arquitectura híbrida con 30 capas Gated DeltaNet y 10 capas de atención completa con compuertas. Los ficheros CMF incluyen el modelo de texto y su capa MTP, pero no la torre de visión del checkpoint original.

Es relevante porque demuestra una vía de despliegue alternativa a los formatos GGUF o safetensors: un único fichero autocontenido de 19,81 GB en cuantización de 4 bits que cabe en GPUs de 24 GB y alcanza 121 tokens/s en decodificación sobre una RTX A5000 con backend CUDA, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida: 30 capas Gated DeltaNet y 10 capas de atención completa con compuertas; 256 expertos enrutados con top-8 más un experto compartido; capa MTP incluida |
| Parametros totales | 35.500 millones (35,5B) |
| Parametros activos | Aproximadamente 3.000 millones (~3B) por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (q4tp y q4tp-v2 con GPTQ en expertos), 8 bits (q8_2f); atención, proyecciones Gated DeltaNet, embeddings y cabeza de salida en 8 bits en todos los ficheros; normas y router en 16 bits |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero único para el motor cortiq); el modelo base está en bf16 (71,9 GB, referencia PyTorch) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.6-35B-A3B con arquitectura MoE híbrida: 256 expertos enrutados con selección top-8 más un experto compartido, distribuidos en 30 capas Gated DeltaNet (atención lineal) y 10 capas de atención completa con compuertas. Esta combinación reduce el coste de atención en contextos largos de hasta 262.144 tokens manteniendo capacidad de recuperación en las capas de atención completa. Incluye una capa MTP (multi-token prediction) que los ficheros CMF conservan.

La cuantización CMF aplica GPTQ a todos los expertos enrutados y al compartido en la variante `q4tp-v2`, calibrada con 262.144 tokens de wikitext-2 de entrenamiento, UltraChat renderizado en la plantilla del modelo y código fuente de Rust. Según la model card, el fine-tune original puntúa 26,5 de perplejidad en wikitext en bruto frente a 5,6 de Qwen3.6-35B-A3B, un dato que atribuye al propio ajuste y no a la cuantización. La variante `q4tp-v2` mantiene una diferencia media de |ΔNLL| de 0,138 frente a 0,160 de `q4tp` en chat, con un 95,2 % de coincidencia top-1 con el checkpoint bf16 en texto de conversación.

## Capacidades

- Generación de texto en inglés, ruso y chino.
- Razonamiento con modo de pensamiento dinámico: el modelo decide en cada turno si razonar y durante cuánto tiempo; el razonamiento consume tokens del límite `--max-tokens`.
- Programación y generación de código, con perplejidad de 1,926 en código de la biblioteca estándar de Python para `q4tp-v2`.
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso y uso como agente.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) con streaming y panel web.
- Plantilla de chat embebida del checkpoint original, con prompt de generación que termina en etiqueta think.
- Muestreo recomendado incluido por defecto: temperatura 1,0, top-p 0,95, top-k 20.
- Sin capacidades de visión: la torre de visión del checkpoint no está incluida en los ficheros CMF.

## Casos de uso

- Asistente de programación en producción: el modelo genera y revisa código con tool calling y puede integrarse en pipelines de CI/CD mediante el servidor compatible con OpenAI, con 1,926 de perplejidad en código Python y 121 tokens/s de decodificación en una RTX A5000.
- Agentes autónomos de investigación: la ventana de 262.144 tokens permite mantener el estado de tareas largas y el modo de pensamiento dinámico ajusta el coste de razonamiento por turno; el soporte de tool calling encaja con agentes que consultan APIs o herramientas externas.
- Atención al cliente multilingüe: cubre inglés, ruso y chino en conversaciones multi-turno con contexto largo, con un 95,2 % de coincidencia top-1 con el modelo bf16 en texto de chat.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el fichero `q4tp-v2` de 19,81 GB cabe en tarjetas como la RTX A5000 o la RTX 4090 y se ejecuta con `cortiq` sin Python ni frameworks de ML, lo que simplifica la instalación en entornos restringidos.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto y 390 tokens/s de lectura de prompt en una A40, es adecuado para resumir o analizar repositorios y documentación larga en una sola pasada.
- Inferencia en CPU o Apple Silicon: el motor `cortiq` soporta CPU y Metal, de modo que el modelo puede ejecutarse en portátiles Apple o servidores sin GPU, aunque con menor rendimiento.
- Servicio local con API compatible con OpenAI: `cortiq serve` expone endpoints de chat y completado con streaming, útil para prototipos que ya usan el cliente de OpenAI sin modificar el código.

## Benchmarks y rendimiento

Calidad de la cuantización (perplejidad sobre los primeros 4096 tokens de wikitext-2 test y de código de la biblioteca estándar de Python, y sobre 8192 tokens de 12 conversaciones UltraChat reservadas):

| Fichero | Expertos | Tamano | Wiki ppl | Code ppl | Chat ppl | Top-1 vs bf16 (chat) |
|---|---|---:|---:|---:|---:|---:|
| `apex-35b-v1.0-q4tp-v2.cmf` | 4 bits, GPTQ | 19,81 GB | 25,83 | 1,926 | 4,071 | 95,2 % |
| `apex-35b-v1.0-q4tp.cmf` | 4 bits | 19,83 GB | 26,86 | 1,905 | 4,029 | 94,9 % |
| `apex-35b-v1.0-q8_2f.cmf` | 8 bits | 35,84 GB | 25,72 | 1,753 | 4,047 | 97,7 % |
| bf16 original (referencia PyTorch) | — | 71,9 GB | 26,52 | 1,759 | 4,025 | — |

Rendimiento con `cortiq bench --core --ignore-eos`, un flujo, cortiq 0.8.48, NVIDIA A40 (48 GB, Vulkan), modelo completo en la tarjeta:

| Fichero | Decode (tok/s) | Decode a 4k / 16k | Prompt 4k / 16k (tok/s) | Primer token, prompt 4k |
|---|---:|---:|---:|---:|
| `q4tp-v2` | 80,3 | 73,3 / 59,5 | 390 / 368 | 10,5 s |
| `q4tp` | 80,5 | 73,7 / 61,1 | 383 / 367 | 10,7 s |
| `q8_2f` | 78,2 | 71,3 / 58,9 | 84 / 76 | 48,7 s |

Pesos residentes: 18,7 GB para `q4tp` y `q4tp-v2`, 34,3 GB para `q8_2f`. El fichero `q8_2f` lee el prompt posición a posición en Vulkan, por lo que para prompts largos se recomienda un fichero de 4 bits.

En una RTX A5000 (24 GB) con CUDA (cortiq 0.8.92, `CMF_GPU=cuda`), `q4tp-v2` decodifica a 121 tok/s, también a profundidad de 4k (Vulkan en la misma tarjeta: 90-92 tok/s, 98 a 4k); un prompt de 4k tokens se lee a 2974 tok/s con primer token en 1,4 s (Vulkan: 441-738 tok/s, 5,6-9,3 s).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,7 GB de pesos residentes para `q4tp` y `q4tp-v2` (ficheros de 19,81-19,83 GB); 34,3 GB para `q8_2f` (fichero de 35,84 GB). Hay que sumar el espacio de la caché KV para el contexto usado.
- GPU recomendadas: NVIDIA A40 (48 GB) para `q4tp-v2` y `q8_2f`; RTX A5000 (24 GB) para `q4tp-v2` con backend CUDA o Vulkan; GPUs de 24 GB o más como opción por defecto para 4 bits; GPUs de 48 GB o CPUs de gran memoria para `q8_2f`.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 con el fichero `q4tp-v2`; no en tarjetas de 16 GB o menos con el modelo completo residente.
- Opciones de despliegue: `cortiq` (CLI y servidor compatible con OpenAI) con backends Vulkan, DX12, Metal, CUDA y CPU; binarios precompilados para Linux, macOS y Windows en la página de releases del repositorio cmf. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI para el formato CMF.
- Latencia y throughput: en A40 con Vulkan, 80,3 tok/s de decodificación y 390 tok/s de lectura de prompt de 4k, con primer token en 10,5 s; en RTX A5000 con CUDA, 121 tok/s de decodificación y 2974 tok/s de lectura de prompt de 4k, con primer token en 1,4 s. En Vulkan sobre la misma A5000: 90-92 tok/s de decodificación y 441-738 tok/s de lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| Apex-35B-V1.0-cmf (este) | 35,5B MoE | ~3B | 262.144 | Apache 2.0 | CMF / cortiq | Cuantizado 4 y 8 bits; sin torre de visión; 121 tok/s en RTX A5000 con CUDA |
| Apex-35B-V1.0 (base) | 35,5B MoE | ~3B | 262.144 | Apache 2.0 | bf16 (71,9 GB) / PyTorch | Checkpoint original con torre de visión; perplejidad wiki 26,5 |
| Qwen3.6-35B-A3B | 35B MoE | ~3B | no disponible | no disponible | no disponible | Modelo del que deriva el fine-tune; perplejidad wiki 5,6 según la model card |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad en wikitext del fine-tune (26,5) es muy superior a la del modelo base Qwen3.6-35B-A3B (5,6) según la propia model card; conviene validar la calidad en el dominio de uso antes de producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de pensamiento dinámico no elimina este riesgo.
- El razonamiento consume tokens del límite `--max-tokens` (por defecto 256), por lo que límites bajos pueden truncar la respuesta; hay que dar margen o usar `--no-think`.
- Idiomas soportados limitados a inglés, ruso y chino; el español no está listado.
- Sin torre de visión: no admite entradas de imagen aunque el checkpoint base la incluya.
- El formato CMF solo se ejecuta con `cortiq` (versión 0.8.48 o posterior); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- El fichero `q8_2f` lee el prompt posición a posición en Vulkan, con throughput de prompt muy inferior (84 tok/s en A40); para prompts largos se recomienda 4 bits.
- La cuantización de 4 bits introduce degradación medible: 95,2 % de coincidencia top-1 con bf16 en chat para `q4tp-v2`.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.6-35B-A3B, no detalladas en la información disponible.
- El repositorio ocupa 75,5 GB por incluir varias variantes; descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Apex-35B-V1.0-cmf
- Modelo base: https://huggingface.co/Apexintelligence-AI/Apex-35B-V1.0
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
