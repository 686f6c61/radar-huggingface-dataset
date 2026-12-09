# arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B es un modelo multimodal (texto, visión y audio) de la familia Nemotron desarrollada por NVIDIA. Esta ficha concreta corresponde a la exportación GGUF publicada por el usuario arvedo, que convierte los pesos NVFP4 del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` a un formato compatible con `llama.cpp` para pruebas locales en escritorio y CPU sin necesidad de Linux ni vLLM. La arquitectura es de tipo transformer con mezcla de expertos (MoE), con aproximadamente 7.518 millones de parámetros totales y una ventana de contexto de 128k tokens.

El interés de esta publicación reside en que permite ejecutar los pesos NVFP4 nativos (tipo `GGML_TYPE_NVFP4` / `E2M1`) en `llama.cpp` mediante tablas de búsqueda software, además de incluir proyectores multimodales para visión y audio y modelos borrador DFlash para decodificación especulativa. Conviene subrayar que, según la propia model card, esta edición GGUF no ofrece mejoras de velocidad frente a un `Q4_K_M` estándar en `llama.cpp`, ya que no aprovecha los Tensor Cores FP4 nativos de Blackwell; para máximo rendimiento en GPU Blackwell/Rubin se recomiendan las ediciones vLLM del mismo autor.

La licencia es OpenMDW 1.1, orientada a pesos abiertos, y los idiomas declarados incluyen inglés, alemán, francés, español, italiano y japonés, aunque el campo `language` del repo solo lista inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 7.518.069.878 |
| Parametros activos | no disponible |
| Longitud de contexto | 128k tokens (calibrado a 128k segun model card) |
| Tipos de cuantizacion | NVFP4 (E2M1), Q8_0 (tabla PLE y mmproj), BF16 (mmproj y borrador DFlash) |
| Idiomas soportados | en, de, fr, es, it, ja (segun tags; campo language del repo: en) |
| Licencia | OpenMDW 1.1 (`license: other`) |
| Formato de pesos | GGUF (modelo principal NVFP4, proyectores Q8_0/BF16, borradores DFlash Q8_0/BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Nemotron, con aproximadamente 7.500 millones de parámetros totales. La model card no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la ficha del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. La denominación "E4B" y la referencia a "gemma4" en los tags sugieren una arquitectura inspirada en diseños recientes con tablas de embedding por capa (PLE, Per-Layer Embedding), que en esta exportación se almacenan en Q8_0.

La innovación técnica más destacable de esta publicación es la exportación a GGUF con tipo nativo `GGML_TYPE_NVFP4` (formato E2M1), que `llama.cpp` emula por software mediante tablas de búsqueda durante la decodificación por lotes. Incluye además proyectores multimodales separados para visión y audio, y modelos borrador DFlash para decodificación especulativa: los tokens visuales y de audio se codifican solo en la fase de prefill, mientras que la decodificación autorregresiva opera sobre el vocabulario de 262k tokens, lo que permite acelerar la generación en torno a un 50% con muestreo de rechazo que, según el autor, garantiza cero pérdida de precisión.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante proyector multimodal.
- Comprensión de audio mediante proyector multimodal.
- Capacidades multilingües declaradas en inglés, alemán, francés, español, italiano y japonés.
- Decodificación especulativa con modelos borrador DFlash (Q8_0 y BF16).
- Ejecución local en `llama.cpp` (`llama-cli` / `llama-server`) en escritorio, CPU o GPU consumer.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Pruebas locales de pesos NVFP4 sin Linux ni vLLM: un desarrollador puede descargar el GGUF de 6,11 GB y el proyector Q8_0 de 532 MB y ejecutar el modelo en `llama-server` para validar el comportamiento de los pesos cuantizados antes de desplegar la edición vLLM en producción.
- Asistente multimodal de escritorio: con el proyector de visión y audio, el modelo puede responder preguntas sobre imágenes y grabaciones en una aplicación de escritorio, aprovechando la ventana de 128k tokens para conversaciones largas con contexto acumulado.
- Prototipado de pipelines image-text-to-text: investigadores que necesiten evaluar la calidad de un modelo multimodal de ~7.500 millones de parámetros en local pueden usar esta exportación como referencia de fidelidad frente a la versión BF16.
- Generación de texto asistida por decodificación especulativa: integrando el borrador DFlash Q8_0 de 381 MB, se puede acelerar la generación en torno a un 50% en `llama.cpp` para tareas de chat o resumen donde la latencia importa.
- Evaluación comparativa de cuantizaciones: al existir variantes NVFP4, Q8_0 y BF16 en el mismo repo, es posible medir el impacto de la cuantización en calidad y velocidad sobre el mismo modelo base.
- Despliegue en entornos sin GPU dedicada: al funcionar en CPU mediante `llama.cpp`, el modelo puede ejecutarse en servidores sin acelerador para tareas de procesamiento por lotes no críticas en latencia.
- Investigación sobre formatos FP4: desarrolladores interesados en el formato E2M1 y su emulación software pueden usar este repo como caso de estudio reproducible.

## Benchmarks y rendimiento

La model card incluye una sección de benchmarks titulada "GGUF Speed & Concurrency Scaling (RTX 5090 Blackwell, llama.cpp)", pero el contenido de la tabla está truncado en la información proporcionada y no permite extraer cifras concretas de MMLU, HumanEval, GSM8K ni de throughput. El único dato numérico explícito es la aceleración de aproximadamente un 50% con decodificación especulativa DFlash y cero pérdida de precisión declarada por el autor.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Modelo principal NVFP4: 6,11 GB en disco.
- Proyector multimodal recomendado Q8_0: 532 MB; alternativa BF16: 946 MB.
- Borrador DFlash recomendado Q8_0: 381 MB; alternativa BF16: 703 MB.
- VRAM estimada para inferencia: aproximadamente 7 GB sumando modelo principal y proyector Q8_0, más overhead de contexto KV; no se especifica cifra oficial de VRAM para la edición GGUF.
- La edición vLLM LowMemory del mismo autor requiere 4,65 GiB de VRAM y está recomendada para GPU de 6 GB o más; la edición vLLM Standard requiere 5,20 GiB.
- GPU recomendadas: RTX 5090 (Blackwell) según los benchmarks del autor; compatible con CPU y GPU consumer en general mediante `llama.cpp`.
- Cabe en GPU consumer de gama media-alta con al menos 8 GB de VRAM para la edición GGUF; para máximo rendimiento FP4 nativo se requiere Blackwell o Rubin con vLLM.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) para esta edición; vLLM para las ediciones safetensors NVFP4 del mismo autor.
- Latencia y throughput: no disponibles en cifras concretas; el autor advierte que esta edición GGUF no es más rápida que un `Q4_K_M` estándar en `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B (esta edicion GGUF) | ~7.500 M | 128k | Vision y audio | OpenMDW 1.1 | llama.cpp, CPU/GPU |
| Nemotron-3.5-Bolt-E4B NVFP4 vLLM Standard | ~7.500 M | 128k | Vision y audio | OpenMDW 1.1 | vLLM, Blackwell/Rubin |
| Nemotron-3.5-Bolt-E4B NVFP4 vLLM LowMemory | ~7.500 M | 128k | Vision y audio | OpenMDW 1.1 | vLLM, GPU 6 GB+ |
| Modelo base BF16 (`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`) | ~7.500 M | 128k | Vision y audio | OpenMDW 1.1 | BF16, mayor VRAM |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Esta edición GGUF no aprovecha los Tensor Cores FP4 nativos de Blackwell: `llama.cpp` emula NVFP4 por software, por lo que no ofrece mejora de velocidad frente a un `Q4_K_M` estándar.
- Para máximo rendimiento en GPU Blackwell/Rubin se deben usar las ediciones vLLM del mismo autor, no esta exportación.
- El campo `language` del repo solo declara inglés, aunque los tags listan seis idiomas; la calidad real en español, alemán, francés, italiano y japonés no está verificada en la información disponible.
- No se detallan sesgos conocidos, tasas de alucinación ni evaluación de seguridad en la model card.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el repo la marca como `license: other`.
- Los benchmarks de velocidad están truncados en la información disponible y no permiten validar las cifras de throughput.
- El repositorio tiene 0 likes y 1.982 descargas, lo que sugiere una adopción limitada y poca validación comunitaria.
- El modelo base es de NVIDIA, pero esta exportación GGUF es de un tercero (arvedo); la responsabilidad sobre la fidelidad de la cuantización recae en el publicador.
- El tamaño del repo (23 GB) incluye todas las variantes; descargar solo los archivos necesarios para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Edición vLLM Standard: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio
- Edición vLLM LowMemory: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio/tree/low-memory
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Patrocinador cDemy: https://cdemy.de/
