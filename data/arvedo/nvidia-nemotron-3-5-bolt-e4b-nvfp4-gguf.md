# arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-GGUF

## Resumen

`arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-GGUF` es una exportación comunitaria en formato GGUF del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA, tipo `E2M1`) con tablas de embeddings por capa (PLE) en Q8_0 o IQ4_NL. La publica el usuario arvedo y está pensada para ejecutar el modelo en local con `llama.cpp` (escritorio, móvil o CPU) sin depender de Linux ni de vLLM, con variantes de 6,06 GB (escritorio) y 4,65 GB (móvil/baja RAM), más un proyector multimodal (`mmproj`) de 557 MB para visión y audio.

El modelo base es multimodal (image-text-to-text, con visión y audio), tiene 7.518.069.878 parámetros según los metadatos del Hub y una ventana de contexto nativa de 131.072 tokens. El repositorio incluye además modelos borrador DFlash para decodificación especulativa, que el autor cifra en una aceleración del 50 % sin pérdida de precisión por muestreo de rechazo.

La relevancia de esta ficha es doble: por un lado, permite probar un modelo multimodal de NVIDIA en hardware de consumo; por otro, conviene advertir de que `llama.cpp` emula `GGML_TYPE_NVFP4` mediante tablas de búsqueda en software durante la decodificación por lotes, en lugar de usar los Tensor Cores FP4 nativos de Blackwell, por lo que este GGUF no es más rápido que un `Q4_K_M` estándar en `llama.cpp`. Para rendimiento máximo en GPU Blackwell/Rubin hay que usar las ediciones vLLM del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de visión y audio; detalles internos de capas y atención no disponibles |
| Parametros totales | 7.518.069.878 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto nativo, según la model card) |
| Tipos de cuantizacion | NVFP4 (`GGML_TYPE_NVFP4` / `E2M1`) con PLE en `Q8_0` (escritorio) o `IQ4_NL` (móvil); proyector multimodal en `Q8_0` o `BF16`; borradores DFlash en `Q8_0` o `BF16` |
| Idiomas soportados | Inglés, alemán, francés, español, italiano y japonés (según la model card; el campo `language` del Hub solo lista inglés) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, composición del dataset ni si hubo RLHF o DPO), por lo que esos datos figuran como no disponibles. Lo que sí se documenta es el pipeline multimodal: los tokens visuales y de audio se codifican únicamente durante el prefill del prompt mediante el proyector multimodal (`mmproj`), y la decodificación autorregresiva posterior es puramente textual sobre un vocabulario de 262.000 tokens.

La innovación técnica destacable de esta exportación es el uso de NVFP4 con tablas PLE (Per-Layer Embedding) separadas, lo que permite una variante móvil de 4,65 GB manteniendo las tablas PLE en flash mediante `mmap` perezoso (`-lm mmap -lzm on`). Además se incluyen modelos borrador DFlash que operan sobre los estados ocultos del modelo de lenguaje para decodificación especulativa, con muestreo de rechazo que garantiza, según el autor, un 0,00 % de pérdida de precisión. La versión v2 de esta exportación se presenta como una mejora sobre la v1 archivada: +1,15 puntos porcentuales en 18 suites compartidas, +5,90 pp en seguimiento de instrucciones en alemán, +5,62 pp en MathArena y +3,50 pp en contexto largo de 128K, reteniendo el 99,01 % del modelo BF16 original en 16 suites compartidas.

## Capacidades

- Generación de texto conversacional y razonamiento, con soporte de contexto largo de hasta 131.072 tokens.
- Procesamiento multimodal: visión (image-text-to-text) y audio, mediante el proyector `mmproj` incluido en el repositorio.
- Capacidades multilingües en inglés, alemán, francés, español, italiano y japonés, con mejoras específicas en seguimiento de instrucciones en alemán según los benchmarks del autor.
- Razonamiento matemático y de código, con mejoras declaradas en MathArena y en tareas de programación respecto a la v1.
- Decodificación especulativa mediante los modelos borrador DFlash incluidos (`Q8_0` de 399 MB o `BF16` de 737 MB).
- Compatibilidad con endpoints y flujo conversacional (tags `endpoints_compatible` y `conversational` en el Hub).
- Soporte de tool calling y de agentes multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente multimodal local en escritorio: con la variante de 6,06 GB y el `mmproj-Q8_0` de 557 MB se puede montar un asistente que responde preguntas sobre imágenes y audio sin salir del equipo, usando `llama-server` como backend compatible con API de chat.
- Despliegue en dispositivos móviles o equipos de baja RAM: la edición `Mobile-IQ4NL-PLE` de 4,65 GB, con las tablas PLE en flash mediante mmap perezoso, permite ejecutar el modelo en portátiles con poca memoria o en entornos embebidos donde no cabría una cuantización estándar de 8 bits.
- Análisis de documentos con contexto largo: la ventana nativa de 131.072 tokens permite resumir o extraer información de documentos extensos, contratos o informes técnicos en una sola pasada sin troceado agresivo.
- Atención al cliente multilingüe: el soporte declarado de seis idiomas (incluido español) y el formato conversacional lo hacen adecuado para prototipos de chat de soporte en varios idiomas, con la salvedad de que el campo `language` del Hub solo lista inglés.
- Aceleración de inferencia en producción local: los borradores DFlash incluidos permiten activar decodificación especulativa en `llama.cpp` con una mejora declarada del 50 % en velocidad de generación y sin pérdida de precisión por muestreo de rechazo.
- Evaluación y benchmarking de cuantizaciones NVFP4: el repositorio sirve como referencia para comparar el comportamiento de `GGML_TYPE_NVFP4` emulado por software frente a `Q4_K_M` en `llama.cpp`, y frente a las ediciones vLLM con Tensor Cores FP4 nativos.
- Prototipado de pipelines de visión y audio en CPU: al no requerir Linux ni vLLM, es una opción práctica para desarrolladores que quieran validar un flujo multimodal en un entorno Windows o macOS antes de migrar a la edición vLLM.

