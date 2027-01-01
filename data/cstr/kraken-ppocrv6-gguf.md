# cstr/kraken-ppocrv6-GGUF

## Resumen

`cstr/kraken-ppocrv6-GGUF` es un repositorio de conversiones a GGUF de los reconocedores de lineas de texto multilingues PP-OCRv6 publicados para kraken 7.1 por Benjamin Kiessling (ALMAnaCH, Inria Paris). Se trata de modelos ligeros de reconocimiento optico de caracteres (OCR) y reconocimiento de texto manuscrito (HTR) que procesan una linea de imagen y devuelven su transcripcion, tanto en documentos impresos como manuscritos.

El repositorio incluye tres variantes (tiny, small y medium) con aproximadamente 0,69 M, 3,24 M y 15,92 M de parametros respectivamente, todas con pesos F16 y cabeza de salida en F32. Son reconocedores CTC con backbone convolucional ligero y cuello de modelado de secuencia no recurrente, con un vocabulario de 1.623 clases y altura de linea fija de 96 pixeles para los checkpoints de kraken.

La relevancia practica de esta publicacion es que permite ejecutar estos reconocedores fuera del ecosistema Python de kraken mediante el runtime nativo C++ de CrispEmbed, con inferencia en CPU y un CLI simple (`crispembed -m <gguf> --ocr line.png`). La licencia Apache-2.0 y la trazabilidad de las conversiones (hashes SHA-256 de safetensors de origen y de los GGUF generados) facilitan su integracion en pipelines documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera + cuello de modelado de secuencia no recurrente, decodificacion CTC |
| Parametros totales | 15.815.639 (metadatos del Hub); variantes: tiny ~0,69 M, small ~3,24 M, medium ~15,92 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; entrada de una linea por imagen, altura de linea 96 pixeles en checkpoints kraken |
| Tipos de cuantizacion | F16 (pesos) con cabeza F32; el autor indica que se puede cuantizar con `crispembed-quantize` y reverificar |
| Idiomas soportados | 44 idiomas en 10 sistemas de escritura segun la model card; etiquetas del Hub: latin, hebreo, arabe, griego y sirio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en los repositorios upstream `small-models-for-glam/kraken-ppocrv6-*`) |

## Arquitectura y entrenamiento

Los modelos son reconocedores de lineas CTC: una backbone convolucional ligera seguida de un cuello de modelado de secuencia no recurrente, con 1.623 clases de salida. Procesan una linea de texto de altura 96 pixeles y generan la secuencia de caracteres de forma voraz mediante CTC. El repositorio contiene tres escalas (tiny, small y medium) que cubren distintos compromisos entre tamano y calidad.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a reconocedores CTC). Los modelos originales fueron publicados por Benjamin Kiessling (ALMAnaCH, Inria Paris) para kraken 7.1. Las conversiones GGUF se realizaron con el script `models/convert-ppocrv6-to-gguf.py` de CrispEmbed, que realiza deteccion automatica de safetensors de Kraken, fusion RepDWConv/BatchNorm, pesos F16 y cabeza F32.

## Capacidades

- Reconocimiento de lineas de texto impresas y manuscritas en 44 idiomas y 10 sistemas de escritura (etiquetas del Hub: latin, hebreo, arabe, griego, sirio).
- Decodificacion CTC voraz en modo escalar y por lotes.
- Inferencia en CPU mediante el runtime nativo `src/ppocrv6_ocr.cpp` de CrispEmbed, con despacho por metadatos, `tensor_invert` RGB y altura de entrada dinamica.
- CLI: `crispembed -m <gguf> --ocr line.png`.
- Variables de entorno para ajuste: `CRISPEMBED_PPOCRV6_KRAKEN_PAD_X` (padding horizontal) y `CRISPEMBED_PPOCRV6_KRAKEN=0` (opt-out).
- No dispone de language model, beam search ni rescoring interno; solo CTC voraz.
- No realiza deteccion ni segmentacion de pagina: procesa una linea por imagen.

## Casos de uso

- Digitalizacion de fondos manuscritos medievales: el modelo reconoce lineas manuscritas en latin; la evaluacion del autor sobre 40 lineas de `Teklia/HOME-Alcar-line` muestra un CER medio de 0,229 en la variante medium, adecuado para transcripcion asistida con revision humana.
- Procesamiento de documentos historicos multilingues: al cubrir latin, hebreo, arabe, griego y sirio, sirve para digitalizar colecciones mixtas combinando deteccion de lineas (BLLA de Kraken o un detector PP-OCRv6) con la etapa de reconocimiento.
- OCR en entornos sin GPU: al ser modelos de 0,69 M a 15,92 M de parametros con runtime C++ sobre CPU, se pueden desplegar en servidores modestos o en ciclos batch masivos de digitalizacion.
- Pipelines de archivo con trazabilidad: los hashes SHA-256 de upstream y de cada GGUF permiten fijar versiones y auditar el origen de los pesos.
- Extraccion de texto en aplicaciones con restricciones de licencia permisiva: la licencia Apache-2.0 permite uso comercial e integracion en productos siempre que se respeten las condiciones de atribucion.
- Experimentacion en reconocimiento de escritura con modelos ligeros: las tres variantes permiten comparar calidades y latencias (CER medio de 0,2565 en tiny, 0,2397 en small y 0,2290 en medium en el mismo panel de 40 lineas).
- Evaluacion de cuantizaciones: el autor sugiere cuantizar con `crispembed-quantize` y volver a ejecutar un panel de lineas antes de confiar en el archivo cuantizado.

