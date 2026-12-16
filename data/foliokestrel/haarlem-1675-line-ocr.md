# foliokestrel/haarlem-1675-line-ocr

## Resumen

`foliokestrel/haarlem-1675-line-ocr` es un modelo de OCR de linea especializado en la transcripcion de recortes horizontales de linea procedentes de escaneos del periodico historico neerlandes *Oprechte Haerlemsche courant* de 1675. Lo desarrolla el usuario `foliokestrel` como una adaptacion (fine-tuning cuantizado) del modelo base `foliokestrel/folio-dutch-newspaper-ocr`, un lector OCR generico de prensa neerlandesa. El modelo resuelve un problema concreto de digitalizacion de patrimonio documental: la lectura fiable de tipografia antigua neerlandesa con grafias historicas, ligaduras y la s larga, manteniendo la ortografia original para busqueda posterior.

Con 1.315.513 parametros, el modelo es extremadamente ligero y esta disenado para ejecutarse en CPU sin conexion mediante ONNX Runtime, lo que facilita su despliegue en entornos de archivo y biblioteca sin infraestructura GPU. La adaptacion al titulo y ano concretos reduce el error de caracter por numero de la version generica de prensa neerlandesa (de 17,76 % a 10,49 % en las lineas de evaluacion), lo que lo convierte en un ejemplo de especializacion por dominio sobre un modelo base pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de image-to-text, exportado a ONNX) |
| Parametros totales | 1.315.513 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operacion por linea, sin ventana de texto definida) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye ya cuantizado respecto al base, segun etiqueta `base_model:quantized`) |
| Idiomas soportados | neerlandes (nl), con ortografia historica del siglo XVII |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (tipo de red, encoder visual, decoder o mecanismo de atencion) en la informacion proporcionada. El modelo es una adaptacion del base `foliokestrel/folio-dutch-newspaper-ocr`, entrenada sobre el dataset `foliokestrel/haarlem-1675-newspaper-ocr`, que contiene imagenes de escaneos y transcripciones corregidas de lineas del periodico. La evaluacion se realizo sobre 4.757 lineas elegibles de 14 numeros separados por issue (293.187 caracteres de referencia), lo que indica un particionado por numero de periodico para evitar fuga de datos.

La innovacion tecnica destacable no esta en la arquitectura sino en el flujo de trabajo: el lector preserva grafias historicas, mayusculas y puntuacion, y normaliza la s larga y ligaduras comunes para facilitar la busqueda. Ademas, el paquete incluye utilidades para procesar paginas completas con cajas ALTO XML, extender cajas de linea cortas (`--extend-short-lines`) y realizar busqueda visual de palabras que el OCR no recupero.

## Capacidades

- Transcripcion de lineas horizontales recortadas de escaneos de periodicos historicos neerlandeses.
- Preservacion de ortografia historica, mayusculas y puntuacion del original.
- Normalizacion de la s larga y ligaduras comunes para busqueda.
- Procesamiento por lotes de multiples lineas en orden de lectura en un solo proceso.
- Transcripcion de paginas completas a partir de imagen y ALTO XML con coordenadas de pixel, generando un registro JSON por linea.
- Extension automatica de cajas de linea cortas estimando el borde derecho a partir de lineas vecinas.
- Busqueda visual de palabras ausentes en el OCR (busqueda por palabra completa y busqueda de palabras partidas entre lineas).
- Ejecucion offline en CPU mediante ONNX Runtime.
- Interfaz web de ejemplo para probar lineas en el navegador y editar el texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general fuera del OCR de linea.

## Casos de uso

- Digitalizacion masiva de fondos de prensa historica neerlandesa: el modelo procesa lotes de recortes de linea en CPU, lo que permite digitalizar colecciones completas en servidores sin GPU y con coste energetico bajo.
- Busqueda de palabras en archivos historicos: al normalizar la s larga y ligaduras, el texto transcrito es indexable y recuperable con busquedas modernas, algo critico para investigadores que consultan corpus de los siglos XVII y XVIII.
- Reconstruccion de paginas con ALTO XML: integrado en pipelines de bibliotecas digitales, el script `read_alto.py` consume imagen de pagina y XML ALTO y devuelve un JSONL por linea con ID, rectangulo, texto de archivo y prediccion nueva, facilitando la comparacion con transcripciones existentes.
- Control de calidad de transcripciones de archivo: al devolver tanto el texto de archivo como la prediccion, permite detectar discrepancias y priorizar revisiones humanas en lineas con mayor riesgo.
- Recuperacion de terminos que el OCR generico pierde: la busqueda visual por palabra completa y por palabras partidas entre lineas permite localizar nombres propios o cifras que el OCR no recupero, con ejemplos documentados (por ejemplo, *Vennip* en el numero del 31 de mayo de 1672).
- Procesamiento de periodicos de anos vecinos: el modelo de 1675 reduce el error de caracter tambien en numeros de 1674 y 1676 (15,86 % frente a 24,74 % del lector generico en 660 lineas), por lo que sirve para series cercanas del mismo titulo.
- Aplicaciones de humanidades digitales y corpus linguisticos: la preservacion de la ortografia original permite estudios de variacion ortografica historica sin perder la forma impresa.

## Benchmarks y rendimiento

Evaluacion sobre 4.757 lineas elegibles de 14 numeros de 1675 (293.187 caracteres de referencia, peso igual por issue):

