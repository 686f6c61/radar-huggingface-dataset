# bshepp/umwelt-trek-dawn_nolight_C0.03

## Resumen

`umwelt-trek-dawn_nolight_C0.03` es una linea de modelo de escena por minuto perteneciente al proyecto umwelt-trek de Silicon Dreaming, una investigacion de sensing personal que modela el entorno inmediato de un portatil a partir de sus propios sensores. No es un modelo de lenguaje: es una regresion logistica con balanceo de clases implementada en scikit-learn, entrenada para predecir la probabilidad de que un minuto concreto corresponda al amanecer local a partir de 357 columnas estandarizadas derivadas de microfonos (como espectros), recuentos y conjuntos con hash de dispositivos Bluetooth y WiFi, barridos de radio, calidad de GPS, una caja IMU y una placa de luz.

El modelo se publica como "seed packet" exacto del zoo del proyecto, con los datos de entrenamiento privados y no publicados. La evaluacion se realiza con validacion leave-one-local-day-out sobre 13 dias y 13.094 minutos puntuados, con 590 positivos y 10 episodios de amanecer. La relevancia es metodologica: demuestra un pipeline completo de extraccion de caracteristicas, entrenamiento, calibracion post-hoc (temperature scaling con T=2,244) y publicacion de puntuaciones honestas, incluida la advertencia explicita de que el modelo no supera al predictor constante en log-loss.

La linea concreta `dawn_nolight_C0.03` excluye los prefijos de caracteristicas `sys_`, `usb_`, `hue_`, `light_` y `opt_`, descarta los indicadores de presencia y fija el parametro de regularizacion C en 0,03. Es utilizable unicamente con el extractor de caracteristicas del proyecto, que se publicara cuando se limpie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica con balanceo de clases (scikit-learn) |
| Parametros totales | 357 coeficientes mas intercept (358 parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por minuto, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en JSON, sin cuantizacion) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (`model.json` con `names`, `mu`, `sd`, `coef`, `intercept`; `calib.json` con parametros de calibracion) |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica lineal sobre 357 columnas estandarizadas, con balanceo de clases y regularizacion L2 con C=0,03. La inferencia se define explicitamente en la model card como `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` seguida de un mapa de calibracion post-hoc por temperature scaling. Un input ausente se trata como 0 tras el escalado, de modo que un minuto con un sensor caido se puntua igualmente con ese grupo en blanco.

El entrenamiento se realizo sobre datos privados de un unico portatil, un unico conjunto de sensores y los dias de una sola persona. La evaluacion es leave-one-local-day-out sobre 13 dias (del 2026-09-24 al 2026-11-05), con 13.094 minutos puntuados de 45.770 disponibles y 590 positivos. La etiqueta de amanecer se construye a partir de un sensor de luz: el primer minuto del dia local cuya mediana de cinco minutos cruza los 10 lux, con una tolerancia de mas o menos 30 minutos. Solo los dias con sensor de luz adjunto y con registro que cubre el onset contribuyen un amanecer; los 23 dias no puntuados faltan por ausencia del sensor de etiquetado, no por falta de inputs.

La innovacion tecnica destacable no esta en el modelo sino en el protocolo: publicacion del "seed packet" exacto, calibracion fitted leave-one-day-out sobre las creencias held-out, tabla de fiabilidad por bins de probabilidad y declaracion explicita de que la linea no supera al predictor constante en log-loss, por lo que debe usarse el ranking y no el numero.

## Capacidades

- Prediccion binaria por minuto de la probabilidad de amanecer local a partir de senales de sensores de un portatil.
- Fusion de sensores heterogeneos: espectros de microfono, recuentos y conjuntos con hash de Bluetooth y WiFi, barridos de radio, calidad de GPS, caja IMU y placa de luz.
- Puntuacion robusta a sensores ausentes: un grupo de input faltante se rellena con 0 tras el escalado.
- Calibracion post-hoc incluida (temperature scaling con T=2,244).
- Ranking de minutos por probabilidad relativa, apto para ordenar candidatos aunque la probabilidad absoluta no sea fiable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Investigacion metodologica en sensing personal: sirve como referencia reproducible de un pipeline completo de extraccion de caracteristicas, entrenamiento, calibracion y evaluacion leave-one-day-out para quien quiera replicar el metodo en su propio hardware.
- Ranking de minutos candidatos a amanecer en un corpus propio: dado un conjunto de minutos con las mismas 357 columnas, el modelo ordena por probabilidad relativa y permite priorizar la inspeccion manual o el etiquetado con sensor de luz.
- Estudio de fusion de sensores en dispositivos de consumo: permite analizar que grupos de caracteristicas (audio, radio, IMU, luz) aportan senal predictiva en un escenario concreto, comparando lineas del zoo del proyecto con distintos prefijos excluidos y valores de C.
- Docencia y divulgacion sobre calibracion: la tabla de fiabilidad por bins y el aviso de que el ranker no supera al predictor constante constituyen un ejemplo realista de como reportar scores honestos y de por que la calibracion importa.
- Auditoria de privacidad en sensing: el diseno (solo recepcion, dispositivos como recuentos y hashes con sal, sin audio ni imagenes almacenadas, sin coordenadas ni nombres) sirve como plantilla para proyectos que necesiten demostrar minimizacion de datos.
- Prototipado de sistemas de contexto ambiental para portatiles: la linea puede integrarse en un pipeline local que marque minutos del dia con probabilidad relativa alta para disparar acciones (por ejemplo, ajustes de brillo o registro) sin depender de servicios externos.
- Evaluacion de cobertura de hardware: el analisis de los 13 dias puntuados frente a los 36 totales, y de los 10 amaneceres detectados, es un caso practico de como el denominador de evaluacion depende del hardware de etiquetado disponible.

