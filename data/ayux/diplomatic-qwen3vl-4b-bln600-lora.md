# ayuX/diplomatic-qwen3vl-4b-bln600-lora

## Resumen

`ayuX/diplomatic-qwen3vl-4b-bln600-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct` para una tarea muy concreta: corrección post-OCR de documentos históricos con información visual, preservando la ortografía diplomática y la estructura física de líneas. Lo desarrolla el usuario ayuX como parte del proyecto `hiroshi75/diplomatic`, y el adaptador se publica en Hugging Face con un tamaño de repositorio de 0,1 GB.

El adaptador se entrenó sobre el conjunto de datos BLN600 (`pykale/bln600-img-patch`, revisión `72944d6472bd37f5b87d0e131761c0cb6c774d31`), con 8.507 fragmentos de entrenamiento durante 266 pasos (una época, batch efectivo de 32). La configuración LoRA es `r=8`, `alpha=16`, `dropout=0.05`, en BF16 no cuantizado, y el entrenamiento se realizó en un Apple M5 Ultra por MPS en 4,9 minutos (4,419 s/paso).

Su relevancia radica en que aborda un problema específico y poco cubierto: corregir texto OCR ruidoso de documentos históricos usando la imagen de la línea como evidencia, sin normalizar mayúsculas, puntuación, diacríticos ni grafías históricas británicas. Con un modelo base de 4B (aproximadamente la mitad de parámetros que alternativas de 7B/8B), reporta una reducción de CER del 92,91 % en el split de test bloqueado y una velocidad de 5,25 líneas por segundo en MPS con batch de 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (vision-language model) |
| Parametros totales | No disponible (adaptador LoRA `r=8, alpha=16, dropout=0.05`; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en BF16 no cuantizado; no se listan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | `apache-2.0-adapter-nc-data` (adaptador y código Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 con dropout 0,05, montado sobre el modelo base multimodal `Qwen/Qwen3-VL-4B-Instruct` (commit `ebb281ec70b05090aa6165b016eac8ec08e71b17`). El modelo base es un vision-language model de arquitectura transformer con capacidad de procesar imagen y texto, y el adaptador se limita a ajustar la tarea de corrección post-OCR condicionada por la imagen de la línea.

El entrenamiento se realizó durante 266 pasos (una época) sobre 8.507 fragmentos de BLN600, con batch efectivo de 32, en un Apple M5 Ultra por MPS, en 4,9 minutos (4,419 s/paso), en BF16 sin cuantizar. La configuración usada (`a_plus_qwen3vl_4b_mac.yaml`) está incluida en el repositorio. No se documentan en la información disponible detalles sobre el dataset de entrenamiento más allá de BLN600, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La innovación técnica destacable es el enfoque "image-informed": el modelo recibe la imagen del fragmento de línea junto con el texto OCR ruidoso y produce una corrección que respeta la grafía original, la puntuación y la estructura de líneas.

## Capacidades

- Corrección post-OCR de texto histórico usando la imagen de la línea como evidencia visual.
- Transcripción diplomática: preserva mayúsculas, puntuación, diacríticos y grafías históricas británicas sin normalización NFKC.
- Preservación de la estructura física de líneas del documento.
- Procesamiento multimodal imagen + texto (hereda las capacidades del modelo base Qwen3-VL-4B-Instruct).
- Evaluación con métricas a nivel de clúster de grafemas extendidos (`\X`), sin normalización.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, ni modos de pensamiento en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).

## Casos de uso

- Digitalización de archivos históricos: el adaptador corrige el texto OCR de líneas escaneadas usando la imagen como referencia, reduciendo el CER del 7,05 % al 0,50 % en el split de test, lo que permite generar transcripciones fiables de manuscritos e impresos antiguos.
- Edición diplomática y crítica: al preservar grafías históricas británicas (94,9 % en test) y la puntuación original, es adecuado para proyectos de edición que requieren fidelidad al original sin modernizar la ortografía.
- Pipelines de OCR en producción: con 5,25 líneas por segundo en MPS con batch de 8, puede integrarse en flujos de procesamiento por lotes de páginas completas divididas en líneas.
- Proyectos de humanidades digitales: investigadores que necesitan transcripciones precisas de corpus históricos pueden desplegar el adaptador sobre el modelo base en hardware de consumo (aproximadamente 8,6 GB en MPS según la model card).
- Corrección de OCR en documentos con estructura de líneas: al preservar la estructura física de líneas, es útil para documentos donde el layout de línea es relevante (poesía, tablas, registros).
- Evaluación y benchmarking de sistemas OCR: el adaptador y su suite de evaluación reproducible (en el repositorio GitHub) sirven como referencia para medir mejoras de corrección post-OCR con métricas a nivel de grafema.
- Prototipado rápido en Mac: el entrenamiento y la inferencia se validaron en Apple M5 Ultra por MPS, lo que facilita experimentación local sin GPU dedicada.

## Benchmarks y rendimiento

Resultados verificados en BLN600 (métricas sobre clústeres de grafemas extendidos `\X`, sin normalización NFKC):

| Split | N (artículos) | CER OCR bruto | CER post (reducción) | Reducción WER | Exact Match | Línea limpia corrupta | Grafía histórica preservada | Velocidad (MPS, bs=8) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `val` | 1280 (60) | 6,68 % | 0,63 % (+90,57 %) | +90,25 % | 75,2 % | 1,59 % | 34/35 (97,1 %) | 5,20 l/s |
| `test` (bloqueado) | 2379 (120) | 7,05 % | 0,50 % (+92,91 %) (bruto 1,25 %, 1 bucle) | +91,73 % | 75,7 % | 1,54 % | 75/79 (94,9 %) | 5,25 l/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la model card indica aproximadamente 8,6 GB en MPS para el modelo base de 4B en BF16.
- GPU recomendadas: no se especifican GPU dedicadas; el entrenamiento y la inferencia se validaron en Apple M5 Ultra por MPS.
- Cabe en GPU de consumo: sí, según el dato de ~8,6 GB en MPS; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: PEFT + Transformers sobre el modelo base (ejemplo de código con `PeftModel` y `AutoModelForImageTextToText` en MPS). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,20 líneas/s en `val` y 5,25 líneas/s en `test` con batch de 8 en MPS; entrenamiento a 4,419 s/paso en Apple M5 Ultra MPS.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona que el adaptador tiene la mitad de parámetros que modelos de 7B/8B, pero no ofrece una comparativa con alternativas concretas de corrección post-OCR ni con otros adaptadores sobre Qwen3-VL.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ayuX/diplomatic-qwen3vl-4b-bln600-lora` | LoRA sobre base 4B | No disponible | CER test 0,50 % en BLN600 | apache-2.0-adapter-nc-data | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo puede introducir correcciones incorrectas, aunque la model card reporta un 1,54 % de líneas limpias corrompidas en test.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el adaptador está especializado en documentos históricos británicos de BLN600.
- Restricciones de licencia: el adaptador y el código son Apache-2.0, pero los datos de entrenamiento BLN600 están bajo CC-BY-NC-ND-4.0 (no comercial, sin derivados), por lo que los usuarios aguas abajo deben respetar los términos del dataset original; la licencia compuesta es `apache-2.0-adapter-nc-data`.
- Caveat para producción: el rendimiento se validó en MPS (Apple M5 Ultra); no se documentan métricas en GPU CUDA ni en despliegues de servidor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria.
- La fecha de creación y actualización registrada es 2026-12-15, dato a tener en cuenta sobre la madurez del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/ayuX/diplomatic-qwen3vl-4b-bln600-lora
- Repositorio GitHub del proyecto: https://github.com/hiroshi75/diplomatic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset BLN600: https://huggingface.co/datasets/pykale/bln600-img-patch
