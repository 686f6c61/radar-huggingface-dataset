# arunjmisra2273/uci-metropt3-compressor-early-warning-mahalanobis

## Resumen

`uci-metropt3-compressor-early-warning-mahalanobis` es un detector de anomalias y sistema de alerta temprana para compresores de aire de unidades de producción de aire (APU) ferroviarias, entrenado sobre el dataset público UCI MetroPT-3 (1.516.948 filas de telemetría, febrero–agosto de 2020). Lo publica el usuario `arunjmisra2273` bajo licencia Apache 2.0 y no es una red neuronal: es un artefacto matemático en JSON/NumPy de 2,54 KB basado en distancia de Mahalanobis con covarianza Ledoit-Wolf y blanqueado ZCA simétrico.

El problema que resuelve es el enmascaramiento de fugas en el SCADA industrial: cuando hay una fuga de aire, el compresor compensa corriendo más tiempo y más caliente mientras la presión aguas abajo (`TP3`) aún parece aceptable, de modo que los umbrales estáticos (`TP3 < 8,0 bar` o el interruptor `LPS`) solo disparan cuando la avería ya es inminente. Este modelo monitoriza cinco sensores aguas arriba (`TP2`, `DV_pressure`, `Oil_temperature`, `Motor_current`, `DV_eletric`) y genera un índice de salud con atribución de causa raíz.

Su relevancia práctica está en el coste computacional y en la ausencia de fugas de datos: la puntuación completa de 22.134 barras de 5 minutos (92,17 días) se ejecuta en CPU en 10,57 ms de núcleo (125,6 ms de extremo a extremo incluyendo lectura de CSV, imputación, ventanas causales, escalado, índice de salud y atribución), sin PyTorch, TensorFlow, ONNX ni pickles de scikit-learn en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadistico determinista: distancia de Mahalanobis cuadrada con covarianza por contraccion de Ledoit-Wolf (shrinkage = 0,00035, suelo de autovalores 0,05) y blanqueado ZCA simetrico W = Sigma^(-1/2) sobre 10 caracteristicas |
| Parametros totales | No disponible en numero de parametros neuronales; el artefacto (model.json) ocupa 2,54 KB de coeficientes JSON/NumPy |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventanas causales de 30 min y 120 min por encima de barras agregadas de 5 min (10 caracteristicas activas) |
| Tipos de cuantizacion | No disponible (los coeficientes son JSON de precision completa en NumPy) |
| Idiomas soportados | No disponible (modelo numerico sobre series temporales, sin interfaz en lenguaje natural) |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | JSON/NumPy (model.json); sin PyTorch, TensorFlow, ONNX ni pickle de scikit-learn en inferencia |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un SSM, sino un estimador estadistico cerrado. Parte de telemetria cruda remuestreada a barras uniformes de 5 minutos (aunque la documentacion de resumen cita 1 Hz, el CSV entregado registra con mediana de 10,0 segundos y 160 huecos > 1 hora con el tren aparcado, maximo de 48,03 h; los ciclos sanos de carga duran P50 = 1,98 min y P95 = 3,47 min). Sobre 50.782 barras activas se construyen dos ventanas causales de 30 y 120 minutos con relleno de huecos usando la media sana del conjunto de entrenamiento `mu_0`, lo que evita falsas alarmas de arranque en frio tras huecos de aparcamiento y mantiene la causalidad estricta.

El espacio de caracteristicas se selecciono por fisica y redundancia: el analisis exploratorio detecto colinealidad extrema (`TP3` frente a depósitos con r = +0,99999; `COMP`, `MPG`, `DV_eletric`, `TP2` y `H1` con |r| = 0,94–0,98) y un cambio de regimen de `Oil_level` en agosto (de 1,00 a 0,26–0,52) sin fallo. Se eligieron cinco sensores aguas arriba (`TP2`, `DV_pressure`, `Oil_temperature`, `Motor_current`, `DV_eletric`), escalados con desviacion tipica y suelos fisicos (`TP2`: 1,0 bar; `DV_pressure`: 0,15 bar; `Oil_temperature`: 5,0 C; `Motor_current`: 1,0 A; `DV_eletric`: 0,12) para absorber la deriva termica estacional entre febrero (mediana 56,6 C) y julio–agosto (65–67 C). Los residuos cuadrados `e = (W (x - mu))^2` suman exactamente la distancia de Mahalanobis cuadrada `D^2`, lo que permite atribucion cerrada de causa raiz por variable.

