# bola23/trafficvision-plate-ocr-cct-s

## Resumen

CCT-S · License plate OCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en matricula de vehiculos, publicado por el usuario bola23 (Bola Maged) en Hugging Face. Toma un recorte RGB de 64 x 128 pixeles de una sola matricula y devuelve hasta diez caracteres alfanumericos latinos (0-9 y A-Z), con un caracter de relleno (`_`) para las posiciones vacias. Su pipeline declarado es `image-to-text` y se distribuye en dos formatos: un checkpoint completo de Keras (`model.keras`, 4,7 MB) y una exportacion ONNX de tamano de lote 1 (`cct_s_v2_global_v4e3_a70.onnx`, 5,1 MB).

El modelo parte de `fast-plate-ocr` CCT-S v2 global (licencia MIT, en torno a 1 millon de parametros) y anade un ajuste fino sobre una mezcla de matriculas reales, chinas (CCPD) y sinteticas, seguido de un mezclado de pesos con el modelo original (70 % ajustado + 30 % original). La arquitectura combina cinco capas convolucionales con dos etapas de blur-pooling para tokenizar la imagen y tres capas transformer de dos cabezas de atencion y proyecciones de 96 dimensiones para mezclar las caracteristicas a lo largo de la matricula.

Su relevancia practica es acotada pero concreta: es un reconocedor extremadamente ligero (aproximadamente 1 M de parametros, 5 MB en ONNX) que puede ejecutarse en CPU para tareas de lectura de matricula en pipelines de vision. El ajuste fino mejoro el acierto exacto sobre el conjunto de test de 76,1 % a 80,1 % (841 recortes, 270 matriculas distintas), aunque empeoro en tres de los cuatro conjuntos externos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida CNN + transformer: 5 capas convolucionales, 2 etapas de blur-pooling y 3 capas transformer (2 cabezas de atencion, proyecciones de 96 dimensiones) |
| Parametros totales | Aproximadamente 1 M (modelo base CCT-S v2 global) |
| Parametros activos | No disponible (no es Mixture of Experts) |
| Longitud de contexto | No aplica (entrada de imagen fija de 64 x 128 px RGB); salida fija de 10 posiciones de caracter |
| Tipos de cuantizacion | No disponible explicitamente en la informacion; se distribuyen pesos Keras y ONNX en precision original |
| Idiomas soportados | No disponible (solo caracteres latinos: 0-9 y A-Z; no transcribe alfabetos no latinos) |
| Licencia | `other` / `cc-by-4.0-contributions`: las contribuciones del ajuste fino bajo CC BY 4.0; el modelo base bajo MIT y las fuentes de entrenamiento con sus propias condiciones |
| Formato de pesos | `model.keras` (4,7 MB) y `cct_s_v2_global_v4e3_a70.onnx` (5,1 MB, lote 1); ficheros YAML de configuracion de matricula y de modelo |

## Arquitectura y entrenamiento

La red tiene un extractor convolutional de cinco capas con dos etapas de blur-pooling que convierte el recorte de matricula en una secuencia de tokens visuales. Sobre esa secuencia actuan tres capas transformer con dos cabezas de atencion y proyecciones de 96 dimensiones, que mezclan informacion a lo largo del ancho de la matricula. La cabeza de salida predice 10 posiciones sobre un vocabulario de 36 caracteres (`0-9`, `A-Z`) mas el caracter de relleno `_`, que se elimina tras la decodificacion.

