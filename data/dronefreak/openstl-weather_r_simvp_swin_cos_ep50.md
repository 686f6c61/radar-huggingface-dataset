# dronefreak/OpenSTL-weather_r_simvp_swin_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_swin_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. Concretamente, el modelo resuelve la tarea de pronostico de humedad relativa a resolucion de 5.625 grados, prediciendo 12 horas futuras a partir de 12 horas de observaciones (12 → 12 h). La arquitectura combina el backbone SimVP con un encoder Swin Transformer, y cuenta con 12,45 millones de parametros.

El checkpoint es un espejo no oficial, publicado por el usuario dronefreak, del peso original `weather_r_simvp_swin_cos_ep50.pth` de la release `weather-5-625-weights` del repositorio OpenSTL. El autor ha anadido una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`), verificado con carga estricta y forward pass en CPU con OpenSTL v0.3.0.

Es relevante porque ofrece un punto de partida reproducible y ligero para experimentos de nowcasting meteorologico con datos ERA5, y porque el formato safetensors facilita su integracion en pipelines modernos sin depender de checkpoints PyTorch antiguos. No es un modelo de lenguaje: es un modelo de vision por video para forecasting fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder Swin Transformer (video prediction / spatiotemporal forecasting) |
| Parametros totales | 12.452.449 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 frames (12 h) y salida de 12 frames (12 h) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en precision original; sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y PyTorch `.pth` original |
| Shape de entrada/salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (T x C x H x W) |
| FLOPs | 6,88 G |
| FPS (referencia OpenSTL) | 581 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder que comprime la secuencia temporal de entrada en una representacion latente, un translator que modela la dinamica temporal y un decoder que reconstruye los frames futuros. En esta variante, el encoder se sustituye por un Swin Transformer, lo que introduce atencion por ventanas con jerarquia espacial sobre los mapas de 32 x 64 celdas. La entrada es un tensor de 12 frames con un canal (humedad relativa) y la salida son 12 frames del mismo canal y resolucion.

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench 5.625 grados, derivado de reanalisis ERA5 del Copernicus Climate Change Service (Rasp et al., JAMES 2020). No se documenta en la informacion disponible el numero exacto de tokens o muestras, la composicion del dataset ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion principal es el uso de Swin como encoder dentro de SimVP para capturar dependencias espaciales multi-escala en campos meteorologicos. El checkpoint publicado es una copia bit-identica del oficial; las metricas no se han re-evaluado.

## Capacidades

- Prediccion espacio-temporal de humedad relativa a 5.625 grados: dado un cubo de 12 x 1 x 32 x 64, genera los 12 frames siguientes.
- Modelado de dinamica fisica atmosferica a corto plazo (nowcasting a 12 horas).
- Procesamiento de secuencias de video meteorologico con encoder Swin (atencion por ventanas).
- Inferencia por lotes en CPU y GPU (forward pass verificado en CPU con OpenSTL v0.3.0).
- Integracion con el ecosistema OpenSTL: carga estricta desde `config.json` y `openstl_hub.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente numerico de vision.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Nowcasting de humedad relativa a 12 horas: el modelo recibe las ultimas 12 horas de campos ERA5 regrillados y emite una prediccion de 12 horas, util para estudios de validacion de modelos fisicos frente a baselines de deep learning.
- Benchmarking de metodos espacio-temporales: sirve como baseline SimVP+Swin con metricas publicadas (MSE 31,332; MAE 3,776; RMSE 5,597) para comparar nuevos metodos en OpenSTL.
- Investigacion en prevision meteorologica con ERA5: permite reproducir experimentos de la release `weather-5-625-weights` sin depender del `.pth` original, gracias a la copia safetensors y al script de carga.
- Prototipado rapido en estaciones de trabajo modestas: con 12,42 M de parametros y 6,88 G FLOPs, cabe en GPU de consumo y permite iterar sobre pipelines de datos sin grandes recursos.
- Educacion y docencia en aprendizaje espacio-temporal: ejemplo compacto y reproducible de SimVP con encoder Swin para cursos de vision por video o meteorologia computacional.
- Validacion de pipelines de datos climaticos: util para comprobar la cadena de regrillado, normalizacion y carga de tensores ERA5 antes de escalar a modelos mayores.
- Generacion de visualizaciones comparativas ground truth vs prediccion (el repo incluye un GIF de ejemplo) para comunicacion cientifica.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 12,42 M | 6,88 G | 581 | 31,332 | 3,776 | 5,597 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, frente a otros metodos de OpenSTL en la misma tarea) mas alla de esta fila.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,42 M de parametros en fp32 el peso ocupa aproximadamente 50 MB, y el forward pass de un lote pequeno cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero validas para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU (forward pass verificado en CPU).
- Opciones de despliegue: inferencia directa con PyTorch y OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: FPS de referencia 581 segun OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints comparables (por ejemplo, otras variantes de OpenSTL en WeatherBench 5.625 grados) con parametros, contexto y metricas verificables. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo predice humedad relativa a 5.625 grados; no es extrapolable a otras variables, resoluciones ni tareas sin reentrenamiento.
- Entrada y salida fijas: 12 x 1 x 32 x 64; no admite ventanas de contexto variables.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes: como todo modelo de forecasting, puede producir campos suavizados o irreales en regimenes extremos.
- Sesgos derivados de los datos: entrenado sobre ERA5 regrillado, hereda los sesgos del reanalisis y de la resolucion 5.625 grados; no representa fenomenos de escala fina.
- Restricciones de licencia: el codigo y el checkpoint son Apache-2.0, pero los datos ERA5 tienen su propia licencia de Copernicus, que puede restringir ciertos usos derivados.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Requiere la rama `OpenSTLv0.3.0` y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_swin_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
