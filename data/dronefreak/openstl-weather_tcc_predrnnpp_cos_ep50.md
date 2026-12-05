# dronefreak/OpenSTL-weather_tcc_predrnnpp_cos_ep50

## Resumen

OpenSTL-weather_tcc_predrnnpp_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con el método PredRNN++ dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de nowcasting meteorológico: a partir de 12 fotogramas horarios de cobertura nubosa total (TCC) sobre una rejilla equirectangular de 32x64 celdas (resolución de 5,625°), predice los 12 fotogramas siguientes, es decir, un horizonte de 12 horas.

No es un modelo de lenguaje ni un transformer generativo: es una red recurrente convolucional espacio-temporal (familia PredRNN) especializada en forecasting de vídeo científico. Su relevancia es la de un artefacto de referencia reproducible y ligero (38,31 M de parámetros, 413 GFLOPs, 15 FPS) para evaluar técnicas de predicción espacio-temporal sobre WeatherBench, el estándar de facto para benchmarks de predicción meteorológica a medio plazo basados en reanálisis ERA5.

El repositorio es un espejo no oficial del peso original `.pth` publicado en el release `weather-5-625-weights` del proyecto OpenSTL, convertido a safetensors con verificación bit a bit y acompañado de un loader (`openstl_hub.py`) y del log de entrenamiento. La licencia es Apache-2.0, aunque los datos de entrenamiento (ERA5) tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente convolucional espacio-temporal, reimplementación de OpenSTL) |
| Parametros totales | 38.313.984 (38,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 h) y salida de 12 pasos (12 h) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precisión de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo numérico sobre rejilla, sin entrada de texto) |
| Licencia | Apache-2.0 (peso y código OpenSTL); datos ERA5/WeatherBench con licencia propia de Copernicus |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch `.pth` original, `config.json`, loader `openstl_hub.py` |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (T x C x H x W) |
| Resolución espacial | rejilla de 5,625° (32 x 64 celdas) |
| FLOPs | 413 G |
| Throughput | 15 FPS (según documentación de OpenSTL) |
| Entrenamiento | 50 épocas, schedule coseno |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal que apila celdas convolucionales con una memoria espacio-temporal compartida entre capas (la denominada *spatiotemporal LSTM*), diseñada para capturar dependencias de corto y largo plazo en secuencias de imágenes. OpenSTL la reimplementa de forma unificada dentro de su framework, de modo que este checkpoint sigue la configuración estándar del benchmark: entrada de 12 fotogramas, salida de 12 fotogramas, canal único (TCC) y rejilla de 32x64.

El entrenamiento se realizó durante 50 épocas con un schedule de learning rate coseno sobre WeatherBench (Rasp et al., JAMES 2020), que es reanálisis ERA5 remuestreado a 5,625°. No se documenta en la información disponible el número exacto de tokens/pasos, la composición detallada del dataset ni el uso de técnicas de regularización adicionales más allá de las propias de PredRNN++. Tampoco se indica que se haya aplicado RLHF/DPO, algo que no aplica a este tipo de modelo. La innovación técnica relevante es la memoria espacio-temporal jerárquica de PredRNN++, que mitiga el desvanecimiento de gradiente en horizontes largos frente a LSTMs convolucionales convencionales.

## Capacidades

- Predicción espacio-temporal determinista de cobertura nubosa total (TCC) a 12 horas vista, sobre rejilla de 5,625°.
- Forecasting de vídeo científico: genera 12 fotogramas futuros a partir de 12 observados, con valores normalizados en [0, 1].
- Modelado de dinámica atmosférica de corto plazo en una variable escalar por celda (canal único).
- Inferencia en CPU y GPU con el loader incluido (`openstl_hub.load_openstl`), carga estricta verificada con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la rejilla numérica.

## Casos de uso

- Nowcasting de nubosidad a 12 h: dado un cubo de 12 observaciones horarias de TCC, el modelo produce las 12 horas siguientes; útil como línea base en pipelines de predicción meteorológica de corto plazo.
- Benchmark reproducible de métodos espacio-temporales: sirve como referencia fija (MSE 0,05479, MAE 0,15435, RMSE 0,23407) para comparar nuevas arquitecturas sobre WeatherBench 5,625°.
- Docencia e investigación en predicción de vídeo: el tamaño reducido (38,31 M de parámetros) y el forward pass en CPU permiten experimentar sin infraestructura pesada.
- Preentrenamiento y fine-tuning sobre ERA5: el checkpoint puede inicializar modelos que predigan otras variables (temperatura, viento, geopotencial) tras adaptar el canal de entrada.
- Validación de pipelines de datos meteorológicos: comprobar el preprocesado (remuestreo a 5,625°, normalización a [0, 1], orden T x C x H x W) antes de escalar a modelos mayores.
- Integración en sistemas de visualización: el GIF de comparación ground truth vs predicción y la salida en tensor facilitan demos y monitorización de la evolución nubosa.
- Estudio de dinámicas de memoria recurrente: al ser PredRNN++, permite analizar el efecto de la memoria espacio-temporal en horizontes de 12 pasos frente a variantes como ConvLSTM o SwinLSTM.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 38,31 M | 413 G | 15 | 0,05479 | 0,15435 | 0,23407 |

No se han publicado en la información disponible resultados comparativos con otros métodos (ConvLSTM, SwinLSTM, SimVP, etc.) sobre esta misma configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,31 M de parámetros y entrada 12x1x32x64, el forward pass cabe holgadamente en menos de 1 GB en FP32, y en unos pocos cientos de MB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también A100/H100 si se integra en pipelines mayores, aunque están sobredimensionadas para este checkpoint.
- Cabe en GPU consumer y en CPU: la model card verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; el repositorio no documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 15 FPS según la documentación de OpenSTL; no se detalla el hardware de medida.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN++ (este) | 38,31 M | 12 → 12 pasos, 32x64 | TCC WeatherBench 5,625° | Apache-2.0 | Hugging Face (espejo) |
| Otros checkpoints OpenSTL WeatherBench | no disponible en esta ficha | 12 → 12 pasos | distintas variables / métodos | Apache-2.0 | release `weather-5-625-weights` |
| PredRNN++ original (paper) | no disponible | variable | predicción de vídeo | según implementación original | código de los autores originales |

No se dispone en la información proporcionada de métricas de modelos alternativos sobre esta misma configuración para una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo determinista: no genera incertidumbre ni ensembles; una única predicción por entrada.
- Resolución gruesa (5,625°) y variable única (TCC): no apto para predicción operativa de alta resolución ni multivariable sin reentrenamiento.
- Horizonte fijo de 12 horas; no admite ventanas de contexto variables sin modificar la arquitectura.
- Riesgo de deriva y acumulación de error en los últimos pasos del horizonte, habitual en modelos recurrentes.
- Sesgos heredados de ERA5 y de WeatherBench: la distribución de entrenamiento condiciona el comportamiento fuera de ese régimen.
- Restricciones de licencia: el peso es Apache-2.0, pero los datos ERA5 derivados están sujetos a la licencia de Copernicus, que puede limitar ciertos usos comerciales.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no se han re-evaluado.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_predrnnpp_cos_ep50
- Repositorio del benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
