# Jotei02/phone-activity-recognition

## Resumen

`Jotei02/phone-activity-recognition` es un clasificador tabular de reconocimiento de actividad humana (HAR) entrenado con XGBoost sobre 159 características extraídas de ventanas de 2,56 segundos de datos de acelerómetro y giroscopio (128 muestras a 50 Hz, 6 ejes). El modelo distingue entre seis clases: `walk`, `stairsup`, `stairsdown`, `sit`, `stand` y `bike`, y se distribuye exportado a ONNX con un tamaño de 0,9 MB. Lo publica el usuario Jotei02 en Hugging Face bajo licencia MIT, junto con el código y el registro de decisiones en un repositorio de GitHub.

Su rasgo diferencial es la invariancia a la rotación del teléfono: las características se calculan de forma que no cambian cuando el dispositivo gira, lo que evita reentrenar o recalibrar el modelo según la orientación del terminal. El modelo está entrenado con datos del dataset público HHAR (58.215 ventanas procedentes de Nexus 4, Galaxy S3 y Galaxy S3 mini) y se evalúa con validación por personas no vistas, obteniendo un Macro-F1 de 0,80 en HHAR (0,82 al promediar las tres últimas predicciones) y 0,81 en UCI HAR como conjunto externo.

Es relevante para desarrolladores que necesiten un detector de actividad ligero, ejecutable en dispositivo con `onnxruntime` y sin GPU, con métricas honestas sobre generalización entre usuarios y modelos de teléfono. No es un modelo de lenguaje ni un transformer: es un modelo clásico de boosting exportado a ONNX para inferencia de series temporales tabularizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted trees) sobre 159 características tabulares extraídas de series temporales; exportado a ONNX |
| Parametros totales | no disponible (modelo de árboles; tamaño del artefacto ONNX: 0,9 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 128 muestras x 6 ejes a 50 Hz, equivalente a 2,56 s) |
| Tipos de cuantizacion | no disponible (artefacto ONNX de 0,9 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo numérico de sensores; no aplica idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Libreria | onnxruntime |
| Pipeline | tabular-classification |
| Tamano del repo | 0,0 GB (artefacto ONNX de 0,9 MB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost entrenado sobre 159 características derivadas de ventanas de 128 muestras y 6 canales: acelerómetro x, y, z en unidades de g (con gravedad incluida) y giroscopio x, y, z en rad/s, muestreados a 50 Hz. Las características están diseñadas para ser invariantes a la rotación del teléfono, de modo que la predicción no depende de la orientación del dispositivo. El artefacto final se exporta a ONNX (0,9 MB) y se ejecuta con `onnxruntime`.

El entrenamiento utiliza el dataset público HHAR (Stisen et al., SenSys 2015, CC BY 4.0), con 58.215 ventanas de Nexus 4, Galaxy S3 y Galaxy S3 mini. La evaluación se realiza mediante nueve pliegues que retienen cada uno tres personas y un modelo de teléfono, midiendo generalización a usuarios y dispositivos no vistos. El modelo publicado se entrenó posteriormente con las nueve personas, por lo que no dispone de una puntuación de test propia sobre HHAR. No se documenta el uso de RLHF, DPO ni técnicas de ajuste fino adicionales; tampoco se detalla la composición exacta del conjunto de entrenamiento más allá del dataset HHAR.

## Capacidades

- Clasificación de actividad humana en seis clases: `walk`, `stairsup`, `stairsdown`, `sit`, `stand`, `bike`.
- Predicción a partir de ventanas de 2,56 segundos de datos IMU (acelerómetro + giroscopio) a 50 Hz.
- Invariancia a la rotación del teléfono: las 159 características no cambian al girar el dispositivo.
- Compatibilidad con promediado temporal: promediar las tres últimas predicciones eleva el Macro-F1 de 0,80 a 0,82 en HHAR.
- Umbral de confianza (`uncertain_below = 0.69` en `model.json`) para descartar predicciones poco fiables.
- Inferencia en dispositivo mediante ONNX Runtime (Python con `numpy` y `onnxruntime`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador numérico.

## Casos de uso

- **Registro de actividad en aplicaciones de salud y bienestar**: el modelo se ejecuta en el propio teléfono con ONNX Runtime y clasifica ventanas de 2,56 s a 50 Hz, permitiendo contabilizar minutos de caminata, bicicleta o escaleras sin enviar datos en bruto a un servidor.
- **Detección de actividad en segundo plano para apps de fitness**: promediar las tres últimas predicciones (F1 de 0,94 en `walk` y `bike`) suaviza la salida y evita parpadeos en la interfaz.
- **Ahorro energético basado en contexto**: usar la etiqueta `sit`/`stand` para ajustar la frecuencia de muestreo de sensores o activar/desactivar servicios cuando el usuario está parado.
- **Estimación de esfuerzo en rutas urbanas**: combinar `stairsup`/`stairsdown` con el giroscopio para distinguir escaleras de caminata plana, útil en apps de senderismo o seguimiento de edificios.
- **Estudios de movilidad con datos abiertos**: el modelo se entrenó con HHAR (CC BY 4.0) y se evalúa en UCI HAR, por lo que sirve como línea base reproducible para investigación en HAR.
- **Prototipado rápido de pipelines de sensores**: al ser un ONNX de 0,9 MB con invariancia a rotación, se integra en prototipos Android o de escritorio sin necesidad de GPU ni de reentrenamiento por orientación.
- **Aviso de actividad en aplicaciones de seguridad laboral**: señalar cuándo un trabajador lleva tiempo de pie o en escaleras, siempre que se respete la advertencia de no usar el modelo para decisiones médicas o de seguridad críticas.

## Benchmarks y rendimiento

| Test | Macro-F1 |
|---|---|
| HHAR, personas nuevas y nuevo modelo de teléfono | 0,80 [0,76, 0,84] |
| HHAR, mismo escenario promediando las tres últimas respuestas | 0,82 [0,77, 0,86] |
| UCI HAR, conjunto externo no visto (5 actividades compartidas, 30 personas), respuestas individuales | 0,81 [0,77, 0,85] |

F1 por actividad en HHAR con respuestas promediadas: `walk` 0,94, `bike` 0,94, `stairsdown` 0,81, `stairsup` 0,77, `sit` 0,77, `stand` 0,75.

Los intervalos son del 95 % calculados sobre personas. Las puntuaciones de HHAR provienen de nueve pliegues que retienen tres personas y un modelo de teléfono cada uno; el modelo publicado se entrenó después con las nueve personas, por lo que no tiene puntuación de test propia en HHAR.

## Requisitos de hardware

- Inferencia en CPU: el artefacto ONNX pesa 0,9 MB y no requiere GPU; funciona con `onnxruntime` en cualquier CPU moderna.
- VRAM estimada: no aplica (modelo de árboles ejecutado en CPU; no se documenta uso de GPU).
- GPU recomendadas: no disponibles ni necesarias.
- Cabe en cualquier dispositivo, incluidos teléfonos de gama media y Raspberry Pi, al ser un modelo de 0,9 MB.
- Opciones de despliegue: `onnxruntime` en Python (según el README, `pip install numpy onnxruntime` y ejecutar `predict.py`); también es exportable a otros runtimes ONNX compatibles.
- Latencia y throughput: no disponibles en la documentación; el README sugiere predecir una vez por segundo para una visualización en vivo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Ventana / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jotei02/phone-activity-recognition | XGBoost sobre 159 características, ONNX | 128 x 6 a 50 Hz (2,56 s) | Macro-F1 0,80 HHAR / 0,81 UCI HAR | MIT | Hugging Face + GitHub |
| Modelos de referencia comparados en el repositorio del autor | no disponible en la información proporcionada (el autor menciona una comparación con otros siete modelos) | no disponible | no disponible | no disponible | GitHub del autor |
| DeepConvLSTM / CNN-LSTM para HAR (literatura) | Redes neuronales convolucionales/recurrentes | ventanas de sensores IMU | no disponible en la información proporcionada | varía | publicaciones académicas |
| Clasificadores clásicos sobre UCI HAR (SVM, Random Forest) | Modelos tabulares sobre características | ventanas de 128 muestras | no disponible en la información proporcionada | varía | repositorios académicos |

No se dispone de cifras detalladas de los siete modelos de comparación en la información proporcionada; el autor remite a su repositorio de GitHub para consultar el registro de decisiones y la comparación completa.

## Limitaciones y advertencias

- **Probado solo con el teléfono en la cintura**: la rotación del teléfono se simuló rotando grabaciones; bolsillos, mano y bolsos no están validados.
- **Siempre elige una de seis actividades**: correr, conducir o estar tumbado recibirán una etiqueta incorrecta.
- **Confusión entre clases**: `sit` y `stand` se confunden con facilidad, igual que `stairsup` y `stairsdown`.
- **No apto para relojes inteligentes** ni para decisiones médicas o de seguridad.
- **Sesgo de la muestra**: entrenado con nueve personas y teléfonos de 2012; la variabilidad de edad, salud y forma física no está representada.
- **Umbral de confianza**: por debajo de 0,69 la predicción es correcta aproximadamente la mitad de las veces; debe mostrarse al usuario o filtrarse.
- **Sin puntuación de test propia en HHAR**: el modelo publicado se reentrenó con todas las personas, por lo que las métricas provienen de los pliegues de validación.
- **Unidades de entrada**: el acelerómetro debe estar en g con gravedad incluida (Android lo entrega en m/s², hay que dividir por 9,80665) y el giroscopio en rad/s.
- **Licencia MIT**: permite uso comercial, pero el dataset HHAR es CC BY 4.0 y exige atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jotei02/phone-activity-recognition
- Repositorio de código y registro de decisiones: https://github.com/Jotei02/human-activity-recognition
- Dataset HHAR (UCI): https://archive.ics.uci.edu/dataset/344/heterogeneity+activity+recognition
- Artículo de referencia: Stisen et al., "Smart Devices are Different: Assessing and Mitigating Mobile Sensing Heterogeneities for Activity Recognition", SenSys 2015.
