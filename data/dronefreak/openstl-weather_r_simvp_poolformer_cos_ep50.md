# dronefreak/OpenSTL-weather_r_simvp_poolformer_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_poolformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. Concretamente, el modelo predice la humedad relativa a resolucion de 5.625 grados y horizontes de 12 a 12 horas: recibe 12 fotogramas de entrada de forma 1 x 32 x 64 y genera los 12 fotogramas siguientes de la misma forma. No es un modelo de lenguaje: es un modelo de vision por video aplicado a campos meteorologicos en rejilla.

La arquitectura combina SimVP (un meta-aprendiz metaformer de prediccion espacio-temporal) con un backbone PoolFormer como extractor de caracteristicas espaciales. El checkpoint tiene 9,99 millones de parametros, 5,61 GFLOPs por inferencia y alcanza 722 FPS segun la documentacion de OpenSTL (no re-medidos en este repo). Se entreno durante 50 epocas con un scheduler coseno.

Este repositorio es un espejo no oficial del peso `weather_r_simvp_poolformer_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un loader (`openstl_hub.py`) y un `config.json` reconstruido a partir del log de entrenamiento. Su relevancia es practica: facilita la carga del checkpoint con `huggingface_hub` y `safetensors` sin depender de la descarga manual de releases de GitHub, manteniendo trazabilidad con el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (metaformer espacio-temporal) |
| Parametros totales | 9.985.313 (9,99 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 12 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch `.pth` |
| Forma de entrada/salida | 12 x 1 x 32 x 64 (in) / 12 x 1 x 32 x 64 (out) |
| FLOPs por inferencia | 5,61 G |
| FPS reportados | 722 |
| Epocas de entrenamiento | 50, scheduler coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion espacio-temporal que separa la extraccion de caracteristicas espaciales de la modelizacion temporal. En esta variante, el extractor espacial es un PoolFormer, una arquitectura tipo metaformer que sustituye la atencion por pooling y resulta computacionalmente barata. El modulo temporal de SimVP opera sobre las representaciones espaciales para producir los fotogramas futuros. La entrada es una secuencia de 12 observaciones de humedad relativa en rejilla de 32 x 64 celdas (resolucion angular de 5.625 grados) y la salida es la prediccion de los 12 pasos siguientes, es decir, un horizonte de 12 horas.

El entrenamiento se realizo sobre WeatherBench, el benchmark de prediccion meteorologica basado en reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a la resolucion indicada. Se usaron 50 epocas con un scheduler de learning rate coseno. La model card no detalla el numero de tokens ni la composicion exacta del split, mas alla de la referencia al dataset WeatherBench (Rasp et al., JAMES 2020). No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision cientifica.

## Capacidades

- Prediccion espacio-temporal de campos de humedad relativa en rejilla regular (32 x 64) a horizonte de 12 horas.
- Generacion de secuencias de video meteorologico (12 fotogramas de salida a partir de 12 de entrada).
- Inferencia rapida: 722 FPS reportados y 5,61 GFLOPs por forward, adecuada para barridos y ensembles.
- Carga estricta verificada con OpenSTL v0.3.0 y forward en CPU funcional.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del dominio meteorologico.

## Casos de uso

- Prediccion operativa de humedad relativa a corto plazo: el modelo genera las 12 horas siguientes de humedad a partir de las 12 anteriores, util para nowcasting en regiones con rejilla de 5.625 grados y para alimentar productos de visualizacion meteorologica.
- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible de SimVP + PoolFormer para comparar con otros metodos (ConvLSTM, PredRNN, Earthformer) sobre el mismo split de WeatherBench.
- Ensemble de pronosticos: gracias a sus 722 FPS y 5,61 GFLOPs, se pueden lanzar multiples pasadas con perturbaciones de entrada para estimar incertidumbre a bajo coste computacional.
- Docencia y prototipado en ciencias del clima: el checkpoint y el loader permiten montar un cuaderno de demostracion que carga el modelo en CPU o GPU modesta y compara prediccion con ground truth usando el GIF incluido.
- Validacion de pipelines de datos ERA5: al ser un modelo pequeno y rapido, se puede usar para comprobar que el preprocesado (remuestreo a 5.625 grados, normalizacion a [0, 1], recorte a 32 x 64) es correcto antes de escalar a modelos mayores.
- Benchmarking de hardware y frameworks: sus dimensiones reducidas lo hacen util para medir throughput de PyTorch, safetensors y OpenSTL en distintas GPUs sin incurrir en costes de memoria elevados.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 9,98 M | 5,61 G | 722 | 31.989 | 3.803 | 5.656 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos sobre el mismo split mas alla de estos valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1, dado el tamano de 9,99 M de parametros y la entrada de 12 x 1 x 32 x 64. Los pesos ocupan aproximadamente 40 MB en fp32.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100. Para maximizar los 722 FPS reportados conviene una GPU con buen ancho de banda, pero el cuello de botella no es la memoria.
- Cabe en GPU de consumo y en CPU: el forward en CPU esta verificado segun la model card.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; el loader `openstl_hub.py` facilita la carga desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 722 FPS reportados por OpenSTL; la latencia por muestra seria del orden de 1,4 ms en el hardware de referencia, aunque no se especifica cual es.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + PoolFormer (este) | 9,99 M | 12 -> 12 fotogramas, 32 x 64 | Humedad relativa WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros checkpoints OpenSTL WeatherBench | no disponible en la informacion | misma ventana | distintas variables y metodos | Apache-2.0 | release `weather-5-625-weights` |
| SimVP original (paper) | no disponible | variable | prediccion espacio-temporal generica | codigo abierto | repositorio OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas con ConvLSTM, PredRNN, Earthformer u otros metodos sobre este mismo split, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice humedad relativa a 5.625 grados y ventana 12 -> 12; no es un modelo general ni un emulador climatico completo.
- Resolucion gruesa: 32 x 64 celdas implica una rejilla muy coarse, inadecuada para prediccion regional o local.
- Horizonte corto: 12 horas de salida; el error acumulado crece rapidamente mas alla de ese horizonte y no se reportan metricas para extensiones.
- Sin evaluacion independiente: las metricas proceden de la documentacion de OpenSTL y no han sido re-medidas en este repositorio.
- Datos de entrenamiento con licencia propia: ERA5 procede de Copernicus y su licencia puede restringir ciertos usos derivados, aunque el codigo y los pesos son Apache-2.0.
- Espejo no oficial: el repositorio no esta afiliado a los autores de OpenSTL; cambios o retirada pueden solicitarse por discussion.
- Sin capacidades linguisticas, de agente ni de tool calling; no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de alucinacion en sentido meteorologico: como todo modelo de prediccion, puede producir campos fisicamente inconsistentes fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_poolformer_cos_ep50
- Repositorio benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no se proporciona URL directa en la model card
