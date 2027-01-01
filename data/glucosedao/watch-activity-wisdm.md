# GlucoseDao/watch-activity-wisdm

## Resumen

Watch activity and eating es un clasificador de actividad humana basado en sensores inerciales de reloj inteligente, desarrollado por GlucoseDAO dentro de su iniciativa open source GlucoSuite y entrenado desde cero con el código de glucosuite-ml. El modelo recibe una ventana de 10 segundos (200 muestras a 20 Hz) de acelerómetro y giroscopio de un reloj Wear OS y devuelve una distribución de probabilidad sobre seis clases: eating, drinking, sitting, standing, walking y other. Su propósito es alimentar recordatorios contextuales en la aplicación GlucoWatch, por ejemplo sugerir registrar una comida tras varios minutos de actividad compatible con comer.

Se trata de un modelo extremadamente pequeño: 130 KB en formato ONNX, pensado para inferencia en el propio dispositivo (teléfono Android o reloj Wear OS) con onnxruntime-android. Está entrenado sobre el conjunto de datos WISDM-2019 (51 personas, 17.032 ventanas etiquetadas) y se publica bajo licencia CC-BY-4.0. Es relevante ahora porque ejemplifica el patrón de modelos de detección de eventos de salud de bajo coste y ejecutables localmente, aunque el propio autor advierte de que su rendimiento fuera de datos guionizados es todavía insuficiente para uso en vida real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal densa de muy pequeño tamano, exportada a ONNX; detalles de capas no especificados) |
| Parametros totales | No disponible (peso del artefacto ONNX: 130 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de entrada de 200 muestras (10 s a 20 Hz) x 6 canales |
| Tipos de cuantizacion | No disponible (el artefacto publicado es float32 ONNX) |
| Idiomas soportados | No disponible (modelo no linguistico; etiquetas en ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`activity.onnx`) complementado con `classes.json` y `anymodel.json` |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequeña que opera sobre tensores `window` de forma `[N, 200, 6]`, donde cada muestra contiene `ax, ay, az` (acelerómetro en m/s² con gravedad incluida, equivalente a `TYPE_ACCELEROMETER` de Android) y `gx, gy, gz` (giroscopio en rad/s, `TYPE_GYROSCOPE`). El escalado de las señales se realiza internamente en el modelo, de modo que la entrada debe ser el valor crudo del sensor. La salida es `probs` de forma `[N, 6]`, con las clases ordenadas según `classes.json`: eating, drinking, sitting, standing, walking, other. La arquitectura concreta de capas no se detalla en la model card, por lo que no se puede confirmar si se trata de una CNN 1D, un MLP con aplanado de la ventana u otra variante.

El entrenamiento se hizo desde cero en glucosuite-ml con datos de WISDM-2019 (51 sujetos, 17.032 ventanas de 10 s procedentes de bloques guionizados de 3 minutos: comer sopa, escribir, caminar, etc.). La evaluación publicada sigue un esquema de validación cruzada agrupada por persona en 5 grupos, con un modelo entrenado sobre cuatro grupos y evaluado sobre el quinto, midiendo AUROC con intervalo del 95 %. No se documenta uso de RLHF, DPO ni augmentation específica, ni el número exacto de épocas o tamaño del conjunto de entrenamiento más allá del recuento de ventanas.

## Capacidades

- Clasificación de actividad humana en 6 clases (eating, drinking, sitting, standing, walking, other) a partir de una ventana de 10 s de acelerómetro y giroscopio.
- Inferencia en dispositivo: el artefacto ONNX de 130 KB se ejecuta con onnxruntime en Python y con onnxruntime-android en teléfonos y relojes Wear OS.
- Procesamiento por lotes de N ventanas simultáneas, lo que permite clasificar flujos continuos de sensores.
- Integración prevista con el cargador AnyModel de la app GlucoWatch mediante el archivo `anymodel.json` (tipo de entrada `window`).
- No soporta tool calling, agentes, generación de texto, visión ni audio; no es un modelo lingüístico y no tiene capacidades multilingües asociadas.
- Detección orientativa de posible ingesta (eating/drinking) como señal auxiliar, no determinística.

## Casos de uso

- Recordatorio de registro de comidas en GlucoWatch: el modelo clasifica cada ventana de 10 s y, si detecta varias consecutivas etiquetadas como eating, la app puede preguntar al usuario si quiere registrar una ingesta. Es adecuado porque la inferencia es local y de coste despreciable en el reloj.
- Prototipado de pipelines de sensores Wear OS: sirve como referencia para construir la adquisición de `TYPE_ACCELEROMETER` y `TYPE_GYROSCOPE` a 20 Hz, el troceado en ventanas y el envío a onnxruntime-android.
- Clasificación offline de sesiones guionizadas: válido para analizar grabaciones controladas (laboratorio, estudios piloto) donde las actividades se realizan en bloques cortos, el dominio donde el modelo alcanza AUROC entre 0,91 y 0,96 por clase.
- Filtro de actividad básica en apps de bienestar: distinguir walking de estados estacionarios (sitting/standing) para ajustar notificaciones o el registro de pasos complementario al sensor de actividad del sistema.
- Investigación sobre generalización entre dispositivos: el propio modelo y sus métricas sirven de base para estudiar el problema de diferencias de ejes y muestreo entre relojes (WISDM frente a Pebble en ExtraSensory).
- Módulo de ejemplo en glucosuite-ml: el repositorio de entrenamiento permite reproducir el flujo completo de datos, entrenamiento y exportación ONNX para crear variantes con otros sensores o ventanas.

## Benchmarks y rendimiento

Evaluación agrupada por persona sobre WISDM-2019 (51 personas, 17.032 ventanas, 5 particiones, intervalo del 95 %):

| Clase | AUROC | Intervalo 95 % |
|---|---|---|
| eating | 0,948 | [0,926; 0,965] |
| drinking | 0,956 | [0,937; 0,971] |
| sitting | 0,912 | [0,862; 0,953] |
| standing | 0,945 | [0,909; 0,974] |
| walking | 0,962 | [0,935; 0,982] |
| other | 0,948 | [0,915; 0,973] |

Precisión balanceada (clase más probable correcta promediada sobre las seis clases): 75 %. El error más frecuente es confundir eating con drinking, sitting o standing.

Evaluación externa sobre ExtraSensory (55 personas, reloj Pebble, etiquetas propias de los usuarios, 137.296 minutos de días ordinarios, versión solo acelerómetro del modelo):

| Clase | AUROC | Intervalo 95 % |
|---|---|---|
| eating | 0,52 | [0,49; 0,55] |
| sitting | 0,56 | no disponible |
| standing | 0,51 | no disponible |
| walking | 0,71 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: inferior a 1 MB para el artefacto ONNX de 130 KB; la memoria real dominada por el búfer de entrada (200 x 6 float32 por ventana, aproximadamente 4,8 KB por ventana).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU de teléfono o reloj. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja frente a CPU.
- Cabe en hardware consumer y en dispositivos vestibles: sí, en cualquier teléfono Android con Wear OS companion y en relojes Wear OS con onnxruntime-android.
- Opciones de despliegue: onnxruntime (Python) y onnxruntime-android (Kotlin); integración prevista mediante el cargador AnyModel de GlucoWatch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la ventana de 200 muestras se espera una inferencia de milisegundos en CPU móvil, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Watch activity and eating (GlucoseDao) | No disponible (130 KB ONNX) | 200 x 6 (acelerómetro + giroscopio, 10 s a 20 Hz) | eating, drinking, sitting, standing, walking, other | CC-BY-4.0 | Hugging Face, integración pendiente en GlucoWatch |
| Alternativas de reconocimiento de actividad con WISDM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos concretos alternativos de reconocimiento de actividad con Wear OS.

## Limitaciones y advertencias

- El propio autor indica que el modelo no funciona aún en vida diaria: sobre ExtraSensory encuentra eating a nivel de azar (AUROC 0,52), sitting y standing apenas (0,56 y 0,51) y walking solo de forma moderada (0,71).
- WISDM se grabó en bloques guionizados de 3 minutos; en un día real las personas permanecen sentadas horas, por lo que una única ventana etiquetada como eating suele ser errónea.
- Entrenado con la mano dominante; la aceptación de cualquiera de las dos muñecas está implementada pero no ha sido validada.
- No está comprobado en la app GlucoWatch: la aplicación aún no cuenta con entrada para ventanas de sensores de movimiento del reloj o del teléfono.
- Las diferencias de nomenclatura de ejes entre relojes (WISDM frente a Pebble) pueden explicar parte de la caída de rendimiento y están en estudio.
- Riesgo de falsos positivos en eating/drinking, con confusión frecuente entre estas clases y los estados estacionarios; no debe usarse para inferir la ingesta real de una persona.
- Es código de investigación, no un dispositivo médico; no debe emplearse en decisiones clínicas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, sin garantía alguna.
- No se documentan sesgos demográficos del conjunto de entrenamiento (51 sujetos de WISDM) ni evaluación por edad, sexo o complexión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/watch-activity-wisdm
- Repositorio de entrenamiento (glucosuite-ml): https://github.com/GlucoseDAO/glucosuite-ml
- Aplicación GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de la app de teléfono: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guía de instalación: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Colección GlucoSuite en Hugging Face: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