## Benchmarks y rendimiento

Evaluacion realizada por el autor el 2026-12-31 sobre 40 lineas de test de `Teklia/HOME-Alcar-line` (licencia MIT, lineas manuscritas latinas medievales con transcripcion diplomatica), decodificadas en CPU con el runtime nativo. Normalizacion: NFKC + minusculas para CER/WER, mas una variante sin puntuacion (`cer_np`/`wer_np`); se elimina la marca `¬` del ground truth.

| Modelo | CER medio | CER micro | WER medio | CER sin puntuacion | WER sin puntuacion |
|---|---:|---:|---:|---:|---:|
| tiny | 0,2565 | 0,2715 | 0,6974 | 0,2392 | 0,6590 |
| small | 0,2397 | 0,2534 | 0,6563 | 0,2232 | 0,6001 |
| medium | 0,2290 | 0,2407 | 0,6334 | 0,2139 | 0,5766 |

El propio autor advierte que se trata de un subconjunto de 40 lineas de un solo benchmark medieval en latin y no constituye una afirmacion de calidad general. El CER elevado refleja abreviaturas medievales, la ausencia de language model o beam decoding y el cambio de dominio frente a la mezcla de entrenamiento; los numeros del modelo base multilingue (9,12 % CER en latin sobre su propio test mixto) no son directamente comparables.

## Requisitos de hardware

- VRAM estimada: muy baja dado el tamano (tiny ~0,69 M, small ~3,24 M, medium ~15,92 M de parametros), pero la informacion disponible no aporta cifras concretas de VRAM; el autor valida la ejecucion en CPU con el runtime nativo.
- GPU recomendadas: no disponible; al ser modelos de pocos millones de parametros, no se requieren GPU de datacenter para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer actual, aunque la model card solo documenta inferencia en CPU.
- Opciones de despliegue: runtime nativo CrispEmbed (`src/ppocrv6_ocr.cpp`, CLI `crispembed`), formato GGUF; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras; el autor indica decodificacion local en CPU en modo escalar y por lotes.

## Comparativa con modelos similares

No disponemos de datos de modelos comparables en la informacion proporcionada (ni de la misma categoria de reconocedores OCR/HTR ligeros en GGUF ni cifras comparativas de PP-OCRv6 respecto a Tesseract u otros reconocedores).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraken-ppocrv6 tiny/small/medium (este repo) | ~0,69 M / ~3,24 M / ~15,92 M | No aplica (linea a linea) | CER 0,2290-0,2565 en HOME-Alcar 40 lineas | Apache-2.0 | Hugging Face (GGUF) y repos `small-models-for-glam` (safetensors) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; el reconocimiento puede degradarse en dominios alejados de la mezcla de entrenamiento (el propio benchmark muestra CER de ~0,23 en manuscrito medieval).
- Riesgo de alucinacion: no existe language model ni rescoring; la salida CTC voraz puede contener errores en abreviaturas, puntuacion y caracteres poco frecuentes, sin mecanismos de correccion interna.
- Limitaciones de contexto y entrada: una linea por imagen; la deteccion y segmentacion de pagina es una etapa separada (detector PP-OCRv6 o BLLA de Kraken). No hay soporte de documentos completos.
- Altura de linea: los checkpoints de kraken asumen 96 pixeles; el runtime admite altura dinamica pero conviene validar el reescalado.
- Cuantizacion: solo se distribuyen GGUF F16; el autor recomienda re-evaluar un panel de lineas tras cuantizar con `crispembed-quantize`.
- Licencia: Apache-2.0 permite uso comercial con atribucion; los benchmarks usan `Teklia/HOME-Alcar-line` bajo licencia MIT.
- Repositorio muy reciente (creado el 2026-12-31) con 0 descargas y 0 likes; sin evidencia de uso en produccion por parte de terceros.
- La model card no detalla el entrenamiento (tokens, datasets, hiperparametros) ni cifras de latency/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/kraken-ppocrv6-GGUF
- Repositorios upstream (safetensors): `small-models-for-glam/kraken-ppocrv6-tiny`, `small-models-for-glam/kraken-ppocrv6-small`, `small-models-for-glam/kraken-ppocrv6-medium` (en Hugging Face)
- Model cards originales (Zenodo): registros 21788403 (tiny), 21788405 (small) y 21788410 (medium), Benjamin Kiessling, ALMAnaCH/Inria Paris
- Proyecto kraken (`mittagessen/kraken`) y CrispEmbed (runtime nativo C++ y script `models/convert-ppocrv6-to-gguf.py`, commit `7bce124cb` del 2026-12-31)
- Benchmark: `Teklia/HOME-Alcar-line` (Hugging Face, licencia MIT)
