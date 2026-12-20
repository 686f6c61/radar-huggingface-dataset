# BDRC/yigdzin-oa-model

## Resumen

Yigdzin-OA es un modelo de OCR especializado en tibetano desarrollado por el Buddhist Digital Resource Center (BDRC). Se construye a partir de PaddleOCR-VL 1.6, al que se le sustituye el vocabulario por uno tibetano (BDRC/yigdzin-oa-base), y se afina exclusivamente con datos de acceso abierto del dataset BDRC/yigdzin-oa. El resultado es un modelo image-text-to-text de 905 millones de parametros (18 capas en el decodificador) orientado a la transcripcion de paginas de manuscritos y blockprints tibetanos.

El modelo resuelve un problema concreto: la digitalizacion fiable de patrimonio documental tibetano, un dominio con escasez de modelos OCR publicos y con convenciones de transcripcion propias (las convenciones Yigdzin 2). Su relevancia actual radica en que ofrece un pipeline reproducible y entrenado solo con datos abiertos, con tres semillas publicadas para medir la varianza entre ejecuciones y con resultados de error de caracter (CER) documentados en paginas reales y sinteticas.

La receta de entrenamiento consiste en un curriculum de cuatro etapas de dificultad creciente con un prompt de estilo de escritura, seguido de una etapa final sobre paginas reales con saltos de linea. La inferencia se realiza con vLLM (runner V1) mas un plugin de posiciones secuenciales de tokens de imagen y decodificacion DRY para evitar bucles de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCR-VL 1.6 con vocabulario tibetano; 18 capas de decodificador |
| Parametros totales | 905.601.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bo (tibetano); retencion de ingles y chino en el entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL 1.6 y sustituye su vocabulario por uno tibetano, dando lugar al checkpoint base BDRC/yigdzin-oa-base, que se afina posteriormente. El decodificador tiene 18 capas. El pipeline es image-text-to-text: recibe una imagen de pagina y un prompt textual, y devuelve la transcripcion. El procesador de imagen guardado en el checkpoint fija el tamano minimo en 1.024 pixeles, frente a los 112.896 de la configuracion original de PaddleOCR-VL 1.6.

El entrenamiento sigue un curriculum de cuatro etapas de dificultad creciente (easy-to-hard) con un prompt de estilo de escritura, y una etapa final sobre paginas reales con saltos de linea. Los datos provienen exclusivamente de fuentes abiertas: BDRC/yigdzin-oa y BDRC/tibetan-ocr-synthetic-v6. Esta version corresponde al reentrenamiento limpio: la misma receta ejecutada solo con datos publicados, sin acceso al almacenamiento privado de BDRC. Se diferencia del estudio original unicamente en la eliminacion de 38 filas de entrenamiento correspondientes a 8 paginas que se determino que no eran de acceso abierto. Se publican tres semillas (raiz, seed2 y seed3) con la misma receta; los resultados del estudio son medias sobre las tres. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre paginas tibetanas, con preservacion de saltos de linea.
- Transcripcion conforme a las convenciones Yigdzin 2.
- Procesamiento de manuscritos y blockprints (paginas reales BEC).
- Generalizacion a fuentes tipograficas no vistas (evaluado en paginas sinteticas con fuentes held-out).
- Retencion de capacidades OCR en ingles y chino (evaluado en dev-retain-oa).
- Entrada multimodal imagen-texto con prompt textual.
- Inferencia conversacional segun el tag del repositorio.
- No se documentan tool calling, function calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Digitalizacion de fondos tibetanos en bibliotecas y archivos: el modelo transcribe paginas de manuscritos y blockprints con un CER medio de 0,090 en paginas reales (media de tres semillas), adecuado para generar texto buscable a partir de escaneos.
- Construccion de corpus de investigacion: al preservar saltos de linea y seguir las convenciones Yigdzin 2, la salida puede integrarse directamente en pipelines de edicion filologica y alineacion con transcripciones diplomaticas.
- Catalogacion automatizada de colecciones BDRC: el modelo procesa lotes de paginas con vLLM y permite indexar contenido tibetano para busqueda y recuperacion.
- Preservacion de patrimonio con datos abiertos: al estar entrenado solo con datos de acceso abierto y bajo Apache 2.0, puede desplegarse en proyectos institucionales sin restricciones derivadas de datos privados.
- Evaluacion de calidad de OCR en dominios de baja recursos: las tres semillas publicadas permiten medir la varianza entre ejecuciones y estimar la incertidumbre del sistema antes de produccion.
- Procesamiento multilingue de paginas mixtas: la retencion de ingles y chino (CER 0,021 en dev-retain-oa) permite manejar paginas con texto tibetano y anotaciones en otros idiomas.
- Integracion en pipelines de digitalizacion masiva: la decodificacion con vLLM mas el plugin de posiciones secuenciales de tokens de imagen y DRY permite procesar volumenes altos evitando bucles de repeticion.

