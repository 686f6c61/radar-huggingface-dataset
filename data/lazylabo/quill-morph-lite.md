# lazylabo/quill-morph-lite

## Resumen

Quill Morph Lite es un modelo ligero de analisis morfologico multilingue desarrollado por lazylabo para la plataforma Quill (magicalquill.net). Su objetivo es sustituir decenas de pipelines NLP por idioma con un unico modelo condicionado por idioma que realiza en una sola pasada tokenizacion, segmentacion de frases, expansion de palabras multi-palabra (MWT), etiquetado `UPOS`, `XPOS`, rasgos universales (`UFeats`) y lematizacion en formato CoNLL-18.

El modelo se construye sobre el backbone mMiniLMv2-L12 (H=384), destilado de XLM-R-Large, con 156 millones de parametros y soporte para 74 idiomas (incluido zero-shot). Se distribuye en dos formatos: ONNX INT8 (262,3 MB) pensado para inferencia en CPU, y safetensors FP32 (598,5 MB) para uso en GPU con PyTorch. Su relevancia actual radica en que ofrece un equilibrio poco comun entre cobertura linguistica amplia, velocidad en CPU (1.621 tokens/s con 4 hilos) y una licencia comercialmente segura (CC BY-SA 4.0 sobre pesos, Apache 2.0 sobre codigo), entrenado exclusivamente con corpus permisivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mMiniLMv2-L12, H=384), destilado de XLM-R-Large |
| Parametros totales | 156.063.831 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX), FP32 (safetensors) |
| Idiomas soportados | 74 (af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza) |
| Licencia | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) |
| Formato de pesos | safetensors (FP32) y ONNX (INT8 y FP32) |

## Arquitectura y entrenamiento

Quill Morph Lite utiliza un encoder transformer de tipo MiniLMv2-L12 con dimension oculta de 384, obtenido por destilacion de XLM-R-Large (modelo base `nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large`). Sobre ese backbone se anaden cabeceras de prediccion para las tareas morfologicas de CoNLL-18: tokenizacion, limites de frase, expansion de MWT, `UPOS`, `XPOS`, `UFeats` y lemas. El modelo es condicionado por idioma, de modo que una misma red sirve para los 74 idiomas listados y admite inferencia zero-shot en idiomas no vistos durante el entrenamiento.

La lematizacion emplea un enfoque hibrido: prediccion de scripts de edicion combinada con un fallback neuronal, con guardas integradas para URLs, simbolos y seguridad entre sistemas de escritura. Segun la model card, el entrenamiento se realizo exclusivamente con corpus permisivos (sin datos con licencias `NC`, `GPL` o `LGPL`) sobre backbones con licencia MIT. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Analisis morfologico completo en una sola pasada: tokenizacion, segmentacion de frases, expansion de MWT, `UPOS`, `XPOS`, `UFeats` y lematizacion.
- Salida en formato CoNLL-U (`to_conllu`), compatible con el estandar Universal Dependencies.
- Soporte multilingue para 74 idiomas, con capacidad zero-shot para idiomas adicionales.
- Condicionamiento por idioma mediante el parametro `lang`.
- Lematizacion hibrida con guardas para URLs, simbolos y cambios de sistema de escritura.
- Ejecucion en CPU mediante ONNX Runtime INT8 y en GPU mediante PyTorch FP32.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de etiquetado.

## Casos de uso

- Preprocesamiento para pipelines de NLP: el modelo genera analisis CoNLL-U listo para alimentar tareas posteriores (NER, parsing de dependencias, clasificacion) en 74 idiomas sin mantener un pipeline por idioma.
- Indexacion y busqueda lexica multilingue: la lematizacion y el etiquetado `UPOS` permiten normalizar terminos y construir indices morfologicos en buscadores o motores de recuperacion documental.
- Analisis linguistico en corpus academicos: investigadores pueden obtener anotaciones morfologicas consistentes sobre corpus multilingues sin depender de modelos mono-idioma.
- Procesamiento en entornos con recursos limitados: con 262,3 MB en INT8 y 1.621 tokens/s en CPU de 4 hilos, es adecuado para servidores sin GPU o despliegues en el borde.
- Normalizacion de texto para TTS y ASR: la expansion de MWT y la tokenizacion precisa mejoran la calidad de entrada en sintetizadores y reconocedores de voz.
- Enriquecimiento de datos para entrenamiento de modelos mayores: generar anotaciones morfologicas a gran escala en 74 idiomas de forma economica en CPU.
- Analisis de contenido en plataformas multilingues: deteccion de categorias gramaticales y lemas para moderacion, clasificacion tematica o analisis de sentimiento basado en rasgos.