## Benchmarks y rendimiento

| Metrica | Valor | Predictor constante |
|---|---|---|
| AUC | 0,714 | no disponible |
| Log-loss (sin calibrar) | 0,472 | 0,184 |
| Log-loss (calibrado) | 0,330 | 0,184 |
| Brier | 0,0957 | 0,0430 |
| Positivos | 590 | no aplica |
| Episodios | 10 | no aplica |
| Minutos puntuados | 13.094 | no aplica |
| Dias held-out | 13 | no aplica |

Calibracion por bins de probabilidad (fraccion de positivos observada):

| Bin de p | n | Fraccion positiva |
|---|---|---|
| 0,0-0,1 | 6947 | 0,02 |
| 0,1-0,2 | 1760 | 0,03 |
| 0,2-0,3 | 1065 | 0,05 |
| 0,3-0,4 | 962 | 0,06 |
| 0,4-0,5 | 867 | 0,07 |
| 0,5-0,6 | 579 | 0,06 |
| 0,6-0,7 | 323 | 0,12 |
| 0,7-0,8 | 240 | 0,36 |
| 0,8-0,9 | 148 | 0,20 |
| 0,9-1,0 | 203 | 0,16 |

La model card indica explicitamente que, como ranker, la linea no supera al predictor constante y que debe usarse el ranking, no el numero.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo son 357 coeficientes mas intercept y dos ficheros JSON, ejecutables en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna, incluidos entornos embebidos.
- Opciones de despliegue: el repositorio del proyecto proporciona un CLI de Python (`python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`); al ser scikit-learn, puede servirse con cualquier stack de Python que cargue los coeficientes.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por la naturaleza del modelo (una multiplicacion matricial de 357 dimensiones por minuto) el coste por minuto es despreciable frente al de la extraccion de caracteristicas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umwelt-trek-dawn_nolight_C0.03 | Regresion logistica tabular | 358 | no aplica | CC-BY-4.0 | Hugging Face |
| Otras lineas del zoo umwelt-trek | Regresion logistica tabular | no disponible | no aplica | no disponible | no disponible |
| Predictor constante (baseline) | Baseline trivial | 1 | no aplica | no aplica | no aplica |

No se dispone de informacion sobre modelos comparables de terceros en la informacion proporcionada. La unica comparacion documentada es contra el predictor constante, frente al cual la linea pierde en log-loss (0,330 calibrado frente a 0,184) y en Brier (0,0957 frente a 0,0430), aunque obtiene un AUC de 0,714.

## Limitaciones y advertencias

- Entrenada sobre un unico portatil, un unico conjunto de sensores y los dias de una sola persona; no es un detector generalizable a otro hardware ni a otras personas.
- Los datos de entrenamiento, la tabla por minuto y las creencias son privados y no se publican; el modelo solo es utilizable con el extractor de caracteristicas del proyecto, aun no publicado.
- Como ranker no supera al predictor constante; el valor absoluto de probabilidad no es fiable y la model card recomienda usar el ranking, no el numero.
- La calibracion se ajusto leave-one-day-out sobre las propias creencias held-out, lo que puede sobreestimar la calidad de la calibracion en dias nuevos.
- Cobertura limitada: solo 13 de 36 dias locales y 13.094 de 45.770 minutos; los 23 dias restantes faltan por ausencia del sensor de etiquetado de luz.
- Dependencia del hardware de etiquetado: solo los dias con sensor de luz adjunto y cuyo registro cubre el onset contribuyen un amanecer; la placa de luz se incorporo el 2026-11-04 y el nodo de ventana el 2026-10-04.
- Huecos en los inputs: el barrido de radio presenta gaps; los minutos con sensores ausentes se puntuan con el grupo en blanco, lo que puede degradar la prediccion de forma no cuantificada.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos por la baja prevalencia (590 positivos en 13.094 minutos) y por la calibracion imperfecta en bins altos.
- Sesgos conocidos: no documentados explicitamente; cabe esperar sesgo hacia las condiciones de luz, ubicacion y rutina del unico usuario.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero la ausencia de datos y de extractor limita su uso practico fuera del proyecto.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo, matematicas, vision ni tareas de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshepp/umwelt-trek-dawn_nolight_C0.03
- Repositorio del proyecto (MIT): https://github.com/bshepp/umwelt-trek
- Documentacion del codigo: https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Articulo y discusion del proyecto: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Perfil del revisor citado en agradecimientos: https://huggingface.co/Twu31