## Benchmarks y rendimiento

CER medio por caracter de pagina (greedy decoding, menor es mejor; valores del estudio y por semilla):

| Conjunto | seed 1 | seed 2 | seed 3 | media del estudio |
|---|---|---|---|---|
| dev-real (369 paginas BEC de manuscrito y blockprint) | 0,075 | 0,093 | 0,099 | 0,090 |
| dev-synth (700 paginas sinteticas, fuentes held-out) | 0,054 | 0,058 | 0,055 | 0,054 |
| dev-retain-oa (600 paginas en ingles y chino) | 0,024 | 0,020 | 0,018 | 0,021 |
| dev-diag3 (80 paginas de diagnostico de densidad de lineas) | 0,0028 | 0,0020 | 0,0018 | 0,0024 |

La dispersion entre semillas en dev-real proviene principalmente de unas pocas paginas con bucles de repeticion; la decodificacion DRY los elimina en su mayoria (en el estudio redujo la dispersion del CER de dev-real entre semillas de 0,035 a 0,006). Los resultados de TEST estan en el README del repositorio yigdzin-oa y se calcularon una sola vez sobre los modelos del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 905,6 millones de parametros, en precision completa (fp32) serian unos 3,6 GB solo de pesos, y en fp16/bf16 unos 1,8 GB, mas el coste del procesador de imagen y del cache de atencion.
- GPU recomendadas: no disponible en la informacion proporcionada; el estudio decodifica con vLLM (runner V1).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 905,6 millones de parametros, aunque no se documenta una configuracion concreta.
- Opciones de despliegue: vLLM (V1 runner) con el plugin deploy/vllm_paddleocr_seqpos y OCR_VLLM_IMAGE_TOKEN_POSITIONS=sequential; decodificacion DRY con longitud permitida 24, multiplicador 0,4 y base 1,75. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yigdzin-OA | 905,6 M | no disponible | CER 0,090 en dev-real (media 3 semillas) | Apache 2.0 | Hugging Face |
| PaddleOCR-VL 1.6 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| BDRC/yigdzin-oa-base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de bucles de repeticion en la generacion: sin decodificacion DRY, algunas paginas producen repeticiones que elevan el CER y la dispersion entre semillas.
- El CER en paginas reales (0,090) es notablemente superior al de paginas sinteticas (0,054), lo que indica mayor dificultad en manuscritos y blockprints reales.
- El modelo esta especializado en tibetano; el soporte de ingles y chino es de retencion y no debe asumirse como OCR multilingue general.
- La evaluacion se realiza a nivel de pagina con CER limitado a 1; no se documentan metricas a nivel de linea ni de caracter individual.
- El checkpoint guarda un processor_config.json con el tamano minimo de imagen fijado a 1.024 pixeles, distinto de la configuracion original de PaddleOCR-VL 1.6; usar otra configuracion puede degradar los resultados.
- Las transcripciones de referencia de dev-real (BDRC/tibetan-diplomatic-transcriptions) se anuncian para publicacion en las proximas semanas, por lo que la evaluacion reproducible depende de su disponibilidad.
- Licencia Apache 2.0 para el modelo; los datos de entrenamiento tienen licencias CC0 1.0 y CC BY-SA 4.0 (paginas de retencion en ingles y chino), lo que debe tenerse en cuenta en productos derivados.
- Los resultados de TEST se calcularon una sola vez sobre los modelos del estudio, no sobre los checkpoints del reentrenamiento limpio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BDRC/yigdzin-oa-model
- Modelo base: https://huggingface.co/BDRC/yigdzin-oa-base
- Modelo original PaddleOCR-VL 1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Dataset de entrenamiento: https://huggingface.co/datasets/BDRC/yigdzin-oa
- Dataset sintetico: https://huggingface.co/datasets/BDRC/tibetan-ocr-synthetic-v6
- Transcripciones diplomaticas tibetanas: https://huggingface.co/datasets/BDRC/tibetan-diplomatic-transcriptions
- Repositorio de codigo y reproduccion: repositorio yigdzin-oa (configs/queue_final.txt, REPRODUCE.md, scripts/decode/ocr_engine.py, scripts/decode/eval_run.py, docs/transcription_conventions.md)
