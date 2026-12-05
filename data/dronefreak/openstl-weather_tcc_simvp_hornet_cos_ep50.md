# dronefreak/OpenSTL-weather_tcc_simvp_hornet_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_hornet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para pronosticar la cobertura nubosa total (total cloud cover, tcc) a partir de datos de reanalisis ERA5 regrillados al benchmark WeatherBench a resolucion de 5.625 grados. No es un modelo de lenguaje: es un modelo de vision por video que recibe 12 fotogramas consecutivos (12 horas) de un unico canal (32x64 pixeles) y predice los 12 fotogramas siguientes, es decir, un horizonte de 12 horas hacia el futuro.

El modelo combina la arquitectura SimVP (SimVP, un codificador-decodificador convolucional para prediccion espacio-temporal) con bloques HorNet (recursive gated convolution) como extractor de caracteristicas espaciales. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak que empaqueta los pesos originales en formato safetensors junto con el log de entrenamiento y un cargador.

Con 12,42 millones de parametros y un coste de 6,84 GFLOPs por muestra, es un modelo muy ligero pensado para investigacion en nowcasting meteorologico y para servir como baseline reproducible del benchmark OpenSTL-WeatherBench. Su relevancia actual es la de un punto de referencia abierto (Apache-2.0) para comparar metodos de prediccion espacio-temporal en tareas climaticas de baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional espacio-temporal) con bloques HorNet (recursive gated convolution) |
| Parametros totales | 12.416.097 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 fotogramas (12 h) y horizonte de salida de 12 fotogramas (12 h) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y .pth en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico de campos meteorologicos, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-exacta) y .pth original de PyTorch |

Otros datos tecnicos: forma de entrada y salida 12 x 1 x 32 x 64 (T x C x H x W); coste computacional 6,84 GFLOPs; throughput reportado de 517 FPS; entrenamiento de 50 epocas con schedule coseno; tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

La arquitectura es SimVP, un diseno encoder-decoder puramente convolucional para prediccion espacio-temporal que evita los mecanismos de atencion y las RNN. El encoder comprime la secuencia de entrada de 12 fotogramas mediante capas de convolucion espacio-temporal, un modulo de transicion modela la evolucion temporal en el espacio latente y el decoder reconstruye los 12 fotogramas futuros. En esta variante concreta, el extractor espacial interno se sustituye por bloques HorNet, basados en recursive gated convolution, que aportan interacciones de orden superior entre caracteristicas espaciales con coste cuadratico en lugar de la atencion global.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un conjunto derivado de ERA5 (reanalisis del Copernicus Climate Change Service) regrillado a 5.625 grados. La tarea es la prediccion de la variable tcc (total cloud cover), normalizada al rango [0, 1]. Se entrenaron 50 epocas con un schedule de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5/WeatherBench, ni si hubo fases de RLHF o ajuste por preferencias (no aplica en un modelo de regresion de campos fisicos).

## Capacidades

- Prediccion espacio-temporal de campos meteorologicos: dado un tensor de 12 fotogramas de cobertura nubosa total (32x64), genera los 12 fotogramas siguientes.
- Nowcasting a corto plazo (12 h) de la variable tcc a resolucion de 5.625 grados.
- Inferencia determinista de un unico canal fisico; no genera distribuciones ni incertidumbre.
- Carga estricta (strict load) verificada contra los pesos originales de OpenSTL v0.3.0, con forward pass en CPU comprobado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico, no linguistico.
- No dispone de modo thinking, vision general, audio ni ninguna capacidad generativa de texto.

## Casos de uso

