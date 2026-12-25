# cun-research/CunSeg

## Resumen

CunSeg es un conjunto de modelos neuronales pequenos para la segmentacion de palabras en vietnamita (word segmentation), es decir, la tarea de insertar espacios entre las unidades lexicas de un texto vietnamita, que se escribe sin separacion explicita entre palabras. Lo desarrolla el proyecto cun-research y se distribuye en formato ONNX, con variantes de distinto tamano (balanced, max, lite y nano) que van desde 0,69 MB hasta 4,08 MB.

El problema que resuelve es una etapa de preprocesado critica en cualquier pipeline de PLN en vietnamita: sin una segmentacion correcta, los tokenizadores y modelos posteriores rinden peor. CunSeg esta disenado para ejecutarse en CPU, sin dependencias externas, en entornos offline y de borde (Windows, Android, WebAssembly), e incluye robustez frente a texto sin diacriticos, en mayusculas, con ortografia de chat (teencode) y sin espacio tras la puntuacion.

Es relevante ahora porque combina modelos de menos de 5 MB con una F1 de palabras de 0,983 en UD Vietnamese-VTB, lo que permite ejecutar segmentacion de alta calidad en dispositivos sin GPU. La libreria de ejecucion esta escrita en Rust y tambien existe un binario nativo con las reglas de RDRsegmenter para compatibilidad exacta con VnCoreNLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de silabas, CNN de caracteres, TCN dilatada y etiquetado B/I |
| Parametros totales | No disponible (tamanos de fichero ONNX: 0,69 MB, 1,17 MB, 2,35 MB y 4,08 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (todas las variantes ONNX) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | apache-2.0-with-attribution-condition (categoria "other") |
| Formato de pesos | ONNX (cun-seg.onnx, cun-seg-max.onnx, cun-seg-lite.onnx, cun-seg-nano.onnx) y binario cun-seg.bin |

## Arquitectura y entrenamiento

CunSeg es un modelo de etiquetado de tokens (token classification) con etiquetas B/I. La arquitectura combina embeddings de silabas, una CNN sobre caracteres y una red convolucional temporal dilatada (TCN) que produce las etiquetas por token. Existen cuatro perfiles de red: balanced (por defecto), max (red mayor), lite y nano (las mas ligeras). Todos se distribuyen cuantizados en INT8. Ademas, se incluye `cun-seg.bin`, un fichero nativo de 0,17 MB que contiene las reglas de RDRsegmenter para programas que necesitan exactamente su salida.

El entrenamiento se asocia al conjunto de datos undertheseanlp/UDD-1, segun los metadatos del modelo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Los vocabularios son especificos de cada perfil (vocab.json para balanced y max, vocab-lite.json para lite y vocab-nano.json para nano) y mezclarlos corrompe silenciosamente los identificadores OOV, segun advierte el autor. La ejecucion puede hacerse con la libreria propia en Rust (DLL de Windows, biblioteca de Android, WebAssembly y paquete de Python) o con ONNX Runtime.

## Capacidades

- Segmentacion de palabras en vietnamita con etiquetado B/I.
- Robustez ante texto sin diacriticos, en mayusculas (Title Case), con ortografia de chat (teencode) y sin espacio despues de la puntuacion.
- Inferencia en CPU, sin dependencias de bibliotecas externas ni conexion a red (offline).
- Despliegue en entornos de borde: Windows, Android y WebAssembly.
- Compatibilidad exacta con VnCoreNLP/RDRsegmenter mediante `cun-seg.bin`.
- Ejecucion mediante ONNX Runtime o con la libreria propia escrita en Rust.
- Verificacion de integridad de ficheros con `SHA256SUMS` y `manifest.json`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; su unica tarea es la segmentacion.

## Casos de uso

- Preprocesado de corpus vietnamitas: insertar delim327 de palabras antes de alimentar modelos de PLN o tokenizadores, mejorando la calidad de cualquier tarea posterior. CunSeg ofrece una F1 de 0,983 en UD-VTB.
- Motor de busqueda o indice invertido en vietnamita: la segmentacion es necesaria para construir un indice de palabras fiable; el modelo es lo bastante rapido (hasta 416.101 silabas por segundo en nano) para indexar grandes colecciones en CPU.
- Aplicaciones moviles Android sin conexion: la libreria de Android y los modelos de 0,69 a 2,35 MB permiten segmentar texto en el dispositivo sin red ni GPU.
- Procesamiento de mensajes de usuario y redes sociales: el modelo ha sido evaluado con ortografia de chat (teencode) y texto sin diacriticos, escenarios habituales en comentarios reales.
- Pipelines de OCR y documentos escaneados: al tolerar texto en mayusculas y sin diacriticos, resulta adecuado para texto extraido de imagenes que no contiene acentos.
- Normalizacion de textos de formularios y titulos: la variante sin diacriticos en mayusculas, habitual en formularios, obtiene valores altos en el conjunto de pruebas "untitled" (0,9544 en balanced v1.3.0).
- Servicios web o de escritorio con ONNX Runtime: al ser ficheros ONNX estandar, se integran en servidores o aplicaciones de escritorio donde ya existe una infraestructura de inferencia.
- Compatibilidad con VnCoreNLP: `cun-seg.bin` reproduce las reglas de RDRsegmenter para proyectos que requieren exactamente la misma salida que la herramienta de referencia.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados) para los modelos balanced (v1.3.0) y comparativa de perfiles:

| Conjunto de evaluacion | Word F1 (balanced v1.3.0) | Word F1 (max v1.3.0) | Word F1 (lite v1.3.0) | Word F1 (nano v1.3.0) |
|---|---:|---:|---:|---:|
| UD Vietnamese-VTB (test, etiquetas humanas) | 0,9830 | 0,9836 | 0,9827 | 0,9815 |
| UD Vietnamese-TueCL (test, etiquetas humanas) | 0,9046 | 0,9041 | 0,9054 | 0,9049 |
| UDD-1 gold (92 frases, etiquetas humanas) | 0,8562 | 0,8536 | 0,8429 | 0,8503 |
| UDD-1 silver (acuerdo con referencia, NO exactitud) | 0,9715 | no disponible | no disponible | no disponible |

Otros resultados del autor (balanced v1.3.0, deducidos de la tabla de versiones):

| Conjunto | Word F1 |
|---|---:|
| Wikipedia | 0,9933 |
| Web | 0,9944 |
| 12 ensayos, minusculas | 0,9934 |
| UD-VTB sin diacriticos | 0,9761 |
| UD-VTB en Title Case | 0,9793 |
| UD-VTB sin espacio tras puntuacion | 0,9733 |
| Ortografia de chat (teencode) | 0,9817 |
| Conjunto duro (media, 18 tipos) | 0,9734 |

Tamanos y velocidad por perfil (medidas por el autor):

| Perfil | Tamano (MB) | Mediana por frase (ms) | Silabas por segundo |
|---|---:|---:|---:|
| balanced | 2,35 | 0,20 | 168.239 |
| max | 4,08 | 0,34 | 90.179 |
| lite | 1,17 | 0,15 | 239.435 |
| nano | 0,69 | 0,10 | 416.101 |

No se dispone de comparacion con modelos de terceros en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. Los modelos ocupan entre 0,69 MB y 4,08 MB en disco (INT8) y se ejecutan en CPU.
- GPU recomendadas: ninguna; el uso previsto es CPU, incluidos dispositivos de borde.
- Cabe en cualquier equipo convencional, incluidos moviles Android, porque el modelo mas grande pesa 4,08 MB.
- Opciones de despliegue: ONNX Runtime, libreria Rust propia de cun-research (DLL para Windows, biblioteca Android, WebAssembly, paquete Python). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados por el autor (v1.3.0): mediana por frase de 0,10 ms (nano) a 0,34 ms (max); velocidad en texto largo de 90.179 a 416.101 silabas por segundo segun el perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CunSeg (balanced) | 2,35 MB ONNX | no disponible | F1 0,983 en UD-VTB | apache-2.0-with-attribution-condition | ONNX, Rust, Android, WASM, Python |
| RDRsegmenter (cun-seg.bin) | 0,17 MB de reglas | no disponible | F1 1,0 (referencia) | no disponible | Binario nativo incluido |
| Otros segmentadores neuronales vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "apache-2.0-with-attribution-condition", que exige atribucion; no es una licencia Apache 2.0 estandar. Revisar `LICENSE` antes de uso comercial.
- El conjunto de evaluacion UDD-1 silver mide "acuerdo con la referencia, no exactitud" (0,9715); no debe interpretarse como rendimiento real.
- Los benchmarks del model-index no estan verificados (`verified: false`) y proceden del propio autor.
- Solo cubre vietnamita; no hay soporte para otros idiomas.
- Los vocabularios son especificos por perfil: mezclar `vocab.json`, `vocab-lite.json` y `vocab-nano.json` corrompe silenciosamente los identificadores OOV.
- En el conjunto duro, el rendimiento baja notablemente en titulos sin diacriticos (0,9544 balanced v1.3.0) y en correos largos con division ambigua (0,9187 balanced v1.3.0).
- Es un modelo de segmentacion, no un modelo de lenguaje: no genera texto ni razona; los errores se limitan a fronteras de palabras.
- La longitud de contexto, el numero de parametros y los datos de entrenamiento no estan disponibles.
- El tamano del repositorio se informa como 0,0 GB, aunque los ficheros individuales indican los tamanos de la tabla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cun-research/CunSeg
- Pagina de releases (Windows, Android, WebAssembly, Python): https://github.com/cun-research/CunSeg/releases
- Conjunto de datos UDD-1: https://huggingface.co/datasets/undertheseanlp/UDD-1
