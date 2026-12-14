# crumeike/astra-regnet-x-1.6gf

## Resumen

ASTRA RegNetX-1.6GF es un modelo de clasificación de imágenes especializado en la evaluación de daños estructurales tras el paso de un tornado, a partir de fotografías de vista a nivel de calle. Lo desarrolla un equipo académico encabezado por Robinson Umeike y publicado en la revista *Expert Systems with Applications* (2026) junto con el artículo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition". El modelo parte de la arquitectura RegNetX-1.6GF, preentrenada en ImageNet y afinada sobre el conjunto de datos Quad-State Tornado Damage (QSTD), y predice una de seis categorías de daño según la taxonomía IN-CORE, desde "sin daños" (DS0) hasta "escombros" (DS5).

El modelo resuelve un problema concreto de respuesta ante desastres: clasificar automáticamente el grado de afectación de edificios a partir de imágenes de calle, una tarea que tradicionalmente requiere inspección humana y que resulta costosa en tiempo tras un evento meteorológico extremo. Con 8,3 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo ligero, pensado para inferencia rápida y despliegue en hardware modesto, no para generación de texto ni tareas multimodales generales.

Su relevancia actual radica en su carácter abierto (licencia MIT) y en que ofrece métricas publicadas tanto en el conjunto de prueba de QSTD como en un escenario de generalización zero-shot sobre TMTD, lo que permite evaluar su robustez fuera del dominio de entrenamiento. Es, por tanto, una pieza útil para pipelines de evaluación de daños post-desastre, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetX-1.6GF (red convolucional, familia RegNet) |
| Parámetros totales | 8.326.118 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es RegNetX-1.6GF, una red neuronal convolucional de la familia RegNet diseñada por escalado de parámetros en el espacio de diseño de redes. El modelo se inicializa con pesos preentrenados en ImageNet y se afina para clasificación de daño en seis clases. La entrada son imágenes redimensionadas a 224x224 píxeles y normalizadas con la media y desviación estándar de ImageNet. La cabeza de clasificación produce seis logits correspondientes a los estados DS0 a DS5 de la taxonomía IN-CORE.

El entrenamiento se realizó sobre el conjunto QSTD con los siguientes hiperparámetros: optimizador Adam, learning rate 0,0001, weight decay 0, sin scheduler, función de pérdida de entropía cruzada, dropout 0, aumento de datos básico, batch size 64, 100 épocas con paciencia de 10 y semilla 42. La ejecución se identifica como `regnet_x_1_6gf_20251016_094323`. No se documenta el número de tokens (no aplica) ni la composición detallada del dataset, que según el autor está pendiente de publicación. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa, dado que es un modelo de clasificación y no generativo.

## Capacidades

- Clasificación de imágenes de vista a nivel de calle en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación de daños post-tornado en edificios a partir de fotografías.
- Inferencia sobre imágenes redimensionadas a 224x224 con normalización ImageNet.
- Generalización zero-shot a otros conjuntos de daños (evaluado sobre TMTD sin entrenamiento previo en ese dominio).
- Salida de índices de clase alineados con el orden de etiquetas DS0-DS5.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, generación de texto, código, matemáticas, visión general, audio ni modo thinking.
- No es un modelo multilingüe ni procesa lenguaje natural.

## Casos de uso

- Evaluación rápida de daños tras un tornado: el modelo clasifica imágenes de calle en seis niveles de afectación, lo que permite priorizar inspecciones humanas en las zonas con mayor proporción de clases DS3-DS5.
- Triaje de imágenes en plataformas de respuesta a desastres: integrado en un pipeline que recibe fotos de ciudadanos o drones, filtra y etiqueta automáticamente las imágenes antes de que un analista las revise.
- Estimación de pérdidas a escala de barrio: agregando las predicciones sobre un conjunto de imágenes georreferenciadas se obtiene una distribución de estados de daño útil para informes preliminares de impacto.
- Seguimiento de la recuperación: comparando clasificaciones en distintas fechas sobre las mismas ubicaciones se puede monitorizar la evolución del estado de los edificios.
- Investigación en visión por computador aplicada a desastres: sirve como baseline ligero (8,3 M de parámetros) para comparar arquitecturas en tareas de evaluación de daños.
- Despliegue en hardware de borde: por su tamaño reducido y su naturaleza convolucional, puede ejecutarse en dispositivos con recursos limitados en vehículos o estaciones de campo para clasificación en tiempo casi real.
- Validación cruzada de modelos más grandes: al ser un modelo pequeño y con métricas publicadas, se usa como referencia para detectar sobreajuste o sesgos en modelos de mayor capacidad.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 79,06 | 66,46 | 76,61 | 91,46 |
| TMTD (zero-shot) | 51,07 | 35,95 | 48,08 | 76,26 |

Los resultados de TMTD son zero-shot: el modelo no se entrenó con imágenes de ese conjunto. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para un modelo de 8,3 M de parámetros; en la práctica, unos pocos cientos de MB incluyendo buffers de activación para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100 o H100 no son necesarias por el tamaño del modelo, pero permiten procesar lotes muy grandes. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para inferencia por lotes moderados.
- Opciones de despliegue: PyTorch nativo (carga vía `hub.load_model` del repositorio ASTRA), exportación a TorchScript u ONNX no documentada pero factible; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables en la misma tarea (clasificación de daño post-tornado con taxonomía IN-CORE). Como referencia estructural, se puede comparar con otras variantes de la familia RegNet y con clasificadores ImageNet genéricos, pero sin métricas de la tarea específica:

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA RegNetX-1.6GF | 8,3 M | imagen 224x224 | Clasificación de daño (6 clases) | MIT | Hugging Face |
| RegNetX-1.6GF (ImageNet) | 8,3 M | imagen 224x224 | Clasificación ImageNet (1000 clases) | según pesos originales | Disponible en torchvision |
| Otros clasificadores de daño | no disponible | no disponible | Evaluación de daños | no disponible | no disponible |

No se conocen en la información disponible alternativas específicas con métricas comparables en QSTD o TMTD.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para daño por tornado; su aplicación a otros tipos de desastre (inundaciones, terremotos, huracanes) no está validada y probablemente degrade el rendimiento.
- El rendimiento zero-shot en TMTD cae notablemente (accuracy 51,07 frente a 79,06 en QSTD), lo que indica sensibilidad al dominio de las imágenes y limitada generalización.
- El Macro-F1 en QSTD es 66,46, bastante inferior al accuracy, lo que sugiere desequilibrio entre clases y peor rendimiento en las clases minoritarias.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; no se documentan calibración ni umbrales de confianza.
- Los conjuntos QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducibilidad y la evaluación independiente.
- No se documentan sesgos demográficos, geográficos ni de composición del dataset; al desconocerse la distribución de las imágenes, no se puede evaluar su representatividad.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción crítica (decisiones de seguros, asignación de recursos) requiere validación adicional.
- No procesa texto ni lenguaje, por lo que no puede integrarse en flujos conversacionales sin un componente externo.
- No se documentan tipos de cuantización ni formatos alternativos a safetensors, lo que limita el despliegue en algunos runtimes de borde sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-regnet-x-1.6gf
- Código ASTRA: https://github.com/crumeike/ASTRA
- Artículo (DOI): https://doi.org/10.1016/j.eswa.2026.133915