El ajuste fino se realizo durante 3 epocas con tasa de aprendizaje 1e-4, pesos EMA y perdida calculada solo sobre la matricula. Cada epoca mezclo tres fuentes: alrededor de un 31 % de matriculas reales procedentes de cinco conjuntos de Roboflow Universe (v6, chars2, plateocr y saudi_full con CC BY 4.0; lp_ocr_v3 con MIT), unas 10,9 mil matriculas, cada una vista 5 veces por epoca, con 3 etiquetas corregidas y 38 descartadas; alrededor de un 57 % de 300.000 matriculas sinteticas generadas con 13 disenos por pais, 12 esquemas de color, marcos, tornillos y pegatinas, y cinco condiciones de camara (nitida, suave, con desenfoque de movimiento, baja resolucion y comprimida), con rotacion de hasta 30 grados, perspectiva, noche, brillo especular y sombra; y alrededor de un 12 % de recortes de CCPD con el caracter de provincia eliminado (uso solo de investigacion). Los disenos sinteticos son imitaciones estilizadas, no disenos oficiales. Posteriormente se mezclaron los pesos: 70 % del modelo ajustado (epoca 3) y 30 % del original, para conservar el comportamiento del modelo base en estilos de matricula no vistos en el ajuste.

## Capacidades

- Reconocimiento de matricula en un recorte unico de 64 x 128 px RGB, con salida de hasta 10 caracteres alfanumericos latinos.
- Vocabulario restringido a 0-9 y A-Z, mas un caracter de relleno que se elimina tras la decodificacion.
- Robustez declarada frente a rotacion de hasta 30 grados, perspectiva, noche, brillo especular y sombra, derivada del entrenamiento sintetico.
- Inferencia en CPU mediante la exportacion ONNX con `fast-plate-ocr`, una imagen por llamada.
- Carga del checkpoint Keras con `keras.saving.load_model(..., compile=False)` tras importar las capas, perdida y metrica de `fast_plate_ocr.train`.
- No soporta transcripcion de alfabetos no latinos.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision general fuera de matricula, audio ni modo de razonamiento extendido.

## Casos de uso

- Control de acceso en parking: el modelo lee el recorte de matricula de un vehiculo en la barrera y permite contrastarlo con una lista blanca; su tamano de 5 MB en ONNX lo hace viable en un controlador de borde con CPU.
- Peaje o logistica de flota: para cada paso por camara se recorta la matricula con un detector previo y se ejecuta CCT-S una vez por recorte, registrando la matricula asociada al evento.
- Auditoria retrospectiva de imagenes: lectura de matriculas ya recortadas y almacenadas en un archivo para enriquecer metadatos o depurar incidencias, sin necesidad de GPU.
- Prototipo academico de OCR de matricula: servir como linea base reproducible de aproximadamente 1 M de parametros y comparar el efecto del mezclado 70/30 frente al modelo original CCT-S v2 global.
- Integracion en pipelines de vision en dispositivos limitados: al ser un modelo convolucional-transformer pequeno y exportable a ONNX, puede incrustarse en un servicio Python con `fast-plate-ocr` corriendo en CPU.
- Validacion de calidad de un detector de matriculas: usar el acierto exacto por recorte como metrica aguas abajo para comprobar si los recortes producidos por un detector son lo bastante ajustados para el OCR.
- Filtrado de imagenes para analitica de trafico: aplicar el reconocedor a recortes de matricula para clasificar o agrupar pasos de vehiculos en un estudio de flujo, asumiendo las limitaciones del vocabulario latino.

## Benchmarks y rendimiento

Acierto exacto porcentual por recorte, comparando el modelo original CCT-S v2 con la mezcla 70/30 (intervalos del 95 % obtenidos por remuestreo de matriculas distintas):

| Conjunto | CCT-S v2 original | Mezcla 70/30 |
|---|---|---|
| Validacion real (680) | 64,9 | 81,8 [78,6; 84,6] |
| Conjunto de test (841 recortes) | 76,1 | 80,1 [76,9; 83,2] |
| Test, por matricula distinta (O/0 e I/1 tolerantes) | 80,8 | 83,1 |
| Turco (249) | 86,7 | 84,3 |
| OpenALPR EU (108) | 93,5 | 93,5 |
| OpenALPR BR (114) | 98,2 | 97,4 |
| OpenALPR US (222) | 89,2 | 86,9 |

