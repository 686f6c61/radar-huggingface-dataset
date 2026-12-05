# dronefreak/OpenSTL-weather_t2m_simvp_incepu_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_incepu_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para pronosticar la temperatura del aire a 2 metros sobre el benchmark WeatherBench a resolucion de 5.625 grados. No es un modelo de lenguaje: es un modelo de vision por video que recibe 12 fotogramas de observacion (12 horas) y genera 12 fotogramas de prediccion (12 horas) sobre una rejilla de 32x64 celdas. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak.

El modelo implementa la variante SimVP con encoder IncepU, una arquitectura convolucional pura sin atencion ni componentes recurrentes, disenada especificamente para eficiencia computacional en prediccion espacio-temporal. Con 14,67 millones de parametros y 8,03 GFLOPs por inferencia, es un modelo muy ligero que alcanza 160 FPS, lo que lo hace apto para experimentacion rapida y despliegue en hardware modesto.

Su relevancia actual es doble: por un lado sirve como linea base reproducible del benchmark OpenSTL para tareas de nowcasting meteorologico; por otro, demuestra que arquitecturas convolucionales bien disenadas pueden competir en tareas de prediccion espacio-temporal sin el coste de los transformers. El checkpoint corresponde a 50 epocas de entrenamiento con schedule coseno y esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder IncepU (CNN espacio-temporal, sin atencion) |
| Parametros totales | 14.666.017 (14,67 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 horas) a 32x64 pixeles, canal unico |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth (comprobado bit-exacto entre ambos) |

## Arquitectura y entrenamiento

SimVP es una arquitectura convolucional pura para prediccion de video que prescinde de modulos recurrentes y de atencion. El flujo tipico es: un encoder que comprime cada fotograma de entrada en un espacio latente, un translator que modela la evolucion temporal en ese espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante el encoder es IncepU, un bloque inspirado en Inception con convoluciones separables en el eje espacial y temporal que reduce el coste de computo manteniendo capacidad de representacion. El modelo opera sobre tensores de forma 12 x 1 x 32 x 64 (tiempo x canal x alto x ancho) tanto en entrada como en salida, con valores normalizados en el rango [0, 1].

El entrenamiento se realizo sobre WeatherBench, el benchmark de Rasp et al. (JAMES 2020) construido a partir de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. El checkpoint corresponde a 50 epocas con schedule de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5, ni si se aplico RLHF/DPO (no aplica en este dominio). El modelo reporta 8,03 GFLOPs por inferencia y 160 FPS, lo que refleja el enfasis de la familia SimVP en eficiencia computacional frente a los enfoques basados en transformers.

## Capacidades

- Prediccion espacio-temporal de la temperatura del aire a 2 metros sobre una rejilla global de 32x64 celdas a resolucion de 5.625 grados.
- Pronostico determinista a 12 horas vista (12 fotogramas de salida) a partir de 12 horas de observacion.
- Inferencia muy rapida: 160 FPS y 8,03 GFLOPs por pasada, apta para barridos de hiperparametros y evaluacion a gran escala.
- Ejecucion en CPU y GPU sin dependencias de kernels especializados, gracias a su naturaleza convolucional.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo numerico de regresion sobre rejillas.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del canal unico de temperatura.

## Casos de uso

- Linea base reproducible en investigacion de prediccion meteorologica: util para comparar nuevas arquitecturas espacio-temporales contra un checkpoint publico con metricas conocidas (MSE 1,238, MAE 0,7037, RMSE 1,113) sin reentrenar.
- Nowcasting de temperatura a corto plazo en prototipos: dado que produce pronosticos a 12 horas sobre una rejilla global de baja resolucion, sirve para validar pipelines de datos ERA5 antes de invertir en modelos de mayor resolucion.
- Docencia y formacion en deep learning espacio-temporal: su tamano (14,67 M de parametros) y su arquitectura convolucional simple permiten ejecutarlo en portatiles y analizar sus activaciones sin infraestructura dedicada.
- Evaluacion de tecnicas de cuantizacion y compresion: al ser un modelo pequeno y rapido, es un banco de pruebas controlado para medir el impacto de INT8/FP16 en tareas de regresion sobre rejillas.
- Generacion de datos sinteticos de temperatura para aumentar datasets de modelos descendentes: las predicciones a 12 horas pueden usarse como pares entrada-salida adicionales en experimentos de data augmentation fisicamente plausible.
- Benchmarking de hardware y frameworks: sus 160 FPS y 8,03 GFLOPs lo convierten en una carga de trabajo ligera para medir throughput de GPUs consumer, CPUs y aceleradores en pipelines de PyTorch.
- Integracion en sistemas de alerta temprana de bajo coste: para regiones con recursos limitados, un modelo de este tamano puede desplegarse en CPUs y producir pronosticos de temperatura a 12 horas con latencia muy baja.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 14,67 M | 8,03 G | 160 | 1,238 | 0,7037 | 1,113 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de tamano 1 (14,67 M de parametros, ~59 MB de pesos, mas activaciones de la rejilla 12x1x32x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo esta limitado por el ancho de banda y no aprovechara GPUs de gama alta.
- Cabe holgadamente en GPU consumer e incluso en CPU: la inferencia en CPU es viable con latencias del orden de decenas de milisegundos por muestra.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), el loader `openstl_hub.py` incluido en el repo, o exportacion manual a TorchScript/ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 160 FPS reportados en la configuracion de referencia, equivalente a unos 6,25 ms por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + IncepU (este) | 14,67 M | 12 fotogramas 32x64 | Prediccion t2m WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release oficial OpenSTL |
| Otras variantes SimVP de OpenSTL (p. ej. con encoder ViT o UNet) | no disponible en la informacion proporcionada | 12 fotogramas 32x64 | Misma tarea | Apache-2.0 | Release oficial OpenSTL |
| Modelos de prediccion meteorologica de mayor resolucion (p. ej. GraphCast, Pangu-Weather) | no disponible en la informacion proporcionada | no disponible | Prediccion global a resolucion superior | varian | publicos |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento entre este checkpoint y las alternativas citadas; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo predice temperatura a 2 metros sobre una rejilla de 32x64 a 5.625 grados; no es un modelo de proposito general ni un LLM.
- Resolucion espacial muy baja (5.625 grados, aproximadamente 600 km por celda en el ecuador), insuficiente para aplicaciones operativas de pronostico local.
- Horizonte fijo de 12 horas; no admite ventanas de contexto o prediccion configurables sin reentrenamiento.
- Riesgo de deriva y acumulacion de error en predicciones autoregresivas si se encadenan multiples pasos, no evaluado en la informacion disponible.
- Es un espejo no oficial: el autor del repositorio no esta afiliado a OpenSTL ni a la Westlake University, y las metricas no han sido re-evaluadas en este repositorio.
- Los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service), cuya licencia puede imponer restricciones adicionales al uso de los pesos o de las predicciones derivadas; conviene revisar los terminos de Copernicus antes de un uso comercial.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a eventos extremos, cambios climaticos o regimenes meteorologicos poco representados en ERA5.
- Requiere la version concreta de OpenSTL (v0.3.0) y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_incepu_cos_ep50
- Repositorio benchmark agregado: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
