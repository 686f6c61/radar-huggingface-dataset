# bshepp/umwelt-trek-waterfall_np_C0.1

## Resumen

`umwelt-trek-waterfall_np_C0.1` es una linea de modelo escena reproducida por un minuto del proyecto de investigacion **Silicon Dreaming**, publicada por el autor `bshepp`. Se trata de una regresion logistica con clases balanceadas sobre 444 columnas estandarizadas derivadas de los sensores de un portatil (espectros de microfono, recuentos y conjuntos con hash de Bluetooth y WiFi, barridos de radio, calidad de GPS, caja IMU y placa de luz). El modelo se plantea como una "linea de escena" dentro del zoo de modelos del proyecto *#umwelt-trek*: dado un minuto de lectura de sensores, asigna una probabilidad calibrada de que en ese minuto haya ocurrido un "paso de cascada" (waterfall pass), etiquetado manualmente por el autor.

El objetivo practico es infundir una senal de contexto ambiental en un sistema personal (lo que el autor llama *scene model*): no un detector generico, sino una manera de ensenar a un portatil a reconocer patrones sensoriales de sus propios trayectos. La relevancia tecnica esta en la metodologia y en la honestidad de la evaluacion (validacion leave-one-local-day-out sobre 18 dias de 36, cobertura explicita, calibracion post-hoc con *platt scaling*), no en el rendimiento bruto: el propio autor advierte que el modelo es un ranker, no un predictor de probabilidades mejor que una constante.

