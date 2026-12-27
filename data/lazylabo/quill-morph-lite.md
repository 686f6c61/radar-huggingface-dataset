# lazylabo/quill-morph-lite

## Resumen

Quill Morph Lite es un analizador morfológico multilingüe de un solo paso desarrollado por lazylabo para el ecosistema Quill (magicalquill.net). El modelo resuelve el análisis morfosintáctico completo —segmentación oracional, tokenización, expansión de palabras multitoken (MWT), etiquetado UPOS y XPOS, rasgos universales (UFeats) y lematización— en una única pasada de encoder, sustituyendo decenas de pipelines específicos por idioma con un solo modelo condicionado por código de lengua y con soporte zero-shot.

Se construye sobre el backbone destilado mMiniLMv2-L12 (H=384, 156 millones de parámetros) y cubre 74 idiomas con formato de salida CoNLL-U compatible con Universal Dependencies. Su principal atractivo es la eficiencia: distribuye un bundle ONNX INT8 de 237,2 MB que se ejecuta sin PyTorch ni Transformers (solo numpy, onnxruntime y sentencepiece) a unos 2.889 tokens/s en CPU de 4 hilos, frente a los 431 tokens/s del tier Standard (XLM-R-Large).

El modelo se publica bajo licencia CC BY-SA 4.0 para pesos y Apache 2.0 para código, con entrenamiento sobre corpus permisivos sin datos NC, GPL ni LGPL. Es relevante para equipos que necesitan análisis morfológico de alta cobertura lingüística en entornos de CPU con memoria limitada y restricciones de licencia comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (mMiniLMv2-L12, H=384), destilado de XLM-R-Large |
| Parametros totales | 156.064.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se recomienda empaquetado de hasta 900 caracteres y 10 elementos por ventana) |
| Tipos de cuantizacion | ONNX INT8 y FP32 (safetensors) |
| Idiomas soportados | 74: af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (código) |
| Formato de pesos | safetensors (FP32), ONNX INT8, lexicon.zip |

## Arquitectura y entrenamiento

El modelo emplea un encoder transformer de 12 capas con dimensión oculta 384, derivado de nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large, un backbone multilingüe destilado de XLM-R-Large. Sobre ese encoder se añaden cabezales de predicción para las distintas capas morfológicas de CoNLL-18 (UPOS, XPOS, UFeats, MWT y lemas), condicionadas por el código de idioma, de modo que una única red cubre los 74 idiomas con capacidad zero-shot para lenguas no vistas.

La lematización es híbrida: combina búsqueda en léxico estático, fallback por cabeza de compuesto con guion, predicción de edit-script y un decodificador neuronal por caracteres con guardas para URL, símbolos y seguridad entre alfabetos. La inferencia se ejecuta en pasada única con banderas opcionales (v2.1) para omitir etapas no utilizadas (XPOS, fallback de decodificador MWT y de lemas), acelerando pipelines específicos.

Según el autor, el entrenamiento se realizó exclusivamente sobre corpus permisivos, sin datos NC, GPL o LGPL, sobre backbones MIT. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO (no aplicable en una tarea de etiquetado).

## Capacidades

- Tokenización, segmentación oracional y expansión de palabras multitoken (MWT) en 74 idiomas.
- Etiquetado morfosintáctico UPOS y XPOS.
- Predicción de rasgos morfológicos universales (UFeats).
- Lematización híbrida (léxico + edición + decodificador neuronal).
- Salida directa en formato CoNLL-U.
- Soporte zero-shot para idiomas fuera de los 74 entrenados.
- Procesamiento por lotes optimizado (`analyze_batch`) con empaquetado de textos cortos.
- Ejecución sin PyTorch en CPU mediante ONNX Runtime INT8.
- Bandera de omisión selectiva de etapas (v2.1) para mayor throughput.
- No dispone de tool calling, agentes, visión ni modo de razonamiento; es un modelo especializado en morfología.

## Casos de uso

