# dronefreak/OpenSTL-weather_t2m_simvp_hornet_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_hornet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la tarea de pronostico de temperatura a 2 metros (t2m) a resolucion de 5.625 grados, con horizontes de 12 horas de entrada y 12 horas de salida. Lo publica el usuario dronefreak como espejo no oficial del release `weather-5-625-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track de Datasets and Benchmarks de NeurIPS 2023.

Aunque el nombre del fichero indica "hornet", la model card advierte de una discrepancia upstream: los tensores del checkpoint corresponden en realidad a un modelo SimVP + UniFormer (carga estricta unicamente como `model_type=uniformer` y falla como HorNet), mientras que su log describe una ejecucion HorNet. El autor conserva el fichero sin modificar y documenta el problema.

El modelo es pequeno (12,03 M de parametros segun safetensors; 12,42 M segun la tabla de resultados del release), opera sobre tensores de forma 12 x 1 x 32 x 64 y esta pensado como referencia de benchmark para comparar metodos de prediccion espacio-temporal, no como modelo generativo de lenguaje. Su relevancia actual es la de un artefacto reproducible y verificable (round trip bit-exacto a safetensors, carga estricta y forward en CPU con OpenSTL v0.3.0) para investigacion en nowcasting meteorologico a baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (etiquetado como SimVP + HorNet upstream; discrepancia documentada) |
| Parametros totales | 12.031.265 (safetensors); 12,42 M en la tabla de resultados del release |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana espacio-temporal de 12 pasos de entrada y 12 de salida, tensor 12 x 1 x 32 x 64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un codificador espacial que comprime cada fotograma, un traductor temporal que modela la evolucion entre pasos y un decodificador que reconstruye los fotogramas futuros. En este checkpoint el bloque espacial corresponde a UniFormer, segun la verificacion del autor del espejo (carga estricta como `model_type=uniformer`), pese a que el nombre del fichero y su log aludan a HorNet. La entrada y la salida son tensores de 12 x 1 x 32 x 64: 12 pasos temporales de un canal (t2m) sobre una rejilla de 32 x 64 celdas a 5.625 grados.

El entrenamiento consta de 50 epocas con schedule coseno, segun el log incluido. Los datos proceden de WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y remuestreado por el Copernicus Climate Change Service; el uso de datos derivados de ERA5 queda sujeto a la licencia de Copernicus. No se documentan en la informacion disponible detalles sobre numero de tokens, composicion exacta del dataset ni tecnicas de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion practica del repositorio es la reproducibilidad: safetensors bit-exacto respecto al .pth, `config.json` con hiperparametros reconstruidos del log, cargador `openstl_hub.py` y verificacion de SHA-256 de cada fichero.

## Capacidades

- Prediccion espacio-temporal determinista de temperatura a 2 metros sobre rejilla global de 32 x 64 celdas (5.625 grados).
- Pronostico a 12 horas a partir de 12 horas de observaciones (entrada 12 x 1 x 32 x 64, salida 12 x 1 x 32 x 64).
- Inferencia en CPU y GPU con OpenSTL v0.3.0 y `timm<=0.6.11`.
- Carga estricta verificada del estado de pesos (sin claves faltantes ni inesperadas) como UniFormer.
- Round trip bit-exacto entre .pth y safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico de regresion, no un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Baseline de benchmark en investigacion: sirve como referencia SimVP + UniFormer para comparar nuevos metodos de prediccion espacio-temporal en WeatherBench 5.625 grados con las mismas metricas (MSE, MAE, RMSE) y el mismo protocolo 12 a 12 horas.
- Reproduccion de resultados de OpenSTL: permite validar la fila t2m de la tabla del release `weather-5-625-weights` sin depender del fichero .pth original, gracias al safetensors bit-exacto y al cargador incluido.
- Prototipado de pipelines de nowcasting a baja resolucion: util para montar un ciclo completo de datos ERA5 remuestreados, inferencia y evaluacion antes de escalar a resoluciones mayores.
- Docencia y formacion: modelo lo bastante pequeno (12 M de parametros, 6,84 GFLOPs, 517 FPS segun el release) para ejecutar ejemplos de prediccion espacio-temporal en CPU en un portatil.
- Auditoria de artefactos de investigacion: el caso de discrepancia HorNet/UniFormer sirve para estudiar como verificar la coherencia entre nombres de fichero, logs y tensores reales en releases cientificos.
- Pruebas de integracion de OpenSTL: validar la API `_predict`, la forma de los tensores y la compatibilidad de versiones (`OpenSTLv0.3.0`, `timm<=0.6.11`) en entornos de CI antes de entrenar modelos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,42 M | 6,84 G | 517 | 1,201 | 0,6906 | 1,096 |

