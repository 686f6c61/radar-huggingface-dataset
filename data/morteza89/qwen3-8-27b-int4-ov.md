# Morteza89/qwen3.8-27b-int4-ov

## Resumen

Qwen3.8 27B OpenVINO INT4 es una conversión no oficial del modelo Qwen/Qwen3.8-27B de Qwen (Alibaba) al formato OpenVINO IR, con compresión de pesos INT4 asimétrica realizada mediante NNCF a través de Optimum Intel. El repositorio lo publica el usuario Morteza89 y está pensado para inferencia local de tipo visión-lenguaje sobre hardware Intel, aceptando texto, imágenes y vídeo según la arquitectura upstream.

El modelo base es un transformer causal denso de 27.000 millones de parámetros con un codificador de visión acoplado, orientado a tareas image-text-to-text. La conversión reduce el espacio en disco y los requisitos de memoria frente a BF16/FP16, lo que permite ejecutarlo en equipos con GPU integrada Intel Arc o en CPU, a costa de una latencia por token notablemente superior a la de aceleradores dedicados.

Su relevancia actual es práctica: demuestra la ruta de exportación de modelos Qwen de última generación a OpenVINO con cuantización INT4 y proporciona scripts de benchmark reproducibles para CPU, GPU y NPU. Es un artefacto de despliegue, no un modelo nuevo: todas las capacidades, sesgos y limitaciones provienen del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión (vision-language model) |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrico, group size 128, ratio 1.0 (pesos); sin datos sobre cuantización de activaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado desde safetensors del modelo base) |
| Tamano del repositorio | 15,7 GB |
| Pipeline | image-text-to-text |
| Libreria | openvino |
| Modelo base | Qwen/Qwen3.8-27B |
| Herramientas de conversion | Optimum Intel (version de desarrollo), NNCF, Transformers 5.2, OpenVINO/OpenVINO GenAI/OpenVINO Tokenizers nightly |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo upstream Qwen3.8-27B: un transformer causal denso de 27B parámetros con un codificador de visión que proyecta representaciones visuales al espacio del modelo de lenguaje, habilitando entradas multimodales de imagen y vídeo junto con texto. El repositorio no documenta detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO o preferencias) más allá de remitir a la model card original de Qwen.

La innovación técnica de esta ficha es la ruta de conversión: exportación con `optimum-cli export openvino` usando la tarea `image-text-to-text`, compresión INT4 asimétrica con group size 128 y ratio 1.0 aplicada por NNCF durante el export, y ejecución mediante OpenVINO GenAI u Optimum Intel. El autor advierte que el soporte de Qwen3.8 es reciente y requiere paquetes nightly; las versiones exactas quedan registradas en `conversion_metadata.json`. No se documentan técnicas de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en formato image-text-to-text.
- Comprensión de imágenes: descripción de contenido visual, respuesta a preguntas sobre imágenes (el ejemplo incluido usa la imagen de demostración AI2D de Hugging Face).
- Entrada de vídeo según la arquitectura upstream (el repositorio solo incluye ejemplos de imagen y texto).
- Razonamiento y generación de código: heredados del modelo base Qwen3.8-27B, no verificados en esta conversión.
- Soporte de tool calling y function calling: no disponible en la documentación de esta conversión; debe consultarse la model card upstream.
- Capacidades de agente y razonamiento multi-paso: no disponible en la documentación de esta conversión.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Ejecución en CPU, GPU y NPU Intel mediante OpenVINO GenAI, con script de benchmark por dispositivo.
- Decodificación greedy soportada en los ejemplos (`do_sample=False`).

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo acepta una imagen y un prompt de texto y genera una descripción en un párrafo; encaja en flujos de catalogación o accesibilidad que deben ejecutarse sin conexión a la nube.
- Asistencia visual en estaciones de trabajo Intel: con GPU integrada Arc o CPU, permite prototipar aplicaciones de pregunta-respuesta sobre imágenes en equipos sin GPU dedicada, aceptando la latencia de ~7,4 tokens/s medida por el autor.
- Validación de pipelines multimodales en CI: el script `benchmark_qwen38_vlm_xpu.py` genera informes Markdown, CSV y JSON con TTFT, ITL, throughput y RAM, útil para detectar regresiones de rendimiento entre versiones de OpenVINO.
- Despliegue en AI PCs y edge: el formato INT4 con 15,7 GB de repositorio permite cargar el modelo en sistemas con 64 GB de RAM y GPU integrada, como el NUC del benchmark de referencia.
- Evaluación comparativa de hardware: al ejecutar cada dispositivo en un proceso aislado y con timeouts configurables, sirve para comparar CPU, GPU y NPU con una carga idéntica.
- Investigación sobre cuantización: permite medir el impacto de INT4 asimétrico con group size 128 frente al modelo BF16/FP16 original en tareas de visión-lenguaje.
- Procesamiento por lotes de documentos escaneados o capturas: combinando OCR externo con el modelo para resumir o extraer información de la imagen, siempre que el contexto lo permita (longitud no documentada).