El entrenamiento se realizo con particiones cronologicas estrictas sin fuga de datos; la evaluacion bloqueada cubre junio–agosto de 2020 sin filas vistas previamente. No se indica en la informacion disponible el uso de RLHF, DPO ni datos sinteticos.

## Capacidades

- Deteccion de anomalias en series temporales tabulares industriales mediante indice de salud continuo y alertas por umbral.
- Alerta temprana de fallos: en el Fallo #3 (fuga de APU/secador, 5–7 de junio) marca inicio a las `2020-06-05 10:20:00`, 52,17 h antes del final y 33,75 h antes que el SCADA estatico `TP3 < 8,0 bar`; en el Fallo #4 (fuga en cliente aguas abajo, 15 de julio) marca `2020-07-15 13:20:00`, 1,17 h antes de que empiece el fallo y 3,84 h antes que el SCADA estatico.
- Atribucion de causa raiz en dos modos: separa el Fallo #3 (`DV_pressure`, 88,2 %) del Fallo #4 (`TP2`, 60,4 %, mas `DV_eletric_roll120m`, 22,1 %) mediante residuos de blanqueado ZCA.
- Control de falsos positivos: 0 alertas (0,0 FA/semana, salud minima 69,71) en el control sano de 14 dias del 5 al 19 de agosto (3.593 barras), mantenido en todo el barrido de umbrales 50–75.
- Inferencia determinista y reproducible, con puntuacion identica entre un CSV completo de 92 dias y recortes de fallo ampliados.
- Sin capacidad de generacion de texto, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Mantenimiento predictivo de compresores APU ferroviarios: el modelo puntua telemetria de 5 minutos y emite alerta con decenas de horas de antelacion frente a umbrales estaticos de presion, permitiendo programar servicio antes de una parada no planificada.
- Monitorizacion en borde con CPU: al ejecutar la puntuacion de 92 dias en 125,6 ms de extremo a extremo, puede desplegarse en pasarelas industriales modestas o en un contenedor sin GPU y sin dependencias de deep learning.
- Triaje de causa raiz en taller: la atribucion por variable distingue una fuga en el secador de aire (`DV_pressure`) de una fuga en cliente aguas abajo (`TP2`), orientando la inspeccion sin instrumentacion adicional.
- Validacion de datos historicos de SCADA: sirve como linea base explicable para comparar el rendimiento de modelos neuronales (incluidos los ONNX citados por el autor) contra un metodo estadistico cerrado.
- Filtrado de falsos positivos en regimen estacional: los suelos fisicos de escalado y el relleno de huecos eliminan alarmas por arranques en frio y por el desplazamiento de `Oil_level` de agosto.
- Integracion en pipelines de datos tabulares: al consumir CSV y devolver un indice de salud y atribuciones, encaja en un proceso programado que persista alertas en un panel de operaciones.
- Auditoria y cumplimiento en entornos regulados: al ser un artefacto JSON de 2,54 KB con licencia Apache 2.0 y sin dependencias pesadas, simplifica la revision de seguridad y la reproducibilidad de la inferencia.

## Benchmarks y rendimiento

