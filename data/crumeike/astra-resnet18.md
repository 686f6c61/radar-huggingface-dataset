# crumeike/astra-resnet18

## Resumen

ASTRA ResNet-18 es un modelo de clasificación de imágenes basado en ResNet-18, preentrenado en ImageNet-1K y ajustado (fine-tuning) sobre el conjunto de datos Quad-State Tornado Damage (QSTD) para evaluar el grado de daño estructural en edificios a partir de imágenes de vista a pie de calle (street-view). Lo desarrolla un equipo académico encabezado por Robinson Umeike y publicado en la revista *Expert Systems with Applications* en 2026, en el marco del trabajo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition".

El modelo resuelve una tarea de clasificación de seis clases según la taxonomía IN-CORE de estados de daño: DS0 (sin daño), DS1 (leve), DS2 (moderado), DS3 (extenso), DS4 (completo) y DS5 (escombros). Con 11,19 millones de parámetros y una entrada fija de 224x224 píxeles, es un modelo ligero pensado para despliegue en entornos con recursos limitados dentro de flujos de respuesta a desastres.

Su relevancia radica en que aborda la evaluación automática de daños tras tornados, una tarea tradicionalmente manual y costosa, y lo hace con un backbone estándar y bien conocido que puede ejecutarse en hardware modesto. El repositorio tiene un tamaño de 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parametros totales | 11.189.190 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 convencional: una CNN residual con bloques BasicBlock, inicializada con pesos preentrenados en ImageNet-1K y posteriormente ajustada sobre el dataset QSTD. La entrada se redimensiona a 224x224 y se normaliza con la media y desviación estándar de ImageNet. La cabeza de clasificación se sustituye por una capa de seis salidas correspondientes a los estados de daño IN-CORE.

El entrenamiento se realizó con optimizador Adam, tasa de aprendizaje 0,0001, weight decay 0, batch size 64, función de pérdida de entropía cruzada, sin scheduler ni dropout, con augmentación básica de datos, durante un máximo de 100 épocas con paciencia de 10 y semilla 42 (ejecución `resnet18_20250602_025325`). No se documenta el número de tokens ni la composición detallada del dataset, y los conjuntos QSTD y TMTD están pendientes de publicación. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de vista a pie de calle en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación de daños post-tornado a partir de fotografías.
- Inferencia ligera apta para entornos con recursos limitados (11,19 M de parámetros).
- Generalización zero-shot a un segundo dataset (TMTD) no visto durante el entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Evaluación rápida de daños tras un tornado: el modelo clasifica imágenes de calle en uno de los seis estados de daño, permitiendo a los equipos de emergencia priorizar inspecciones en las zonas con mayor severidad (DS3-DS5) sin revisar manualmente cada fotografía.
- Triaje de imágenes en plataformas de crowdsourcing: integrado en un pipeline que recibe fotos enviadas por ciudadanos, filtra y etiqueta automáticamente las que muestran daño extenso o completo para revisión humana.
- Apoyo a la estimación de pérdidas económicas: la distribución de estados de daño por manzana o calle alimenta modelos actuariales y de asignación de recursos, ya que un backbone ligero permite procesar grandes volúmenes de imágenes en poco tiempo.
- Despliegue en dispositivos de borde: con 11,19 M de parámetros y entrada de 224x224, el modelo puede ejecutarse en GPUs de consumo o incluso en CPU, lo que facilita su uso en vehículos de inspección o unidades móviles con conectividad limitada.
- Investigación en evaluación de desastres: sirve como línea base reproducible (semilla 42, hiperparámetros documentados) para comparar nuevas arquitecturas en la tarea de clasificación de daño post-tornado.
- Monitorización post-evento a lo largo del tiempo: al procesar imágenes repetidas de las mismas ubicaciones, permite seguir la evolución de la reconstrucción clasificando cada captura en su estado de daño correspondiente.
- Análisis de transferencia entre regiones: los resultados zero-shot sobre TMTD permiten estudiar cómo generaliza el modelo a tornados de características distintas a los del conjunto de entrenamiento.

## Benchmarks y rendimiento

| Evaluacion | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 78,10 | 65,24 | 75,76 | 90,73 |
| TMTD (zero-shot) | 47,47 | 35,52 | 46,22 | 73,38 |

Los resultados sobre TMTD son zero-shot: el modelo no se entrenó con imágenes de ese conjunto. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para un modelo de 11,19 M de parámetros con entrada de 224x224; en FP16 o con cuantización dinámica se reduce aún más.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama de entrada como GTX 1650 pueden ejecutar el modelo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime o TensorRT tras exportación; también es viable servir con FastAPI o similar. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA ResNet-18 | 11,19 M | Imagen 224x224 | QSTD acc. 78,10; macro-F1 65,24 | MIT | Hugging Face |
| ResNet-18 ImageNet-1K (baseline) | 11,69 M | Imagen 224x224 | No evaluado en QSTD en la informacion disponible | BSD-3 / MIT segun implementacion | Amplia (torchvision) |
| Otros modelos de evaluacion de dano post-desastre | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones directas con otros modelos especializados en evaluación de daños post-tornado en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con imágenes del dataset QSTD; su rendimiento cae notablemente en zero-shot sobre TMTD (accuracy 47,47 frente a 78,10), lo que indica una generalización limitada a tornados o regiones con características distintas.
- El macro-F1 en QSTD es 65,24, sustancialmente inferior al accuracy, lo que sugiere un desequilibrio de clases y un rendimiento desigual entre los seis estados de daño; las clases minoritarias pueden clasificarse peor.
- Riesgo de error en la clasificación de daño: un falso negativo (clasificar como DS0 o DS1 una estructura gravemente dañada) podría tener consecuencias en la priorización de recursos; se recomienda revisión humana en decisiones críticas.
- El modelo solo procesa imágenes de vista a pie de calle; no está validado para imágenes aéreas, satelitales o de dron.
- Los datasets QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducción exacta de los resultados y la evaluación independiente.
- No se documentan sesgos demográficos o geográficos específicos, pero al entrenarse con datos de una región concreta (Quad-State) puede tener sesgos hacia tipos de construcción y arquitectura locales.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Para producción, conviene validar el modelo con imágenes del dominio objetivo antes de desplegarlo, dado el bajo rendimiento observado en transferencia zero-shot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-resnet18
- Repositorio de código ASTRA: https://github.com/crumeike/ASTRA
- Paper (DOI): https://doi.org/10.1016/j.eswa.2026.133915