## Benchmarks y rendimiento

El autor publica un benchmark de referencia medido el 28 de agosto de 2026 en un ASUS NUC16GDKX76 con Intel Core Ultra X7 358H (16 núcleos), GPU integrada Intel Arc B390, 63,4 GiB de RAM, Windows 11 build 26200, OpenVINO 2026.4.0rc1 y OpenVINO GenAI 2026.4.0.0rc1. Carga: prompt "Describe this image in one concise paragraph.", imagen AI2D de Hugging Face, 2.177 tokens de entrada, 64 tokens de salida, decodificación greedy, 2 ejecuciones de calentamiento y 3 medidas.

| Metrica | Resultado (GPU Intel Arc B390) |
|---|---:|
| Tiempo de carga del pipeline | 18,31 s |
| TTFT medio | 6.344,97 ms |
| ITL / TPOT medio | 135,38 ms/token |
| ITL p50 | 134,70 ms/token |
| ITL p95 | 138,98 ms/token |
| Throughput de salida medio | 7,39 tokens/s |
| Latencia end-to-end de `generate()` | 14,88 s |
| Duración de inferencia del modelo | 10.941,60 ms |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que la cifra es una referencia de reproducibilidad, no un benchmark de fabricante.

## Requisitos de hardware

- Almacenamiento: 15,7 GB para el repositorio en formato OpenVINO IR INT4.
- Memoria: el benchmark de referencia usa 63,4 GiB de RAM del sistema; la RAM pico se mide como RSS del proceso y no equivale a VRAM dedicada.
- GPU: validado en GPU integrada Intel Arc B390; no hay datos publicados para A100, H100 o RTX 4090, ya que el runtime es OpenVINO y no CUDA.
- CPU: soportado con `--device CPU`; sin cifras de rendimiento publicadas.
- NPU: el script de benchmark acepta `--devices NPU`, pero no se publican resultados.
- GPU de consumo: no se documenta compatibilidad con GPU NVIDIA o AMD; el artefacto está orientado a hardware Intel.
- Despliegue: OpenVINO GenAI (recomendado por el autor) y Optimum Intel; requiere OpenVINO, OpenVINO Tokenizers y OpenVINO GenAI nightly, además de Transformers 5.2.
- Latencia y throughput: 7,39 tokens/s de salida y TTFT de 6,34 s en el sistema de referencia con 2.177 tokens de entrada y una imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Morteza89/qwen3.8-27b-int4-ov | 27B denso + vision | no disponible | OpenVINO IR INT4 | Apache 2.0 | Hugging Face, 13 descargas |
| Qwen/Qwen3.8-27B (upstream) | 27B denso + vision | no disponible | safetensors BF16/FP16 | Apache 2.0 | Hugging Face, oficial |
| Otras conversiones OpenVINO de Qwen | no disponible | no disponible | OpenVINO IR | según modelo base | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de esta conversión con el modelo upstream ni con alternativas de la misma categoría. La comparación relevante es de despliegue: frente al modelo original en BF16/FP16, esta versión reduce el tamaño a 15,7 GB y permite ejecución en hardware Intel sin GPU dedicada, a cambio de posible degradación numérica por la cuantización INT4.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Qwen ni de OpenVINO; el autor no garantiza paridad con el modelo original.
- La cuantización INT4 puede alterar el comportamiento numérico y la calidad de salida; es obligatorio validar el modelo en la aplicación concreta antes de producción.
- Requiere paquetes nightly o en desarrollo (OpenVINO, OpenVINO GenAI, OpenVINO Tokenizers, Optimum Intel); la API y el comportamiento pueden cambiar entre versiones.
- Longitud de contexto e idiomas soportados no documentados en esta ficha; deben consultarse en la model card upstream.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta conversión.
- Sesgos conocidos: no documentados en la información disponible.
- Rendimiento medido únicamente en un equipo con GPU integrada Intel Arc B390; no hay datos para CPU, NPU ni otras configuraciones.
- El benchmark mide RSS del proceso, no VRAM dedicada, por lo que las cifras de memoria no son directamente comparables con las de GPUs discretas.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a los términos del modelo base y a las licencias de las dependencias nightly utilizadas.
- Solo 13 descargas y 1 like en el momento de la consulta: comunidad y soporte muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Morteza89/qwen3.8-27b-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen de ejemplo del benchmark: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/transformers/tasks/ai2d-demo.jpg
- Optimum Intel: no disponible enlace directo en la información proporcionada
- OpenVINO GenAI: no disponible enlace directo en la información proporcionada
- NNCF: no disponible enlace directo en la información proporcionada
