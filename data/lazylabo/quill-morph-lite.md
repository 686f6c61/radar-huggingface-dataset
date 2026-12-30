# lazylabo/quill-morph-lite

## Resumen

Quill Morph Lite es un analizador morfológico multilingüe de un solo paso desarrollado por lazylabo, pensado para la plataforma Quill. Ejecuta tokenización, segmentación de oraciones, expansión de MWT, etiquetado `UPOS`/`XPOS`, rasgos universales (UFeats) y lematización en una sola pasada sobre texto en 74 idiomas, lo que permite sustituir decenas de pipelines específicos por idioma por un único modelo condicionado por lenguaje.

El modelo parte del backbone destilado `nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large` (transformer encoder con dimensión oculta de 384) y contiene 159.895.982 parámetros totales en FP32. Se distribuye en dos formatos: un bundle ONNX INT8 de 233,7 MB pensado para ejecución en CPU sin PyTorch (numpy + onnxruntime + sentencepiece) y un `model.safetensors` FP32 de 610,0 MB para uso con PyTorch/GPU. El repositorio completo ocupa 3,5 GB.

Su relevancia actual radica en la combinación de cobertura lingüística amplia (incluidos idiomas de bajos recursos como koi, kpv, mdf, myv, olo, sme, sms o zza), un coste de ejecución muy bajo en CPU (3.641 tokens/segundo con 4 hilos según el autor) y una licencia de pesos CC BY-SA 4.0 sobre backbones MIT, sin datos de entrenamiento no comercial, GPL o LGPL. Es un modelo especializado de análisis gramatical, no un modelo generativo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mMiniLMv2-L12, H=384, 12 capas) con cabezales de análisis morfológico multi-tarea |
| Parametros totales | 159.895.982 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 y FP32 (safetensors) |
| Idiomas soportados | 74 (af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (código) |
| Formato de pesos | ONNX INT8 (bundle de 233,7 MB) y safetensors FP32 (610,0 MB) |
| Modelo base | nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder transformer derivado de mMiniLMv2, un destilado de XLM-R-Large con dimensión oculta de 384 y 12 capas, por lo que la carga computacional se concentra en la inferencia del backbone más cabezales de predicción supervisados con formato CoNLL-18. La card describe un proceso "single-pass" que emite tokenización, límites de oración, expansión de MWT (multi-word tokens), `UPOS`, `XPOS`, `UFeats` y lemas en una única pasada del encoder, con predicción condicionada por el idioma de entrada y soporte declarado de modo zero-shot.

La lematización híbrida combina cuatro mecanismos: consulta a un léxico estático empaquetado en `lexicon.zip`, heurística de fallback al núcleo de compuestos con guion, predicción de edit-script y un decoder neuronal de caracteres con protecciones para URLs, símbolos y seguridad entre sistemas de escritura. La versión v2.1 añade flags para saltar etapas (`run_xpos`, `mwt_decoder_fallback`, `lemma_decoder_fallback`) y acelerar pipelines específicos, y `analyze_batch` empaqueta textos cortos del mismo idioma en menos ventanas del encoder (hasta 900 caracteres o 10 elementos por paquete).

El autor indica que el entrenamiento se realizó exclusivamente con corpus permisivos (sin datos `NC`, `GPL` ni `LGPL`) y que la evaluación se efectuó sobre los splits de test de UD 2.19 corregidos con anotaciones gold. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (tampoco procede en un modelo de etiquetado).

## Capacidades

- Análisis morfológico completo en formato CoNLL-U/CoNLL-18: tokenización, segmentación de oraciones y expansión de multi-word tokens.
- Etiquetado POS con `UPOS` y `XPOS` y predicción de rasgos morfológicos universales (`UFeats`) siguiendo el esquema de Universal Dependencies.
- Lematización híbrida con fallback neuronal y protección ante URLs, símbolos y cambios de alfabeto.
- Cobertura multilingüe de 74 idiomas con condicionamiento explícito por código de lengua y soporte declarado de modo zero-shot.
- Ejecución en CPU sin PyTorch mediante ONNX INT8 y `onnxruntime`, además de backend PyTorch FP32 opcional para GPU.
- Empaquetado en lote (`analyze_batch`) con ventanas de hasta 900 caracteres y 10 ítems para mejorar el throughput.
- No dispone de generación de texto libre, tool calling, capacidades de agentes, visión ni audio: es un modelo discriminativo de análisis lingüístico.

## Casos de uso

- Normalización y análisis léxico en pipelines de búsqueda: usar la salida de lemas y `UPOS` para indexar documentos en 74 idiomas y resolver consultas con flexiones verbales y plurales sin construir reglas por idioma.
- Preprocesamiento para modelos downstream: generar anotaciones CoNLL-U de entrada a sistemas de traducción automática, reconocimiento de entidades o parsers sintácticos que requieran segmentación de oraciones y MWT correctos.
- Extracción de términos en corpus científicos y técnicos: filtrar sustantivos y verbos por `UPOS` y reducir a lemas antes de aplicar técnicas de minería de texto en idiomas con morfología rica como finés, ruso o checo.
- Construcción de corpus anotados en universal dependencies: el modelo acelera la anotación asistida en idiomas con pocos recursos (koi, kpv, mdf, myv, olo, sme, sms, zza) donde no hay modelos públicos de calidad.
- Servicio local de análisis gramatical en dispositivos sin GPU: el bundle ONNX INT8 de 233,7 MB y el requisito de solo `numpy` + `onnxruntime` + `sentencepiece` permiten desplegarlo en contenedores pequeños o entornos de borde con CPU de 4 hilos a 3.641 tokens/s.
- Detección de límites de oración y tokenización para sistemas de subtitulado o asistentes conversacionales: segmentación combinada con normalización de MWT en un mismo paso, reduciendo el número de dependencias en el pipeline.
- Control de calidad editorial: marcar etiquetas POS improbables o lemas anómalos en textos generados y detectar palabras mal segmentadas antes de publicar contenido multilingüe.

## Benchmarks y rendimiento

La model card publica resultados agregados sobre los splits de test de UD 2.19 (68 splits de test de los 82 disponibles, corregidos con anotaciones gold) y un test de velocidad en CPU.

| Modelo | Backbone | Bundle ONNX / FP32 | Velocidad CPU 4 hilos (`pack`) | UPOS / Lematización (82 idiomas ONNX) |
|---|---|---|---|---|
| quill-morph-lite | mMiniLMv2-L12 (H=384) | 233,7 MB / 610,0 MB | 3.641 tok/s | 90,19 / 90,40 |
| quill-morph-standard | XLM-R-Large (H=1024) | 638,2 MB / 2.280,3 MB | 667 tok/s | 92,29 / 91,24 |

La medición de throughput corresponde a una muestra de test UD 2.19 de seis idiomas (200 oraciones por idioma) con `analyze_batch` y 4 hilos. No se han publicado resultados por idioma ni comparación con otros sistemas en la información disponible.

## Requisitos de hardware

- VRAM en GPU: no aplica al backbones, pero el modo FP32 (610,0 MB de pesos) requiere aproximadamente 1 GB de VRAM para inferencia en lote pequeño.
- Bundle ONNX INT8 de 233,7 MB: se ejecuta en CPU sin PyTorch, por lo que basta con memoria RAM estándar (del orden de 1 GB incluyendo el lexicon).
- GPU recomendadas: basta una GPU consumer de gama baja (RTX 3060 o superior) para el modo FP32; en GPU profesional (A100, H100) el modelo está limitado por el ancho de banda de memoria y no aprovecha el computo, por lo que la CPU resulta más rentable.
- Cabe con holgura en cualquier GPU consumer moderna y en portátiles sin GPU mediante ONNX.
- Opciones de despliegue: `onnxruntime` (backend por defecto, INT8), PyTorch/Transformers con `model.safetensors` (FP32/GPU), y servidores de inferencia sobre `onnxruntime`. No se anuncia soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 3.641 tokens por segundo en CPU con 4 hilos y `analyze_batch` (packing); `analyze_batch` reporta un ~1,87x más que `analyze` por oración; el backend XLM-R-Large baja a 667 tokens por segundo.
- Latencia estimada: no disponible de forma explícita; el throughput mencionado implica del orden de sub-milisegundos por token extremadamente bajo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Uso principal |
|---|---|---|---|---|---|
| quill-morph-lite | 159,9 M | 74 | no disponible | CC BY-SA 4.0 | Análisis morfológico CoNLL-18 multifunción |
| quill-morph-standard | no disponible | 74 | no disponible | CC BY-SA 4.0 | Mismo pipeline con mayor precisión (XLM-R-Large) |
| nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large | ~118 M (backbone) | 100+ (por herencia) | 512 (backbone) | MIT | Backbone de codificación de oraciones |
| Stanza (Stanford NLP) | no disponible | 70+ | no disponible | Apache 2.0 (código), licencias de modelos | Analizador morfosintáctico UD |
| spaCy pipelines (multi-idioma) | no disponible | 70+ | no disponible | MIT (código) | Análisis lingüístico con modelos por idioma |

Stanza y spaCy no comparten exactamente el mismo formato ni el mismo modelo de pesos, pero son las alternativas de referencia más habituales para análisis morfológico multilingüe; no hay datos de comparación directa publicados en la información disponible.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado morfológico: no genera texto, no soporta tool calling ni agentes y no tiene capacidades multimodales.
- La licencia CC BY-SA 4.0 de los pesos es viral: cualquier modelo derivado o redistribución debe mantener la misma licencia, lo que puede condicionar el uso comercial cerrado.
- El autor declara soporte zero-shot, pero no publica métricas por idioma ni por lengua de bajos recursos; la cobertura real en idiomas como koi, kpv, mdf, myv, olo o zza no está cuantificada en la información disponible.
- Las métricas reportadas provienen de splits de test UD 2.19 corregidos con anotaciones gold, por lo que pueden no trasladarse a dominios fuera de Universal Dependencies (lenguaje informal, código, textos jurídicos).
- El modelo está condicionado por el código de idioma: una identificación incorrecta del idioma puede degradar el etiquetado sin aviso.
- Los fallbacks neuronales de lematización y MWT pueden producir errores sistemáticos en neologismos, abreviaturas y palabras con guion; la card menciona protecciones para URLs y símbolos, pero no detalla su comportamiento.
- No se ha publicado información sobre sesgos de género, dialectales ni de variedad lingüística; conviene validar el etiquetado en su dominio concreto antes de usarlo en producción.
- Requiere `huggingface_hub` para descargar el snapshot y añadir `sys.path.insert(0, local_dir)` en el script de ejemplo; no se documenta integración con bibliotecas estándar tipo Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lazylabo/quill-morph-lite
- Versión estándar: https://huggingface.co/lazylabo/quill-morph-standard
- Sitio del proyecto Quill: https://www.magicalquill.net
- Backbone base: https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