No se han publicado en la informacion disponible comparaciones con otros checkpoints de la misma tabla (por ejemplo, la variante SimVP + UniFormer `cos_ep50` o las filas HorNet), mas alla de la advertencia de que la fila HorNet de la tabla t2m debe leerse teniendo en cuenta la discrepancia de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12 M de parametros, el estado de pesos ocupa decenas de MB en fp32 y la activacion de un lote 1 x 12 x 1 x 32 x 64 es minima, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1060 o superior, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en consumer GPU: si, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: OpenSTL v0.3.0 con PyTorch, `timm<=0.6.11`, `huggingface_hub` y `safetensors`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 517 FPS reportados en la tabla del release (hardware no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + HorNet/UniFormer (este checkpoint) | 12,03 M (safetensors) / 12,42 M (tabla) | 12 a 12 horas, 32 x 64 | MSE 1,201; MAE 0,6906; RMSE 1,096; 517 FPS | Apache-2.0 | Hugging Face (espejo) y release de GitHub |
| OpenSTL SimVP + UniFormer `weather_t2m_simvp_uniformer_cos_ep50` | no disponible | 12 a 12 horas, 32 x 64 | no disponible en la informacion proporcionada | Apache-2.0 | Release `weather-5-625-weights` de OpenSTL |
| Otros metodos de OpenSTL en WeatherBench 5.625 grados (ConvLSTM, PredRNN, etc.) | no disponible | 12 a 12 horas, 32 x 64 | no disponible en la informacion proporcionada | Apache-2.0 | Release `weather-5-625-weights` de OpenSTL |

No se dispone de datos suficientes para comparar con modelos externos a OpenSTL (por ejemplo, FourCastNet, GraphCast o Pangu-Weather) en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia upstream: el fichero se llama "hornet" y su log describe una ejecucion HorNet, pero los tensores cargan estrictamente como UniFormer. No es copia de `weather_t2m_simvp_uniformer_cos_ep50`. La fila HorNet de la tabla t2m debe interpretarse con esta salvedad.
- Resolucion muy baja: 5.625 grados (rejilla 32 x 64) no es adecuada para pronostico operativo; es una referencia de benchmark.
- Una sola variable: solo temperatura a 2 metros, sin precipitacion, viento, presion ni otras variables.
- Horizonte corto: 12 horas de salida, sin capacidad de pronostico extendido ni asimilacion de datos.
- Metricas no re-evaluadas: los valores de MSE, MAE y RMSE proceden de la documentacion de OpenSTL; el autor del espejo no los ha recalculado.
- Licencia de datos: ERA5 derivado esta sujeto a la licencia de Copernicus, que puede restringir algunos usos aunque el codigo y los pesos sean Apache-2.0.
- Sin soporte de lenguaje, tool calling ni agentes: no debe evaluarse con criterios de modelos generativos.
- Sin garantias de mantenimiento: es un espejo no oficial, no afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- Dependencias fragiles: requiere `OpenSTLv0.3.0` y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_hornet_cos_ep50
- Repositorio de benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper de UniFormer: no disponible enlace directo en la informacion proporcionada
