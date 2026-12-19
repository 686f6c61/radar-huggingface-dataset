# infosave/Mellum2.1-12B-A2.5B-Thinking-CMF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-CMF es una cuantización en formato CMF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de mezcla de expertos (MoE) orientado a código y razonamiento. La versión CMF la publica el usuario infosave y está pensada para ejecutarse con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning, con soporte para GPU NVIDIA, AMD e Intel vía Vulkan/DX12, Apple Silicon vía Metal y CPU.

El modelo base tiene 12,15 mil millones de parámetros totales con 2,5 mil millones activos por token, 64 expertos con enrutamiento top-8, 21 capas de atención de ventana deslizante y 7 de atención completa, y una ventana de contexto de 131 000 tokens. Incluye soporte de tool calling y un modo de razonamiento que genera un bloque de pensamiento antes de la respuesta final.

La relevancia de esta ficha radica en que ofrece el modelo en dos archivos cuantizados (4 bits y 8 bits) con métricas de perplejidad y acuerdo con el modelo sin cuantizar, además de datos de rendimiento en GPUs de consumo como la RTX 3090 o un Mac mini M4. El archivo de 4 bits ocupa 6,88 GB y cabe en 8 GB de VRAM, lo que acerca el modelo a equipos de desarrollo habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 64 expertos con enrutamiento top-8; 21 capas de atención de ventana deslizante y 7 de atención completa |
| Parametros totales | 12,15 B (modelo base) |
| Parametros activos | 2,5 B por token |
| Longitud de contexto | 131 000 tokens (131k) |
| Tipos de cuantizacion | CMF 4 bits (`q4tp`) y CMF 8 bits (`q8_2f`); atención, embeddings y cabeza de salida en 8 bits en ambos archivos; router y normalizaciones en 16 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos únicos para el motor `cortiq`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 12,15 B de parámetros totales y 2,5 B activos por token. Emplea 64 expertos con enrutamiento top-8 y alterna 21 capas de atención de ventana deslizante con 7 capas de atención completa, una configuración híbrida que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global. La ventana de contexto alcanza los 131 000 tokens.

La model card disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización CMF mantiene atención, embeddings y cabeza de salida en 8 bits, y router y normalizaciones en 16 bits. El autor reporta métricas de calidad frente al modelo sin cuantizar ejecutado con el mismo motor (perplejidad de código 3,182 y de wiki 7,120): el archivo `q4tp` obtiene perplejidad de código 3,242, perplejidad de wiki 7,407 y un 93,4 % de acuerdo top-1; el archivo `q8_2f` obtiene 3,146, 7,180 y 98,1 % respectivamente. Las perplejidades se miden sobre 2048 tokens de código de la biblioteca estándar de Python y del conjunto de test de wikitext-2.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de pensamiento: el modelo produce un bloque de razonamiento (etiquetas think) antes de la respuesta; se puede desactivar con `--no-think` o `"enable_thinking": false`.
- Generación de código: el modelo está orientado a programación (tags `code`), con ejemplos de Python en la model card.
- Tool calling / function calling: acepta herramientas en formato OpenAI y responde con `<tool_call>{"name": …, "arguments": …}</tool_call>`; el servidor lo expone como `message.tool_calls` con `finish_reason: "tool_calls"`, en streaming o no.
- Razonamiento multi-paso y uso de agentes: el modo de pensamiento y el soporte de herramientas permiten cadenas de llamadas; el autor reporta 6 de 6 conversaciones de prueba con llamada y respuesta correctas, con y sin bloque de pensamiento.
- Capacidades multilingües: limitadas al inglés según la model card.
- Ejecución multiplataforma mediante `cortiq`: GPU NVIDIA, AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU.
- Servidor compatible con OpenAI: endpoints `/v1/chat/completions`, `/v1/completions` y `/v1/models`, más un panel web en el mismo puerto.

## Casos de uso

- Asistente de programación local: el modelo puede generar y completar código Python y de otros lenguajes con un contexto de 131k tokens, ejecutándose en una GPU de consumo con el archivo `q4tp` de 6,88 GB. Es adecuado para entornos sin conexión o con requisitos de privacidad.
- Integración en pipelines de CI/CD con tool calling: el modelo emite llamadas a herramientas estructuradas que el servidor devuelve como `message.tool_calls`, lo que permite encadenar acciones como consultar repositorios, ejecutar tests o abrir incidencias.
- Agentes de razonamiento multi-paso: el modo de pensamiento (etiquetas think) permite resolver tareas que requieren planificación intermedia antes de la respuesta, útil en automatización de tareas de desarrollo.
- Servidor de inferencia compatible con OpenAI: `cortiq serve` expone una API compatible con `/v1/chat/completions`, de modo que clientes y frameworks existentes pueden apuntar al servidor local sin cambios de código.
- Despliegue en Apple Silicon: con Metal en un Mac mini M4 (24 GB) el modelo `q4tp` decodifica a 46,8 tok/s, lo que permite asistencia de código interactiva en portátiles y equipos de sobremesa Apple.
- Evaluación y prototipado de cuantizaciones: los dos archivos CMF con métricas de perplejidad y acuerdo top-1 permiten comparar el impacto de la cuantización 4 bits frente a 8 bits sobre el mismo motor antes de decidir un despliegue.
- Chat interactivo con control de determinismo: la CLI ofrece modo interactivo, `--greedy` para salida determinista y parámetros de muestreo (temperatura 0,6 y top-p 0,95 recomendados por JetBrains).

