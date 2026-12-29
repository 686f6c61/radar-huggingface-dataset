# cyttic/exp44-crnn-mishneh-pre-k9-f2-seed43

## Resumen

`exp44-crnn-mishneh-pre-k9-f2-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de la serie de experimentos `exp44`, orientada a validar un metodo de lectura de paginas no etiquetadas. En concreto, se trata de un lector CRNN con capa de salida CTC entrenado desde cero (pretrain from scratch) con la semilla 43 sobre el *fold* 2 de un conjunto sintetico de 50.000 lineas de texto hebreo (`mt_glyph_d_f2_50k`).

El modelo se ha evaluado sobre dos paginas de desarrollo del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, escritura sefardi del siglo XV), con un resultado de CER de 0,3029 y WER de 0,9177 en decodificacion voraz (*greedy*). Con aproximadamente 5,33 millones de parametros es un modelo muy ligero, disenado para extraer transcripciones de lineas manuscritas en escritura hebrea historica a partir de imagenes.

Su relevancia es acotada pero tecnica: ilustra el uso de datos sinteticos para preentrenar lectores HTR cuando no hay transcripciones etiquetadas del manuscrito objetivo, un escenario habitual en proyectos de humanidades digitales con colecciones historicas. No obstante, las cifras de error publicadas son altas y el modelo no cuenta con descargas ni validacion externa en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con lineas sinteticas de escritura hebrea) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clasico para HTR: un extractor de caracteristicas convolucional seguido de capas recurrentes y una cabeza de salida con funcion de perdida CTC, lo que permite alinear secuencias de caracteres sin segmentacion previa a nivel de glifo. La informacion disponible no detalla el numero de capas convolucionales, el tipo de celda recurrente (LSTM o GRU), las dimensiones internas ni la resolucion de entrada.

El entrenamiento se realizo desde cero sobre 50.000 lineas sinteticas del conjunto local `mt_glyph_d_f2_50k`, sin preentrenamiento sobre datos reales del manuscrito. No se indica el numero de tokens o pasos de entrenamiento, ni si hubo tecnicas de aumento de datos, regularizacion o ajuste fino posterior. El experimento corresponde al *fold* 2 de una validacion cruzada con semilla 43, dentro de la serie `exp44` ("unlabelled-pages method").

## Capacidades

- Reconocimiento de texto manuscrito linea a linea en escritura hebrea historica (sefardi del siglo XV) mediante decodificacion CTC.
- Transcripcion de imagenes de linea a secuencias de caracteres sin segmentacion previa.
- Entrenamiento basado en datos sinteticos, lo que permite adaptarse a un manuscrito sin disponer de transcripciones etiquetadas del mismo.
- Salida en modo voraz (*greedy*) para evaluacion de CER y WER.
- No consta soporte de tool calling, agentes, vision multimodal generica, audio ni modo de razonamiento (*thinking*).
- No consta capacidad multilingue declarada: el entrenamiento se circunscribe a lineas sinteticas de escritura hebrea.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos historicos: el modelo procesa imagenes de linea del *Mishneh Torah* (Or. 10037) y produce transcripciones preliminares que un paleografo puede corregir, reduciendo el trabajo manual inicial aunque el CER de 0,30 exija revision intensa.
- Generacion de transcripciones para *crowdsourcing* y revision humana: al ser un modelo de 5,3 M de parametros, puede desplegarse en portatiles o navegador para ofrecer borradores a voluntarios de proyectos de humanidades digitales.
- Investigacion en metodos HTR sin etiquetas: sirve como linea base reproducible (semilla 43, *fold* 2) para comparar tecnicas de pretrain sintetico frente a modelos preentrenados en colecciones etiquetadas.
- Evaluacion de series de datos sinteticos: permite medir el impacto del conjunto `mt_glyph_d_f2_50k` en la calidad final del lector sobre paginas reales del manuscrito.
- Prototipado de pipelines de busqueda sobre fondos manuscritos: las transcripciones aproximadas pueden indexarse para localizacion de pasajes o palabras clave, con la precision limitada por el WER de 0,92.
- Docencia y formacion en HTR: por su tamano reducido y su licencia MIT, es adecuado como ejemplo didactico para explicar la arquitectura CRNN-CTC y la metrica CER en cursos de procesamiento de imagen y humanidades digitales.

## Benchmarks y rendimiento

La unica evaluacion publicada en la model card corresponde a dos paginas de desarrollo (152 lineas) del *Mishneh Torah*, Or. 10037, con decodificacion voraz:

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Paginas de desarrollo (Mishneh Torah, Or. 10037) | 152 | greedy | 0,3029 | 0,9177 |

No se han publicado resultados de benchmarks en la informacion disponible (no hay comparaciones con otros modelos HTR ni resultados en MMLU, HumanEval, GSM8K u otros benchmarks generales).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (float32), dado un modelo de 5,33 millones de parametros; aproximadamente 10-20 MB solo de pesos.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer reciente (GTX 1660, RTX 3050, RTX 4090) es sobrada, e incluso puede ejecutarse en CPU.
- Cabe ampliamente en GPU consumer y en equipos sin GPU dedicada (portatiles, Raspberry Pi con precauciones).
- Opciones de despliegue: al no estar en formato GGUF ni haber pipelines declarados, la inferencia requiere cargar los pesos safetensors con el codigo de entrenamiento original del autor; no consta soporte oficial en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones oficiales con modelos HTR de referencia en la informacion proporcionada. Los datos disponibles solo permiten ubicarlo como un CRNN-CTC muy ligero (5,33 M de parametros) con resultados de CER 0,3029 y WER 0,9177 sobre 152 lineas de prueba.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-pre-k9-f2-seed43` | 5,33 M | no disponible | 0,3029 | MIT | Hugging Face |
| Alternativas HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,3029 y el WER de 0,9177 indican una calidad baja: aproximadamente un tercio de los caracteres y una fraccion muy alta de las palabras se transcriben de forma incorrecta; el modelo no es apto para transcripcion automatica sin revision humana.
- La evaluacion se limita a dos paginas de desarrollo (152 lineas), por lo que no existe validacion estadisticamente robusta.
- El entrenamiento se realizo solo con 50.000 lineas sinteticas; no consta ajuste fino con imagenes reales del manuscrito, lo que probablemente explica el alto error.
- No hay datos declarados sobre sesgos, idiomas soportados ni composicion del conjunto sintetico (los conjuntos de imagenes y lineas no se publican en el repositorio).
- Riesgo de alucinacion en la salida CTC: el decodificador voraz puede generar secuencias de caracteres plausibles pero erroneas, especialmente en zonas degradadas del manuscrito.
- La licencia MIT permite uso comercial, pero las transcripciones de origen estan bajo CC BY-SA 4.0 y las imagenes proceden de la British Library / The National Library of Israel (proyecto Ktiv), por lo que las condiciones de reutilizacion de los datos subyacentes deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni documentacion tecnica detallada de inferencia; la reproducibilidad depende del codigo de entrenamiento, que no se enlaza en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f2-seed43
- Transcriptions: HTR Winter School 2025, Hebrew group (Bianca Plattner): https://github.com/HTR-School-Vienna/2025-hebrew
- Images: The British Library / The National Library of Israel, "Ktiv" project (sin URL especifica en la informacion proporcionada)
