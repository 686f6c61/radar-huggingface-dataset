# HanzuRana/wattwise-cnn-lstm-household-energy

## Resumen

Wattwise CNN-LSTM es un modelo de series temporales en PyTorch desarrollado por el usuario HanzuRana para el pronostico de consumo electrico residencial a 24 horas vista, a partir de una ventana multivariante de 48 horas con las 7 variables del dataset UCI Individual Household Electric Power Consumption. Implementa la arquitectura hibrida CNN-LSTM propuesta por Kim y Cho (2019), combinando capas convolucionales 1D para extraer patrones locales entre sensores con una LSTM para modelar la dinamica temporal.

El modelo es extremadamente ligero: 21.912 parametros y 90,2 KB serializados, con una latencia mediana de 0,388 ms por muestra en CPU. Esto lo hace adecuado para despliegues en dispositivos con recursos limitados o para experimentacion academica sobre forecasting energetico. Su relevancia radica en servir como linea base reproducible y de bajo coste para tareas de prediccion de carga electrica, aunque su rendimiento predictivo es modesto (R² de 0,2631 en el split de test cronologico).

No es un modelo de lenguaje: no procesa texto ni tiene capacidades generativas. Es un regresor de series temporales especializado, con licencia MIT y publicado bajo el ecosistema de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-LSTM hibrida (2 capas Conv1D + MaxPool1d + LSTM + MLP de 2 capas) |
| Parametros totales | 21.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 48 horas, horizonte de salida de 24 horas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (pesos serializados, 90,2 KB) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de Kim y Cho (2019): dos capas convolucionales 1D con 32 filtros y kernel de tamano 3, seguidas de MaxPool1d, extraen motivos locales multivariantes entre los 7 sensores del dataset. La salida se pasa a una LSTM de 48 unidades que modela la dinamica temporal de la secuencia, y finalmente un MLP de 2 capas proyecta a las 24 horas futuras de `Global_active_power`.

La entrada es un tensor `[batch_size, 48, 7]` estandarizado con `scaler.json` sobre las variables `Global_active_power`, `Global_reactive_power`, `Voltage`, `Global_intensity`, `Sub_metering_1`, `Sub_metering_2` y `Sub_metering_3`. La salida es `[batch_size, 24]` estandarizada, que debe invertirse usando la media y escala del canal 0. El entrenamiento se realizo sobre el dataset UCI Individual Household Electric Power Consumption. No se especifican en la model card el numero de tokens, epocas, funcion de perdida, optimizador ni si hubo tecnicas de regularizacion o ajuste fino. La evaluacion se hizo sobre un split cronologico de test con 5.153 ventanas.

## Capacidades

- Pronostico de consumo electrico residencial a 24 horas vista (`Global_active_power` en kW).
- Procesamiento de series temporales multivariantes con 7 canales de entrada.
- Inferencia en CPU con latencia mediana de 0,388 ms por muestra.
- Modelo de tamano reducido (90,2 KB) apto para entornos con memoria limitada.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo linguistico).
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Prediccion de carga en hogares inteligentes: el modelo recibe las ultimas 48 horas de mediciones electricas y devuelve el pronostico horario de las proximas 24 horas, util para programar el encendido de electrodomesticos o la carga de vehiculos electricos en franjas de bajo precio.
- Gestion de baterias residenciales: con el pronostico a 24 horas, un sistema de gestion energetica puede decidir cuando cargar o descargar una bateria domestica para maximizar el autoconsumo solar.
- Linea base en investigacion de forecasting: por su bajo coste computacional y su arquitectura de referencia publicada, sirve como punto de comparacion reproducible frente a modelos mas complejos (Transformers, N-BEATS, TFT) en experimentos academicos.
- Prototipado rapido en entornos embebidos: los 90,2 KB de pesos y los 0,388 ms por muestra en CPU permiten integrar el modelo en Raspberry Pi o microcontroladores con capacidad de ejecutar PyTorch Lite para demostraciones de bajo coste.
- Deteccion de anomalias en consumo: comparando la prediccion del modelo con el consumo real observado, un sistema puede marcar desviaciones significativas como posibles fugas o fallos en electrodomesticos.
- Simulacion de escenarios de demanda agregada: desplegando multiples instancias del modelo sobre distintos hogares, se pueden agregar pronosticos para estimar la demanda de un barrio o comunidad de vecinos en proyectos piloto de redes electricas inteligentes.
- Educacion y formacion tecnica: por su simplicidad arquitectonica y su referencia academica clara, es adecuado para ensenar tecnicas de CNN-LSTM aplicadas a series temporales en cursos de machine learning.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split cronologico de test (5.153 ventanas):

| Metrica | Valor |
|---|---|
| RMSE (kW) | 0,5986 |
| MAE (kW) | 0,4269 |
| MAPE (%) | 57,57% |
| MSE normalizado | 0,4173 |
| MAE normalizado | 0,4607 |
| R² | 0,2631 |
| Parametros | 21.912 |
| Tamano serializado | 90,2 KB |
| Latencia mediana en CPU | 0,388 ms / muestra |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB (los pesos ocupan 90,2 KB; el modelo cabe en cualquier GPU o CPU moderna).
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia mediana de 0,388 ms por muestra. Cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) ejecuta la inferencia sin cuello de botella.
- Cabe en cualquier GPU consumer y en CPU de gama baja, incluidos dispositivos embebidos tipo Raspberry Pi.
- Opciones de despliegue: PyTorch nativo (torch.load o torch.jit), TorchScript, ONNX Runtime tras exportacion, o PyTorch Lite para entornos moviles y embebidos. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 0,388 ms por muestra en CPU (mediana). El throughput depende del batch y del hardware; no se proporcionan cifras adicionales.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos en la informacion proporcionada. Como referencias conceptuales de la misma categoria (forecasting de consumo electrico residencial con arquitecturas hibridas o recurrentes), podrian considerarse variantes como LSTM pura, GRU o modelos Transformer de series temporales, pero no se han encontrado datos de rendimiento comparables en la informacion disponible.

| Modelo | Parametros | Contexto | R² | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wattwise CNN-LSTM (este modelo) | 21.912 | 48 h entrada / 24 h salida | 0,2631 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento predictivo modesto: R² de 0,2631 indica que el modelo explica solo aproximadamente el 26% de la varianza del consumo en el split de test; el MAPE del 57,57% es alto y sugiere errores relativos grandes, especialmente en horas de bajo consumo.
- Entrenado sobre un unico dataset (UCI Individual Household Electric Power Consumption, un solo hogar); la generalizacion a otros hogares, paises o patrones de consumo no esta validada.
- No es un modelo de lenguaje ni un asistente conversacional; no debe usarse para tareas de NLP, generacion de texto o razonamiento.
- La estandarizacion depende de `scaler.json`; usar el modelo sin aplicar correctamente la media y escala del canal 0 produce predicciones incorrectas.
- No se documentan sesgos especificos, pero al provenir de un unico hogar con un periodo concreto, el modelo puede reflejar patrones estacionales o de estilo de vida no representativos.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables en regimenes de consumo atipicos no vistos en entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero la ausencia de validacion en produccion y el bajo R² desaconsejan su uso directo en sistemas criticos sin reentrenamiento o calibracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzuRana/wattwise-cnn-lstm-household-energy
- Paper de referencia: Kim, T.-Y., & Cho, S.-B. (2019). Predicting residential energy consumption using CNN-LSTM neural networks. Energy, 182, 72-81.
- Dataset UCI Individual Household Electric Power Consumption: https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption
