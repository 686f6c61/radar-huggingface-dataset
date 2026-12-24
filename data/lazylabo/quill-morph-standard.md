# lazylabo/quill-morph-standard

## Resumen

Quill Morph Standard es un analizador morfologico multilingue de un solo paso disenado para el motor Quill, desarrollado por el usuario lazylabo. Se trata de un modelo derivado de FacebookAI/xlm-roberta-large (593.928.423 parametros) que sustituye decenas de pipelines NLP por idioma con un unico modelo condicionado por lenguaje, con soporte zero-shot para un total de 74 idiomas. Su tarea principal es el analisis morfologico CoNLL-18 completo: segmentacion de frases, tokenizacion, expansion de palabras multivocabulary (MWT), etiquetado `UPOS`/`XPOS`/`UFeats` y lematizacion.

El modelo se distribuye en dos formatos: un bundle ONNX INT8 de 661,4 MB (acompanado de un `lexicon.zip` descargable por treebank) y pesos FP32 en `safetensors` de 2.375,8 MB. La variante ONNX INT8 esta disenada para inferencia en CPU sin dependencia de PyTorch, usando unicamente `numpy`, `onnxruntime` y `sentencepiece`. Es relevante ahora porque demuestra un enfoque de produccion con licencias permisivas (CC BY-SA 4.0 en pesos, Apache 2.0 en codigo, entrenamiento exclusivo con corpus permisivos sin datos NC/GPL/LGPL) y ofrece una alternativa de alta precision (92,24 UPOS / 90,44 lemas en el conjunto All-82) frente a la tier Lite del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa con "char fusion" INT8 offload y cabeceras neurals de lematizacion |
| Parametros totales | 593.928.423 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX), FP32 (safetensors); el runtime menciona FP16 en cabeceras grandes |
| Idiomas soportados | 74: af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza |
| Licencia | cc-by-sa-4.0 (pesos); Apache 2.0 (codigo), segun la model card |
| Formato de pesos | safetensors (FP32), ONNX (INT8 e FP32), `lexicon.zip` por treebank |

## Arquitectura y entrenamiento

El modelo parte de un backbone Transformer encoder XLM-RoBERTa-Large con dimension oculta H=1024. Sobre esa base anade un modulo `char_fusion_int8.onnx` offloadeado, cabeceras grandes en FP16 y un `lexicon.zip` lazy por treebank. El pipeline emite toda la anotacion CoNLL-18 en una sola pasada: segmentacion de frases, tokenizacion, expansion de MWT, `UPOS`, `XPOS`, `UFeats` y lemas. La lematizacion es hibrida: consulta en lexico estatico, fallback de cabeza para compuestos con guion, prediccion de edit-script y un decodificador neurals de caracteres con guardas para URLs, simbolos y seguridad entre escrituras.

Segun la model card, el entrenamiento se realizo exclusivamente con corpus permisivos, sin datos NC, GPL ni LGPL, sobre backbones MIT. El modelo esta condicionado por lenguaje y soporta uso zero-shot, segun indica el autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Tokenizacion y segmentacion de frases en 74 idiomas.
- Expansion de palabras multivocabulary (MWT).
- Etiquetado `UPOS`, `XPOS` y `UFeats` segun el esquema CoNLL-18.
- Lematizacion hibrida con lexico, edit-script y decodificador neurals de caracteres.
- Salida directa en formato CoNLL-U mediante `to_conllu`.
- Procesamiento por lotes con empaquetado (`analyze_batch(..., pack_max_chars=900, pack_max_items=10)`) que reduce ventanas del encoder y multiplica el throughput.
- Runtime CPU sin PyTorch (`numpy` + `onnxruntime` + `sentencepiece`).
- Backend alternativo PyTorch/GPU con `backend="torch"`.
- Soporte zero-shot para idiomas no vistos (segun el autor).

## Casos de uso

- Analisis morfologico de corpus multilinguales: el modelo procesa 74 idiomas con una sola API y devuelve anotaciones CoNLL-U directamente, lo que simplifica la construccion de treebanks y dataset de evaluacion.
- Preprocesamiento para modelos de lenguaje: tokenizar, segmentar y lematizar texto en varias lenguas antes de alimentar pipelines de clasificacion o generacion.
- Busqueda linguistica y motores de recuperacion: los lemas y `UPOS` generados permiten indexar por forma canonica y filtrar por categoria gramatical.
- Generacion y mantenimiento de treebanks: la salida CoNLL-18 completa (MWT, `XPOS`, `UFeats`) encaja con herramientas UD existentes para anotacion asistida.
- Atencion al cliente multilingue: normalizar y analizar consultas en 74 idiomas en CPU sin GPU, con opcion de empaquetado de frases cortas para reducir coste.
- Analisis de codigo y textos mixtos: los guardas para URLs y simbolos y la deteccion de caracteres cruzados de escritura reducen artefactos al analizar contenido tecnico o con cuentas.
- Servicios on-premise sin GPU: la variante ONNX INT8 con dependencias minimas permite desplegar en contenedores CPU ligeros sin PyTorch.

## Benchmarks y rendimiento

El autor publica resultados en el conjunto All-82 (UPOS / Lemmatization) para la tier Standard en INT8:

| Modelo | Backbone | Tamano bundle ONNX / FP32 | Velocidad CPU 4t (`pack`) | All-82 UPOS / Lem | Mejor para |
|---|---|---|---|---|---|
| quill-morph-lite | mMiniLMv2-L12 (H=384) | 237,2 MB / 624,3 MB | 4.876 tok/s | 89,92 / 89,65 (INT8) | Baja memoria, CPU rapida |
| quill-morph-standard | XLM-R-Large (H=1024) | 661,4 MB / 2.375,8 MB | 724 tok/s | 92,24 / 90,44 (INT8) | Maxima precision y batching GPU |

La velocidad CPU se midio sobre un slice representativo de 6 idiomas de UD 2.18 (en, de, fr, ko, ja, zh_gsdsimp) con `analyze_batch`, `threads=4` y `enable_cpu_mem_arena=False`. No se detallan en la informacion disponible resultados desagregados por idioma ni comparaciones con otros modelos fuera de la familia Quill Morph.

## Requisitos de hardware

- Inferencia CPU (ONNX INT8): el bundle ocupa 661,4 MB en disco; el runtime requiere `numpy`, `onnxruntime` y `sentencepiece`. No requiere GPU.
- Inferencia FP32 (safetensors): 2.375,8 MB de pesos; el autor indica que la tier Standard es la adecuada para GPU y batching.
- Memoria estimada para FP32 en GPU: no disponible en la informacion del autor.
- El throughput CPU medido es de 724 tok/s con 4 hilos en el slice de 6 idiomas; la opcion `pack` ofrece aproximadamente 1,7x frente a llamadas una a una.
- Despliegue: `ai.onnxruntime` con backend CPU, o PyTorch (`backend="torch"`, `device="auto"`) para GPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Recomendacion de hilos: usar el numero de nucleos fisicos y ajustar `OMP_NUM_THREADS` y `OPENBLAS_NUM_THREADS` para evitar sobresuscripcion.
- Consumo de VRAM para la tier Standard en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UPOS / Lem (All-82) | Velocidad CPU 4t | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quill-morph-standard | 593,9 M | no disponible | 92,24 / 90,44 | 724 tok/s | CC BY-SA 4.0 | Hugging Face |
| quill-morph-lite | no disponible | no disponible | 89,92 / 89,65 | 4.876 tok/s | no disponible en la informacion | Hugging Face |
| XLM-RoBERTa-Large (base) | 593,9 M | 512 tokens (segun base model; no confirmado en la informacion) | no disponible como tarea morfologica | no disponible | MIT (backbone) | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros analizadores morfologicos multilingues (por ejemplo, Stanford Stanza, UDPipe o spaCy) con resultados equiparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con corpus permisivos puede sobrerrepresentar ciertos idiomas o dominios respecto a otros.
- Riesgo de alucinacion: la lematizacion usa un decodificador neurals de caracteres con guardas, pero no se documentan tasas de error por idioma ni sobre dominios fuera de Universal Dependencies.
- Cobertura desigual: los 74 idiomas no implica el mismo nivel de calidad; los benchmarks solo se publican agregados y para un slice de 6 idiomas en velocidad.
- Contexto maximo: no se especifica; el empaquetado (`pack_max_chars=900`, `pack_max_items=10`) sugiere ventanas limitadas, no aptas para documentos largos sin fragmentacion.
- Licencia: los pesos son CC BY-SA 4.0, lo que implica atribucion y share-alike si se redistribuyen o se derivan pesos; verificar compatibilidad en productos comerciales.
- El codigo de inferencia se distribuye aparte (Apache 2.0 segun la model card), pero el repositorio del modelo puede requerir descargar `inference.py` y el `lexicon.zip`.
- En el momento de la consulta el modelo tenia 0 descargas y 0 likes: no hay validacion comunitaria publica.
- El nombre de la cabecera en la model card muestra una incoherencia de tier (badge "Lite" enlazado a `quill-morph-lite` aunque el modelo es Standard): comprobar las rutas de descarga antes de desplegar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lazylabo/quill-morph-standard
- Hugging Face de la tier Lite: https://huggingface.co/lazylabo/quill-morph-lite
- Sitio del proyecto Quill: https://www.magicalquill.net
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Licencia de pesos (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
- Licencia de codigo (Apache 2.0): https://www.apache.org/licenses/LICENSE-2.0
