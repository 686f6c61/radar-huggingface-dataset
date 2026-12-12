# bshepp/umwelt-trek-carrier_C0.03

## Resumen

`bshepp/umwelt-trek-carrier_C0.03` es una linea de clasificacion por minuto dentro del proyecto de investigacion umwelt-trek de Silicon Dreaming. No es un modelo de lenguaje ni una red neuronal: es una regresion logistica multinomial con balanceo de clases, serializada como artefacto de scikit-learn, que clasifica el minuto de uso de un portatil en una de cuatro categorias de escena (desk, bag-carried, bag-at-rest, vehicle) a partir de 478 columnas estandarizadas derivadas de los sensores propios del equipo (espectros de microfono, recuentos y conjuntos hasheados de Bluetooth y WiFi, barridos de radio, calidad de GPS, una caja IMU y una placa de luz).

El modelo resuelve un problema de sensor fusion y reconocimiento de contexto local: inferir donde esta el portatil sin almacenar audio, imagenes ni identificadores. Es relevante como ejemplo metodologico de evaluacion honesta, ya que el autor publica las puntuaciones held-out con validacion leave-one-local-day-out sobre 36 dias y 40.876 minutos anotados manualmente, ademas de un mapa de calibracion post-hoc con temperatura ajustada.

La linea `carrier_C0.03` corresponde a una generacion concreta del zoo de modelos del proyecto (generacion `2026-11-06T0815Z`), con hiperparametro de regularizacion C=0.03. El modelo es un paquete de semillas reproducible, pero solo es utilizable junto al extractor de caracteristicas del proyecto, que no se incluye en el repositorio de Hugging Face. El entrenamiento se realizo sobre datos privados de un unico portatil y una unica persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial con balanceo de clases (scikit-learn) |
| Parametros totales | 478 coeficientes por clase mas interceptes (no se especifica el numero exacto de clases activas en la serializacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por minuto, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (pesos en JSON, precision flotante nativa) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | JSON (`model.json` para coeficientes y `calib.json` para calibracion) |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica lineal sobre 478 caracteristicas estandarizadas, con un hiperparametro de regularizacion C=0.03 (regularizacion relativamente fuerte). La inferencia se define explicitamente en la model card como `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` seguida de un mapa de calibracion. Los valores ausentes se tratan como 0 tras el escalado. Quince entradas nunca variaron durante el entrenamiento y tienen `sd` 0 en `model.json`; el loader oficial las trata como `sd` 1, de modo que no aportan peso.

El entrenamiento se realizo sobre una tabla privada de minutos con etiquetas derivadas del registro manual del autor sobre la ubicacion del portatil. La evaluacion es leave-one-local-day-out: 36 dias held-out (del 2026-09-24 al 2026-11-05) y 40.876 minutos puntuados de 45.770 disponibles. Se aplico calibracion post-hoc mediante temperature scaling con T=1.7153917971817878, ajustada tambien leave-one-day-out. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos. La innovacion metodologica destacable es la trazabilidad de la cobertura: cada linea del zoo reporta que dias y minutos entran en el denominador, y el autor distingue explicitamente la evaluacion de la linea congelada en dias nuevos del reentrenamiento.

## Capacidades

- Clasificacion de escena por minuto en cuatro clases: desk, bag-carried, bag-at-rest y vehicle.
- Fusion de sensores heterogeneos: espectros de microfono, recuentos y conjuntos hasheados de Bluetooth y WiFi, barridos de radio, calidad de GPS, IMU y placa de luz.
- Salida probabilistica calibrada (log-loss 0.210 frente a 0.253 sin calibrar y 0.299 del predictor constante).
- Tratamiento robusto de entradas ausentes (se imputan como 0 tras escalado).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues, de vision, audio generativo ni modo thinking.
- No es un detector generalizable: esta entrenado sobre un unico portatil, un unico conjunto de sensores y los dias de una unica persona.

## Casos de uso

- Investigacion metodologica en reconocimiento de contexto: sirve como referencia reproducible para comparar tecnicas de calibracion y validacion leave-one-day-out en modelos de sensores, ya que el autor publica las puntuaciones honestas y el mapa de calibracion.
- Prototipado de clasificadores de escena en portatiles: un equipo de investigacion puede reutilizar el pipeline del repositorio umwelt-trek (MIT) para entrenar su propia linea con sus sensores y comparar contra esta.
- Analisis de privacidad en sensing pasivo: el modelo demuestra que se puede inferir contexto (portatil en mochila, en mesa, en vehiculo) sin almacenar audio, imagenes ni identificadores, usando solo espectros, recuentos y hashes salados.
- Benchmark de cobertura de datos: la seccion Coverage documenta que 36 de 36 dias y 40.876 de 45.770 minutos estan puntuados, lo que sirve como plantilla para reportar cobertura en estudios longitudinales.
- Docencia en machine learning aplicado: ejemplo de regresion logistica con desbalanceo severo de clases (38.057 minutos de desk frente a 41 de vehicle) y de como reportar precision y recall por clase en lugar de solo accuracy.
- Auditoria de calibracion: el par de ficheros `model.json` y `calib.json` permite reproducir el efecto de temperature scaling sobre las probabilidades, util para estudiar el impacto de la calibracion en clases minoritarias.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (36 dias, 40.876 minutos):

| Metrica | Valor |
|---|---|
| Accuracy global | 0.951 |
| Accuracy de la clase mayoritaria | 0.931 |
| Log-loss sin calibrar | 0.253 |
| Log-loss calibrado (T=1.715) | 0.210 |
| Log-loss del predictor constante | 0.299 |

Rendimiento por clase:

| Clase | n | Precision | Recall |
|---|---|---|---|
| bag-at-rest | 880 | 0.07 | 0.06 |
| bag-carried | 1.898 | 0.81 | 0.83 |
| desk | 38.057 | 0.98 | 0.98 |
| vehicle | 41 | 0.23 | 0.34 |

El accuracy global esta dominado por la clase desk; las clases minoritarias (bag-at-rest y vehicle) tienen rendimiento muy bajo. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo es una regresion logistica serializada en JSON de 478 columnas.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en CPU de portatil; el cuello de botella es el extractor de caracteristicas de sensores, no el modelo.
- Opciones de despliegue: Python con scikit-learn y el paquete `umwelt_trek` del repositorio del proyecto; comando `python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una multiplicacion matricial de 478 dimensiones, la latencia por minuto es despreciable frente a la extraccion de caracteristicas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umwelt-trek carrier_C0.03 | Regresion logistica tabular | 478 caracteristicas | no aplica | cc-by-4.0 | Hugging Face (pesos) y GitHub (codigo MIT) |
| Alternativas de clasificacion de contexto con sensores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. El propio autor indica que la linea se publica para mostrar un metodo y sus puntuaciones honestas, no como detector para otro hardware.

## Limitaciones y advertencias

- Entrenado sobre un unico portatil, un unico conjunto de sensores y los dias de una unica persona; no generaliza a otro hardware ni a otros usuarios.
- El accuracy global de 0.951 es enganoso: la clase mayoritaria ya alcanza 0.931 y las clases minoritarias tienen precision y recall muy bajos (bag-at-rest 0.07/0.06; vehicle 0.23/0.34).
- Requiere el extractor de caracteristicas del proyecto, que no esta incluido en el repositorio de Hugging Face; sin el, los pesos no son utilizables.
- Quince entradas tienen `sd` 0 en `model.json`; el autor advierte que deben tratarse como 1 y que se corregira en la proxima publicacion.
- Los datos de entrenamiento, la tabla por minuto y las creencias calibradas son privados y no se publican.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el sentido de que el modelo puede asignar probabilidad alta a clases incorrectas en escenas no representadas en el entrenamiento.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero el modelo no esta pensado para produccion como detector.
- El sensing es receive-only y los dispositivos Bluetooth y WiFi entran solo como recuentos, estadisticas de senal y hashes salados; no se almacenan audio, imagenes, coordenadas ni nombres de personas.
- La validacion leave-one-day-out no cubre cambios de hardware ni estacionalidad mas alla de los 36 dias evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshepp/umwelt-trek-carrier_C0.03
- Repositorio del proyecto: https://github.com/bshepp/umwelt-trek
- Documentacion del codigo: https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Articulo del proyecto: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Perfil del autor del feedback: https://huggingface.co/Twu31
