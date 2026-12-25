# infosave/NeoHorse-1-4B-cmf

## Resumen

NeoHorse-1-4B-cmf es un checkpoint cuantizado del modelo de texto NeoHorse-1-4B (desarrollado por TokenRhythm), empaquetado por el usuario infosave en un único archivo CMF (formato propio del proyecto CMF/cortiq) listo para ejecutarse con el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de aprendizaje automático. El modelo original es un ajuste fino sobre Qwen3.5-4B, de 4,21 mil millones de parámetros, orientado a generación de texto, razonamiento y uso de herramientas (tool calling) en entornos agénticos.

La arquitectura es híbrida: 24 capas de atención lineal intercaladas con 8 capas de atención completa (una de cada cuatro), con una ventana de contexto declarada de 256 000 tokens. El checkpoint es exclusivamente de texto: la torre de visión de Qwen3.5 no forma parte de esta distribución. El empaquetado en CMF permite inferencia en GPU NVIDIA, AMD e Intel a través de Vulkan/DX12, en Apple Silicon mediante Metal y también en CPU, lo que lo hace relevante para escenarios sin stack Python, como aplicaciones de escritorio o entornos embebidos.

El paquete ofrece dos perfiles de cuantización: `q4tp` (4 bits, 2,22 GB) y `q8_2f` (8 bits, 4,24 GB), con una perplejidad en wikitext-2 de 13,42 y 12,66 respectivamente. Se publica con licencia Apache-2.0, lo que facilita su uso comercial y la redifusión de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas de atención lineal + 8 capas de atención completa (una cada cuatro), 32 capas totales |
| Parametros totales | 4,21 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens declarada |
| Tipos de cuantizacion | q4tp (4 bits con escalas geométricas por fila) y q8_2f (8 bits) |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (archivo único); pesos internos q8_2f con embeddings, normas y cabeza en f16 en el perfil de 8 bits, y nibbles de 4 bits con escalera de escalas por fila en q4tp |

## Arquitectura y entrenamiento

El modelo base, NeoHorse-1-4B, se construye sobre Qwen3.5-4B y conserva su arquitectura híbrida: 32 capas en total, de las cuales 24 son de atención lineal y 8 de atención completa, intercaladas una de cada cuatro. Esta disposición reduce el coste computacional de la atención a largo contexto frente a un transformer clásico con atención cuadrática en todas las capas. La longitud de contexto declarada alcanza los 256k tokens.

El ajuste fino del autor original está orientado a uso agéntico y de herramientas (agentic/tool-use post-training). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineación. El checkpoint distribuido en este repositorio es de solo texto: la torre de visión de Qwen3.5 no se incluye. La cuantización se realiza directamente desde el checkpoint bf16 en una sola pasada en streaming; el perfil `q8_2f` mantiene 201 matrices en q8_2f y 225 entradas de embeddings, normas y cabeza en f16, mientras que `q4tp` usa nibbles de 4 bits con una escalera de escalas geométricas por fila. No hay decodificación especulativa: la cabecera del checkpoint declara una cabeza MTP pero los pesos liberados no la incluyen.

## Capacidades

- Generación de texto en inglés, ruso y chino.
- Razonamiento paso a paso con modo "thinking" (bloque de razonamiento previo a la respuesta) y modo directo (`--no-think`).
- Aritmética básica (por ejemplo, `17 * 23` resuelto correctamente en las pruebas del autor) aunque con limitaciones en otras tareas.
- Generación de código en contextos sencillos (el autor documenta fallos en una tarea de factorial en Python con cuantización de 4 bits).
- Uso de herramientas y función llamada (tool calling / function calling) implícito en el post-entrenamiento agéntico, aunque no se documentan ejemplos explícitos de esquemas de herramientas.
- Capacidad de razonamiento agéntico multi-paso, según el post-entrenamiento declarado.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Sin capacidades de visión, audio ni multimodalidad (checkpoint de solo texto).

## Casos de uso

- Inferencia local en portátil: con el perfil `q4tp` (2,22 GB) el modelo cabe en GPUs de 6–8 GB de VRAM y también en CPU. Adecuado para asistentes personales offline sin dependencias de Python ni de servicios en la nube.
- Aplicaciones de escritorio multiplataforma en Rust: al ejecutarse con `cortiq`, puede integrarse en clientes de escritorio que desplieguen inferencia local en Windows, macOS o Linux sin empaquetar Python ni frameworks de aprendizaje automático.
- Atención técnica multilingüe en inglés, ruso y chino: el modelo cubre los tres idiomas y puede usarse para respuestas concretas en modo `--no-think` con baja latencia (0,06 s hasta el primer token en RTX 5080 con `q4tp`).
- Asistente con contexto largo: los 256k tokens declarados permiten alimentar documentos extensos o historiales de conversación largos; en RTX 5080 con `q4tp` el procesamiento de un prompt de 16k tokens tarda 20 s y decodifica a 107 tok/s en esa profundidad.
- Prototipado de agentes con tool calling: el motor `cortiq serve` expone una API compatible con OpenAI, facilitando pruebas con frameworks de orquestación de agentes que hablen ese protocolo.
- Inferencia en entornos sin GPU: en un host x86 de 16 núcleos, `q4tp` alcanza 17,1 tok/s de decodificación en CPU, suficiente para asistentes interactivos no acelerados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica medidas de perplejidad en wikitext-2 y de velocidad de inferencia:

| Metrica | Perfil | Valor |
|---|---|---:|
| Perplejidad wikitext-2 | q4tp | 13,42 |
| Perplejidad wikitext-2 | q8_2f | 12,66 |

Velocidad de decodificación (un stream, RTX 5080 16 GB, Vulkan):

| Backend | Perfil | Decode (tok/s) | Procesamiento de prompt (tok/s) | TTFT |
|---|---|---:|---:|---:|
| Vulkan | q4tp | 165,0 | 685 | 0,06 s |
| Vulkan | q8_2f | 109,4 | 261 | 0,16 s |
| CPU 16 núcleos | q4tp | 17,1 | 69,2 | 0,59 s |
| CPU 6 núcleos | q4tp | 5,9 | 14,2 | 2,94 s |
| CPU 6 núcleos | q8_2f | 4,5 | 22,9 | 1,70 s |

Contexto largo (RTX 5080, Vulkan, perfil q4tp):

| Prompt | Procesamiento (tok/s) | TTFT | Decode a esa profundidad (tok/s) |
|---|---:|---:|---:|
| 1000 tokens | 1330 | 0,75 s | 156,0 |
| 16000 tokens | 801 | 20,0 s | 107,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GB con `q4tp` y ~4,2 GB con `q8_2f` (tamaño del archivo CMF). No se publica la VRAM real pico, pero los perfiles están orientados a 6–8 GB y 8+ GB respectivamente.
- GPU recomendadas: RTX 5080 (16 GB) para las velocidades publicadas; cualquier GPU NVIDIA, AMD o Intel compatible con Vulkan/DX12 puede ejecutar `cortiq`; Apple Silicon vía Metal.
- Cabe en GPU de consumo: sí, en GPUs con 6–8 GB o más para `q4tp` y 8 GB o más para `q8_2f`. También funciona íntegramente en CPU.
- Opciones de despliegue: `cortiq-cli` (instalable con `cargo install cortiq-cli`), servidor OpenAI-compatible con `cortiq serve`, y binarios precompilados para Linux, macOS y Windows. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT de 0,06 s (RTX 5080, `q4tp`, prompt corto) y 0,75–20 s según profundidad de contexto; en CPU 16 núcleos 0,59 s para prompt corto. Decode de 165 tok/s en RTX 5080 con `q4tp` y 17,1 tok/s en CPU de 16 núcleos. En CPU, el óptimo es de 5–6 hilos en un host de 6 núcleos; 12 hilos hiperhilo es ~20% más lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---:|---|
| NeoHorse-1-4B-cmf | 4,21B | 256k | Apache-2.0 | CMF / cortiq | Checkpoint solo texto, dos cuantizaciones |
| NeoHorse-1-4B (base) | 4,21B | 256k | Apache-2.0 | safetensors (presumible, no confirmado) | Checkpoint original sin cuantizar |
| Qwen3.5-4B | no disponible en la información | no disponible | no disponible | no disponible | Modelo base declarado; incluye torre de visión (no presente en este paquete) |
| no disponible | — | — | — | — | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo texto: la torre de visión de Qwen3.5 no está incluida, por lo que no puede procesar imágenes.
- Idiomas limitados a inglés, ruso y chino; el español no figura entre los idiomas declarados.
- Riesgo de alucinación: no hay datos publicados de alineación ni de benchmarks de fidelidad; el autor documenta fallos en tareas de razonamiento lógico (silogismo con término medio no distribuido) y en generación de código con la cuantización de 4 bits (factorial en Python).
- La cuantización `q4tp` degrada más la calidad que `q8_2f`; en la batería de pruebas del autor, `q4tp` falló en un caso de código Python donde `q8_2f` acertó.
- No activar `--o1`: la ruta Nyström O(1) degrada el rendimiento en este modelo (de 107 a 33 tok/s a 16k de contexto en RTX 5080) por la proporción ya alta de capas de atención lineal.
- Sin decodificación especulativa: la cabecera declara una cabeza MTP pero los pesos no la traen.
- Dependencia del motor `cortiq` y del formato CMF: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la interoperabilidad con stacks habituales.
- Licencia Apache-2.0: sin restricciones documentadas para uso comercial, pero conviene revisar las obligaciones de atribución que impone la licencia.
- El modelo tiene pocas descargas (34) y un único "like" en el momento de la ficha; se trata de un empaquetado comunitario, no de una publicación oficial del autor original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/NeoHorse-1-4B-cmf
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Proyecto CMF en GitHub: https://github.com/infosave2007/cmf
- Releases de binarios: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
