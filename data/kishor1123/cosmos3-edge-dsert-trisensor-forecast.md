# kishor1123/Cosmos3-Edge-DSERT-TriSensor-Forecast

## Resumen

Cosmos3-Edge DSERT TriSensor Forecast es un modelo de world model orientado a conduccion autonoma, publicado por el usuario kishor1123 como fine-tune completo de nvidia/Cosmos3-Edge sobre el dataset de conduccion DSERT-RoLL. Su tarea es la prediccion video-a-video multimodal: a partir de 0,5 s de conduccion real (5 fotogramas) genera los 2 s siguientes (20 fotogramas evaluados) de forma simultanea para tres sensores: camara RGB frontal, camara termica y profundidad LiDAR.

El modelo resuelve un problema concreto de planificacion y simulacion en vehiculos autonomos: disponer de una futura plausible y coherente entre sensores en condiciones meteorologicas adversas, donde la vision RGB pierde informacion pero la termica y el LiDAR siguen siendo utiles. La salida se organiza como un unico video en rejilla 2x2 (RGB arriba a la izquierda, termica arriba a la derecha, profundidad LiDAR abajo a la izquierda, cuadrado negro abajo a la derecha) a 1280x704 y 10 fps.

Con 3.773.848.496 parametros en los pesos completos y un repositorio de 15,3 GB, se distribuye en formato safetensors con codigo personalizado y la libreria cosmos. Su relevancia actual radica en que combina forecasting multi-sensor y robustez meteorologica en un unico checkpoint, con resultados medidos frente a repetir el ultimo fotograma y frente a TriCosmos-2.5-predict, aunque con licencia restringida a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model de difusion video-a-video (familia Cosmos3 de NVIDIA, tag cosmos3_omni); detalles internos no disponibles |
| Parametros totales | 3.773.848.496 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; entrada de 5 fotogramas a 10 fps (0,5 s) y salida de 93 fotogramas, de los que se evaluan los fotogramas 5-24 (2 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el prompt es una frase fija de layout mas condiciones meteorologicas e iluminacion en ingles) |
| Licencia | openmdw1.1-license (https://openmdw.ai/license/1-1/); el dataset DSERT-RoLL es CC BY-NC 4.0, uso solo de investigacion no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (base_model_relation: finetune) de nvidia/Cosmos3-Edge, un world model de la familia Cosmos3 etiquetado como cosmos3_omni y con pipeline video-to-video. La model card no detalla la arquitectura interna mas alla de su pertenencia a la familia Cosmos3 y del uso de la libreria cosmos y del framework cosmos-framework de NVIDIA, que descarga por separado el VAE de Wan2.2 (no incluido en el repositorio). Las entradas se construyen con un script auxiliar (tri_grid.py) que compone la rejilla 2x2 a partir de 5 imagenes RGB, 5 imagenes termicas y 5 matrices de profundidad en metros en formato .npy.

El entrenamiento se realizo sobre el dataset jeongyh98/DSERT-RoLL, con 103 secuencias de conduccion. Las teselas de LiDAR se generaron combinando el barrido actual y los dos anteriores, cerrando pequenos huecos entre lineas de escaneo. La codificacion de profundidad es round(1 + 254 x (1 - metros / 80)), con lo cercano brillante y 0 como ausencia de retorno. El prompt combina una frase fija de layout con palabras de meteorologia (clear weather, fog, light rain, heavy rain, light snow, heavy snow) e iluminacion (low light, overexposed, high dynamic range o ninguna). El checkpoint final se eligio comparando los pasos 1.500, 2.000 y 2.500 mas una ejecucion separada de 1.000 pasos sobre 40 ventanas de validacion adicionales; la perdida de validacion fue minima en el paso 900 y subio despues mientras las metricas de forecasting seguian mejorando ligeramente. No se menciona RLHF ni DPO.

## Capacidades

- Prediccion video-a-video multi-sensor: genera los 2 s siguientes (20 fotogramas evaluados) de RGB, termica y profundidad LiDAR a partir de 5 fotogramas de entrada.
- Coherencia entre sensores: las tres modalidades comparten un unico video en rejilla 2x2, lo que permite forecasting conjunto frente a modelos de un solo sensor.
- Generacion condicionada por meteorologia e iluminacion mediante texto en el prompt.
- Generacion de profundidad LiDAR sintetica en el espacio de la camara con codificacion de 8 bits y alcance de hasta 80 m.
- Salida de 93 fotogramas en total, con los fotogramas 0-4 repitiendo la entrada y los fotogramas 5-24 como ventana de forecasting evaluada; el resto no fue evaluado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni comprension de lenguaje natural generico.

## Casos de uso

- Simulacion de escenarios adversos para percepcion: generar futuros plausibles de 2 s en niebla, lluvia o nieve a partir de 5 fotogramas reales, utiles para estresar pipelines de fusion de sensores antes de pruebas en pista.
- Aumento de datos de conduccion: producir secuencias sinteticas etiquetadas por meteorologia e iluminacion para entrenar o validar modelos de deteccion y segmentacion en condiciones poco frecuentes.
- Validacion de modelos de prediccion de movimiento: usar los fotogramas 5-24 como referencia generativa frente a un predictor propio, comparando PSNR, LPIPS y error LiDAR.
- Analisis de robustez de LiDAR: evaluar cuanto empeora la reconstruccion de profundidad en nieve intensa (13,5 m de error medio documentado) para decidir umbrales de degradacion en produccion.
- Investigacion en world models multi-sensor: extender el enfoque de rejilla 2x2 a otras combinaciones de sensores o a nuevos dominios de conduccion.
- Docencia y prototipado de forecasting: ejemplo reproducible de fine-tune completo de un world model sobre un dataset de conduccion, con scripts de construccion de entrada y evaluacion.
- Comparativa de estrategias de entrenamiento: servir de referencia frente a enfoques LoRA como TriCosmos-2.5-predict en estudios de coste y rendimiento.

## Benchmarks y rendimiento

Evaluacion sobre 300 ventanas de 58 secuencias de validacion en seis condiciones meteorologicas, a 2 s y 640x352 por sensor, sin secuencias de entrenamiento. Metricas comparadas con repetir el ultimo fotograma y con TriCosmos-2.5-predict (cifras de su model card).

| Metrica | Repetir ultimo fotograma | TriCosmos, LoRA tri-sensor | TriCosmos, LoRA mono-sensor | Este modelo |
|---|---|---|---|---|
| RGB PSNR (dB), mayor es mejor | 19,26 | 21,71 | 21,79 | 21,93 |
| RGB LPIPS, menor es mejor | 0,351 | 0,304 | 0,284 | 0,282 |
| Termica PSNR (dB), mayor es mejor | 22,90 | 24,61 | 24,86 | 25,39 |
| Termica LPIPS, menor es mejor | 0,258 | 0,270 | 0,243 | 0,229 |
| Error medio LiDAR (m), menor es mejor | 5,71 | 4,68 | 6,81 | 4,26 |
| LiDAR delta1, mayor es mejor | 0,777 | 0,794 | 0,752 | 0,823 |

Sobre las 31 secuencias no usadas para elegir checkpoint:

| Metrica | Repetir ultimo fotograma | Este modelo |
|---|---|---|
| RGB PSNR / LPIPS | 18,17 / 0,368 | 21,00 / 0,293 |
| Termica PSNR / LPIPS | 20,94 / 0,297 | 23,74 / 0,256 |
| LiDAR error medio (m) / delta1 | 4,78 / 0,782 | 3,45 / 0,839 |

Resultados por meteorologia (este modelo, entre parentesis repetir ultimo fotograma):

| Condicion | Secuencias | RGB PSNR | Termica PSNR | Error medio LiDAR (m) |
|---|---|---|---|---|
| Despejado | 30 | 20,6 (17,9) | 22,3 (19,1) | 3,1 (4,2) |
| Niebla | 9 | 26,5 (23,6) | 33,1 (32,4) | 5,4 (6,9) |
| Lluvia ligera | 5 | 23,0 (20,4) | 27,7 (25,8) | 4,8 (6,9) |
| Lluvia intensa | 6 | 25,1 (23,2) | 29,8 (28,7) | 5,5 (7,4) |
| Nieve ligera | 6 | 20,7 (18,0) | 31,1 (29,5) | 4,0 (5,9) |
| Nieve intensa | 2 | no evaluado | no evaluado | 13,5 (16,3) |

Datos adicionales: el error medio LiDAR a menos de 10 m es de 2,47 m frente a 2,99 m al repetir el fotograma; 285 ventanas cuentan para RGB y 280 para termica tras excluir imagenes casi vacias. La model card advierte de que no es una comparacion equivalente: este modelo es un fine-tune completo de otra base sobre 103 secuencias, mientras TriCosmos es un LoRA entrenado con 35 secuencias.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de magnitud, el repositorio ocupa 15,3 GB en safetensors para 3.773.848.496 parametros, lo que supone pesos en precision de 32 bits; en bfloat16 el peso seria de unos 7,5 GB, pero no se documenta la precision ni el consumo real de inferencia.
- GPU recomendadas: no disponibles; la model card no indica hardware probado.
- Encaje en GPU de consumo: no disponible. Con 3.773.848.496 parametros, un despliegue en bfloat16 requeriria mas de los 16 GB habituales de una RTX 4080/4090 una vez anadidos el VAE de Wan2.2 y las activaciones, pero no hay datos confirmados.
- Opciones de despliegue: INFERENCIA mediante NVIDIA cosmos-framework (probado en el commit b52271d) con el script cosmos_framework.scripts.inference y el preset de paralelismo latency; el VAE de Wan2.2 lo descarga el framework. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, coherentes con un modelo de difusion video-a-video y no con un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge DSERT TriSensor Forecast (este modelo) | 3.773.848.496 | 5 fotogramas de entrada, 20 fotogramas evaluados | Fine-tune completo tri-sensor (RGB, termica, LiDAR) | openmdw1.1-license; dataset CC BY-NC 4.0 | Hugging Face (kishor1123) |
| nvidia/Cosmos3-Edge | No disponible | No disponible | Modelo base de world model Cosmos3 | No disponible en la informacion | Hugging Face (nvidia) |
| TriCosmos-2.5-predict (SORALab) | No disponible | Mismo esquema de rejilla y tarea | LoRA de prediccion tri-sensor sobre 35 secuencias | No disponible en la informacion | Hugging Face (SORALab) |

La comparacion de rendimiento entre ambos modelos aparece en la seccion de benchmarks, con la advertencia de que no es equivalente por diferencias en modelo base, metodologia (fine-tune completo frente a LoRA) y volumen de datos de entrenamiento.

## Limitaciones y advertencias

- Nieve intensa: el error medio LiDAR sube a 13,5 m, solo hay dos secuencias evaluadas y sus imagenes de camara son demasiado vacias para puntuar; en las pocas ventanas de nieve intensa usadas para elegir checkpoint, la termica fue peor que repetir el ultimo fotograma (38,4 frente a 41,3 dB).
- Termica en niebla y lluvia intensa: la ganancia es escasa; en niebla el LPIPS termico es ligeramente peor que repetir el ultimo fotograma (0,113 frente a 0,106).
- Sobrentrenamiento: la perdida de validacion fue minima en el paso 900 y subio despues, por lo que entrenar mas tiempo con los mismos clips probablemente no mejore el resultado.
- Forecasting no determinista: cada salida es solo un futuro plausible, no una prediccion accionable; usuarios de la carretera pequenos o que aparecen de repente pueden faltar.
- Generalizacion limitada: entrenado con una unica configuracion de sensores; otros vehiculos, camaras, LiDARs y regiones no han sido probados.
- No validado para uso critico en seguridad ni como verdad de referencia para tareas de percepcion.
- Licencia: openmdw1.1-license con requisito de uso solo de investigacion no comercial derivado del dataset DSERT-RoLL (CC BY-NC 4.0); cualquier otro uso debe consultarse con los autores del dataset.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion y artefactos visuales: no cuantificado en la informacion proporcionada, mas alla del aviso de que los futuros generados son plausibles y no fieles a la realidad.
- Limitaciones de idioma: el prompt de entrada esta en ingles y restringido a vocabulario fijo de meteorologia e iluminacion.
- Produccion: la integracion depende de cosmos-framework en un commit concreto (b52271d) y de un VAE externo no incluido, lo que anade fragilidad de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/Cosmos3-Edge-DSERT-TriSensor-Forecast
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset: https://huggingface.co/datasets/jeongyh98/DSERT-RoLL
- TriCosmos-2.5-predict: https://huggingface.co/SORALab/TriCosmos-2.5-predict
- Framework: https://github.com/NVIDIA/cosmos-framework
- Licencia: https://openmdw.ai/license/1-1/
- Paper referenciado en los tags: arxiv:2611.22669
