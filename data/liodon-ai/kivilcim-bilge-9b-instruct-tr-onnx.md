# liodon-ai/Kivilcim-Bilge-9B-Instruct-TR-ONNX

## Resumen

Kivilcim-Bilge-9B-Instruct-TR-ONNX es la exportación a formato ONNX del modelo merterbak/Kivilcim-Bilge-9B-Instruct-TR, publicada por Liodon AI. Se trata de un modelo de generación de texto de aproximadamente 9.000 millones de parámetros, orientado a instrucciones y con sufijo TR que indica enfoque en turco, aunque la model card no detalla los idiomas soportados. La exportación se realizó con la librería optimum de Hugging Face mediante la tarea text-generation-with-past, de modo que el grafo expone entradas y salidas de past-key-value para decodificación autorregresiva con caché KV.

El interés de esta publicación radica en que permite ejecutar el modelo con ONNX Runtime en lugar de PyTorch, lo que facilita el despliegue en entornos de producción con distintos execution providers (CPU, CUDA, TensorRT, etc.) y reduce la dependencia del stack de PyTorch. El repositorio ocupa 55,4 GB e incluye dos variantes de pesos: model.onnx en FP32 (36,13 GB) y model_fp16.onnx en FP16 (19,27 GB). La model card menciona además un fichero model_quantized.onnx en el ejemplo de código, aunque no aparece listado en la tabla de ficheros.

La ficha se basa únicamente en la información disponible en la página de Hugging Face y en la model card; muchos datos técnicos del modelo base (arquitectura exacta, contexto, datos de entrenamiento, benchmarks) no están publicados en esta página y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag qwen3); detalles internos no disponibles |
| Parametros totales | ~9B (segun nombre del modelo); cifra exacta no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y FP16 en el repo; la model card menciona model_quantized.onnx sin detallar el esquema de cuantizacion |
| Idiomas soportados | no disponible (el sufijo TR sugiere turco, sin confirmar) |
| Licencia | other (licencia no estandar; condiciones no detalladas) |
| Formato de pesos | ONNX (model.onnx FP32, model_fp16.onnx FP16) |
| Libreria | onnx / onnxruntime |
| Tamano del repositorio | 55,4 GB |
| Modelo base | merterbak/Kivilcim-Bilge-9B-Instruct-TR |
| Exportado por | liodon-ai (Liodon AI) |
| Tarea | text-generation-with-past (con cache KV) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá del tag qwen3, que apunta a la familia Qwen3 de Alibaba. El modelo tiene aproximadamente 9.000 millones de parámetros y está afinado para seguir instrucciones (Instruct). No se publican detalles sobre número de capas, dimensión de atención, tipo de atención (estándar o lineal), ni sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, o técnicas de alineación.

La exportación a ONNX se realizó con optimum.exporters.onnx.main_export en la tarea text-generation-with-past, lo que genera un grafo con entradas y salidas de past-key-value para decodificación autorregresiva con caché KV. Esto implica que el grafo espera tensores de caché KV (de longitud cero en el primer forward pass) y que el usuario debe gestionar ese estado, o bien usar el wrapper ORTModelForCausalLM de optimum.onnxruntime, que automatiza la contabilidad de la caché. No se documentan innovaciones técnicas adicionales ni cambios respecto al modelo base más allá de la conversión de formato.

## Capacidades

