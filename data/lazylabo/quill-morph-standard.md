# lazylabo/quill-morph-standard

## Resumen
Quill Morph Standard es un modelo de analisis morfologico multilingue de un solo paso desarrollado por lazylabo para la plataforma Quill. Se construye sobre el backbone FacebookAI/xlm-roberta-large (encoder transformer de 24 capas y dimension oculta 1024) y se distribuye como un clasificador multi-cabeza que emite, en una sola pasada, segmentacion de frases, tokenizacion, expansion de palabras multi-palabra (MWT) y etiquetas `UPOS`, `XPOS`, `UFeats` y lemas en formato CoNLL-U.

El modelo cubre 74 idiomas con un unico modelo condicionado por idioma, lo que sustituye decenas de pipelines linguisticos por pais. Frente a la variante `quill-morph-lite` (mMiniLMv2-L12, H=384), la version Standard prioriza precision: reporta 91,34 `UPOS` y 89,97 de lematizacion en el conjunto FP32 de 82 idiomas, a costa de un throughput en CPU 4 hilos de 431 tok/s frente a 2.889 tok/s del modelo Lite.

Su relevancia actual radica en el despliegue sin PyTorch: incluye un runtime ONNX INT8 con numpy, onnxruntime y sentencepiece, con un bundle de 661,4 MB y un modelo FP32 en safetensors de 2.375,8 MB. La version citada en la model card es la v2.1 y la licencia de pesos es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer XLM-RoBERTa-Large con cabezas de analisis morfologico (multi-tarea) |
| Parametros totales | 593.928.680 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada; el empaquetado batch usa `pack_max_chars=900`) |
| Tipos de cuantizacion | INT8 (ONNX) y FP32 (safetensors) |
| Idiomas soportados | 74: af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (codigo) |
| Formato de pesos | safetensors (FP32), ONNX (INT8 y FP32) |
| Modelo base | FacebookAI/xlm-roberta-large |
| Tarea principal | Analisis morfologico CoNLL-18 (tokenizacion, segmentacion de frases, MWT, UPOS, XPOS, UFeats, lemas) |
| Tamano del repo | 9,2 GB |
| Version | v2.1 |

## Arquitectura y entrenamiento
El modelo reutiliza el encoder XLM-RoBERTa-Large de FacebookAI (24 capas, dimension oculta 1024) y le anade cabezas especificas que producen simultaneamente las etiquetas del estandar CoNLL-18: `UPOS`, `XPOS`, `UFeats`, lemas, fronteras de oracion y expansion de MWT. La inferencia es de un solo paso, con posibilidad de omitir cabezas concretas (`run_xpos=False`, `mwt_decoder_fallback=False`, `lemma_decoder_fallback=False`) para acelerar pipelines especificos.

La lematizacion es hibrida en cuatro niveles: busqueda en un lexico estatico, fallback a la raiz de compuestos con guion, prediccion de scripts de edicion y, como ultima instancia, un decodificador neuronal de caracteres con salvaguardas para URL, simbolos y cambios de alfabeto. Segun el autor, el entrenamiento se realizo exclusivamente sobre corpus permisivos (sin datos NC, GPL ni LGPL) y sobre backbones con licencia MIT. No se proporciona el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; las etiquetas `universal-dependencies` sugieren el uso de arboles UD, pero no se detalla la version ni la porcion anotada.

## Capacidades
- Analisis morfologico de un solo paso en formato CoNLL-18: tokenizacion, segmentacion de frases, expansion MWT, `UPOS`, `XPOS`, `UFeats` y lemas.
- Cobertura multilingue de 74 idiomas con soporte zero-shot segun el autor.
- Lematizacion hibrida (lexico estatico, raiz de compuestos, edit-script y decodificador neuronal de caracteres).
- Empaquetado de textos cortos en ventanas comunes (`pack_max_chars=900`, `pack_max_items=10`), con un rendimiento aproximadamente 1,77 veces superior al procesamiento frase a frase.
- Ejecucion en CPU sin PyTorch (numpy, onnxruntime, sentencepiece) mediante ONNX INT8.
- Ejecucion alternativa en PyTorch FP32 con GPU (`backend="torch"`, `device="auto"`).
- Omision selectiva de etapas en v2.1 para pipelines especializados.
- Salida directamente en formato CoNLL-U (`to_conllu`).
- No se documentan capacidades de generacion de texto, razonamiento, vision, audio, tool calling ni agentes.

## Casos de uso
- Analisis lingüistico en corpus multilingues: procesar un dataset que mezcla aleman, griego, coreano y tailandes con un unico modelo y una misma salida CoNLL-U, evitando mantener 74 modelos y preprocesamientos distintos.
- Construccion de arboles sintacticos en Universal Dependencies: generar `UPOS`, `UFeats` y lemas como paso previo a un parser de dependencias, con la ventaja de que la etiquetacion se obtiene en una sola pasada.
- Buscadores y motores de indice: normalizar consultas y documentos mediante lemas (`lemma_decoder_fallback`) para mejorar la recuperacion, con un coste CPU de 431 tok/s en 4 hilos.
- Procesamiento en el borde (edge): ejecutar el runtime ONNX INT8 con numpy y onnxruntime en entornos sin GPU ni PyTorch, con un bundle de 661,4 MB.
- Integracion en pipelines de analisis de datos: empaquetar textos cortos con `analyze_batch` para aumentar el rendimiento y omitir las cabezas no necesarias (por ejemplo, `run_xpos=False`) cuando solo se requiere `UPOS` y lemas.
- Servicio de API de analisis morfologico: usar la variante FP32 con `backend="torch"` y procesamiento por lotes en GPU cuando la precision es critica y la throughput de CPU no es suficiente.
- Estudios comparativos y normalizacion terminologica: obtener una tokenizacion lematizada coherente entre lenguas con distinta escritura (latina, cirilica, arabe, hangul, CJK, tailandes) y verificar la salida con las salvaguardas de cambio de alfabeto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks exhaustivos en la informacion disponible. La model card solo aporta dos cifras de evaluacion interna sobre un conjunto FP32 de 82 idiomas y un throughput medido en CPU de 4 hilos (Apple Silicon) sobre un fragmento de test de UD 2.18 de 6 idiomas:

| Metrica | quill-morph-lite | quill-morph-standard |
|---|---|---|
| Backbone | mMiniLMv2-L12 (H=384) | XLM-R-Large (H=1024) |
| Bundle ONNX / FP32 | 237,2 MB / 624,3 MB | 661,4 MB / 2.375,8 MB |
| Throughput CPU 4 hilos (`pack`) | 2.889 tok/s | 431 tok/s |
| UPOS (conjunto FP32, 82 idiomas) | 89,48 | 91,34 |
| Lematizacion (conjunto FP32, 82 idiomas) | 89,20 | 89,97 |

No se han publicado metricas sobre MMLU, HumanEval, GSM8K ni equivalentes generativos, ya que el modelo no es de generacion de texto.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia de tamano de pesos, el bundle ONNX INT8 ocupa 661,4 MB y el modelo FP32 safetensors 2.375,8 MB, a lo que hay que sumar el lexico (`lexicon.zip`).
- GPU recomendadas: no se especifican en la model card. Para el backend PyTorch FP32 se documenta `device="auto"`, compatible con cualquier GPU con al menos los 2,4 GB de pesos mas activaciones; no hay cifras propias de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el tamano del modelo FP32 de 2.375,8 MB, aunque la informacion disponible no indica requisitos de VRAM por modelo concreto ni si el empaquetado de batch incrementa significativamente el consumo.
- Opciones de despliegue: ONNX Runtime (CPU, sin PyTorch), PyTorch con Transformers (GPU) y el paquete de inferencia propio `inference.py` (`QuillMorph.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 431 tok/s en CPU con 4 hilos para la variante Standard, con un factor aproximado de 1,77x al usar `analyze_batch` con empaquetado. La latencia por lote no se documenta.

## Comparativa con modelos similares
La unica comparacion publicada es con la variante Lite de la misma familia; no se aportan comparaciones frente a modelos de terceros.

| Modelo | Backbone | Parametros | Contexto | UPOS / Lem (82 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quill-morph-standard | XLM-R-Large (H=1024) | 593.928.680 | No disponible | 91,34 / 89,97 | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | Hugging Face: lazylabo/quill-morph-standard |
| quill-morph-lite | mMiniLMv2-L12 (H=384) | No disponible | No disponible | 89,48 / 89,20 | No disponible en la informacion proporcionada | Hugging Face: lazylabo/quill-morph-lite |
| Otros analizadores morfologicos multilingues | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La informacion disponible no documenta sesgos linguisticos, pero el modelo se entrena sobre corpus UD y su rendimiento variara por idioma; los idiomas con menos datos (por ejemplo, `kpv`, `mdf`, `myv`, `olo`, `zza`) pueden tener una precision inferior a la de los idiomas mayoritarios.
- No se documentan tasas de alucinacion, aunque al no ser un modelo generativo el riesgo se limita a errores de etiquetado y lematizacion, especialmente en palabras desconocidas cubiertas por el decodificador neuronal.
- La longitud de contexto no esta especificada; los textos largos deben segmentarse y el empaquetado por defecto limita a 900 caracteres y 10 elementos.
- Licencia CC BY-SA 4.0 para los pesos: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; el uso comercial esta permitido, pero con la obligacion de share-alike. El codigo de ejemplo se distribuye bajo Apache 2.0.
- El autor afirma que el entrenamiento usa solo corpus permisivos, pero no se publica la lista de datasets ni la trazabilidad completa.
- El rendimiento en CPU (431 tok/s) es casi 7 veces menor que el de la variante Lite; para servicios de alto volumen en CPU conviene usar la variante Lite o GPU.
- La model card esta marcada como v2.1 y la metadata de Hugging Face como `standard`; conviene fijar una revision concreta del repositorio en produccion.
- No se proporciona pipeline de Hugging Face (`pipeline: no disponible`), por lo que la integracion debe usar el codigo de inferencia propio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lazylabo/quill-morph-standard
- Variante Lite: https://huggingface.co/lazylabo/quill-morph-lite
- Sitio web del proyecto: https://www.magicalquill.net
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Universal Dependencies: https://universaldependencies.org
