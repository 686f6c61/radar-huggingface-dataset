# AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps-GGUF

## Resumen

`AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps-GGUF` es una cuantización en formato GGUF de un modelo derivado de la familia Gemma 4, publicada por el usuario AlexHung29629 en Hugging Face. El nombre del repositorio indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones de parámetros activos por token (el sufijo "a4b"), entrenada mediante destilación on-policy (OPD, on-policy distillation) a partir de un modelo profesor, en un proceso de 78 pasos ("78steps") documentado en el nombre.

El modelo base es `AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps`, del que este repositorio es una versión cuantizada lista para su uso con llama.cpp y ecosistemas compatibles. La información pública disponible es muy limitada: no se especifican idiomas, pipeline ni resultados de benchmarks, y el repositorio tiene acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Por su naturaleza (modelo de estudiante destilado, cuantizado, orientado a agentes según los tags "agent" y "pinchbench"), está pensado para despliegues de inferencia local o en servidores modestos donde el ahorro de memoria y el uso eficiente de parámetros activos (MoE) resultan críticos. La licencia Apache 2.0 permite uso comercial, aunque la condición de acceso restringido conviene verificarla antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Gemma 4; transformer con expertos enrutados (según nombre y tags) |
| Parametros totales | 25.233.142.046 (≈25,2 B) |
| Parametros activos | ≈4 B (sufijo "a4b" del nombre; no confirmado oficialmente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones múltiples; niveles concretos no especificados en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp e imatrix según tags) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) basada en la familia Gemma 4, con unos 25,2 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El nombre del repositorio indica que el modelo se obtuvo mediante destilación on-policy (OPD) con un profesor no especificado, en un proceso de 78 pasos, y que posteriormente se fusionaron los pesos ("merged") antes de cuantizar a GGUF. La cuantización se realizó con llama.cpp empleando imatrix, técnica que calibra las matrices de cuantización con estadísticas de activaciones para minimizar la pérdida de calidad en precisiones bajas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni detalles sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Los tags "agent" y "pinchbench" sugieren que el modelo fue evaluado o ajustado para tareas de agente, pero no se aportan métricas concretas.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Razonamiento multi-paso y uso como agente (tags "agent" y "pinchbench").
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Integración con llama.cpp y endpoints compatibles (tag "endpoints_compatible").

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al ser GGUF cuantizado y con solo ~4 B de parámetros activos, puede ejecutarse en GPUs de 24 GB o incluso en configuraciones con memoria unificada, manteniendo la calidad de un modelo de 25 B.
- Asistentes conversacionales multi-turno: el tag "conversational" y la arquitectura MoE permiten gestionar diálogos con buen throughput en servidores modestos.
- Automatización de tareas de agente: los tags "agent" y "pinchbench" indican que el modelo fue entrenado o evaluado para flujos de agente; puede integrarse en pipelines de razonamiento multi-paso con llamadas a herramientas.
- Prototipado e investigación en destilación: al ser un estudiante destilado de 78 pasos, sirve como referencia para estudiar el efecto de la destilación on-policy en modelos MoE.
- Inferencia en entornos con restricciones de memoria: la cuantización GGUF con imatrix permite ajustar el nivel de cuantización al presupuesto de VRAM disponible.
- Servicio de generación de texto en endpoints compatibles con llama.cpp: el tag "endpoints_compatible" facilita su integración en APIs HTTP estándar.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre distintos niveles GGUF sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 25,2 B de parámetros en GGUF, una cuantización Q4_K_M ocuparía aproximadamente 15-16 GB; Q5_K_M en torno a 18 GB; Q8_0 cerca de 27 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4/Q5; A100 40 GB o H100 para Q8 o FP16; también viable en GPUs con 16 GB usando cuantizaciones Q3 o inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB para cuantizaciones Q4/Q5; en GPUs de 16 GB con cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python, text-generation-webui); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles. Al tener ~4 B de parámetros activos, el throughput debería ser notablemente superior al de un modelo denso de 25 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| gemma4-26b-a4b-mopd-merged-student-78steps-GGUF | ≈25,2 B | ≈4 B | no disponible | Apache 2.0 | GGUF |
| Gemma 2 27B (referencia de familia) | 27 B | denso | 8K | Gemma license | safetensors, GGUF |
| Mixtral 8x7B | 46,7 B | ≈12,9 B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 32B | 32,5 B | denso | 128K | Apache 2.0 | safetensors, GGUF |

La comparativa con Gemma 2 27B, Mixtral 8x7B y Qwen2.5 32B es orientativa por categoría de tamaño; no se dispone de benchmarks del modelo evaluado que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo; verificar los términos antes de uso comercial.
- Información pública muy escasa: no se documentan idiomas, contexto, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones de fiabilidad.
- Sesgos: no documentados; al derivar de Gemma 4, podría heredar sesgos de la familia base, pero no se confirma.
- Proceso de destilación de solo 78 pasos: el número de pasos es bajo para un ajuste completo, por lo que la calidad final puede depender fuertemente del profesor y del dataset, no especificados.
- Cuantización GGUF: puede introducir degradación adicional respecto a los pesos originales en safetensors, especialmente en cuantizaciones bajas.
- Sin garantías de soporte: repositorio de un autor individual, con 0 likes y 97 descargas en la fecha de consulta; no hay evidencia de mantenimiento activo.
- Compatibilidad: al ser GGUF, no es directamente utilizable con frameworks que solo aceptan safetensors (vLLM, TGI) sin conversión.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps-GGUF
- Modelo base: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- llama.cpp (herramienta de cuantización e inferencia): https://github.com/ggerganov/llama.cpp
- Documentación de Gemma: https://ai.google.dev/gemma
- Paper de destilación on-policy (referencia general): no disponible en la información proporcionada
