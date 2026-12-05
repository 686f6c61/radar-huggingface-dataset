# dronefreak/OpenSTL-weather_t2m_simvp_mlpmixer_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_mlpmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark WeatherBench, concretamente para la tarea de predecir la temperatura a 2 metros (t2m) a resolucion de 5.625 grados, con un horizonte de 12 horas de entrada y 12 horas de salida. No es un modelo de lenguaje: es un modelo de vision por video aplicado a campos meteorologicos en rejilla, implementado con la combinacion SimVP + MLP-Mixer dentro del framework OpenSTL.

Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_t2m_simvp_mlpmixer_cos_ep50.pth` del release `weather-5-625-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el paper de NeurIPS 2023 Datasets and Benchmarks Track. El checkpoint tiene 11,10 millones de parametros y ocupa unos 0,1 GB en el repositorio, con una copia en safetensors verificada como bit-exacta respecto al `.pth` original.

Su relevancia es acotada pero clara: sirve como referencia reproducible para tareas de nowcasting meteorologico a baja resolucion, como base para comparativas dentro de OpenSTL y como ejemplo de aplicacion de arquitecturas de video-prediction (SimVP con bloques MLP-Mixer) a datos de reanalisis ERA5. No es un modelo generativo de proposito general ni soporta texto, codigo ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques MLP-Mixer (video-prediction / spatiotemporal forecasting) |
| Parametros totales | 11.100.257 (11,10 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 frames de entrada (12 h) y 12 de salida (12 h) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo numerico sobre rejilla, no linguistico) |
| Licencia | Apache-2.0 (pesos); datos ERA5/WeatherBench sujetos a la licencia de Copernicus |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` original |
| Entrada | tensor `(B, 12, 1, 32, 64)` en rango [0, 1] |
| Salida | tensor `(B, 12, 1, 32, 64)` |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| FLOPs | 5,92 G |
| FPS | 713 |
| Epocas de entrenamiento | 50, scheduler coseno |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder espacial que comprime cada frame, un translator temporal que modela la evolucion entre frames y un decoder que reconstruye la prediccion. En esta variante el translator se sustituye por bloques MLP-Mixer, que alternan mezclas de tokens (espaciales) y mezclas de canales (temporales) mediante perceptrones multicapa, sin atencion. Esto reduce el coste computacional frente a alternativas basadas en transformers y explica los 5,92 GFLOPs y los 713 FPS reportados.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno sobre WeatherBench, el benchmark construido a partir de la reanalisis ERA5 del Copernicus Climate Change Service (Rasp et al., JAMES 2020), remuestreada a 5.625 grados. La tarea concreta es la prediccion de temperatura a 2 metros con ventana 12 a 12 horas. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de regularizacion adicionales mas alla de las del framework OpenSTL.

El checkpoint es un espejo no oficial: el autor verifica round-trip bit-exacto a safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero las metricas no se han re-evaluado y proceden de la documentacion de OpenSTL.

## Capacidades

- Prediccion espacio-temporal de campos meteorologicos en rejilla: dada una secuencia de 12 frames de temperatura a 2 m, genera los 12 frames siguientes.
- Modelado de dependencias temporales de corto plazo (horizonte de 12 horas) y espaciales sobre una rejilla de 32 x 64 celdas.
- Inferencia rapida: 713 FPS reportados, adecuada para barridos de evaluacion o generacion de ensembles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni ninguna capacidad generativa fuera del dominio numerico.
- Compatible con el ecosistema OpenSTL v0.3.0 y con el cargador `openstl_hub.py` incluido en el repo.

## Casos de uso

- Nowcasting de temperatura a baja resolucion: usar el modelo para generar predicciones a 12 horas de t2m sobre la rejilla 5.625 grados como linea base en estudios de downscaling o comparativas con modelos fisicos.
- Benchmark reproducible en investigacion: servir como referencia fija (11,10 M parametros, 5,92 GFLOPs, 713 FPS) para comparar nuevas arquitecturas espacio-temporales dentro de OpenSTL.
- Generacion de ensembles sinteticos: por su bajo coste computacional y alta tasa de frames por segundo, permite generar muchas trayectorias de prediccion para analisis de incertidumbre o perturbacion de condiciones iniciales.
- Prototipado de pipelines meteorologicos: integrar el modelo en un pipeline de datos ERA5 para validar el flujo completo (preprocesado, inferencia, postprocesado) antes de escalar a modelos mayores o resoluciones mas finas.
- Educacion y divulgacion: el GIF incluido y la simplicidad del checkpoint lo hacen util para demostrar visualmente la diferencia entre ground truth y prediccion en charlas o cursos sobre ML aplicado a ciencias del clima.
- Base para fine-tuning en dominios cercanos: reutilizar el encoder/decoder SimVP para tareas de prediccion de otras variables (presion, viento) o resoluciones similares, con el consiguiente reentrenamiento.
- Validacion de infraestructura de despliegue: por su tamano reducido (0,1 GB), sirve para probar entornos de inferencia en CPU o GPU consumer antes de desplegar modelos mas pesados.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 11,10 M | 5,92 G | 713 | 1,255 | 0,7011 | 1,119 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre la misma tarea mas alla de estas cifras absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de tamano 1, dado el tamano del modelo (11,10 M parametros) y la entrada `(1, 12, 1, 32, 64)`.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien A100/H100 para despliegues de gran throughput.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia puntual; el autor verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 713 FPS reportados en la configuracion de referencia; la latencia por batch dependera del hardware y del tamano de batch efectivo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL sobre la misma tarea (misma resolucion, misma variable, mismo horizonte) para establecer una comparativa numerica rigurosa. Como referencia cualitativa, dentro del propio framework OpenSTL existen variantes como PredRNN, ConvLSTM, PhyDNet o SimVP con distintos translators, pero no se aportan sus metricas en la documentacion disponible para esta ficha.

| Modelo | Parametros | Contexto / ventana | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MLP-Mixer (este) | 11,10 M | 12 → 12 h, 5.625 grados | 1,255 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL (PredRNN, ConvLSTM, PhyDNet, etc.) | no disponible | no disponible | no disponible | Apache-2.0 | GitHub OpenSTL |
| Modelos fisicos NWP (IFS, GFS) | no aplica | no aplica | no disponible | varía | servicios meteorologicos |

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo predice temperatura a 2 m sobre una rejilla de 5.625 grados y un horizonte de 12 horas; no generaliza a otras variables, resoluciones ni horizontes sin reentrenamiento.
- Resolucion espacial gruesa (32 x 64 celdas): inadecuado para predicciones locales o de alta resolucion.
- Horizonte corto: 12 horas de salida; errores acumulados mas alla de ese plazo no estan caracterizados.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a la Westlake University; las metricas no se han re-evaluado y proceden de la documentacion original.
- Sesgos y alucinacion: al ser un modelo de regresion sobre rejilla, el riesgo de "alucinacion" se traduce en predicciones fisicamente inconsistentes o suavizadas; no se documentan analisis de sesgo en la informacion disponible.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (ERA5/WeatherBench) estan sujetos a la licencia de Copernicus, que puede restringir ciertos usos derivados; conviene revisarla antes de uso comercial.
- No apto para produccion operativa meteorologica sin validacion adicional contra modelos fisicos y datos observados.
- No soporta texto, codigo, tool calling ni agentes; cualquier uso fuera del dominio numerico es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_mlpmixer_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo agregado en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): referencia citada en la model card, sin URL explicita en la informacion disponible.
