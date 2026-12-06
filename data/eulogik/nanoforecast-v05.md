# eulogik/nanoforecast-v05

## Resumen

NanoForecast v0.5 es un modelo fundacional de predicción de series temporales de 6,5 millones de parámetros desarrollado por Eulogik. Su propósito es ofrecer *forecasting* zero-shot sobre series no vistas, sin necesidad de reentrenamiento, generando predicciones puntuales acompañadas de intervalos de incertidumbre por cuantiles (p10 a p90). Frente a alternativas de más de 200 millones de parámetros como TimesFM o Chronos, el modelo se orienta explícitamente a restricciones de despliegue: inferencia en CPU, exportación a ONNX y ejecución en dispositivos edge/ARM o en el navegador.

La arquitectura combina un transformer con convoluciones largas (LongConv) y un mecanismo DeltaNet con estado recurrente, lo que habilita un modo de inferencia en streaming en el que se introduce un valor cada vez sin recomputar la ventana completa. El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una librería propia (`nanoforecast`) publicada en PyPI. Su relevancia actual reside en la relación entre rendimiento y coste: el autor declara que iguala o supera a TimesFM en cuatro de los seis benchmarks estándar evaluados con 31 veces menos parámetros.

El contexto de evaluación declarado es de 512 pasos de entrada y horizonte de 48, con ventanas de test no solapadas. El modelo admite múltiples cabezas de salida en un único forward pass: pronóstico puntual, cuantiles y detección de anomalías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LongConv y DeltaNet (estado recurrente para streaming) |
| Parametros totales | 6.518.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 pasos (protocolo de evaluacion declarado) |
| Tipos de cuantizacion | INT8 (exportacion ONNX) y FP32; otras no disponibles |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; exportacion ONNX (9,2 MB INT8 / 27,9 MB FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer de 6,5 millones de parámetros que incorpora convoluciones largas (LongConv) para capturar dependencias de largo alcance y un componente DeltaNet con estado recurrente que permite la inferencia en streaming: en lugar de reprocesar la ventana de contexto en cada paso, el modelo actualiza un estado interno al recibir cada nuevo valor. Esta combinación es la que hace viable la ejecución en CPU y en dispositivos con recursos limitados.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (no procede en este dominio). Los conjuntos de referencia empleados en la evaluación son ETTh1, ETTh2, ETTm1, exchange_rate, electricity y traffic. El autor ofrece además un flujo de ajuste fino a partir de CSV y un cuaderno de entrenamiento en Colab, lo que sugiere que el pipeline de entrenamiento es reproducible y está documentado en el repositorio.

## Capacidades

- Predicción zero-shot de series temporales no vistas, sin ajuste fino previo.
- Pronóstico puntual y probabilístico mediante cuantiles p10, p25, p50, p75 y p90 con garantía de monotonía.
- Inferencia en streaming con estado recurrente DeltaNet, alimentando un valor por paso.
- Detección de anomalías como cabeza adicional en el mismo forward pass.
- Soporte multivariante según las etiquetas del modelo y los datasets de evaluación.
- Exportación a ONNX para despliegue en edge, IoT y navegador.
- Inferencia en CPU con latencia mediana declarada de 19,5 ms en Apple M4.
- Ajuste fino a partir de ficheros CSV.
- No dispone de generación de texto, código, visión ni tool calling: es un modelo puramente numérico.

## Casos de uso

- Monitorización de sensores IoT: el modelo puede ejecutarse en una Raspberry Pi o dispositivo ARM vía ONNX INT8 y generar pronósticos locales de las lecturas de cada sensor sin enviar datos a la nube, gracias a sus 9,2 MB en INT8 y su latencia de milisegundos.
- Predicción de demanda energética: con la ventana de 512 pasos y el horizonte de 48, encaja en la previsión horaria de consumo eléctrico a dos días vista, un caso directamente cubierto por el dataset electricity de su evaluación.
- Detección de anomalías en telemetría industrial: la cabeza de anomalías integrada permite marcar desviaciones respecto al pronóstico en el mismo forward pass, útil en pipelines de mantenimiento predictivo.
- Previsión financiera de alta frecuencia: el modo streaming permite actualizar el pronóstico con cada nuevo tick sin recomputar la ventana, adecuado para tipos de cambio y series de mercado como exchange_rate.
- Gestión de tráfico y aforos: la predicción de series de tráfico con intervalos de cuantiles permite dimensionar capacidades y detectar congestiones con margen de incertidumbre explícito.
- Ajuste fino por cliente en entornos con datos propios: el flujo de entrenamiento desde CSV permite adaptar el modelo a series específicas de un cliente en minutos, manteniendo la licencia Apache 2.0 para uso comercial.
- Pronóstico en el navegador: la exportación ONNX posibilita ejecutar el modelo en cliente sin backend, útil para paneles interactivos que proyectan series introducidas por el usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), protocolo de contexto 512, horizonte 48, ventanas de test no solapadas y MASE escalado por el naive estacional con MAE in-sample.

