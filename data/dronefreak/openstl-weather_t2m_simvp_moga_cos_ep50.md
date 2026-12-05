# dronefreak/OpenSTL-weather_t2m_simvp_moga_cos_ep50

## Resumen

Este repositorio contiene un checkpoint de SimVP con backbone MogaNet, entrenado para predicción espacio-temporal de la temperatura a 2 metros sobre el benchmark WeatherBench a resolución de 5.625 grados. No es un modelo de lenguaje: es un modelo de video-predicción aplicado a reanálisis meteorológico ERA5, con una ventana de entrada de 12 fotogramas horarios y una salida de otros 12, sobre una rejilla de 32x64 celdas con un único canal (temperatura). Fue desarrollado originalmente por el CAIRI AI Lab de la Westlake University en el marco de OpenSTL, y este repositorio es un espejo no oficial publicado por el usuario dronefreak que convierte los pesos a safetensors y añade un cargador.

El modelo tiene 12,77 millones de parámetros, un coste de 7,01 GFLOPs por inferencia y alcanza 416 FPS según la documentación de OpenSTL. Su relevancia es práctica: permite reproducir el resultado del benchmark WeatherBench 5.625 grados sin depender del fichero .pth original, con carga estricta verificada y una licencia Apache-2.0 que facilita su integración en pipelines de investigación.

Conviene subrayar que no procesa texto ni mantiene conversaciones: su única tarea es forecasting de campos meteorológicos a corto plazo (12 horas). Cualquier uso fuera de ese dominio requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (SimVPredictor) con backbone MogaNet |
| Parametros totales | 12.770.825 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 horas), 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32 safetensors) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada | tensor (B, 12, 1, 32, 64), valores en [0, 1] |
| Salida | tensor (B, 12, 1, 32, 64) |
| FLOPs por inferencia | 7,01 G |
| FPS | 416 |
| Resolucion espacial | 5.625 grados (rejilla 32x64) |
| Entrenamiento | 50 epocas, schedule coseno |

## Arquitectura y entrenamiento

SimVP es un modelo de predicción espacio-temporal puro basado en convoluciones: un encoder que comprime la secuencia de entrada, un traductor que modela la evolución temporal y un decoder que reconstruye los fotogramas futuros. En esta variante el encoder y el decoder usan bloques MogaNet, una familia de redes convolucionales con agregación multiorden de características que mejora la eficiencia frente a ViT en tareas densas. El modelo no emplea atención global ni mecanismos de tipo transformer; toda la modelización temporal se hace mediante convoluciones y operaciones de mezcla de canales.

El entrenamiento se realizó sobre WeatherBench, un dataset derivado del reanálisis ERA5 de Copernicus, con 50 épocas y un schedule de learning rate coseno. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del split, aunque WeatherBench define particiones estándar de entrenamiento, validación y test. Tampoco consta RLHF, DPO ni ningún ajuste por preferencias, algo esperable en un modelo de regresión numérica. La innovación técnica relevante es la combinación SimVP + MogaNet, que reduce parámetros y FLOPs manteniendo métricas competitivas en forecasting meteorológico.

## Capacidades

- Predicción de campos de temperatura a 2 metros a 12 horas vista, sobre rejilla global de 5.625 grados.
- Forecasting espacio-temporal determinista con ventana fija de 12 fotogramas de entrada y 12 de salida.
- Procesamiento por lotes de múltiples muestras simultáneas (dimensión de batch).
- Ejecución en CPU y GPU (verificado forward pass en CPU con OpenSTL v0.3.0).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Integración con el ecosistema OpenSTL para evaluación y comparación con otros métodos.

## Casos de uso

- Investigación en forecasting meteorológico: sirve como baseline reproducible para comparar nuevos métodos de predicción espacio-temporal sobre WeatherBench 5.625 grados, gracias a que las métricas y el checkpoint están estandarizados en OpenSTL.
- Validación de pipelines de reanálisis ERA5: permite comprobar que una cadena de preprocesado (normalización a [0, 1], remuestreo a 32x64) produce resultados coherentes con las métricas publicadas (MSE 1.152, MAE 0.6665).
- Enseñanza y demostración: el reducido tamaño (12,77 M de parámetros, 0,1 GB) y los 416 FPS permiten ejecutar ejemplos interactivos de predicción meteorológica en portátiles sin GPU dedicada.
- Prototipado de sistemas de alerta temprana a corto plazo: aunque la resolución es gruesa, el modelo puede integrarse en un pipeline que genere mapas de temperatura a 12 horas para regiones amplias y sirva de entrada a modelos de downscaling.
- Benchmarking de hardware: con 7,01 GFLOPs y 416 FPS constituye una carga de trabajo ligera y estable para medir throughput de GPUs y CPUs en tareas de video-predicción.
- Generación de datos sintéticos de temperatura: útil para aumentar datasets de entrenamiento de modelos de downscaling o de asimilación, siempre que se valide la fidelidad física de las salidas.
- Comparación de backbones: al estar disponible junto a otras variantes de OpenSTL, permite aislar el efecto de MogaNet frente a otros encoders en la misma tarea.

## Benchmarks y rendimiento

Datos publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12,76 M | 7,01 G | 416 | 1,152 | 0,6665 | 1,073 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre esta misma configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para batch 1, dado el tamaño del modelo (12,77 M de parámetros, ~51 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 2080 o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecución en CPU: viable; el forward pass en CPU está verificado con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 416 FPS según la documentación de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MogaNet (este) | 12,77 M | 12 → 12 h | WeatherBench t2m 5.625° | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes SimVP en OpenSTL | no disponible en la informacion | 12 → 12 h | WeatherBench t2m 5.625° | Apache-2.0 | GitHub OpenSTL |
| Otros metodos de OpenSTL (ConvLSTM, PredRNN, etc.) | no disponible en la informacion | 12 → 12 h | WeatherBench t2m 5.625° | Apache-2.0 | GitHub OpenSTL |

No se dispone en la información proporcionada de métricas comparativas entre estas variantes, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de regresión numérica: no genera texto ni comprende lenguaje; cualquier uso conversacional es inválido.
- Dominio muy restringido: solo predice temperatura a 2 metros en la rejilla 5.625 grados de WeatherBench; no sirve para otras variables, resoluciones ni regiones sin reentrenamiento.
- Ventana fija: la entrada debe ser exactamente 12 fotogramas de 32x64; no admite longitudes variables sin modificar el código.
- Resolución gruesa: 5.625 grados implica celdas de cientos de kilómetros; inadecuado para predicción local o regional.
- Horizonte corto: 12 horas de predicción, insuficiente para planificación a medio plazo.
- Riesgo de deriva y alucinación numérica en horizontes largos si se encadena la salida como nueva entrada; no se documenta estabilidad más allá de las 12 horas.
- Sesgos heredados de ERA5 y WeatherBench: los datos de entrenamiento proceden de reanálisis, con sus propias limitaciones y sesgos regionales.
- Licencia del modelo Apache-2.0, pero los datos ERA5 derivados tienen sus propios términos (Copernicus Climate Change Service) que pueden restringir ciertos usos; conviene revisarlos antes de un despliegue comercial.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas en este repositorio.
- No se documentan cuantizaciones ni optimizaciones para producción más allá de FP32.
- Sin garantías de mantenimiento: el repositorio es un espejo puntual con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_moga_cos_ep50
- Repositorio de benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