- Pipeline de NLP multilingüe en producción: sustituye por sí solo decenas de analizadores específicos de idioma, reduciendo el coste operativo de mantenimiento.
- Procesado en servidores sin GPU: el bundle ONNX INT8 de 237 MB corre en CPU con numpy y onnxruntime, ideal en entornos con memoria limitada.
- Preprocesado para búsqueda y recuperación: el lema y los enlaces MWT permiten indexar variantes morfológicas de forma compacta en 74 idiomas.
- Análisis gramatical para herramientas educativas: la salida CoNLL-U con UPOS y UFeats alimenta correctores y ejercicios de idiomas.
- Extracción de entidades sobre texto crudo: la tokenización y segmentación consistentes facilitan el alineamiento con modelos downstream.
- Normalización de corpus académicos: el empaquetado de texto en lotes de hasta 900 caracteres y 10 elementos permite procesar grandes volúmenes a unos 2.889 tok/s por núcleo de 4 hilos.
- Sistemas que requieren licencia comercial segura: el uso solo de corpus permisivos y código Apache 2.0 elimina fricciones legales.

## Benchmarks y rendimiento

| Metrica | quill-morph-lite | quill-morph-standard |
|---|---|---|
| Backbone | mMiniLMv2-L12 (H=384) | XLM-R-Large (H=1024) |
| ONNX Bundle / FP32 | 237,2 MB / 624,3 MB | 661,4 MB / 2375,8 MB |
| Velocidad CPU 4 hilos (`pack`) | 2.889 tok/s | 431 tok/s |
| All-82 FP32 UPOS / Lem | 89,48 / 89,20 | 91,34 / 89,97 |

Las métricas de precisión se miden en un slice de test UD 2.18 de 6 idiomas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, por no ser un modelo de generación.

## Requisitos de hardware

- VRAM no necesaria en modo CPU (ONNX INT8); en GPU se usa el FP32 safetensors.
- Modo CPU: 237,2 MB de disco, con ~280 MB de RSS ahorrados al desactivar el arena de memoria de ONNX Runtime.
- Modo FP32: 624,3 MB de disco, ejecutable en GPU consumer (RTX 4090, A100, H100) o CPU.
- Despliegue con onnxruntime + numpy + sentencepiece (recomendado) o torch + transformers (backend=`torch`).
- Throughput de referencia: 2.889 tok/s en 4hilos Apple Silicon (lite) frente a 431 tok/s (standard).
- Latencia: no se detalla por token; el empaquetado `pack_max_chars=900`, `pack_max_items=10` multiplica ~1,87x el throughput.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto | UPOS / Lem | Licencia |
|---|---|---|---|---|---|
| lazylabo/quill-morph-lite | mMiniLMv2-L12 | ~156 M | No disponible | 89,48 / 89,20 | CC BY-SA 4.0 + Apache 2.0 |
| lazylabo/quill-morph-standard | XLM-R-Large | No disponible | No disponible | 91,34 / 89,97 | No disponible en la información |
| Stanza (UD, por idioma) | LSTM/Transformer | Por idioma | Variable | Depende del idioma | Apache 2.0 en mayoría (verificar) |
| spaCy multilingual | Mixed | Variable | Variable | Variable | MIT/otras (verificar) |

## Limitaciones y advertencias

- Riesgo de alucinación en lematización: el decodificador neuronal puede generar lemas incorrectos; se recomienda validar en producción.
- Cobertura de 74 idiomas con métricas agregadas; el rendimiento por idioma concreto puede variar y no se detalla.
- Longitud de contexto no especificada; los textos largos deben trocearse manualmente.
- Licencia CC BY-SA 4.0 en los pesos exige compartir-al-igual en derivados; revisar compatibilidad para uso comercial.
- Las métricas se basan en un slice de 6 idiomas de UD 2.18, no en el conjunto completo.
- Spring: el uso de banderas `run_xpos=False`, `mwt_decoder_fallback=False` puede degradar precisión y debe validarse.
- Repositorio con 0 descargas y 0 likes a fecha de la ficha; comunidad pequeña y sin validación externa publicada.

## Enlaces

- https://huggingface.co/lazylabo/quill-morph-lite
- https://huggingface.co/lazylabo/quill-morph-standard
- https://www.magicalquill.net
- https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
