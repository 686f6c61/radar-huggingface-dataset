# foliokestrel/haarlem-1677-1683-line-ocr

## Resumen

`foliokestrel/haarlem-1677-1683-line-ocr` es un modelo de OCR (reconocimiento optico de caracteres) especializado en lineas de periodico neerlandes impreso en los anos 1677, 1678 y 1683, en concreto para la publicacion *Oprechte Haerlemsche courant*. Lo desarrolla el usuario de Hugging Face foliokestrel y es una continuacion del modelo previo `foliokestrel/haarlem-1675-line-ocr`. El problema que resuelve es la transcripcion fiable de tipografia historica (long s, ligaduras habituales, ortografia antigua) sin necesidad de GPU: el modelo ONNX ocupa 5,3 MB y se ejecuta en CPU.

La arquitectura combina capas convolucionales, una LSTM bidireccional y decodificacion CTC voraz. El modelo cuenta con aproximadamente 1.315.513 parametros, acepta una imagen horizontal de linea (o una pagina con rectangulos de linea en ALTO XML) y devuelve texto en neerlandes, conservando la ortografia historica y normalizando la s larga y ligaduras frecuentes a letras buscables.

Su relevancia radica en que mejora de forma medible el lector de 1675 sobre los anos de entrenamiento: en 54 numeros posteriores, el error de caracteres medio paso del 11,76 % al 8,57 % sobre 19.141 rectangulos evaluados, y del 11,63 % al 8,50 % sobre escaneos originales. Ademas se distribuye un lector offline de navegador (ZIP de 29 MB) para probarlo sin Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + LSTM bidireccional + CTC (reconocimiento de linea) |
| Parametros totales | 1.315.513 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una imagen de linea por inferencia; no es modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX (5,3 MB) y safetensors (pesos PyTorch) |
| Idiomas soportados | Neerlandes (`nl`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`); repo de 0,1 GB |

## Arquitectura y entrenamiento

La red combina capas convolucionales para extraer caracteristicas de la imagen de linea, una LSTM bidireccional para modelar la secuencia y decodificacion CTC voraz (greedy) para obtener la transcripcion. Es, por tanto, un modelo de reconocimiento de texto en linea clasico, no un transformer generativo ni un modelo multimodal de proposito general.

Se entreno continuando el modelo de 1675 durante dos pasadas sobre 24.576 lineas normalizadas distintas procedentes de 229 numeros de Haarlem. La seleccion de lineas de entrenamiento se hizo filtrando aquellas en las que el texto de la biblioteca coincidia ampliamente con una lectura OCR general de neerlandes, lo que favorece la letra legible; la evaluacion, en cambio, incluye todos los rectangulos emparejados en los numeros retenidos. El repositorio incluye los pesos PyTorch (`model.safetensors`), la definicion de arquitectura (`reader.py`), instrucciones de entrenamiento (`training/README.md`) y el plan de evaluacion (`training/plan.md`).

## Capacidades

- Reconocimiento de texto (OCR) de lineas horizontales impresas en neerlandes historico.
- Conservacion de la ortografia historica y conversion de s larga y ligaduras frecuentes a letras buscables.
- Entrada directa de una imagen de linea (PNG, JPEG, TIFF o WebP) o de una pagina con rectangulos de linea en ALTO XML (con unidades en pixeles coincidentes con la imagen).
- Decodificacion CTC voraz en CPU con ONNX Runtime; ejecucion completamente offline.
- Procesamiento de paginas completas mediante `read_alto.py`, que devuelve por cada linea el ID, la caja original, el texto ALTO, la prediccion y el estado.
- Manejo de cajas rotadas o invalidas devolviendo prediccion nula.
- Sin soporte de tool calling, agentes, vision general, audio ni razonamiento multi-paso: es un modelo especializado de OCR de linea.

## Casos de uso

- Digitalizacion de hemeroteca historica: transcribir numeros de la *Oprechte Haerlemsche courant* de 1677, 1678 y 1683 linea a linea usando los rectangulos ALTO de la biblioteca, con un error de caracteres medio del 8,50 % sobre escaneos originales.
- Busqueda en archivos historicos: al convertir la s larga y las ligaduras a letras estandar, el texto generado permite indexar y buscar terminos en corpus de prensa neerlandesa del XVII.
- Revisión asistida de transcripciones de biblioteca: los resultados por linea (acierto exacto, edicion o error) ayudan a priorizar que lineas requieren correccion manual, por ejemplo citas, nombres propios y numeros.
- Despliegue en equipos modestos o sin GPU: el modelo ONNX de 5,3 MB puede ejecutarse en portatiles en CPU, lo que lo hace viable en proyectos de humanidades digitales con recursos limitados.
- Uso en navegador para pruebas rapidas: el ZIP offline de 29 MB permite abrir `reader.html`, seleccionar una linea y transcribirla sin instalar Python, util para revisar material propio con cajas dibujadas a mano.
- Integracion en pipelines de extraccion de datos: mediante `FrakturReader` o `read_line.py` se pueden procesar lotes de recortes en un script, cargando el lector una sola vez para muchos recortes.
- Estudio comparativo de modelos OCR historicos: el repositorio incluye las lecturas de 1675 y del nuevo lector sobre 19.141 rectangulos, lo que permite reproducir la evaluacion y comparar metodologias.

## Benchmarks y rendimiento

El autor publica resultados de error de caracteres (CER) sobre escaneos originales de 110 numeros, comparando el lector de 1675 con el nuevo y contando aciertos exactos (lineas completas iguales a la transcripcion normalizada de la biblioteca).

| Ano | Numeros | Lineas | Lector 1675 | Lector nuevo | Exactos antes | Exactos ahora |
|---|---:|---:|---:|---:|---:|---:|
| 1677 | 17 | 5.835 | 20,05 % | 15,50 % | 159 | 515 |
| 1678 | 11 | 3.741 | 9,77 % | 7,36 % | 433 | 829 |
| 1683 | 26 | 9.565 | 6,92 % | 4,40 % | 1.208 | 3.036 |
| Todos | 54 | 19.141 | 11,63 % | 8,50 % | 1.800 | 4.380 |

Adicionalmente, sobre 54 numeros posteriores en copias WebP en escala de grises (19.141 rectangulos), el CER medio bajo del 11,76 % al 8,57 %; todos los 54 numeros mejoraron. El nuevo lector hizo menos ediciones en 13.511 lineas, empato en 4.641 y hizo mas en 989; recupero 15.289 coincidencias de palabras de referencia y perdio 1.251 (contando cada palabra distinta de cuatro o mas letras o digitos una vez por linea, sin distinguir mayusculas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX de 5,3 MB esta disenado para ejecutarse en portatiles sin GPU mediante ONNX Runtime.
- VRAM estimada: no disponible; el modelo cabe con holgura en memoria de sistema en CPU y ocuparia muy poco en GPU (orden de pocos MB).
- GPU recomendadas: no disponibles; el autor no documenta GPU especificas y el enfoque es CPU.
- Cabida en GPU de consumo: si, en cualquier GPU de consumo (incluso integradas), aunque no se publican mediciones.
- Opciones de despliegue: ONNX Runtime (Python), lector offline de navegador (`reader.html`) y script `read_line.py`/`read_alto.py`; los pesos PyTorch estan incluidos (`model.safetensors`, `reader.py`).
- Latencia y throughput: no disponibles. La evaluacion cubre 19.141 rectangulos en CPU con los lectores de 1675 y el nuevo, pero no se detallan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foliokestrel/haarlem-1677-1683-line-ocr | 1.315.513 | No disponible (OCR de linea) | 8,50 % sobre 19.141 lineas | CC-BY-SA-4.0 | Hugging Face (ONNX y safetensors) |
| foliokestrel/haarlem-1675-line-ocr | No disponible | No disponible (OCR de linea) | 11,63 % sobre las mismas 19.141 lineas | No disponible | Hugging Face (modelo base) |
| OCR general de neerlandes | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos concretos publicada es frente al lector de 1675; para otros modelos OCR historicos de neerlandes no se dispone de resultados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo por seleccion de entrenamiento: las lineas de entrenamiento se escogieron por coincidir ampliamente con una lectura OCR general, lo que favorece la letra legible y puede penalizar impresiones deficientes.
- Riesgo de errores concretos: lineas individuales pueden empeorar, sobre todo cuando el recorte corta una palabra; el autor recomienda verificar citas, nombres y numeros contra el escaneo.
- Cobertura temporal y geografica estrecha: entrenado con 229 numeros de Haarlem de 1677, 1678 y 1683; la transferencia a otras fechas, tipografias o publicaciones no esta documentada.
- Idioma unico: solo neerlandes (`nl`); no soporta otros idiomas ni texto manuscrito, segun la informacion disponible.
- Dependencia de cajas de linea: para paginas completas necesita rectangulos ALTO validos; las cajas rotadas o invalidas devuelven prediccion nula.
- Licencia CC-BY-SA-4.0: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones antes de uso comercial.
- Riesgo de alucinacion tipico de OCR: puede generar letras o palabras plausibles pero incorrectas en signos, cifras y nombres propios; no debe usarse sin verificacion en contextos documentales criticos.
- Sin datos de latencia, throughput ni requisitos de GPU; las afirmaciones de rendimiento en CPU no van acompanadas de tiempos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr
- Modelo base (1675): https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Revision concreta del modelo base 1675 referenciada en la model card: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/tree/d45c85c3dd85d1bffdb439c8293cfe8ff7c13bdb
- Lector offline de navegador: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr/resolve/main/browser/haarlem-reader.zip?download=true
- Pagina de ejemplo 1678-06-07, pagina 2: https://resolver.kb.nl/resolve?urn=ddd:010927740:mpeg21:p002
- Pagina de ejemplo 1678-11-08, pagina 1: https://resolver.kb.nl/resolve?urn=ddd:010759189:mpeg21:p001
- Archivos de evaluacion en el repo: `evaluation/README.md`, `evaluation/examples.json`, `evaluation/scan-issues.csv`, `evaluation/gained.png`, `evaluation/lost.png`
- Documentacion de uso y pruebas de navegador: `browser/README.md` y `browser/nederlands.md`
- Instrucciones de entrenamiento y plan de evaluacion: `training/README.md`, `training/plan.md`
- Arquitectura y scripts en el repo: `reader.py`, `read_line.py`, `read_alto.py`, `labels.py`, `config.json`, `requirements.txt`