La arquitectura es un clasificador lineal `sklearn` (no una red neuronal ni un transformer), con 444 caracteristicas estandarizadas y muy pocos parametros (444 coeficientes mas un intercepto). Los datos de entrenamiento son privados y no se publican; la *model card* aclara que el paquete solo es utilizable con el extractor de caracteristicas del proyecto, incluido en el repositorio `umwelt-trek`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn) sobre 444 columnas estandarizadas |
| Parametros totales | 444 coeficientes + 1 intercepto (no MoE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo por minuto, no de contexto) |
| Tipos de cuantizacion | no disponible (pesos del modelo en JSON) |
| Idiomas soportados | no disponibles (no aplica: modelo sensorial numerico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.json` + `calib.json`; vector `coef` y parametros `mu`, `sd`, `intercept` |

## Arquitectura y entrenamiento

La linea es una regresion logistica con `C=0.1` y **presence dropout 0.5** entrenada con clases balanceadas sobre 444 caracteristicas estandarizadas. Los prefijos `sys_` y `usb_` fueron excluidos y no se descarto ningun grupo de caracteristicas; las *presence flags* se eliminaron del vector de entrada. El numero de minutos etiquetados es 1.870 (de 45.770 posibles) distribuidos en 18 dias locales, correspondientes al periodo 2026-09-24 a 2026-11-05. La evaluacion es leave-one-local-day-out: se entrena dejando fuera un dia completo y se evalua sobre ese dia, con un total de 18 dias *held-out*.

El sesgo de clase es extremo: solo hay 31 minutos positivos y 8 episodios etiquetados manualmente como "waterfall pass". El pipeline incluye una calibracion post-hoc mediante *platt scaling* con parametros `a = 0.3909933723518483` y `b = -1.8998307032615567`, ajustados tambien en leave-one-day-out sobre las creencias del conjunto *held-out*. El autor indica explicitamente que, tras la calibracion, la log-loss pasa de 0,178 a 0,113 pero que **no supera al predictor constante (0,084)**: el modelo debe usarse como ranker, no como estimador bien calibrado de probabilidades. El codigo de entrenamiento, extraccion y prediccion esta en el repositorio `umwelt-trek` bajo Apache-2.0.

## Capacidades

- Prediccion por minuto de la probabilidad de ocurrencia de un evento "paso de cascada" a partir de 444 caracteristicas sensoriales.
- Extraccion de caracteristicas sensoriales: espectros de microfono (sin audio almacenado), recuentos y estadisticas de senal de Bluetooth y WiFi (con hashes salados, sin identificadores), barridos de radio, calidad de GPS, caja IMU y placa de luz.
- Inferencia directa con Python (`model.json` + `calib.json`), sin dependencias de GPU ni de frameworks de deep learning.
- Tratamiento de entradas faltantes: se rellenan con 0 tras el escalado; si `sd` es 0 (15 entradas nunca variaron en entrenamiento), se sustituye por 1.
- Clasificacion binaria con salida calibrada opcional (`p = sigmoid(((x - mu) / sd) @ coef.T + intercept)`, seguida del mapa de calibracion).
- No soporta generacion de texto, codigo, tool calling, agentes, vision ni capacidades multilingues: es un modelo numerico de fusion de sensores.

## Casos de uso

- Deteccion personal de eventos sonoros o ambientales en un portatil: dado un minuto de lectura de microfono (espectros) y del entorno radio, la linea asigna una probabilidad de "waterfall pass" que puede usarse como ranker para priorizar la escucha humana o el archivado de clips en un sistema personal de recuerdo.
- Investigacion en *sensor fusion* de bajo coste: el modelo sirve como linea base reproducible para comparar un clasificador lineal con dropout de presencia frente a alternativas mas complejas (MLP, gradient boosting) sobre el mismo extractor de caracteristicas.
- Deteccion de contexto de trayecto (caminar o desplazarse): el autor restringe los negativos a minutos en los que el portatil era transportado, por lo que la linea es un buen ejemplo de diseno de casos negativos para senales de movilidad.
- Prototipado de "scene models" personales: usar `model.json` y `calib.json` en un script local para obtener una probabilidad calibrada por minuto y umbralizarla segun el coste de falsos positivos.
- Auditoria de privacidad en sensado: el proyecto demuestra un flujo en el que no se almacenan audio ni imagenes, solo espectros y resumenes de color, y en el que Bluetooth/WiFi entran como recuentos y hashes; util como plantilla para disenos de sensado respetuosos con la privacidad.
- Ensenanza de evaluacion honesta en ML aplicado: la *model card* documenta cobertura (1.870/45.770 minutos), dias evaluados (18/36) y la brecha entre log-loss del modelo y del predictor constante, un material didactico excelente para discutir metricas y validacion temporal.
- Integracion en un pipeline de investigacion sobre hardware autonomo: el repositorio `umwelt-trek` incluye el formato de registro y un conjunto de datos inventado para ejecutar el flujo completo con `python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la propia *model card*, evaluados en leave-one-local-day-out (18 dias *held-out*, 1.870 minutos, 31 positivos, 8 episodios):

| Metrica | Valor | Predictor constante | Observaciones |
|---|---|---|---|
| AUC | 0,831 | no disponible | Buen ranking sobre datos del propio autor |
| Log-loss (sin calibrar) | 0,179 | 0,084 | Peor que la constante |
| Log-loss (con *platt scaling*) | 0,113 | 0,084 | Mejora, sigue por detras de la constante |
| Brier | 0,0417 | 0,0163 | Peor que la constante |

Tabla de calibracion (fraccion de positivos por bin de probabilidad):

| Bin p | n | Fraccion positiva |
|---|---|---|
| 0,0-0,1 | 1733 | 0,01 |
| 0,1-0,2 | 54 | 0,02 |
| 0,2-0,3 | 22 | 0,04 |
| 0,3-0,4 | 12 | 0,00 |
| 0,4-0,5 | 13 | 0,15 |
| 0,5-0,6 | 4 | 0,75 |
| 0,6-0,7 | 5 | 0,40 |
| 0,7-0,8 | 6 | 0,17 |
| 0,8-0,9 | 11 | 0,64 |
| 0,9-1,0 | 10 | 0,20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 bytes en GPU; el modelo pesa del orden de 444 coeficientes en JSON y se ejecuta en CPU.
- GPU recomendadas: ninguna; CPU de portatil es suficiente.
- Cabe en cualquier *consumer device*, incluido Raspberry Pi o portatil sin GPU.
- Opciones de despliegue: script Python con `scikit-learn`/NumPy desde el repositorio `umwelt-trek`; no hay *safetensors*, GGUF, vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles formalmente; para 444 operaciones por minuto, el cuello de botella sera la extraccion de caracteristicas sensoriales, no la inferencia.
- Requiere el extractor de caracteristicas del proyecto y el formato de tabla `scene_minutes.csv` descrito en `CODE.md`; sin el extractor, el paquete no es utilizable.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `bshepp/umwelt-trek-waterfall_np_C0.1` | Regresion logistica sklearn | 444 columnas sensoriales | CC BY 4.0 | Publico en HF, datos privados |
| Otras lineas del zoo `umwelt-trek` (no disponibles) | Regresion logistica sklearn | Prefijos excluidos variables | CC BY 4.0 | Publico en HF |
| Clasificadores clasicos sobre features de audio (p. ej., YAMNet + cabeza lineal) | Red preentrenada + clasificador | Embeddings de audio | Apache-2.0 / CC | Publico |
| Modelos de actividad humana (HAR) con IMU (p. ej., DeepConvLSTM) | Red convolucional/recurrente | Series temporales IMU | Apache-2.0 | Codigo publico, pesos variables |

La comparativa carece de modelos directamente equivalentes: no hay modelos publicos de la misma categoria con los mismos 444 inputs, la misma etiqueta de "waterfall pass" ni el mismo extractor. Los datos de comparacion numerica no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Uso previsto**: el autor lo declara explicitamente como una linea de *ranker* (ordenacion) y no como un detector de probabilidades fiables; la log-loss y el Brier con calibracion siguen siendo peores que el predictor constante.
- **Datos privados**: el modelo se entreno sobre datos de una sola persona, un solo portatil y un solo conjunto de sensores; no es transferible a otro hardware ni a otras personas. El propio autor lo publica "para mostrar un metodo y sus puntuaciones honestas", no como detector reusable.
- **Desbalance extremo**: solo 31 positivos y 8 episodios en 18 dias, lo que produce intervalos de confianza muy anchos y calibracion inestable en bins de p alto (por ejemplo, bin 0,7-0,8 con fraccion positiva 0,17 frente a bin 0,8-0,9 con 0,64).
- **Cobertura limitada**: 18 de 36 dias locales y 1.870 de 45.770 minutos; los negativos solo incluyen minutos en que el portatil era transportado, lo que sesga el dominio de aplicacion a trayectos y desplazamientos.
- **Entradas faltantes**: 15 entradas tienen `sd = 0` en `model.json` y se tratan como 1; si se carga sin aplicar ese tratamiento, el resultado es incorrecto. Este defecto esta documentado y se corregira en la siguiente publicacion.
- **Dependencia del extractor**: sin el script de extraccion del repositorio `umwelt-trek`, el modelo no se puede ejecutar; no hay *pipeline* estandar de Hugging Face ni *inference widget*.
- **Licencia**: CC BY 4.0 permite uso comercial con atribucion, pero la ausencia de datos de entrenamiento impide reproducir o auditar el entrenamiento completo.
- **Sesgos**: al ser un modelo personal, hereda los sesgos del entorno, rutas y patrones sensoriales del autor; la etiqueta "waterfall pass" es una anotacion manual subjetiva.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto; el riesgo equivalente es una probabilidad calibrada engañosa cuando el modelo opera fuera de su dominio de entrenamiento.

## Enlaces

- [Hugging Face: bshepp/umwelt-trek-waterfall_np_C0.1](https://huggingface.co/bshepp/umwelt-trek-waterfall_np_C0.1)
- [Repositorio umwelt-trek (Apache-2.0)](https://github.com/bshepp/umwelt-trek)
- [CODE.md: descripcion del pipeline y formato de datos](https://github.com/bshepp/umwelt-trek/blob/main/CODE.md)
- [Articulo del autor: umwelt-trek models (blog de Hugging Face)](https://huggingface.co/blog/bshepp/umwelt-trek-models)
- [Perfil de @Twu31 en Hugging Face (feedback sobre cobertura y evaluacion)](https://huggingface.co/Twu31)