| Lector | Error de caracter medio por issue | Ediciones de caracter | Lineas exactas |
|---|---:|---:|---:|
| Lector generico de prensa neerlandesa | 17,76 % | 52.252 | 103 |
| Adaptacion Haarlem | 10,49 % | 30.813 | 569 |

Con `--extend-short-lines` sobre las mismas 4.757 lineas retenidas de 1675, 143 cajas cambiaron y el error medio por issue bajo de 10,49 % a 9,24 %, con cuatro lineas que empeoraron en caracteres.

Anos vecinos (11 numeros muestreados de 1674 y 1676, 660 lineas):

| Lector | Error medio por issue |
|---|---:|
| Lector generico de prensa neerlandesa | 24,74 % |
| Adaptacion Haarlem | 15,86 % |

Otros cinco titulos de prensa (split de test congelado KB IMPACT, 200 recortes de 38 paginas):

| Lector | Ediciones de caracter | Tasa de error |
|---|---:|---:|
| Lector generico de prensa neerlandesa | 321 | 5,33 % |
| Adaptacion Haarlem | 377 | 6,26 % |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU mediante ONNX Runtime, con 1.315.513 parametros.
- GPU recomendadas: no se documentan; no requiere GPU.
- Cabe en GPU de consumo: si, aunque su uso previsto es CPU; el modelo es lo bastante pequeno para ejecutarse en cualquier equipo.
- Opciones de despliegue: ONNX Runtime (via `read_line.py` y `read_alto.py` del paquete descargado con `hf download`), Python con Pillow (OpenJPEG para JPEG 2000), y las utilidades de evaluacion incluidas en el repo.
- Latencia y throughput: no disponibles de forma explicita; la model card menciona reproduccion en CPU para los anos vecinos, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 1675 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `foliokestrel/haarlem-1675-line-ocr` | 1.315.513 | no disponible | 10,49 % CER medio por issue | cc-by-sa-4.0 | Hugging Face |
| `foliokestrel/folio-dutch-newspaper-ocr` (base) | no disponible | no disponible | 17,76 % CER medio por issue | no disponible | Hugging Face |
| Otros lectores OCR de prensa historica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible en la informacion se limita al modelo base frente a su adaptacion; no se han documentado alternativas externas de la misma categoria con datos comparables.

## Limitaciones y advertencias

- El modelo esta especializado en un titulo y un ano concretos (*Oprechte Haerlemsche courant*, 1675); su rendimiento fuera de ese dominio es inferior, como muestra el 6,26 % de error en cinco titulos distintos frente al 5,33 % del lector generico.
- Las referencias de evaluacion son transcripciones de archivo normalizadas y corregidas; algunas cajas de origen cortan parte de la linea de referencia, por lo que las cifras miden acuerdo con esas referencias y no calidad absoluta.
- Riesgo de alucinacion en nombres, cifras y citas: la propia model card advierte de que, para trabajo que dependa de un nombre, numero o cita, se verifique contra el escaneo.
- En la busqueda de siete terminos documentados del numero del 31 de mayo de 1672, ambos lectores visuales fallaron las nueve ocurrencias marcadas, aunque la transcripcion corregida de la biblioteca contiene las siete grafias.
- Licencia cc-by-sa-4.0: permite uso comercial pero impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar la integracion en productos propietarios.
- El modelo procesa lineas individuales; no realiza segmentacion de pagina por si mismo y requiere cajas de linea (ALTO XML) o recortes ya preparados.
- La entrada JPEG 2000 requiere Pillow con soporte OpenJPEG.
- Las cajas ALTO rotadas o invalidas se omiten y su estado se reporta en la salida, lo que exige revisar el JSONL para no perder lineas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Dataset de imagenes y cajas de linea: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Busqueda de ejemplo (octubre de 1675, palabra *versch*): https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html#q=versch&month=1675-10&body=1&haarlem=1&line=010927556%2F1%2FP1_TL00140
- Lector de linea en el navegador (ejemplo de febrero): https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?reader=haarlem&example=1675
- Busqueda visual de ejemplo (1672, palabra *Vennip*): https://foliokestrel-folio-find.static.hf.space/word-search/haarlem-1672/index.html?q=Vennip
- Hoja de revision de cinco lineas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/resolve/main/evaluation/word-search/vennip-review.html?download=true
- Evaluacion de anchura de linea: evaluation/line-width/README.md (en el repositorio del modelo)
- Evaluacion de busqueda de palabras: evaluation/word-search/README.md
- Evaluacion de palabra completa: evaluation/whole-word/README.md
- Evaluacion de palabras partidas: evaluation/split-word-search/README.md
- Evaluacion de anos vecinos: evaluation/adjacent-years/README.md
- Evaluacion de busqueda de palabras de 1672: evaluation/1672-word-search/README.md
- Resumen de evaluacion por issue: evaluation/evaluation-summary.json
- Predicciones emparejadas: evaluation/evaluation.jsonl
- Ejemplo de registro: example.json
- Recurso de ejemplo KB (pagina 1 del numero del 8 de febrero de 1674): https://resolver.kb.nl/resolve?urn=ddd:010927313:mpeg21:p001:image y https://resolver.kb.nl/resolve?urn=ddd:010927313:mpeg21:p001:alto