## Benchmarks y rendimiento

La model card proporciona únicamente comparativas relativas entre versiones, no resultados absolutos por benchmark:

| Comparativa | Resultado |
|---|---|
| v2 frente a v1 (18 suites compartidas) | +1,15 pp |
| v2 frente a v1 en seguimiento de instrucciones en alemán | +5,90 pp |
| v2 frente a v1 en MathArena | +5,62 pp |
| v2 frente a v1 en contexto largo de 128K | +3,50 pp |
| v2 frente al modelo BF16 original (16 suites compartidas) | 99,01 % retenido |
| Aceleración con decodificación especulativa DFlash | +50 % de velocidad, 0,00 % de pérdida de precisión (según el autor) |

No se han publicado resultados absolutos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,06 GB para la variante de escritorio y 4,65 GB para la variante móvil, más 557 MB del proyector multimodal `Q8_0` (992 MB en `BF16`) y, opcionalmente, 399 MB del borrador DFlash `Q8_0` (737 MB en `BF16`).
- GPU recomendadas: el autor menciona explícitamente Blackwell y Rubin (etiquetas `blackwell`, `rubin`, `rtx5090`), pero advierte de que en `llama.cpp` el NVFP4 se emula por software, por lo que las ventajas de los Tensor Cores FP4 solo se aprovechan en las ediciones vLLM.
- Cabe en GPU de consumo: sí, con la variante de escritorio de 6,06 GB en tarjetas de 8 GB o más; la variante móvil de 4,65 GB está pensada para equipos de 6–8 GB o con poca RAM. El autor recomienda la edición vLLM LowMemory (4,73 GiB) para GPU de 6–8 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-server`) para esta edición GGUF; vLLM para las ediciones safetensors del mismo autor (`arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio`, con revisiones `low-memory` y estándar).
- Latencia y throughput estimados: no disponibles de forma absoluta; solo se indica la mejora relativa del 50 % con decodificación especulativa DFlash y que el NVFP4 emulado no supera en velocidad a un `Q4_K_M` estándar en `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Nemotron-3.5-Bolt-E4B-NVFP4 GGUF) | 7.518.069.878 | 131.072 | GGUF (NVFP4 + PLE Q8_0/IQ4_NL) | OpenMDW 1.1 | Multimodal (visión y audio), borradores DFlash incluidos |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` | No disponible | No disponible | Safetensors BF16 | No disponible | Modelo base sin cuantizar; referencia de precisión |
| `arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio` (vLLM) | No disponible | No disponible | Safetensors NVFP4 | No disponible | Edición vLLM con Tensor Cores FP4 nativos; 5,92 GiB estándar y 4,73 GiB LowMemory |
| Cuantización `Q4_K_M` estándar en `llama.cpp` | No disponible | No disponible | GGUF | No disponible | El autor indica que rinde más rápido que este NVFP4 emulado en `llama.cpp` |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otros fabricantes de la misma categoría (mismo tamaño o misma tarea multimodal).

## Limitaciones y advertencias

- El NVFP4 en `llama.cpp` se emula mediante tablas de búsqueda en software durante la decodificación por lotes, no con Tensor Cores FP4 nativos; por tanto, esta edición no ofrece mejora de velocidad frente a un `Q4_K_M` estándar en `llama.cpp`. Para rendimiento máximo en Blackwell/Rubin hay que usar las ediciones vLLM.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá de la lista de idiomas.
- El campo `language` del Hub solo lista inglés, mientras que la model card declara seis idiomas (inglés, alemán, francés, español, italiano y japonés); conviene validar el comportamiento en español antes de usarlo en producción.
- La licencia OpenMDW 1.1 está etiquetada como `other` en el Hub; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que hay que revisar el texto de la licencia enlazado en la model card.
- El repositorio ocupa 33,7 GB e incluye múltiples artefactos (variantes de escritorio y móvil, proyectores y borradores); hay que descargar solo los ficheros necesarios.
- Los archivos v1 están archivados en la rama `v1-gen1-legacy`; mezclar artefactos de v1 y v2 puede provocar incompatibilidades.
- El modelo es una cuantización comunitaria (autor arvedo) y no una publicación oficial de NVIDIA; la reproducibilidad de los benchmarks relativos declarados depende del autor.
- La decodificación especulativa con DFlash requiere cargar un modelo borrador adicional, lo que incrementa el consumo de memoria y la complejidad del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Edición vLLM del mismo autor: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio
- Rama v1 legacy: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF/tree/v1-gen1-legacy
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Patrocinador mencionado en la model card: https://cdemy.de/
