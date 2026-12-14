# crumeike/astra-swin-v2-b

## Resumen

ASTRA Swin-V2-B es un modelo de clasificación de imágenes basado en la arquitectura Swin Transformer V2 (variante B) afinado para evaluar el grado de daño estructural en edificios a partir de fotografías de vista a nivel de calle tomadas tras el paso de un tornado. Lo desarrolla el equipo de investigación encabezado por Robinson Umeike y publicado en *Expert Systems with Applications* (2026) bajo el título "ASTRA: Architectural Insights for Post-Tornado Damage Recognition".

El modelo resuelve un problema concreto de la respuesta ante desastres: la asignación rápida y consistente de estados de daño según la taxonomía IN-CORE, desde DS0 (sin daño) hasta DS5 (escombros), sustituyendo o asistiendo la inspección manual de campo. Con 87 millones de parámetros y una entrada de 224x224 píxeles, se sitúa en el rango de los clasificadores de imagen de tamaño medio, lo que lo hace desplegable en hardware modesto.

Su relevancia actual radica en que ofrece un punto de partida reproducible (licencia MIT, pesos en safetensors, código público) para pipelines de evaluación de daños post-desastre, con métricas reportadas tanto en el conjunto de test de entrenamiento (QSTD) como en un escenario de generalización zero-shot sobre otro dataset (TMTD).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2, variante B (swin_v2_b) |
| Parámetros totales | 87.021.102 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo parte de un Swin Transformer V2 de tamaño B, una arquitectura de visión jerárquica con atención por ventanas desplazadas que procesa la imagen en resoluciones progresivamente menores. La cabeza de clasificación se ha reentrenado para producir seis clases de daño (DS0 a DS5) siguiendo la taxonomía IN-CORE. La entrada se redimensiona a 224x224 y se normaliza con media y desviación típica de ImageNet.

El ajuste fino se realizó sobre el dataset Quad-State Tornado Damage (QSTD), con los siguientes hiperparámetros: batch de 64, optimizador SGD con learning rate 0,001, sin weight decay, sin scheduler, pérdida de entropía cruzada, sin dropout, aumentación básica de datos, 100 épocas con paciencia de 10 y semilla 42 (ejecución `swin_v2_b_20250609_031841`). No se documenta en la model card el número de tokens ni la composición detallada del dataset, que según el autor está pendiente de publicación. Tampoco se indica si hubo RLHF, DPO u otras etapas de alineación, algo esperable en un clasificador de visión.

## Capacidades

- Clasificación de imágenes de vista a nivel de calle en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación de daño post-tornado en edificios, orientada a respuesta ante desastres y evaluación de daños.
- Generalización zero-shot a otros datasets de daño por tornado (reportada sobre TMTD).
- Integración con el código ASTRA para inferencia por línea de comandos o desde Python mediante `load_model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni generación de texto.
- No dispone de capacidades multimodales más allá de la clasificación de imagen; no procesa audio ni vídeo de forma nativa.

## Casos de uso

- Triaje rápido de daños tras un tornado: dado un lote de fotografías de calle, el modelo asigna un estado DS0-DS5 a cada edificio, permitiendo priorizar inspecciones en las zonas con mayor proporción de DS3-DS5.
- Asistencia a la inspección de campo: el clasificador puede preetiquetar imágenes capturadas por equipos de evaluación, reduciendo el tiempo de revisión manual y homogeneizando criterios entre inspectores.
- Integración en plataformas de gestión de emergencias: el modelo puede exponerse como servicio de inferencia que recibe imágenes georreferenciadas y devuelve la clase de daño para su volcado en sistemas GIS o de mando de incidentes.
- Análisis retrospectivo de eventos: procesar archivos fotográficos históricos de tornados para reconstruir la distribución espacial de daños y validar modelos de fragilidad estructural.
- Validación de modelos de simulación de daño: comparar las predicciones del clasificador sobre imágenes reales con las salidas de simulaciones de ingeniería estructural para calibrar curvas de fragilidad.
- Investigación en visión por computador aplicada a desastres: servir como baseline reproducible (MIT, pesos públicos, hiperparámetros documentados) para comparar nuevas arquitecturas o estrategias de aumentación en la tarea de evaluación de daños.
- Filtrado previo en pipelines de seguros o evaluación de siniestros: descartar automáticamente imágenes sin daño (DS0) o con daño leve (DS1) antes de la revisión por peritos.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 78,10 | 66,13 | 76,57 | 91,70 |
| TMTD (zero-shot) | 48,98 | 34,31 | 45,79 | 77,68 |

La caída de rendimiento en TMTD (zero-shot) refleja la dificultad de generalizar a un dataset no visto; la precisión ordinal Top-1 del 77,68 indica que, aun fallando en la clase exacta, la predicción suele ser adyacente en la escala de daño. No se han publicado en la información disponible comparaciones con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,35 GB solo para pesos, más activaciones; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en FP16: aproximadamente 0,18 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos la GPU no será el cuello de botella.
- Cabe en GPU consumer: sí, en todas las GPU modernas (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: PyTorch nativo (recomendado por el autor vía el repositorio ASTRA), exportación a TorchScript/ONNX no documentada, y despliegue como servicio REST envolviendo el modelo con FastAPI o similar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparaciones con otros modelos de clasificación de daño post-desastre. Como referencias genéricas de la misma familia, podrían considerarse otros clasificadores de imagen de tamaño similar (por ejemplo, variantes de Swin V2, ConvNeXt o ViT de rango 80-100 M de parámetros), pero no se aportan métricas comparables en la misma tarea.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ASTRA Swin-V2-B | 87,0 M | 224x224 px | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento cae de forma notable en evaluación zero-shot sobre TMTD (accuracy 48,98 frente a 78,10 en QSTD), lo que indica una generalización limitada a dominios visuales distintos del de entrenamiento.
- El modelo se ha entrenado específicamente con imágenes de daño por tornado; su uso en otros tipos de desastre (inundaciones, terremotos, huracanes) no está validado.
- La taxonomía de seis clases es ordinal; errores entre clases adyacentes son menos graves que errores entre extremos, pero la métrica de accuracy no captura esa gradación (de ahí la métrica ordinal reportada).
- Los datasets QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducción exacta de los resultados y la auditoría del sesgo de los datos.
- No se documentan análisis de sesgos por tipo de vivienda, región geográfica, condiciones de iluminación o calidad de imagen; es previsible que el rendimiento varíe con la calidad fotográfica y la perspectiva de la toma.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza, especialmente en imágenes ambiguas o con oclusión parcial del edificio.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia de los datasets subyacentes cuando se publiquen, ya que podría imponer restricciones adicionales.
- No es un modelo de lenguaje: no genera explicaciones ni texto; cualquier justificación de la predicción requiere técnicas externas (Grad-CAM, etc.) no incluidas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-swin-v2-b
- Código ASTRA: https://github.com/crumeike/ASTRA
- Paper (DOI): https://doi.org/10.1016/j.eswa.2026.133915