| Escenario | Resultado reportado |
|---|---|
| Fallo #3 (fuga APU/secador, junio) | Inicio 2020-06-05 10:20:00; 52,17 h antes del final; +33,75 h frente a SCADA `TP3 < 8,0 bar`; precursor el 3 de junio a las 10:40 |
| Fallo #4 (fuga cliente aguas abajo, julio) | Inicio 2020-07-15 13:20:00; 1,17 h antes del inicio del fallo; +3,84 h frente a SCADA; +4,42 h frente a `LPS`; monotonicidad Spearman rho = 0,9956 |
| Control sano 5–19 de agosto (3.593 barras) | 0 alertas; 0,0 FA/semana; salud minima 69,71; 0,0 FA/semana en el barrido de umbrales 50–75 |
| Atribucion Fallo #3 | `DV_pressure` 88,2 % |
| Atribucion Fallo #4 | `TP2` 60,4 %; `DV_eletric_roll120m` 22,1 % |
| Latencia de puntuacion (22.134 barras, 92,17 dias, CPU) | 10,57 ms nucleo; 125,6 ms extremo a extremo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el artefacto `model.json` ocupa 2,54 KB y la computacion es NumPy sobre CPU.
- GPU recomendadas: no aplica; GPU no requerida. Cualquier CPU es suficiente.
- Cabe en GPU de consumo: si, pero es innecesario; el cuello de botella es la lectura del CSV, no el calculo.
- Opciones de despliegue: script Python con NumPy sobre CSV; no se dispone de integraciones publicadas con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: 10,57 ms por puntuacion de 22.134 barras de 5 minutos y 125,6 ms extremo a extremo con lectura e imputacion incluidas, segun el autor.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados de otros modelos de la misma tarea en la informacion proporcionada. La model card menciona dos modelos neuronales ONNX como referencia cualitativa (que rompen el 0,0 FA/semana en el barrido de umbrales 50–75), pero no ofrece sus nombres, tamanos ni metricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uci-metropt3-compressor-early-warning-mahalanobis | 2,54 KB en JSON | Ventanas causales de 30 y 120 min | 0,0 FA/semana en barrido 50–75; avances de 33,75 h y 3,84 h frente a SCADA | Apache 2.0 | Hugging Face (0 descargas) y GitHub del autor |
| Modelos neuronales ONNX citados | No disponible | No disponible | Rompen el 0,0 FA/semana en el barrido 50–75, segun el autor | No disponible | No disponible |
| SCADA estatico (`TP3 < 8,0 bar`, `LPS`) | No aplica | No aplica | Se retrasa 33,75 h en el Fallo #3 y 3,84 h en el Fallo #4; `LPS` no detecta el Fallo #3 | No aplica | En operacion industrial |

## Limitaciones y advertencias

- Entrenado y verificado sobre un unico activo del dataset UCI MetroPT-3 (febrero–septiembre de 2020); la transferencia a otros compresores, modelos de APU o emplazamientos no esta validada en la informacion disponible.
- El umbral de alerta forma parte del procedimiento de operacion: el autor valida el barrido 50–75 sobre un control de 14 dias, pero no se documentan garantias para otros regimenes estacionales.
- El propio autor advierte de cambios de regimen sin fallo (`Oil_level` de 1,00 a 0,26–0,52 en agosto) y de colinealidad extrema entre canales; modificar la lista de sensores invalida el escalado y la covarianza calibrada.
- No hay documentacion sobre sesgos demograficos por no tratar datos personales, pero si sobre dependencia del remuestreo a 5 minutos y del relleno con `mu_0`: una cadencia distinta del CSV o huecos no tratados degradan la puntuacion.
- Riesgo de alucinacion no aplicable al no generar texto; el riesgo analogo es de atribucion erronea de causa raiz cuando varias variables covarian.
- Licencia Apache 2.0 permisiva para uso comercial, con obligacion de conservar el aviso de licencia; no fija restricciones adicionales de uso.
- Repositorio con 0 descargas y 0 likes en la fecha de creacion: no hay validacion independiente por terceros.
- El modelo no incluye interfaz de lenguaje natural ni soporte de idiomas; las etiquetas y la documentacion estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/arunjmisra2273/uci-metropt3-compressor-early-warning-mahalanobis
- Repositorio de entrenamiento, EDA y reproducibilidad: https://github.com/arunjmisra2273/compressor-early-warning
- Dataset UCI MetroPT-3: no se proporciona enlace directo en la informacion disponible; la model card hace referencia al documento `Data Description_Metro.pdf` del repositorio UCI.
