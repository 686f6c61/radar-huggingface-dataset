# Derivative2005/ai-text-detector-distilbert

## Resumen

El modelo `Derivative2005/ai-text-detector-distilbert` es un clasificador binario de texto en inglés que distingue entre texto humano y texto generado por ChatGPT. Está construido mediante fine-tuning del modelo base `distilbert-base-uncased` de Hugging Face sobre respuestas del conjunto de datos HC3, con el que se ha entrenado durante 2 épocas usando 8.000 respuestas.

Con 66,9 millones de parámetros totales y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a la detección de contenido generado por IA en aplicaciones de moderación y análisis. El autor reporta un AUC de 0,9995 sobre 17.057 respuestas no vistas, aunque advierte de un sesgo documentado: el 33 % de los ensayos escritos por personas no nativas de inglés fueron clasificados como IA, frente al 0 % de los ensayos de hablantes nativos.

Su relevancia actual reside en la necesidad creciente de herramientas de detección de texto sintético, si bien el propio autor desaconseja explícitamente utilizarlo como prueba de uso de IA. La ficha refleja esta naturaleza de clasificador ligero de propósito específico, con las advertencias que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), fine-tuning de `distilbert-base-uncased` |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (el modelo base DistilBERT admite hasta 512 tokens, pero no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificación binaria: humano (0) vs ChatGPT (1) |
| Modelo base | `distilbert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder tipo BERT destilado de 6 capas y 66 millones de parámetros. Se ha realizado un fine-tuning de clasificación de secuencias para una tarea binaria (humano vs ChatGPT) sobre 8.000 respuestas extraídas del dataset HC3, durante 2 épocas. No se documenta en la información disponible si se emplearon técnicas de ajuste adicionales (RLHF, DPO, LoRA o congelación de capas), ni la composición detallada del conjunto de entrenamiento más allá de los 8.000 ejemplos citados.

El autor reporta un AUC de 0,9995 sobre un conjunto de test de 17.057 respuestas no vistas. No se especifican hiperparámetros (tasa de aprendizaje, batch size, función de pérdida, división train/test) ni innovaciones técnicas destacadas; se trata de un fine-tuning estándar de un encoder compacto para clasificación binaria.

## Capacidades

- Clasificación binaria de texto en inglés: devuelve etiqueta 0 (humano) o 1 (ChatGPT).
- Detección de texto generado por ChatGPT en respuestas tipo pregunta-respuesta (dominio HC3).
- Inferencia rápida y de bajo coste computacional gracias al tamaño reducido del encoder.
- Compatible con la librería `transformers` de Hugging Face mediante `AutoModelForSequenceClassification`.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe: no disponible (entrenado y etiquetado solo para inglés).
- Capacidad especial: no disponible.

## Casos de uso

- Moderación de foros y comunidades: filtrar respuestas sospechosas de ser generadas por ChatGPT en hilos de preguntas y respuestas, gracias a su baja latencia y coste reducido de inferencia por llamada.
- Evaluación académica asistida (solo como señal, nunca como prueba): marcar ensayos candidatos a revisión humana adicional en un flujo de triaje previo, teniendo presente el sesgo contra hablantes no nativos.
- Detección de contenido sintético en plataformas de contenido generado por usuarios: procesar lotes masivos de comentarios y respuestas con un encoder de 66 M de parámetros que cabe en cualquier GPU consumer.
- Clasificación de datasets de investigación: etiquetar automáticamente respuestas como humanas o generadas por IA para construir o depurar corpus de entrenamiento en estudios sobre texto sintético.
- Filtrado previo en pipelines de contenido periodístico: señalar artículos o secciones sospechosas antes de la revisión editorial humana.
- Análisis de calidad de datos de encuestas abiertas: detectar respuestas generadas automáticamente en preguntas de texto libre mediante una pasada de clasificación por lote.
- Integración en APIs de validación de formularios: ofrecer una señal de confianza sobre la autoría humana de respuestas largas en inglés cuando se combina con otras comprobaciones.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los reportados por el autor en la model card:

| Metrica | Valor | Conjunto |
|---|---|---|
| AUC | 0,9995 | 17.057 respuestas no vistas (test) |
| Epocas de entrenamiento | 2 | 8.000 respuestas HC3 |
| Falsos positivos (ensayos escritos por no nativos de inglés) | 33 % | Ensayos de escritores no nativos |
| Falsos positivos (ensayos escritos por nativos) | 0 % | Ensayos de escritores nativos |

No se publican resultados en benchmarks estandarizados (por ejemplo MMLU, GLUE, SuperGLUE) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 M de parámetros, ~268 MB de pesos en FP32, ~134 MB en FP16), más los buffers de activación para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual (RTX 3060, RTX 4060, RTX 4090, incluso GPUs integradas con memoria compartida).
- Opciones de despliegue: `transformers` (PyTorch), `optimum` para ONNX/OpenVINO; no se documentan archivos GGUF ni integración oficial con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Se trata de un encoder pequeño, pero no se publican medidas concretas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para modelos comparables en la información disponible. A continuación se indican las alternativas más habituales para clasificación de texto generado por IA, con los datos que sí aparecen en la información de la ficha:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Derivative2005/ai-text-detector-distilbert | DistilBERT fine-tuned | 66,9 M | No disponible | Apache 2.0 | Hugging Face |
| Detectores basados en RoBERTa fine-tuned (alternativas de la categoría) | Encoder | No disponible en esta informacion | No disponible | Variable | No disponible en esta informacion |
| Detectores basados en clasificadores estadísticos/estilométricos (alternativas de la categoría) | No basados en red neuronal | No aplica | No aplica | Variable | No disponible en esta informacion |

No se confirma en la información proporcionada el rendimiento de las alternativas, por lo que no se incluyen comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgo documentado y elevado: el 33 % de los ensayos escritos por personas no nativas de inglés se clasifican como IA, frente al 0 % en hablantes nativos. Este sesgo invalida el uso del modelo como prueba de autoría.
- El autor advierte explícitamente: "Do not use as proof of AI use". No debe emplearse como evidencia concluyente en entornos académicos, legales o laborales.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos sistemáticos según el dominio del texto.
- Limitación de idioma: sólo está entrenado para inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- Limitación de dominio: el fine-tuning se realizó sobre respuestas del dataset HC3 (estilo pregunta-respuesta de ChatGPT); su generalización a otros formatos (ensayos, artículos, redes sociales) no está validada.
- Longitud de contexto: no se especifica en la model card, aunque el modelo base DistilBERT está limitado a 512 tokens; textos más largos deben truncarse o dividirse.
- Sin cuantizaciones oficiales documentadas más allá de los pesos safetensors; las cuantizaciones a GGUF/INT8 requerirían conversiones externas y sin validación publicada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y avisos; no obstante, la advertencia de sesgo hace recomendable no automatizar decisiones críticas a partir de sus predicciones.
- Ausencia de métricas de calibración, precisión/recall por umbral y matriz de confusión: el AUC único no permite fijar un umbral operativo con garantías.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes independientes de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Derivative2005/ai-text-detector-distilbert
- Repositorio del autor con detalles y avisos: https://github.com/anshk4525/ai-text-detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset HC3 (referencia citada por el autor): no disponible enlace específico en la información proporcionada.
