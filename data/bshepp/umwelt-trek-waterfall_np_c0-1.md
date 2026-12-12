# bshepp/umwelt-trek-waterfall_np_C0.1

## Resumen

`bshepp/umwelt-trek-waterfall_np_C0.1` es una "linea de escena" del proyecto de investigacion umwelt-trek, desarrollado por Silicon Dreaming. No es un modelo de lenguaje: es un clasificador binario por minuto construido como una regresion logistica con balanceo de clases sobre los sensores de un portatil (microfonos convertidos en espectros, recuentos de dispositivos Bluetooth y WiFi, barridos de radio, calidad de GPS, una caja IMU y una placa de luz). El objetivo concreto es detectar los minutos en los que el portatil atraviesa una cascada, etiquetados manualmente por el autor.

El modelo se evalua con validacion leave-one-local-day-out sobre 1.870 minutos y 18 dias reservados, y publica sus puntuaciones honestas: AUC 0,831, log-loss 0,179 antes de calibracion y 0,113 tras aplicar escalado de Platt. El propio autor advierte de que el calibrador no supera al predictor constante, por lo que la salida debe interpretarse como ranking y no como probabilidad calibrada.

Lo relevante aqui no es el rendimiento, sino la metodologia: fusion de sensores de bajo coste, tratamiento cuidadoso de la privacidad (solo recuentos, hashes con sal y resumenes de color, nunca audio ni coordenadas) y una publicacion explicita de cobertura y limitaciones. El paquete es un "seed packet" del zoo del proyecto y solo es utilizable junto con el extractor de caracteristicas del repositorio, que no se distribuye con el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica con balanceo de clases (scikit-learn) |
| Parametros totales | 444 coeficientes mas intercept y dos parametros de calibracion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por minuto) |
| Tipos de cuantizacion | no disponible (pesos en JSON de precision completa) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.json` y `calib.json` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica lineal sobre 444 columnas estandarizadas. La inferencia se define explicitamente en la model card como `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` seguida de un mapa de calibracion. Las entradas son caracteristicas derivadas de sensores: espectros de microfono, recuentos y conjuntos con hash de dispositivos Bluetooth y WiFi, barridos de radio, indicadores de calidad de GPS, una caja IMU y una placa de luz. Se excluyeron los prefijos `sys_` y `usb_`, se descartaron los indicadores de presencia y se aplico un dropout de presencia de 0,5 con regularizacion C = 0,1.

El entrenamiento se realizo sobre datos privados no publicados de un unico portatil, un unico conjunto de sensores y los dias de una sola persona. La evaluacion es leave-one-local-day-out sobre 18 dias reservados y 1.870 minutos, con 31 positivos repartidos en 8 episodios. La calibracion post-hoc es escalado de Platt con parametros `a = 0,3909933723518483` y `b = -1,8998307032615567`, ajustado tambien leave-one-day-out. Quince entradas nunca variaron durante el entrenamiento y tienen `sd` cero en `model.json`; el cargador las trata como `sd = 1` para que no aporten peso.

## Capacidades

- Clasificacion binaria por minuto de escenas de un portatil en movimiento, con salida de probabilidad transformada por el calibrador.
- Fusion de sensores heterogeneos: audio espectral, radio (Bluetooth y WiFi), GPS, IMU y luz.
- Manejo de entradas ausentes: un valor faltante cuenta como 0 tras el escalado.
- Funciona como ranker: ordena minutos por verosimilitud de corresponder a una cascada.
- No genera texto, no razona, no ejecuta codigo, no procesa vision ni audio de forma generativa.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no aplica.
- Capacidad especial: ninguna mas alla de la clasificacion tabular; no hay modo de pensamiento ni modalidades adicionales.

## Casos de uso

- Investigacion en sensing pasivo: sirve como referencia reproducible para comparar tecnicas de fusion de sensores de bajo coste en un portatil, ya que el codigo de extraccion, entrenamiento y calibracion esta publicado.
- Deteccion de contexto acustico en movilidad: el modelo identifica minutos de trayecto con presencia de cascada a partir de espectros de microfono, util para estudios de paisaje sonoro urbano.
- Prototipado de asistentes sensibles al contexto: un sistema podria usar el ranking de minutos para activar o desactivar funciones cuando el usuario camina cerca de un entorno con agua en movimiento.
- Auditoria de privacidad en pipelines de sensores: el proyecto demuestra como agregar Bluetooth y WiFi como recuentos y hashes con sal sin almacenar identificadores, lo que sirve de plantilla para disenos que cumplan con minimizacion de datos.
- Evaluacion metodologica: el modelo documenta cobertura (18 de 36 dias, 1.870 de 45.770 minutos) y calibracion por bins, lo que lo convierte en un ejemplo didactico de reporte honesto de resultados en ML aplicado.
- Base para transferencia a nuevo hardware: el autor plantea puntuar la linea congelada en dias nuevos por separado de cualquier reentrenamiento, lo que permite estudiar degradacion por dominio en sensores.

## Benchmarks y rendimiento

| Metrica | Valor | Predictor constante |
|---|---|---|
| AUC | 0,831 | no disponible |
| Log-loss (pre-calibracion) | 0,179 | 0,084 |
| Log-loss (post-calibracion) | 0,113 | 0,084 |
| Brier | 0,0417 | 0,0163 |
| Positivos | 31 | no disponible |
| Episodios | 8 | no disponible |
| Minutos evaluados | 1.870 | no disponible |
| Dias reservados | 18 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo son unos pocos KB en JSON y se ejecuta en CPU.
- GPU recomendadas: no se necesita GPU; cualquier CPU sirve.
- Cabe en cualquier GPU consumer y en cualquier portatil, incluidos sistemas embebidos.
- Opciones de despliegue: el repositorio `umwelt-trek` (MIT) con `python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`; tambien es trivial reimplementarlo con scikit-learn o NumPy.
- Latencia y throughput: no disponibles de forma explicita; al ser una multiplicacion matriz-vector de 444 dimensiones, la inferencia es del orden de microsegundos por minuto en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares de escena sobre sensores de portatil con licencia abierta y evaluacion leave-one-day-out publicada).

## Limitaciones y advertencias

- Entrenado con un unico portatil, un unico conjunto de sensores y los dias de una sola persona; no es un detector generalizable a otro hardware.
- El calibrador no supera al predictor constante en log-loss; el autor recomienda usar el ranking y no el valor de probabilidad.
- Los datos de entrenamiento, la tabla por minuto y las creencias del modelo son privados y no se publican.
- El paquete solo es usable con el extractor de caracteristicas del proyecto, que aun no se ha publicado ("follows when it is scrubbed").
- Quince entradas tienen `sd` cero en `model.json`; el cargador las corrige a 1, pero una implementacion propia debe replicar ese comportamiento para obtener resultados equivalentes.
- La cobertura es parcial: 18 de 36 dias y 1.870 de 45.770 minutos; los negativos solo incluyen minutos en los que el portatil se llevaba encima, de modo que el modelo no se ha evaluado en reposo.
- Riesgo de sesgo por la composicion del dataset (una persona, un entorno geografico y temporal acotado).
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero la ausencia de datos y de extractor limita su aplicacion practica fuera del proyecto.
- No debe presentarse como detector de cascadas listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshepp/umwelt-trek-waterfall_np_C0.1
- Repositorio del proyecto: https://github.com/bshepp/umwelt-trek
- Documentacion del codigo: https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Articulo y discusion del proyecto: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Perfil del revisor citado: https://huggingface.co/Twu31