## Benchmarks y rendimiento

### UD 2.18 Overall (Raw-Text CoNLL-18 F1)

| Split | Variante | Tokens | Sentences | Words | UPOS | UFeats | Lemmas |
|---|---|---|---|---|---|---|---|
| All-82 | FP32 (safetensors) | 99.25 | 93.45 | 98.53 | 90.37 | 85.09 | 89.59 |
| All-82 | ONNX INT8 | 99.23 | 93.10 | 98.52 | 89.94 | 84.71 | 89.41 |
| All-82 | udmono (82 modelos) | 99.13 | 93.61 | 98.54 | 91.59 | 86.68 | 91.18 |
| Core-15 | FP32 (safetensors) | 98.29 | 93.18 | 98.27 | 95.11 | 95.01 | 95.08 |
| Core-15 | ONNX INT8 | 98.26 | 92.84 | 98.24 | 94.87 | 94.81 | 94.96 |
| Core-15 | udmono (15 modelos) | 98.82 | 96.50 | 98.81 | 96.31 | 96.72 | 97.27 |

### Comparativa por idioma (UPOS / Lemma F1)

| Treebank | FP32 | ONNX INT8 | UDPipe 2 (UD 2.17) | Stanza (UD 2.12) | Trankit (UD 2.5) | spaCy |
|---|---|---|---|---|---|---|
| en_ewt (ingles) | 96.95 / 97.15 | 96.70 / 96.97 | 96.75 / 97.13 | 96.20 / 96.63 | 95.95 / 96.84 | 86.99 / 87.16 |
| fr_gsd (frances) | 98.27 / 98.48 | 98.15 / 98.49 | 97.43 / 97.73 | 97.63 / 98.20 | 97.85 / 97.80 | 89.67 / 88.55 |
| fi_tdt (finlandes) | datos no disponibles en la informacion proporcionada | datos no disponibles | datos no disponibles | datos no disponibles | datos no disponibles | datos no disponibles |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es de 156 millones de parametros, por lo que en FP32 ocupa aproximadamente 598,5 MB de pesos y en INT8 unos 262,3 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para FP32; el modelo esta pensado principalmente para CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (INT8, backend por defecto en CPU) y PyTorch con Transformers (backend FP32 en GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.621 tokens/s en CPU de 4 hilos con ONNX INT8, segun la model card. No se reportan cifras para GPU.
- Tamano del repositorio: 0,9 GB.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto | UPOS / Lemma (All-82) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quill-morph-lite | mMiniLMv2-L12 (H=384) | 156 M | no disponible | 89,94 / 89,41 (INT8) | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | Hugging Face |
| quill-morph-standard | XLM-R-Large (H=1024) | no disponible | no disponible | 92,24 / 90,21 (INT8) | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | Hugging Face |
| udmono (TurkuNLP) | XLM-R-Large mono-idioma | no disponible | no disponible | 91,59 / 91,18 | no disponible | Hugging Face |
| UDPipe 2 | no disponible | no disponible | no disponible | no disponible (solo datos por idioma) | no disponible | no disponible |
| Stanza | no disponible | no disponible | no disponible | no disponible (solo datos por idioma) | no disponible | no disponible |
| Trankit | no disponible | no disponible | no disponible | no disponible (solo datos por idioma) | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo puramente discriminativo de etiquetado morfologico; no genera texto ni razona, por lo que no debe usarse para tareas generativas.
- Precisión inferior a modelos mono-idioma de mayor tamano como `udmono` (XLM-R-Large) en el conjunto All-82 (89,94 frente a 91,59 en UPOS), lo que refleja el compromiso por velocidad y tamano.
- La cuantizacion INT8 introduce una ligera perdida frente a FP32 (por ejemplo, 89,94 frente a 90,37 en UPOS All-82).
- No se dispone de datos sobre sesgos, tasas de alucinacion (no aplica en sentido estricto a un etiquetador, pero si posibles errores de etiquetado) ni comportamiento en dominios fuera de Universal Dependencies.
- La licencia CC BY-SA 4.0 sobre los pesos exige compartir bajo la misma licencia las obras derivadas y reconocer la autoria; el codigo esta bajo Apache 2.0. Conviene revisar las implicaciones para uso comercial de los pesos.
- No se especifican la longitud de contexto ni los datos exactos de entrenamiento, lo que limita la evaluacion de su comportamiento en documentos muy largos.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos, con 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/lazylabo/quill-morph-lite
- Modelo hermano (Standard): https://huggingface.co/lazylabo/quill-morph-standard
- Sitio web del proyecto: https://www.magicalquill.net
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
- Referencia udmono (TurkuNLP): https://huggingface.co/TurkuNLP