La fila tolerante cuenta matriculas distintas y considera equivalentes O/0 e I/1. El acierto exacto mejoro 4,0 puntos en el conjunto de test, pero empeoro en tres de los cuatro conjuntos externos. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable; el ONNX ocupa 5,1 MB y hay aproximadamente 1 M de parametros, por lo que cabe en CPU y en cualquier GPU consumer.
- GPUs recomendadas: no se requiere GPU; cualquier RTX consumer o incluso una CPU de portatil es suficiente. No hay datos de referencia para A100, H100 o RTX 4090.
- Cabida en GPU consumer: si, en todas las gamas actuales; tambien en CPU.
- Opciones de despliegue: `fast-plate-ocr` con backend ONNX (`pip install "fast-plate-ocr[onnx]"`), uso directo del checkpoint `model.keras` con Keras, o exportacion a otros runtimes a partir del ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La exportacion ONNX tiene tamano de lote 1 y no admite entrada por lotes, por lo que el throughput depende de procesar un recorte por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CCT-S v2 global (fast-plate-ocr, base) | ~1 M | Recorte de matricula; salida de 10 posiciones | 76,1 % exacto en el conjunto de test de este autor | MIT | GitHub `ankandrew/fast-plate-ocr` |
| trafficvision-plate-ocr-cct-s (este modelo) | ~1 M | Recorte 64 x 128 px RGB; salida de 10 posiciones | 80,1 % exacto en test; 81,8 % en validacion real | CC BY 4.0 (contribuciones) + terminos del base | Hugging Face `bola23/trafficvision-plate-ocr-cct-s` |
| OpenALPR (reconocedor) | No disponible | No disponible | Usado solo como conjunto de evaluacion externa (EU 93,5 %, BR 97,4 %, US 86,9 %) | AGPL-3.0 (conjuntos de test) | Repositorio OpenALPR |

No se dispone de datos publicados de otros reconocedores de matricula comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El reconocedor solo transcribe caracteres latinos (0-9 y A-Z); no maneja alfabetos no latinos, a pesar de haberse entrenado con recortes de CCPD sin el caracter de provincia.
- El acierto exacto en el conjunto de validacion real es del 81,8 %, y en los conjuntos externos baja del original en turco (84,3 frente a 86,7), OpenALPR BR (97,4 frente a 98,2) y OpenALPR US (86,9 frente a 89,2); la transferencia a camaras concretas debe validarse empiricamente.
- El conjunto de test contiene 841 recortes pero solo 270 matriculas distintas (copias aumentadas), lo que infla la aparente variedad de la evaluacion; los intervalos de confianza se calcularon por remuestreo de matriculas distintas.
- Riesgo de confusion entre caracteres visualmente similares, mitigado en parte por la tolerancia O/0 e I/1, que no aplica en la evaluacion estricta.
- La licencia es compuesta: las contribuciones del autor van bajo CC BY 4.0 con obligacion de atribucion, enlace a la ficha y descripcion de cambios; el modelo base `fast-plate-ocr` tiene sus propios terminos MIT y las fuentes de entrenamiento (Roboflow, CCPD) tienen condiciones adicionales, incluido el uso solo de investigacion de CCPD. Debe revisarse antes de uso comercial.
- La exportacion ONNX solo acepta lote 1, lo que limita el throughput en despliegues de alto volumen.
- La model card advierte de que los disenos sinteticos son imitaciones estilizadas y no disenos oficiales de matricula.
- No hay informacion sobre sesgos demograficos ni sobre el comportamiento fuera de condiciones de iluminacion y camara cubiertas en el entrenamiento sintetico.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s
- Archivos del repositorio: https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s/tree/main
- Checkpoint Keras: https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s/blob/main/model.keras
- Licencia: https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s/blob/main/LICENSE.md
- Revision fijada del ejemplo: https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s/tree/5d586b8294019ddfd7ac63a7d45a39ba295a029a
- Modelo base fast-plate-ocr: https://github.com/ankandrew/fast-plate-ocr
- Conjunto CCPD: https://github.com/detectRecog/CCPD
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
