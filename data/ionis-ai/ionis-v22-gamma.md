# ionis-ai/ionis-v22-gamma

## Resumen

IONIS V22-gamma es una red neuronal de regresión tabular, pequeña y con restricciones físicas, desarrollada por Greg Beam (KI7MT) dentro del proyecto ionis-ai. Su tarea es predecir la relación señal-ruido (SNR) esperada de un trayecto de radio HF a partir de los grid squares de las dos estaciones, la banda, la hora y las condiciones solares y geomagnéticas. El modelo resuelve un problema clásico de la radioafición y de la planificación de enlaces: estimar qué banda y qué franja horaria ofrecerán propagación viable sin depender de un motor de ray tracing completo.

La relevancia del modelo está en su tamaño y en su trazabilidad: 205.621 parámetros, 825 KB, inferencia en CPU, y un conjunto de datos de propagación publicado junto al modelo para que cualquier afirmación sea verificable. Emplea una arquitectura propia denominada IonisGate, con un tronco de 256 unidades y compuertas aprendidas, más un componente auxiliar ("sidecar") dedicado a los términos solares y geomagnéticos, y una capa determinista de anulación física aplicada después de la red.

El modelo se distribuye con licencia CC BY 4.0 para los pesos y GPL-3.0-or-later para el código de inferencia y entrenamiento, y se publica junto al paquete `ionis-validate` en PyPI, que incluye los mismos pesos exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IonisGate: red neuronal feedforward con tronco de 256 unidades, compuertas aprendidas y sidecar de 8 unidades ocultas para términos solares/geomagnéticos; capa de anulación física determinista posterior |
| Parametros totales | 205.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 17 características, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en su forma original; 825 KB) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Pesos: CC BY 4.0; código de inferencia y entrenamiento: GPL-3.0-or-later |
| Formato de pesos | no disponible en la información proporcionada (el paquete `ionis-validate` incluye los pesos con SHA-256) |

## Arquitectura y entrenamiento

IonisGate es una red neuronal de regresión tabular con un tronco de 256 unidades cuya salida alimenta compuertas aprendidas. Los términos de clima espacial se enrutan por un componente separado de 8 unidades ocultas (el "sidecar"), de modo que la red debe pasar la información solar y geomagnética por un módulo que la codifica explícitamente en lugar de absorberla en el tronco. El entrenamiento usa pérdida de Huber con δ = 1.0, un término de varianza de compuertas y un clamp de pesos a [0.5, 2.0] tras cada paso. Sobre la red se aplica una capa determinista de anulación física escrita en numpy (`physics_override.py`), que codifica restricciones ionosféricas que el optimizador podría sacrificar: cierre de bandas altas de noche (15 m y superiores, ≥ 21 MHz, cuando ambos extremos superan el crepúsculo civil o el transmisor supera el crepúsculo astronómico) y absorción de la capa D en bandas bajas de día (80 m y 160 m, ≤ 4 MHz, con trayectos de más de 1.500 km si cualquiera de los extremos está a la luz; 40 m y 60 m, 4–7,5 MHz, solo si ambos lo están).

El modelo se entrenó sobre 38.760.089 muestras durante 100 épocas, con datos del 2008-03-11 al 2026-02-21, todos trazables a las firmas publicadas `ionis-ai/ionis-signatures` v1.0. La composición es: 20.000.000 de filas de WSPR (muestreo aleatorio de 93.576.105 filas válidas), 13.022.950 de DXpedition (260.459 filas replicadas × 50) y 5.737.139 de concurso. Las fuentes `rbn` y `pskr` no se usaron. La entrada son 17 características derivadas de grids, banda, hora y condiciones: distancia, logaritmo de frecuencia, hora (seno/coseno), azimut (seno/coseno), diferencia de latitud, latitud del punto medio, estación (seno/coseno), latitud del vértice del trayecto, ángulo de depresión solar en cada extremo, frecuencia × oscuridad en cada extremo, flujo solar (SFI) y una penalización por tormenta Kp.

## Capacidades

- Predicción de SNR esperada de un trayecto HF, expresada en desviaciones estándar respecto a la media WSPR de la banda (0σ es un spot WSPR típico; −2σ equivale aproximadamente a −31 dB, por debajo del umbral de decodificación de WSPR de −28 dB).
- Regresión tabular sobre 17 características calculadas a partir de grid squares de 4 caracteres, banda, hora, mes, día del año, SFI y Kp.
- Modelado de propagación ionosférica con restricciones físicas explícitas (cierre nocturno de bandas altas, absorción D en bandas bajas de día).
- Integración de condiciones de clima espacial mediante el sidecar solar/geomagnético.
- Inferencia en CPU sin GPU, apta para entornos embebidos o scripts de planificación.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; es un regresor numérico especializado.