- Baseline reproducible en investigacion: sirve como referencia fija (MSE 0,04692, MAE 0,14751, RMSE 0,21661) contra la que comparar nuevos metodos de prediccion espacio-temporal en WeatherBench, gracias a que los pesos y el log de entrenamiento estan empaquetados y verificados.
- Nowcasting de nubosidad a baja resolucion: alimentar el modelo con las 12 horas previas de cobertura nubosa ERA5 para obtener una prediccion de las 12 horas siguientes en estudios de climatologia regional.
- Docencia y divulgacion: el modelo es lo bastante pequeno (12,42 M de parametros, 0,1 GB) para ejecutarse en portatil y demostrar el funcionamiento de SimVP y HorNet en un caso climatico real.
- Pruebas de integracion de pipelines: validar el cargador `openstl_hub.py` y el flujo de inferencia con OpenSTL v0.3.0 antes de desplegar variantes mayores o con mas variables.
- Experimentos de ablation: sustituir el extractor HorNet por otras alternativas (ConvNeXt, Swin) manteniendo el resto del pipeline SimVP para aislar el efecto del bloque espacial.
- Generacion de datos sinteticos de nubosidad para aumento de datos en modelos de downscaling o en tareas de asimilacion, siempre que se acepte la baja resolucion de 5.625 grados.
- Comparacion de eficiencia: con 6,84 GFLOPs y 517 FPS, es util como referencia de coste computacional frente a metodos mas pesados en estudios de eficiencia energetica.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,42 M | 6,84 G | 517 | 0,04692 | 0,14751 | 0,21661 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos del benchmark (por ejemplo, PredRNN, ConvLSTM o Earthformer) para esta variable y resolucion concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 12,42 M de parametros en fp32, los pesos ocupan aproximadamente 50 MB; el tensor de entrada 1 x 12 x 1 x 32 x 64 es minimo.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una RTX 4090, A100 o H100 desperdician capacidad; basta con una GTX 1650, RTX 3050 o incluso CPU.
- Cabe en cualquier GPU de consumo actual y en la mayoria de portatiles; el forward pass en CPU esta verificado por el autor del espejo.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), cargador `openstl_hub.py` incluido, y `timm<=0.6.11` como dependencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 517 FPS reportados en la documentacion de OpenSTL, lo que equivale a aproximadamente 1,9 ms por muestra en el hardware de referencia (no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + HorNet (este) | 12,42 M | 12 -> 12 fotogramas | tcc WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otras variantes OpenSTL WeatherBench (SimVP, PredRNN, ConvLSTM, etc.) | no disponible | 12 -> 12 fotogramas | misma tarea | Apache-2.0 | Repositorio OpenSTL-WeatherBench |
| Earthformer | no disponible en la informacion | no disponible | prediccion espacio-temporal climatica | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre estas alternativas para la variable tcc, por lo que la comparativa cuantitativa queda pendiente.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL. Las metricas no se han re-evaluado; proceden de la documentacion original.
- Modelo de dominio muy especifico: solo predice cobertura nubosa total a 5.625 grados y 12 h de horizonte. No es reutilizable para otras variables, resoluciones ni horizontes sin reentrenamiento.
- Resolucion espacial muy baja (32x64 pixeles globales), insuficiente para aplicaciones operativas de nowcasting regional.
- Prediccion determinista: no modela incertidumbre ni produce ensembles, lo que limita su uso en toma de decisiones con riesgo.
- Riesgo de deriva y suavizado: como todo modelo convolucional de prediccion, tiende a producir salidas mas suaves que la realidad y a perder estructura en horizontes largos; el horizonte de 12 h es corto por diseno.
- Los datos de entrenamiento (ERA5) tienen sus propias condiciones de licencia de Copernicus, que pueden restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Requiere la version exacta de OpenSTL (v0.3.0) y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- Sin soporte de texto ni de lenguaje natural: no debe evaluarse con las metricas habituales de LLM (MMLU, HumanEval, GSM8K) porque no aplican.
- Sesgos conocidos en la informacion disponible: no documentados mas alla de los inherentes al reanalisis ERA5 y a la resolucion del benchmark.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_hornet_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL (rama OpenSTLv0.3.0): https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper de WeatherBench (Rasp et al., JAMES 2020): no disponible como enlace directo en la informacion proporcionada
- Paper de HorNet: no disponible como enlace directo en la informacion proporcionada