- Generación de texto en modo instrucción (Instruct), orientado a seguir indicaciones del usuario.
- Generación autorregresiva con caché KV gracias a la exportación con past-key-value.
- Ejecución con ONNX Runtime, lo que permite usar execution providers de CPU y GPU (CUDA, TensorRT, etc.).
- Capacidad multilingüe: no confirmada; el sufijo TR sugiere turco, pero la model card no lista idiomas.
- Razonamiento, código, matemáticas, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Despliegue en producción con ONNX Runtime: el modelo puede integrarse en servicios que ya usan ONNX Runtime en lugar de PyTorch, aprovechando execution providers como CUDA o TensorRT para inferencia en GPU y CPUExecutionProvider para entornos sin GPU. Es adecuado porque el grafo ya expone la caché KV y existe el wrapper ORTModelForCausalLM.
- Generación de texto en turco (si se confirma el enfoque TR): el sufijo del nombre sugiere un modelo orientado a turco, útil para asistentes conversacionales o generación de contenido en ese idioma, aunque la model card no lo confirma explícitamente.
- Prototipado rápido en entornos con recursos limitados: la variante FP16 (19,27 GB) permite cargar el modelo en GPUs con 24 GB o más, y la mención de model_quantized.onnx sugiere la posibilidad de reducir aún más el footprint para CPU.
- Servicios de generación de texto con instrucciones: al ser un modelo Instruct de ~9B, puede emplearse en tareas de resumen, reescritura, respuesta a preguntas y generación de contenido a partir de prompts, siempre que se valide su calidad en el idioma objetivo.
- Integración en pipelines de CI/CD para evaluación de modelos: el formato ONNX facilita la ejecución reproducible en contenedores sin depender de versiones concretas de PyTorch.
- Investigación sobre cuantización y exportación ONNX: el repositorio sirve como referencia para estudiar el flujo optimum → ONNX con caché KV en un modelo de ~9B.
- Aplicaciones de chat multi-turno: la caché KV expuesta en el grafo permite mantener contexto entre turnos, aunque la longitud máxima de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: FP32 (36,13 GB de pesos) requiere aproximadamente 40 GB o más de VRAM; FP16 (19,27 GB) requiere aproximadamente 22-24 GB de VRAM, más el espacio para la caché KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: para FP16, GPUs con 24 GB o más (RTX 4090, A10G, L4, A100 40/80 GB, H100). Para FP32, A100 80 GB o H100.
- Cabe en consumer GPU: la variante FP16 cabe en una RTX 4090 (24 GB) con margen ajustado; la variante FP32 no cabe en GPUs de consumo actuales.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, TensorRTExecutionProvider), optimum.onnxruntime con ORTModelForCausalLM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta página.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de esta exportación, por lo que la comparativa se limita a características estructurales. Los modelos comparables serían otros Instruct de ~9B en formato ONNX o PyTorch, pero no se han encontrado alternativas documentadas en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kivilcim-Bilge-9B-Instruct-TR-ONNX | ~9B | no disponible | other | ONNX | Hugging Face (liodon-ai) |
| Modelo base merterbak/Kivilcim-Bilge-9B-Instruct-TR | ~9B | no disponible | other | no disponible | Hugging Face (merterbak) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "other", no estándar; no se detallan las condiciones de uso comercial, por lo que debe revisarse antes de usar en producción.
- No se documentan los idiomas soportados; el sufijo TR sugiere turco, pero el rendimiento en castellano u otros idiomas no está garantizado.
- No se publica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- No hay benchmarks publicados, por lo que no se puede evaluar la calidad frente a alternativas.
- La model card menciona model_quantized.onnx en el ejemplo de código, pero la tabla de ficheros solo lista model.onnx y model_fp16.onnx; conviene verificar qué ficheros están realmente disponibles en el repositorio.
- El tamaño del repositorio (55,4 GB) implica requisitos de almacenamiento y descarga considerables.
- El uso directo de ONNX Runtime requiere gestionar manualmente las entradas de past_key_values en el primer forward pass; se recomienda usar el wrapper ORTModelForCausalLM para evitar errores.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no está validado por la comunidad.

## Enlaces

- Hugging Face (exportación ONNX): https://huggingface.co/liodon-ai/Kivilcim-Bilge-9B-Instruct-TR-ONNX
- Modelo base: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Perfil de Liodon AI: https://huggingface.co/liodon-ai
- Repositorio de optimum: https://github.com/huggingface/optimum
