# bshepp/umwelt-trek-carrier_C0.03

## Resumen

`umwelt-trek-carrier_C0.03` es un clasificador de regresion logistica publicado por `bshepp` dentro del proyecto de investigacion de sensado *Silicon Dreaming* (linea umwelt-trek). A partir de variables extraidas de los sensores de un portatil (espectros de microfono, recuentos y hashes de Bluetooth y WiFi, barridos de radio, calidad de GPS, caja IMU y placa de luz), el modelo asigna cada minuto de actividad a una de cuatro clases de ubicacion o estado del portatil: `desk`, `bag-carried`, `bag-at-rest` y `vehicle`.

El modelo no es una red neuronal ni un modelo de lenguaje: es una regresion logistica con 478 columnas estandarizadas de entrada, pesos y un factor de calibracion post-hoc, empaquetado como `model.json` y `calib.json` para uso con la libreria `sklearn` del proyecto. Se entreno sobre 40.876 minutos anotados procedentes de 36 dias locales de un unico portatil y una unica persona, evaluado con validacion leave-one-local-day-out, y se publica principalmente como demostracion metodologica con sus metricas honestas.

Su relevancia es acotada pero clara para quien investigue sensado de contexto en el propio dispositivo: muestra un pipeline completo de extraccion de caracteristicas, entrenamiento con clases desbalanceadas, calibracion de temperatura y evaluacion por dias no vistos, con todos los datos de entrenamiento privados y sin identificadores de dispositivos ni de personas. No esta pensado como detector general para otro hardware distinto del de su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (clasificador lineal multiclase) con calibracion post-hoc por temperatura |
| Parametros totales | 478 caracteristicas de entrada con coeficientes por clase mas intercepto (cuenta exacta de parametros no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo secuencial; cada prediccion corresponde a un minuto) |
| Tipos de cuantizacion | No disponible (pesos en JSON de punto flotante) |
| Idiomas soportados | No disponibles (el modelo no procesa texto ni audio en bruto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `model.json` y `calib.json`, cargables con `sklearn` del proyecto umwelt-trek |

Datos adicionales de la model card: generacion `2026-11-06T0815Z`, entradas de 478 columnas estandarizadas (`names` en `model.json`), hiperparametro C = 0.03, sin prefijos excluidos ni grupos eliminados, indicadores de presencia conservados con presencia dropout de 0.0, 40.876 minutos puntuados sobre 36 dias reservados.

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica entrenada sobre 478 columnas estandarizadas derivadas de sensores. La prediccion se define como `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` sobre las columnas nombradas, seguida de un mapa de calibracion por escalado de temperatura con `T = 1.7153917971817878`, ajustado leave-one-day-out sobre las creencias de los dias reservados. Una entrada ausente se contabiliza como 0 despues de la estandarizacion. El conjunto de datos de entrenamiento es privado y no se publica; solo se libera el paquete de pesos y el codigo del proyecto.

El entrenamiento empleo 40.876 minutos anotados en 36 dias locales (del 24 de septiembre de 2026 al 5 de noviembre de 2026) sobre un unico portatil, un unico conjunto de sensores y los dias de una sola persona. La evaluacion es leave-one-local-day-out, con el parametro de regularizacion `C = 0.03` y balanceo de clases. Una peculiaridad tecnica relevante: 15 entradas de esta linea nunca variaron durante el entrenamiento y tienen `sd = 0` en `model.json`; el cargador debe tratar un `sd` nulo como 1 para que esas entradas no aporten peso. El autor indica que se corregira en la siguiente publicacion.

Sobre el tratamiento de datos: el sensado es solo de recepcion; los dispositivos Bluetooth y WiFi entran unicamente como recuentos, estadisticas de senal y hashes con sal, nunca como identificadores; no se almacenan audio ni imagenes, solo espectros y resumenes de color; no aparecen coordenadas, nombres de lugar ni personas en los modelos, las puntuaciones ni la tarjeta.

## Capacidades

- Clasificacion por minuto de la ubicacion o estado del portatil en cuatro clases: `desk`, `bag-carried`, `bag-at-rest` y `vehicle`.
- Fusion multisensor: combina espectros de microfono, recuentos y hashes de Bluetooth y WiFi, barridos de radio, calidad de GPS, caja IMU y placa de luz.
- Manejo de entradas ausentes mediante imputacion a 0 tras el escalado.
- Calibracion probabilistica de las salidas (escalado de temperatura ajustado fuera de muestra).
- Indicadores de presencia de sensor conservados como caracteristicas.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue, modo de pensamiento, vision o audio: no disponibles, no forman parte del modelo.

## Casos de uso

- Investigacion en sensado de contexto en dispositivo: usar la linea como referencia reproducible para comparar metodos de extraccion de caracteristicas y calibracion dentro del marco umwelt-trek, ejecutando el pipeline sobre el conjunto inventado que acompana al repositorio.
- Registro de tiempo de portatil en escritorio frente a transporte: en el entorno del propio autor, el modelo permite segmentar minutos de uso en escritorio, transporte en mochila o vehiculo para analisis retrospectivo de habitos de trabajo, siempre con los datos de su portatil concreto.
- Demostracion de evaluacion honesta por dias no vistos: sirve como ejemplo didactico de validacion leave-one-local-day-out con cobertura declarada (36 de 36 dias, 40.876 de 45.770 minutos) y comparacion frente a un predictor constante.
- Prototipo de calibracion probabilistica de clasificadores desbalanceados: el flujo `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` con escalado posterior de temperatura es directamente reutilizable para ilustrar como bajar el log-loss de 0.253 a 0.210 frente a 0.299 del predictor constante.
- Base para reproducir el proyecto con datos propios: el repositorio Apache-2.0 incluye el formato de registro, el extractor y un conjunto inventado, de modo que un equipo puede entrenar una linea equivalente con su propio hardware y comparar su metodologia con la de esta publicacion.
- Analisis de fusion de sensores en el borde: la combinacion de radios, IMU y luz con solo recepcion y anonimizacion por hashes sirve de plantilla de diseno para pipelines de sensado que deban evitar identificadores personales.

## Benchmarks y rendimiento

Resultados sobre dias reservados (leave-one-local-day-out, 36 dias, 40.876 minutos puntuados):

| Metrica | Valor |
|---|---|
| Accuracy global | 0.951 (clase mayoritaria 0.931) |
| Log-loss sin calibrar | 0.253 |
| Log-loss con calibracion (T = 1.7153917971817878) | 0.210 |
| Log-loss de predictor constante | 0.299 |

Precision y recall por clase:

| Clase | n | Precision | Recall |
|---|---|---|---|
| bag-at-rest | 880 | 0.07 | 0.06 |
| bag-carried | 1898 | 0.81 | 0.83 |
| desk | 38057 | 0.98 | 0.98 |
| vehicle | 41 | 0.23 | 0.34 |

Cobertura: 36 de 36 dias locales de la tabla y 40.876 de 45.770 minutos. El propio autor senala que el accuracy global esta dominado por la clase `desk` y que el rendimiento en `bag-at-rest` y `vehicle` es bajo, por lo que la cifra global no debe leerse como rendimiento equilibrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es una regresion logistica sobre 478 columnas y se ejecuta en CPU.
- GPU recomendadas: no disponible; no requiere GPU. La inferencia es inmediata en cualquier CPU que ejecute el modulo `umwelt_trek.predict`.
- Cabe en consumer GPU: si, y tambien en CPU sin aceleracion.
- Opciones de despliegue: linea de comandos del proyecto (`python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`) y carga directa de `model.json`/`calib.json` con la libreria `sklearn`. vLLM, llama.cpp, Ollama y TGI no son aplicables.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el calculo es una operacion matricial de una fila por 478 columnas por minuto de actividad.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables de la misma categoria (clasificadores lineales de estado del portatil por sensado de contexto) en la informacion disponible. Las alternativas de modelos de lenguaje o vision no son comparables en parametros, contexto, licencia ni disponibilidad dentro de este documento.

## Limitaciones y advertencias

- Entrenado sobre un unico portatil, un unico conjunto de sensores y los dias de una unica persona; el autor indica expresamente que se publica para mostrar un metodo y sus puntuaciones honestas, no como detector para otro hardware.
- El accuracy global de 0.951 es enganoso por el desbalance extremo de clases: `desk` supone 38.057 de los 40.876 minutos y la clase mayoritaria ya alcanza 0.931. En `bag-at-rest`, precision 0.07 y recall 0.06; en `vehicle`, precision 0.23 y recall 0.34; con n = 41 en vehiculo y n = 880 en mochila en reposo.
- Las entradas no pueden usarse en bruto: el modelo solo es operable con el extractor de caracteristicas del proyecto, que acompana al repositorio.
- 15 entradas nunca variaron en entrenamiento y tienen `sd = 0` en `model.json`; si se carga sin sustituir ese cero por 1 se produce una division por cero. El cargador del autor ya lo corrige.
- Los datos de entrenamiento, la tabla por minuto y las creencias son privados y no se publican, por lo que no es posible auditar el conjunto de datos ni reproducir los entrenamientos exactos.
- Restricciones de licencia: los pesos se publican bajo CC-BY-4.0, lo que permite uso comercial con atribucion; el codigo del repositorio asociado usa Apache-2.0.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del dominio del autor; cualquier uso distinto del portatil y del entorno original debe tratarse como no validado.
- Las etiquetas provienen del registro manual del autor sobre donde estaba el portatil, de modo que los errores de anotacion y la definicion de clases no son independientes de esa fuente.
- El reconocimiento de la contribucion de `@Twu31` fue sobre el reporte de resultados; esa persona no valido de forma independiente los modelos ni los datos.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreinterpretar las probabilidades calibradas fuera de las clases dominantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshepp/umwelt-trek-carrier_C0.03
- Repositorio del proyecto: https://github.com/bshepp/umwelt-trek
- Documentacion del codigo (CODE.md): https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Articulo sobre los modelos umwelt-trek: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Perfil del contribuidor de feedback: https://huggingface.co/Twu31