| Dataset | NanoForecast v0.5 (6,5M) | TimesFM (200M) | PatchTST (15M+) |
|---|---:|---:|---:|
| ETTh1 (MASE) | 0,676 | 0,705 | 0,781 |
| ETTh2 (MASE) | 1,110 | 1,360 | 1,467 |
| ETTm1 (MASE) | 0,287 | 0,545 | 0,488 |
| exchange_rate (MASE) | 4,317 | 4,383 | 3,861 |
| electricity (MASE) | 2,029 | 0,923 | 1,347 |
| traffic (MASE) | 1,805 | 0,765 | 1,379 |
| Overall MASE | 1,704 | 1,447 | 1,554 |

Resultados sMAPE (%) declarados en el model-index:

| Dataset | sMAPE (%) |
|---|---:|
| ETTh1 | 16,63 |
| ETTh2 | 10,41 |
| ETTm1 | 7,56 |
| exchange_rate | 3,28 |
| electricity | 23,08 |
| traffic | 57,60 |
| Overall | 19,76 |

Según el autor, el modelo supera a TimesFM en cuatro de los seis benchmarks (ETTh1, ETTh2, ETTm1 y exchange_rate) con 31 veces menos parámetros, mientras que TimesFM gana en electricity y traffic. En el agregado, TimesFM obtiene mejor MASE global (1,447 frente a 1,704).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. En FP32 ocupa unos 27,9 MB en ONNX y 9,2 MB en INT8.
- GPU recomendadas: no necesarias. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja frente a la CPU en este tamaño.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Despliegue: librería `nanoforecast` (PyPI), exportación ONNX para edge/ARM y navegador, y modo streaming con estado recurrente. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este dominio.
- Latencia: 19,5 ms de mediana en Apple M4 según el autor. El throughput no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall MASE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NanoForecast v0.5 | 6,5M | 512 | 1,704 | Apache 2.0 | Hugging Face, PyPI, ONNX |
| TimesFM | 200M | no disponible | 1,447 | no disponible en la informacion | Hugging Face |
| PatchTST | 15M+ | no disponible | 1,554 | no disponible en la informacion | Hugging Face |

NanoForecast destaca por su tamaño reducido y su licencia permisiva, con un coste en MASE agregado algo superior al de TimesFM pero con ventajas en cuatro conjuntos concretos. PatchTST queda por debajo en el agregado y no ofrece las capacidades de streaming ni de cuantiles descritas para NanoForecast.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- El rendimiento es claramente inferior a TimesFM en electricity (2,029 frente a 0,923) y traffic (1,805 frente a 0,765), por lo que no es adecuado como opción única en esos dominios.
- El contexto de 512 pasos puede resultar insuficiente para series con estacionalidades muy largas o dependencias de mayor alcance.
- El sMAPE en traffic (57,60 %) indica un error relativo elevado en esa familia de datos.
- No se detallan sesgos ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos de generalización.
- No se especifican los tipos de cuantización soportados más allá de INT8 y FP32.
- Al ser un modelo numérico, no cubre tareas de texto, visión ni agentes; su uso fuera del dominio de series temporales no está soportado.
- La licencia Apache 2.0 permite uso comercial sin restricciones declaradas, pero conviene revisar el repositorio para confirmar términos de los datasets de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eulogik/nanoforecast-v05
- Repositorio GitHub: https://github.com/eulogik/NanoForecast
- Paquete PyPI: https://pypi.org/project/nanoforecast/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/eulogik/nanoforecast
- Cuaderno de entrenamiento en Colab: https://colab.research.google.com/github/eulogik/NanoForecast/blob/v0.5/deploy/colab_training_v05.ipynb
- Licencia: https://github.com/eulogik/NanoForecast/blob/main/LICENSE
- Sitio del autor: https://eulogik.com
- Paper referenciado (arXiv:2609.31669): https://arxiv.org/abs/2609.31669
