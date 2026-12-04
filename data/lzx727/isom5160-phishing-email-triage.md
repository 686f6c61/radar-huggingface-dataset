# lzx727/isom5160-phishing-email-triage

## Resumen

El modelo `lzx727/isom5160-phishing-email-triage` es un clasificador binario de correo electrónico entrenado para distinguir entre mensajes legítimos y correos de phishing. Se trata de un fine-tuning de DistilBERT, una versión destilada de BERT con 6 capas y 66.955.010 parámetros, construido a partir del checkpoint `aamoshdahal/email-phishing-distilbert-finetuned` y ajustado sobre el dataset público `zefang-liu/phishing-email-dataset`. El modelo resuelve una tarea de clasificación de texto (pipeline `text-classification`) con dos etiquetas: `legitimate` y `phishing`.

El proyecto nace como trabajo de curso (ISOM5160) y está pensado para alimentar una aplicación Streamlit de triaje de correos reportados por empleados a un SOC (Security Operations Center). No obstante, el propio autor advierte explícitamente de que está construido con fines didácticos y no para uso en producción. La relevancia práctica es limitada por su escasa difusión (0 descargas, 0 likes en el momento de la consulta) y por la ausencia de una licencia declarada, pero resulta un ejemplo útil de fine-tuning de un encoder pequeño para una tarea de seguridad.

Arquitectónicamente es un transformer encoder de tipo DistilBERT, con una ventana de entrada truncada a 256 tokens durante el entrenamiento. El modelo solo declara soporte para inglés y no incluye información sobre cuantizaciones alternativas ni formatos distintos de safetensors. Su tamaño de repositorio es de 0,3 GB, lo que lo sitúa en la franja de modelos ligeros desplegables en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto nativo; entradas truncadas a 256 tokens durante el entrenamiento |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder de 6 capas obtenido por destilación de BERT, con 66.955.010 parámetros y una cabeza de clasificación binaria sobre las etiquetas `legitimate` y `phishing`. Parte del checkpoint `aamoshdahal/email-phishing-distilbert-finetuned` y se ajusta sobre el dataset `zefang-liu/phishing-email-dataset`. El proceso de fine-tuning consistió en 2 épocas, tasa de aprendizaje 2e-05, tamaño de lote 16 y truncado de las entradas a 256 tokens; la mejor época se seleccionó por F1 sobre un conjunto de validación de 1.400 correos. El conjunto de entrenamiento empleado fue de 12.598 correos y el de test de 3.099 correos retenidos, que según el autor no formaban parte del entrenamiento de ninguno de los modelos candidatos comparados.

No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un encoder de clasificación. Tampoco se detalla la composición del dataset más allá de su origen, ni innovaciones técnicas destacables como decodificación especulativa o atención lineal; se trata de un fine-tuning estándar de clasificación sobre un encoder preentrenado.

## Capacidades

- Clasificación binaria de correo electrónico en dos clases: `legitimate` y `phishing`.
- Detección de indicios de phishing en el texto del mensaje, aprendidos del dataset de entrenamiento.
- Integración como paso de triaje en un flujo de trabajo de SOC (aplicación Streamlit de referencia).
- Procesamiento de entradas de hasta 256 tokens; el texto más largo se trunca.
- Soporte exclusivo de inglés.
- No dispone de tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni comportamiento agéntico.
- No incorpora capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- No ofrece generación de texto libre; su salida es una etiqueta de clasificación.

## Casos de uso

- Triaje de correos reportados por empleados: el modelo clasifica cada correo reenviado a un buzón de seguridad como legítimo o phishing, permitiendo priorizar la cola de revisión de analistas de SOC. Es adecuado por su latencia baja y su tamaño reducido, aunque el propio autor desaconseja su uso en producción.
- Filtrado previo en pasarelas de correo: como clasificador ligero de primera etapa que descarte correos claramente legítimos antes de un análisis más profundo con herramientas de sandboxing o cabeceras.
- Etiquetado asistido en proyectos de formación: útil como ejemplo docente de fine-tuning de DistilBERT para clasificación de texto en seguridad, replicable con el código del repositorio del autor.
- Generación de conjuntos de datos etiquetados: el modelo puede emplearse para preetiquetar grandes volúmenes de correos en inglés que luego se revisen manualmente, acelerando la anotación.
- Análisis de campañas de concienciación: clasificar lotes de correos de simulación de phishing para medir la precisión de las herramientas internas frente a un modelo de referencia.
- Prototipado rápido en CPU: al ser un encoder de 67 millones de parámetros, puede ejecutarse en entornos sin GPU para validar una idea de producto de triaje antes de invertir en un modelo mayor o en un LLM.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 3.099 correos de test retenidos:

| Version | Accuracy | Precision | Recall | F1 | False positive rate | Phishing no detectados | Falsas alarmas |
|---|---|---|---|---|---|---|---|
| Pretrained (base) | 0.9864 | 0.9711 | 0.9853 | 0.9781 | 0.0131 | 14 | 28 |
| Fine-tuned | 0.9932 | 0.9885 | 0.9895 | 0.9890 | 0.0051 | 10 | 11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable dado que se trata de un clasificador de texto y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 millones de parámetros, aproximadamente 268 MB de pesos); en fp16 alrededor de 134 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, FastAPI con ONNX Runtime, o exportación a ONNX para inferencia en CPU; también es viable servirlo con Text Embeddings Inference o con un contenedor ligero de Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por correo en CPU moderna y throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lzx727/isom5160-phishing-email-triage | 66.955.010 | 256 tokens (truncado en entrenamiento) | Clasificación phishing/legítimo | no disponible | Hugging Face (0 descargas) |
| aamoshdahal/email-phishing-distilbert-finetuned | no disponible | no disponible | Clasificación phishing/legítimo | no disponible | Hugging Face (modelo base) |
| DistilBERT base (`distilbert-base-uncased`) | 66.955.010 | 512 tokens | Clasificación/encoder genérico | Apache 2.0 | Hugging Face |

La comparación con el checkpoint base es la más directa: el modelo aquí descrito mejora al checkpoint del que parte en accuracy (0,9932 frente a 0,9864) y reduce la tasa de falsos positivos (0,0051 frente a 0,0131) sobre el mismo conjunto de test. Frente a un encoder genérico como DistilBERT base, la diferencia es la especialización en la tarea, no el tamaño.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo está construido con fines didácticos y no debe usarse en producción.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue.
- Solo soporta inglés; correos en otros idiomas no están cubiertos.
- Las entradas se truncan a 256 tokens, por lo que los correos largos pierden información potencialmente relevante para la detección.
- Riesgo de sesgo y de falsos negativos: el dataset de entrenamiento condiciona qué patrones de phishing se detectan; campañas nuevas o sofisticadas pueden escapar al modelo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- El modelo no analiza cabeceras, adjuntos ni URLs de forma explícita; solo el texto del correo.
- Escasa validación externa: 0 descargas y 0 likes, sin evidencia de uso independiente.
- El autor declara no estar afiliado a HSBC, lo que sugiere que el proyecto pudo inspirarse en un contexto corporativo concreto sin respaldo oficial.
- No se han publicado datos sobre calibración de probabilidades ni sobre rendimiento en dominios distintos al del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/lzx727/isom5160-phishing-email-triage
- Modelo base: https://huggingface.co/aamoshdahal/email-phishing-distilbert-finetuned
- Dataset de entrenamiento: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Código del proyecto: https://github.com/lzx727/ISOM5160-phishing-triage
