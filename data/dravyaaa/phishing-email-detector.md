# dravyaaa/phishing-email-detector

## Resumen

Phishing Email Detector es un modelo de clasificación de texto obtenido mediante fine-tuning de distilroberta-base sobre el dataset público zefang-liu/phishing-email-dataset. Lo desarrolla el usuario dravyaaa y su tarea es binaria: determinar si el cuerpo de un correo electrónico es seguro o constitutivo de phishing. Con 82.119.938 parámetros y una ventana de entrada limitada a 256 tokens, es un clasificador ligero orientado a experimentación y aprendizaje más que a despliegues de producción.

El modelo resulta relevante como referencia de bajo coste para tareas de detección de phishing en inglés: entrena sobre una base transformer destilada, se distribuye con licencia MIT y admite despliegue tanto en transformers como en ONNX y en Text Embeddings Inference. Su rendimiento declarado en el conjunto de test (98,63 % de accuracy y F1 de 0,9816 para la clase phishing) queda ligeramente por debajo de un baseline clásico de TF-IDF con regresión logística, lo que conviene tener en cuenta al evaluar su utilidad real.

La ficha se basa exclusivamente en la model card y en los metadatos del repositorio de Hugging Face. No se han publicado detalles sobre hiperparámetros, composición exacta del dataset ni resultados en dominios modernos de phishing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilada, distilroberta-base) para clasificación de secuencias |
| Parametros totales | 82.119.938 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncado en el pipeline de ejemplo; la arquitectura base admite hasta 512 posiciones) |
| Tipos de cuantizacion | No disponible (el repositorio incluye safetensors y ONNX; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |
| Modelo base | distilbert/distilroberta-base |
| Pipeline | text-classification |
| Dataset de entrenamiento | zefang-liu/phishing-email-dataset |
| Tamano del repositorio | 0,7 GB |
| Descargas / likes | 26 / 0 |

## Arquitectura y entrenamiento

El modelo parte de distilroberta-base, una versión destilada de RoBERTa con 6 capas y aproximadamente 82 millones de parámetros, y añade una cabeza de clasificación sobre la representación del token especial de inicio de secuencia. Se trata, por tanto, de un encoder bidireccional estándar de tipo transformer, sin mecanismos de atención lineal, mezcla de expertos ni decodificación especulativa. La innovación técnica es mínima: el valor del modelo reside en el ajuste fino sobre una tarea concreta de ciberseguridad.

El entrenamiento se realizó sobre el dataset zefang-liu/phishing-email-dataset, que combina correo corporativo de Enron con spam de mediados de los años 2000. La model card no especifica el número de tokens de entrenamiento, la proporción de ejemplos por clase, la configuración de hiperparámetros ni si se aplicaron técnicas de RLHF o DPO (no aplicables, en principio, a una tarea de clasificación supervisada). El autor advierte explícitamente de que parte de lo aprendido puede corresponder a la fuente y la época del correo más que a la intención de phishing, lo que limita la generalización a campañas actuales.

## Capacidades

- Clasificación binaria de texto: etiqueta un cuerpo de correo como seguro o phishing.
- Detección de indicadores léxicos típicos de phishing en inglés: urls sospechosas, lenguaje de urgencia, solicitudes de verificación de identidad.
- Integración sencilla en pipelines de transformers mediante `pipeline("text-classification")`.
- Exportación a ONNX para inferencia optimizada.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.
- Multilingüe: no disponible; solo inglés.

## Casos de uso

- Filtro de primera línea en una pasarela de correo: clasificar el cuerpo de cada mensaje entrante y derivar los positivos a cuarentena o a revisión humana, aprovechando su bajo coste computacional y su latencia reducida en CPU.
- Etiquetado de datasets de ciberseguridad: usar el modelo para preanotar grandes volúmenes de correo y reducir el esfuerzo manual de revisión antes de entrenar un clasificador propio.
- Prototipado rápido de un producto antiphishing: al ser un modelo pequeño con licencia MIT, permite validar una idea o una interfaz de demo sin invertir en infraestructura.
- Educación y análisis forense: inspeccionar qué correos de un archivo histórico (por ejemplo, Enron) activan la etiqueta de phishing para estudiar patrones de fraude de la época.
- Componente auxiliar en un sistema híbrido: combinar la salida del modelo con reglas heurísticas sobre dominios, cabeceras y reputación de remitente para mejorar la precisión global.
- Inferencia en entornos con recursos limitados: desplegarlo en CPU o en GPU de gama baja dentro de un contenedor pequeño, gracias a sus 82 millones de parámetros y a la exportación ONNX.
- Demo interactiva: la Space pública del autor sirve como ejemplo de integración en una aplicación web de demostración.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.751 correos de test reservados:

| Modelo | Accuracy | F1 (phishing) |
|---|---|---|
| TF-IDF + regresión logística (baseline) | 98,91 % | 0,9854 |
| Phishing Email Detector (este modelo) | 98,63 % | 0,9816 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni evaluaciones sobre campañas de phishing modernas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,35 GB solo para pesos, más el overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16 el modelo ocupa aproximadamente 0,17 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso iGPU; también funciona en CPU con latencias de milisegundos por correo.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en muchas integradas.
- Opciones de despliegue: transformers, ONNX Runtime, Text Embeddings Inference y endpoints de Hugging Face. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo de transformers es probable que TGI lo sirva; no confirmado en la información disponible.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto en lote, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phishing Email Detector (dravyaaa) | 82,1 M | 256 tokens (truncado) | Clasificación phishing/seguro | MIT | Hugging Face |
| distilroberta-base (base) | 82,1 M | 512 tokens | Modelo base sin ajustar | MIT | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Clasificación phishing/seguro | No disponible | Referencia interna del autor |

No se dispone de información sobre otros modelos públicos comparables de detección de phishing en la documentación proporcionada.

## Limitaciones y advertencias

- El entrenamiento mezcla correo corporativo de Enron y spam de mediados de los años 2000; parte del aprendizaje puede reflejar la fuente y la época del correo más que la intención maliciosa, con menor precisión esperada en phishing moderno.
- Entrada truncada a 256 tokens: los correos largos pierden información y los indicadores situados al final del mensaje pueden no ser vistos por el modelo.
- Solo admite inglés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de falsos negativos y falsos positivos no cuantificado fuera del conjunto de test original.
- El autor lo describe como proyecto de investigación y aprendizaje, no como filtro de producción.
- Sesgos conocidos: no documentados explícitamente, pero el sesgo de dominio y de época del dataset es una limitación estructural.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías de idoneidad para producción.
- No debe usarse como única capa de defensa en un sistema antiphishing real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dravyaaa/phishing-email-detector
- Código y notebook: https://github.com/dravyaaa/phishing-email-detector
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/dravaya/phishing-email-detector-demo
- Dataset: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