## Casos de uso

- Planificación de bandas para radioaficionados: dado el grid del operador, el grid del corresponsal, la hora y las condiciones solares, el modelo estima qué banda ofrece SNR viable y permite ordenar las opciones antes de llamar en el aire.
- Herramientas de logging y software de estación: integración vía `ionis-validate` para mostrar una predicción de propagación junto a cada spot o QSO, con inferencia en CPU y sin dependencias pesadas.
- Evaluación de DXpeditions: estimar de antemano las ventanas horarias y bandas con mayor probabilidad de SNR útil para un trayecto concreto, usando el SFI y el Kp previstos.
- Educación y divulgación: el modelo y sus firmas publicadas permiten reproducir el entrenamiento y estudiar cómo influyen SFI, Kp, hora y geometría del trayecto en la propagación, con código GPL-3.0-or-later.
- Validación de motores de propagación: usar las predicciones como referencia ligera para comparar con ray tracing u otros modelos en trayectos de 500 km o más.
- Investigación en clima espacial aplicada: el sidecar solar/geomagnético y las comprobaciones de cordura (beneficio por SFI de +0,48σ, coste por tormenta de 2,81σ) permiten analizar la sensibilidad del modelo a Kp y SFI en estudios de impacto operativo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Trayectos operativos KI7MT (17 puertas pass/fail) | 17/17 con la capa de anulación; 16/17 sin ella |
| TST-900 banda × hora | 9/11 (falla aperturas de oscuridad mutua en 160 m y 80 m) |
| RMSE de validación | 0,835σ |
| Correlación de Pearson en validación | +0,459 |
| Beneficio por SFI / coste por tormenta (sidecar) | +0,48σ / 2,81σ |

Resultados producidos por `ionis-validate test` (4.0.4) en CPU el 2026-12-05. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo (825 KB, 205.621 parámetros) se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: paquete `ionis-validate` 4.0.4 en PyPI (incluye los pesos con SHA-256), o uso directo de los pesos con el código de inferencia GPL-3.0-or-later.
- Latencia y throughput: no disponibles en la información proporcionada; al ser una red de 205.621 parámetros, la inferencia por muestra es de orden de microsegundos o milisegundos en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (regresión tabular de propagación HF). Alternativas clásicas como VOACAP o Proplab no se detallan en la documentación del modelo y no se dispone de datos para una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Predice el comportamiento típico de una hora y un mes bajo unas condiciones solares dadas; no es un pronóstico en tiempo real de la ionosfera de un día concreto.
- No modela Esporádica-E ni eventos ionosféricos transitorios.
- Falla aperturas de oscuridad mutua en 160 m y 80 m según la suite TST-900 (9/11).
- Entrenado con trayectos de 500 km o más; la onda de superficie y los rangos NVIS quedan fuera de sus datos.
- Los grid squares son de 4 caracteres; no se modelan el terreno local ni las antenas.
- La muestra WSPR se extrajo al azar sin semilla fija: el recuento y la fuente son reproducibles, pero no las 20 millones de filas exactas.
- Los pesos son CC BY 4.0, pero el código de inferencia y entrenamiento es GPL-3.0-or-later, lo que impone obligaciones de copyleft si se integra en productos derivados.
- Riesgo de extrapolación fuera del rango de condiciones solares y geomagnéticas cubierto por los datos de entrenamiento (2008-2026).
- No disponible información sobre sesgos específicos más allá de los derivados de la cobertura de datos WSPR, DXpedition y concursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ionis-ai/ionis-v22-gamma
- Dataset de firmas: https://huggingface.co/datasets/ionis-ai/ionis-signatures
- Paquete de inferencia en PyPI: https://pypi.org/project/ionis-validate/4.0.4/
- Código de inferencia: https://github.com/IONIS-AI/ionis-validate
- Código de entrenamiento: https://github.com/IONIS-AI/ionis-training
- Artículo "The Dialectical Engine": https://doi.org/10.5281/zenodo.20982639
- Artículo "From Nanometers to Neurons": https://doi.org/10.5281/zenodo.21002576
- Proyecto ionis-ai: https://ionis-ai.com
- Referencia Kp (GFZ Potsdam): https://doi.org/10.5880/Kp.0001
