# ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8

## Resumen

ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8 es una conversion a ONNX del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B V3, realizada por el autor ideaplexa (Voicetypr) con cuantizacion dinamica selectiva a INT8. El modelo original emplea una arquitectura TDT (Token-and-Duration Transducer) de aproximadamente 600 millones de parametros, disenada para transcripcion de voz con marcas de tiempo a nivel de palabra. Esta variante no ha sido reentrenada ni ajustada: se limita a convertir el checkpoint original (`.nemo`) a ONNX y a cuantizar un subconjunto de matrices de pesos a 8 bits, manteniendo el resto en float32.

La relevancia de esta version radica en que permite ejecutar el modelo en CPU con el cargador TDT sin modificar de `parakeet-rs`, lo que facilita el despliegue en entornos sin GPU. El autor reporta mejoras de WER y de tiempo de procesamiento frente a otra exportacion INT8 publica de referencia sobre 100 clips de Google FLEURS en cuatro idiomas (ingles, aleman, espanol y polaco). El paquete completo ocupa 948.100.165 bytes (aproximadamente 0,9 GB) repartidos en tres ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), conversion a ONNX |
| Parametros totales | 0,6 B (aproximadamente 600 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico selectivo en un subconjunto de matrices; resto en float32 |
| Idiomas soportados | no disponible en la model card; evaluado en ingles, aleman, espanol y polaco |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (tres ficheros, 948.100.165 bytes en total) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B V3, un sistema de reconocimiento automatico del habla basado en arquitectura TDT (Token-and-Duration Transducer), que predice conjuntamente tokens de texto y duraciones, lo que permite emitir marcas de tiempo a nivel de palabra. Esta variante se ha obtenido convirtiendo el checkpoint original `parakeet-tdt-0.6b-v3.nemo` (SHA-256 `3cbdc85877e668ca7b82d0d56770eb1fac76691f55d6b97545e8d61ca588d10d`, revision `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`) a ONNX mediante NVIDIA NeMo.

No se ha realizado entrenamiento ni fine-tuning, ni se ha usado voz de calibracion para la cuantizacion. La cuantizacion es dinamica y selectiva: solo un conjunto elegido de matrices de pesos pasa a 8 bits, mientras el resto permanece en float32. El tokenizador y el vocabulario no se han modificado. El paquete de tres ficheros se carga con el cargador TDT sin cambios de `parakeet-rs`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en CPU mediante ONNX Runtime.
- Marcas de tiempo a nivel de palabra (word timestamps) habilitadas en las pruebas reportadas.
- Inferencia multihilo configurable (intra-op threads); el autor verifico resultados identicos con uno y dos hilos.
- Evaluado en ingles, aleman, espanol y polaco; el conjunto completo de idiomas soportados no esta documentado en la model card.
- Compatibilidad con el cargador TDT de `parakeet-rs` 0.3.8 sin modificaciones.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de audio en servidores sin GPU: al ejecutarse con el execution provider de CPU de ONNX Runtime, el modelo es adecuado para despliegues en contenedores o maquinas virtuales donde no hay acelerador disponible, con un tiempo de procesamiento por audio de aproximadamente 0,072-0,076 segundos por segundo de audio en las pruebas del autor.
- Subtitulado y generacion de transcripciones con marcas de tiempo: la arquitectura TDT emite timestamps a nivel de palabra, lo que permite alinear el texto con el audio para generar subtitulos o indices de busqueda.
- Procesamiento por lotes de grabaciones en cuatro idiomas (ingles, aleman, espanol, polaco): el modelo fue evaluado especificamente en estos idiomas con clips de FLEURS, por lo que es una opcion razonable para pipelines multilingues limitados a ese conjunto.
- Integracion en aplicaciones de escritorio o edge con `parakeet-rs`: el paquete de tres ficheros se carga con el cargador TDT sin cambios, lo que simplifica la integracion en herramientas nativas que ya usen esa libreria.
- Transcripcion de reuniones o notas de voz en CPU: el tamano de 0,9 GB y la ejecucion en CPU permiten desplegar el modelo en portatiles o equipos de sobremesa sin GPU dedicada, como el Ryzen 7 5825U usado en las pruebas.
- Pipelines de analitica de audio a escala moderada: la mejora de WER reportada frente a la exportacion INT8 de referencia (5,81 % frente a 8,94 % en crudo en el entorno Linux) lo hace preferible cuando la precision importa y no hay GPU disponible.

## Benchmarks y rendimiento

El autor reporta resultados sobre 100 clips publicos del test set de Google FLEURS (25 por idioma: ingles, aleman, espanol y polaco), sin grabaciones sinteticas ni privadas. El control es una exportacion INT8 publica ampliamente usada del mismo modelo.

| Entorno | WER crudo candidato | WER crudo control | WER normalizado candidato | WER normalizado control | Tiempo de procesamiento |
|---|---:|---:|---:|---:|---|
| Linux AMD EPYC cloud, 2 hilos intra-op | 5,81 % | 8,94 % | 5,89 % | 8,61 % | 0,07219 vs 0,08025 (ratio procesamiento/audio); ratios repetidos 0,84-0,88 |
| Windows Ryzen 7 5825U, 8 hilos intra-op | 5,73 % | 8,77 % | 5,80 % | 8,48 % | 0,0759 vs 0,0848 (ratio procesamiento/audio); ratio 0,895 |

Notas metodologicas del autor: el WER crudo aplica NFKC, minusculas, eliminacion de puntuacion y simbolos, y distancia de edicion a nivel de palabra (2.270 palabras de referencia). El WER normalizado expande digitos enteros a palabras cardinales segun el idioma en ambos lados (2.310 palabras); no es una normalizacion inversa contextual completa. Los tiempos son tiempos de procesamiento, no tiempos de pared de la aplicacion. En Windows, candidato y control se intercalaron dentro del mismo proceso sobre los mismos clips. En la nube, el texto candidato coincidio en 100/100 clips con uno y dos hilos y antes y despues del empaquetado final. El autor advierte que los resultados describen este pequeno conjunto de cuatro idiomas y no constituyen una garantia universal de precision o velocidad.

## Requisitos de hardware

- VRAM: no aplica para ejecucion en CPU; el paquete ONNX ocupa 948.100.165 bytes (aproximadamente 0,9 GB) en disco. Para ejecucion en GPU no se proporcionan datos.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU con el execution provider de ONNX Runtime.
- Cabe en consumer GPU: no disponible (no se documenta ejecucion en GPU).
- Opciones de despliegue: ONNX Runtime 1.28.0 (API 28) con execution provider de CPU, probado con `parakeet-rs` 0.3.8 y `ort` 2.0.0-rc.13.
- Latencia y throughput: en Linux AMD EPYC cloud con 2 hilos intra-op, ratio procesamiento/audio de 0,07219 (candidato) frente a 0,08025 (control); en Windows Ryzen 7 5825U con 8 hilos intra-op, 0,0759 frente a 0,0848. Son tiempos de procesamiento, no de pared.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8 | 0,6 B | no disponible | WER crudo 5,73-5,81 % en FLEURS (4 idiomas) | CC-BY-4.0 | ONNX, Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 0,6 B | no disponible | no disponible en la informacion | no disponible en la informacion | checkpoint `.nemo`, Hugging Face |
| Exportacion INT8 publica de referencia (control) | 0,6 B | no disponible | WER crudo 8,77-8,94 % en FLEURS (4 idiomas) | no disponible | no disponible |

El autor no identifica por nombre la exportacion INT8 de control, solo la describe como una exportacion INT8 publica ampliamente usada del mismo modelo. No se dispone de datos de benchmarks del modelo original NVIDIA en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion cubre solo 100 clips de FLEURS en cuatro idiomas (ingles, aleman, espanol y polaco); el autor advierte explicitamente que no es una garantia universal de precision ni de velocidad.
- El WER normalizado no realiza normalizacion inversa contextual completa: solo expande digitos enteros a palabras cardinales.
- La cuantizacion es dinamica y selectiva, sin voz de calibracion; no se documenta el impacto de la cuantizacion en dominios distintos de FLEURS (ruido, acentos, audio telefonico, etc.).
- La lista completa de idiomas soportados no esta disponible en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio preservar la atribucion a NVIDIA, el enlace a la licencia y la nota de modificaciones al redistribuir. No implica respaldo de NVIDIA.
- El modelo es exclusivamente ASR: no soporta generacion de texto, razonamiento, tool calling ni agentes.
- Los tiempos reportados son de procesamiento, no de pared de la aplicacion, y dependen del hardware y del numero de hilos.
- No se documenta soporte de GPU ni de otros execution providers de ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8
- Modelo base NVIDIA Parakeet TDT 0.6B V3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3/tree/541d1f99c6b0c3cd0b11a95167540bb8edefd82b
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