## Benchmarks y rendimiento

Métricas de calidad de la cuantización frente al modelo sin cuantizar (mismo motor, perplejidad sobre 2048 tokens de código Python de la biblioteca estándar y de wikitext-2 test):

| Archivo | Expertos | Tamano | Perplejidad código | Perplejidad wiki | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|
| `q4tp` | 4 bits | 6,88 GB | 3,242 | 7,407 | 93,4 % |
| `q8_2f` | 8 bits | 12,22 GB | 3,146 | 7,180 | 98,1 % |
| Sin cuantizar (referencia) | — | — | 3,182 | 7,120 | — |

Rendimiento de inferencia con `cortiq bench --core --ignore-eos`, un flujo, mediana de tres ejecuciones, cortiq 0.8.15:

| Hardware | Backend | Archivo | Decodificación (tok/s) | Decodificación a 3-4k tokens | Prompt de 3-4k tokens (tok/s) | Tiempo hasta el primer token |
|---|---|---|---:|---:|---:|---:|
| RTX A5000 (24 GB) | CUDA | `q4tp` | 167 | 148 | 3746 | 1,1 s |
| RTX 3090 (24 GB) | Vulkan | `q4tp` | 150 | 129 | 382 | 10,5 s |
| RTX 3090 (24 GB) | Vulkan | `q8_2f` | 140 | 132 | 547 | 7,3 s |
| Mac mini M4 (24 GB) | Metal | `q4tp` | 46,8 | 40,9 | 413 | 7,3 s |
| Mac mini M4 (24 GB) | Metal | `q8_2f` | 35,6 | 31,2 | 318 | 9,8 s |
| Mac mini M4 (24 GB) | CPU, 10 núcleos | `q4tp` | 34,9 | 17,3 | 110 | 31,7 s |

Notas del autor: las filas de RTX 3090 usan un prompt de 4000 tokens y las del M4 de 3000. En Vulkan, los kernels de decodificación de `q8_2f` requieren subgrupos de 32 lanes (NVIDIA); en otras GPUs el prompt se ejecuta en GPU y la decodificación operación por operación. La fila de RTX A5000 corresponde a cortiq 0.8.92 con `CMF_GPU=cuda` y un prompt de 4096 tokens; con Vulkan en la misma tarjeta la decodificación es de 136-139 tok/s y la lectura del prompt de 693-796 tok/s.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo `q4tp` ocupa 6,88 GB y cabe en 8 GB de VRAM; el archivo `q8_2f` ocupa 12,22 GB y requiere una GPU de 16 GB o más (o ejecución en CPU).
- GPU recomendadas: RTX A5000 (24 GB) con backend CUDA (167 tok/s de decodificación); RTX 3090 (24 GB) con Vulkan (150 tok/s con `q4tp`); Apple Silicon con Metal (Mac mini M4, 24 GB, 46,8 tok/s).
- Cabe en GPU de consumo: sí, el archivo `q4tp` en GPUs de 8 GB o más; el `q8_2f` en GPUs de 16 GB o más.
- Opciones de despliegue: motor `cortiq` (CLI `cortiq run`, servidor compatible con OpenAI `cortiq serve`, binarios precompilados para Linux, macOS y Windows, versión 0.8.15 o superior); backend CUDA opcional con `cargo install cortiq-cli --features cuda`. No se mencionan soporte de vLLM, llama.cpp, Ollama o TGI para el formato CMF.
- Latencia y throughput: tiempo hasta el primer token de 1,1 s en RTX A5000 (CUDA), 7,3-10,5 s en RTX 3090 (Vulkan) y 7,3-31,7 s en Mac mini M4 según backend; velocidad de lectura de prompt de hasta 3746 tok/s en RTX A5000 CUDA.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de comparativas con modelos de la misma categoría en la información proporcionada. La única comparación interna disponible es entre las dos cuantizaciones CMF del propio modelo y el modelo sin cuantizar, recogida en la sección de benchmarks. No disponible.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; al ser un modelo orientado a código y razonamiento, conviene validar las salidas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Formato propietario del motor: los archivos CMF están diseñados para `cortiq`; no se documenta compatibilidad con otros motores de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- Modo de pensamiento: sin `--no-think` el modelo razona antes de responder y consume más tokens; el límite por defecto de la CLI es de 256 tokens nuevos, por lo que hay que aumentar `--max-tokens` (el ejemplo de JetBrains usa 4096).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de la licencia y las del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking.
- Caveats de hardware: en Vulkan, los kernels de decodificación de `q8_2f` requieren subgrupos de 32 lanes (NVIDIA); en otras GPUs la decodificación de ese archivo es operación por operación. El backend CUDA requiere compilar `cortiq-cli` con `--features cuda`.
- Cuantización: el archivo `q4tp` pierde calidad frente al modelo sin cuantizar (acuerdo top-1 del 93,4 % y perplejidad de wiki 7,407 frente a 7,120); para casos sensibles a la precisión conviene usar `q8_2f`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Mellum2.1-12B-A2.5B-Thinking-CMF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Repositorio del formato CMF y del motor cortiq: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
