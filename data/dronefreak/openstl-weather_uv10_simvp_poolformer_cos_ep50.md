# dronefreak/OpenSTL-weather_uv10_simvp_poolformer_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_poolformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark WeatherBench a resolucion 5.625 grados, especializado en el pronostico a 12 horas de las componentes u y v del viento a 10 metros. Lo publica el usuario de Hugging Face `dronefreak` como espejo no oficial del peso original `weather_uv10_simvp_poolformer_cos_ep50.pth` incluido en la release `weather-5-625-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track de datasets y benchmarks de NeurIPS 2023.

No se trata de un modelo de lenguaje: es una red neuronal convolucional para series temporales de rejilla, concretamente la combinacion SimVP (SimVP como meta-arquitectura de aprendizaje espacio-temporal) con un backbone PoolFormer como extractor espacial. Con 9.985.634 parametros y un coste de 5.62 GFLOPs por muestra, opera sobre tensores de entrada de forma 12 x 2 x 32 x 64 (12 pasos temporales, 2 canales, rejilla 32 x 64) y produce una salida de la misma forma, es decir, 12 horas de prediccion a partir de 12 horas de observacion.

Su relevancia es la de un artefacto de referencia reproducible: permite cargar el modelo con safetensors de forma bit-exacta respecto al `.pth` original, validar el pipeline de OpenSTL v0.3.0 y servir como linea base de pronostico meteorologico a bajo coste computacional. No es un modelo listo para produccion meteorologica operativa, sino una pieza de investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (red convolucional espacio-temporal, no transformer autorregresivo) |
| Parametros totales | 9.985.634 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth` en precision original, presumiblemente fp32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder espacio-temporal que comprime la secuencia de entrada, un modulo de traduccion intermedio y un decoder que reconstruye la secuencia futura. En esta variante el extractor espacial es un PoolFormer, que sustituye la atencion por operaciones de pooling como mecanismo de mezcla de tokens, lo que reduce el coste computacional frente a alternativas tipo ViT. La entrada y la salida son tensores de forma 12 x 2 x 32 x 64, correspondientes a 12 pasos horarios de las componentes u y v del viento a 10 m sobre una rejilla global de 32 x 64 celdas (resolucion 5.625 grados).

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno sobre el dataset WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y remuestreado a la resolucion indicada. No se documenta en la informacion disponible el numero total de tokens ni la composicion exacta del split, mas alla de la referencia al benchmark WeatherBench. Tampoco se indica si hubo etapas de RLHF, DPO o ajuste fino posterior, algo que en este dominio no es habitual. La innovacion tecnica destacable es la combinacion de SimVP con PoolFormer para obtener un modelo de pronostico de bajo coste (5.62 GFLOPs, 717 FPS segun la documentacion de OpenSTL) manteniendo errores competitivos en la rejilla 5.625 grados.

## Capacidades

- Prediccion espacio-temporal determinista de las componentes u y v del viento a 10 metros sobre una rejilla global de 32 x 64 celdas.
- Pronostico a 12 horas a partir de 12 horas de observacion (configuracion 12 a 12).
- Inferencia rapida: 717 FPS y 5.62 GFLOPs por muestra segun la documentacion de OpenSTL.
- Carga estricta y reproducible mediante `openstl_hub.py`, con verificacion bit-exacta respecto al `.pth` original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues, de vision general, audio ni modo thinking.
- No genera texto: su salida es exclusivamente un tensor de prediccion meteorologica.

## Casos de uso

- Linea base en investigacion de prediccion espacio-temporal: sirve para comparar nuevos metodos de forecasting contra un resultado publicado y reproducible en WeatherBench 5.625 grados.
- Validacion de pipelines de OpenSTL: al cargar de forma estricta con `openstl_hub.py` y OpenSTL v0.3.0, permite comprobar que una instalacion o un entorno de evaluacion funciona correctamente antes de entrenar modelos propios.
- Prototipado de sistemas de pronostico a corto plazo: con 12 horas de observacion se obtiene una prediccion de 12 horas de viento a 10 m, util para experimentar con postprocesado o asimilacion de datos en un entorno controlado.
- Docencia y divulgacion: el bajo numero de parametros (9.99M) y el coste de 5.62 GFLOPs permiten ejecutar ejemplos completos en CPU o en una GPU de consumo, lo que facilita explicar arquitecturas SimVP y PoolFormer.
- Evaluacion comparativa de backbones: al ser un checkpoint concreto de la familia SimVP + PoolFormer, permite aislar el efecto del backbone frente a otras variantes de OpenSTL sobre el mismo dataset y resolucion.
- Generacion de visualizaciones y demos: el repositorio incluye un GIF de comparacion entre ground truth y prediccion, reutilizable para material docente o entradas de blog.
- Pruebas de integracion en servicios de inferencia: al ser un modelo pequeno y determinista, es adecuado para validar el despliegue de modelos PyTorch en servidores de inferencia antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 9.99M | 5.62G | 717 | 1.6123 | 0.8410 | 1.2698 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split mas alla de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para una muestra de forma 12 x 2 x 32 x 64, dado el tamano del modelo (9.99M parametros, aproximadamente 40 MB de pesos).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 717 FPS segun la documentacion de OpenSTL, equivalente a aproximadamente 1.4 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL sobre el mismo split y resolucion, por lo que no es posible establecer una comparativa numerica fiable. Como referencia cualitativa, la familia OpenSTL incluye variantes como PredRNN, ConvLSTM, PhyDNet, SimVP con backbone CNN y SimVP con backbone ViT, todas ellas sobre el mismo benchmark WeatherBench. No disponible para parametros, contexto y rendimiento comparados de esas alternativas en esta ficha.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no esta afiliado ni respaldado por los autores de OpenSTL, y estos pueden solicitar cambios o retirada.
- Modelo de investigacion, no operativo: no debe usarse como sistema de pronostico meteorologico real sin validacion adicional y sin comparacion con modelos numericos de prediccion.
- Dominio muy restringido: solo predice las componentes u y v del viento a 10 m en una rejilla 5.625 grados; no cubre temperatura, presion, precipitacion ni otras variables.
- Horizonte limitado: 12 horas de prediccion a partir de 12 horas de observacion; no soporta ventanas arbitrarias sin reentrenamiento o adaptacion.
- Riesgo de deriva y alucinacion fisica: como todo modelo de forecasting, puede producir predicciones fisicamente inconsistentes en regimenes extremos no vistos en entrenamiento.
- Licencia del modelo Apache-2.0, pero los datos de entrenamiento (ERA5 via WeatherBench) tienen sus propios terminos, que pueden restringir ciertos usos; conviene revisar la licencia de Copernicus para usos derivados.
- Sin datos de sesgo documentados: no se han publicado analisis de sesgo geografico o estacional en la informacion disponible.
- Sin soporte de cuantizacion documentado: no se ofrecen variantes GGUF, GPTQ ni AWQ.
- Las metricas no han sido re-evaluadas por el autor del espejo; se toman de la documentacion de OpenSTL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_poolformer_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
