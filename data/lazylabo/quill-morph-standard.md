# lazylabo/quill-morph-standard

## Resumen

Quill Morph Standard es un modelo de análisis morfológico multilingüe desarrollado por lazylabo para la plataforma Quill (magicalquill.net). Se trata de un modelo derivado de FacebookAI/xlm-roberta-large (593,9 millones de parámetros) afinado para realizar en una sola pasada tokenización, segmentación de oraciones, expansión de palabras multi-palabra (MWT), etiquetado POS (`UPOS`, `XPOS`), rasgos morfológicos (`UFeats`) y lematización en formato CoNLL-18 sobre 74 idiomas.

Su relevancia radica en que sustituye decenas de pipelines NLP por idioma con un único modelo condicionado por idioma (con soporte zero-shot), entrenado exclusivamente con corpus permisivos (sin datos NC, GPL ni LGPL) y distribuido en ONNX INT8 (667,8 MB) para inferencia en CPU y en safetensors FP32 (2.268,9 MB) para GPU. En la evaluación sobre UD 2.18 obtiene 92,24 de F1 en `UPOS` y 90,21 en lemas sobre los 82 treebanks, superando ligeramente a la referencia monolingüe `udmono` en `UPOS` y `UFeats` agregados.

El modelo pertenece a una familia de dos variantes: `quill-morph-lite` (mMiniLMv2-L12, más rápido en CPU) y `quill-morph-standard` (XLM-R-Large, mayor precisión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-Large); no disponible el detalle exacto de cabezas de tarea |
| Parametros totales | 593.928.423 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 y FP32 (safetensors) |
| Idiomas soportados | 74 idiomas (af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza) |
| Licencia | cc-by-sa-4.0 (pesos); codigo Apache 2.0 segun la model card |
| Formato de pesos | ONNX (INT8 y FP32) y safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone XLM-RoBERTa-Large de FacebookAI (encoder transformer con representaciones multilingües). Sobre ese backbone, Quill Morph Standard resuelve de forma conjunta y en una sola pasada las tareas CoNLL-18: segmentación de tokens, detección de límites de oración, expansión de palabras multi-palabra, etiquetado `UPOS` y `XPOS`, predicción de rasgos universales (`UFeats`) y lematización.

La lematización utiliza un enfoque híbrido que combina predicción de scripts de edición con un mecanismo neuronal de respaldo y salvaguardas integradas para URL, símbolos y cambios de escritura. Según la model card, el entrenamiento se realizó exclusivamente con corpus permisivos (sin datos con licencia NC, GPL o LGPL) sobre backbones MIT. El número exacto de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Análisis morfológico completo en una sola pasada: tokenización, segmentación de oraciones, expansión MWT, `UPOS`, `XPOS`, `UFeats` y lemas.
- Salida en formato CoNLL-U/CoNLL-18 mediante el método `to_conllu`.
- Cobertura de 74 idiomas con un único modelo condicionado por idioma, con soporte zero-shot.
- Lematización híbrida con salvaguardas para URL, símbolos y cambios de escritura.
- Inferencia en CPU mediante ONNX INT8 y en GPU mediante PyTorch FP32 (`backend="torch"`).
- No dispone de generación de texto libre, razonamiento, tool calling, capacidades de agente ni visión, al tratarse de un modelo discriminativo de análisis morfológico.

## Casos de uso

- Preprocesado lingüístico para pipelines NLP multilingües: sustituir decenas de modelos por idioma con un único checkpoint que emite CoNLL-U directamente, reduciendo mantenimiento y dependencias.
- Indexación y búsqueda multilingüe: obtener lemas y POS para normalizar texto en motores de búsqueda o sistemas de recuperación de información sobre corpus en varios idiomas.
- Construcción de corpus anotados: generar anotaciones CoNLL-18 automáticas sobre texto bruto para entrenar modelos posteriores o validar anotaciones manuales.
- Analítica de texto en producción: clasificación y extracción de entidades basadas en POS/lemas en entornos con presupuesto de CPU limitado usando la variante ONNX INT8 (424 tok/s en 4 hilos).
- Procesamiento de idiomas de bajos recursos: cubrir lenguas como ckb, koi, kpv, mdf, myv, sme, sms, olo o zza con un único modelo, sin necesidad de entrenar por idioma.
- Servicios de anonimización o normalización de texto: usar lemas y rasgos morfológicos para detectar y normalizar variantes flexivas antes de aplicar reglas de privacidad o cumplimiento.
- Análisis de contenido en foros y redes sociales: segmentación de oraciones y POS sobre texto ruidoso con URL y símbolos, gracias a las salvaguardas de lematización.
- Enseñanza de lenguas asistida: generar análisis morfológico detallado de oraciones para herramientas didácticas de gramática.

## Benchmarks y rendimiento

### UD 2.18 Overall (Raw-Text CoNLL-18 F1)

| Split | Variante | Tokens | Sentences | Words | UPOS | UFeats | Lemmas |
|---|---|---|---|---|---|---|---|
| All-82 | FP32 (safetensors) | 99.37 | 94.58 | 98.73 | 92.45 | 87.47 | 90.31 |
| All-82 | ONNX INT8 | 99.36 | 94.57 | 98.72 | 92.24 | 87.20 | 90.21 |
| All-82 | udmono (82 modelos) | 99.13 | 93.61 | 98.54 | 91.59 | 86.68 | 91.18 |
| Core-15 | FP32 (safetensors) | 98.66 | 96.01 | 98.65 | 96.11 | 96.51 | 95.84 |
| Core-15 | ONNX INT8 | 98.62 | 95.76 | 98.61 | 95.97 | 96.33 | 95.74 |
| Core-15 | udmono (15 modelos) | 98.82 | 96.50 | 98.81 | 96.31 | 96.72 | 97.27 |

### Comparativa por idioma (`UPOS / Lemma` F1)

| Treebank | FP32 | ONNX INT8 | UDPipe 2 (UD 2.17) | Stanza (UD 2.12) | Trankit (UD 2.5) | spaCy |
|---|---|---|---|---|---|---|
| en_ewt (inglés) | 97.98 / 97.62 | 97.76 / 97.50 | 96.75 / 97.13 | 96.20 / 96.63 | 95.95 / 96.84 | 86.99 / 87.16 |
| fr_gsd (francés) | 98.52 / 98.72 | 98.39 / 98.63 | 97.43 / 97.73 | 97.63 / 98.20 | 97.85 / 97.80 | 89.67 / 88.55 |
| fi_tdt (finés) | 98.52 / 93.98 | 98.37 / 93.86 | No disponible | No disponible | No disponible | No disponible |

La model card indica que la referencia `udmono` corresponde a modelos monolingües XLM-R-Large de TurkuNLP evaluados sobre los mismos splits de test de UD 2.18. Core-15 cubre en, de, fr, es, fi, nl, be, lt, ga, ko, ja, zh_gsd, zh_gsdsimp, th y vi. El resto de resultados por idioma no se incluye en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 2,3 GB de pesos más overhead de activaciones; el repo ocupa 3,1 GB en total.
- VRAM estimada en ONNX INT8: aproximadamente 668 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con cuantización INT8 cabe en GPUs integradas o de gama baja; en FP32 cabe en GPUs de consumo con 4 GB o más.
- Despliegue: ONNX Runtime (backend `onnx`, por defecto en CPU) y PyTorch con `transformers` (backend `torch`, con `device="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo encoder de este tipo.
- Throughput en CPU: 424 tok/s con 4 hilos en la variante ONNX INT8.
- Latencia y throughput en GPU: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | UPOS / Lemmas (All-82) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quill-morph-standard | XLM-R-Large (H=1024) | 593,9 M | No disponible | 92,24 / 90,21 (INT8) | CC BY-SA 4.0 (pesos) | ONNX INT8 + safetensors FP32 |
| quill-morph-lite | mMiniLMv2-L12 (H=384) | No disponible | No disponible | 89,94 / 89,41 (INT8) | CC BY-SA 4.0 (pesos) | ONNX INT8 + safetensors FP32 |
| udmono (TurkuNLP) | XLM-R-Large por treebank | Por modelo | No disponible | 91,59 / 91,18 | No disponible | Modelos separados por treebank |
| UDPipe 2 | No disponible | No disponible | No disponible | No disponible (datos parciales por idioma) | No disponible | Toolkit |
| Stanza | No disponible | No disponible | No disponible | No disponible (datos parciales por idioma) | No disponible | Toolkit |
| Trankit | No disponible | No disponible | No disponible | No disponible (datos parciales por idioma) | No disponible | Toolkit |

Quill Morph Standard supera a `udmono` en `UPOS` y `UFeats` agregados sobre All-82, aunque queda ligeramente por debajo en lemas (90,21 frente a 91,18). Frente a UDPipe 2, Stanza y Trankit, los datos disponibles muestran ventajas en `UPOS` y lemas en inglés y francés, y en `UPOS` en finés.

## Limitaciones y advertencias

- Es un modelo discriminativo de análisis morfológico: no genera texto ni mantiene conversaciones.
- Riesgo de alucinación limitado al ámbito de las etiquetas y lemas; pueden aparecer errores en `UFeats`, lematización de formas irregulares o expansión MWT en idiomas poco representados.
- La cobertura de 74 idiomas no implica el mismo rendimiento en todos; los benchmarks publicados se centran en All-82 y Core-15, sin desglose completo por idioma.
- Licencia CC BY-SA 4.0 en los pesos: obliga a atribución y a compartir derivados bajo la misma licencia; revisar compatibilidad antes de uso comercial cerrado.
- El código se distribuye bajo Apache 2.0 según la model card, pero no se detalla el alcance exacto de esa licencia en la información disponible.
- El modelo está condicionado por idioma (`lang`): es necesario especificar el idioma correcto para obtener el mejor rendimiento.
- No se han publicado datos sobre sesgos, robustez frente a texto adversario ni comportamiento en dominios fuera de Universal Dependencies.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lazylabo/quill-morph-standard
- Variante Lite: https://huggingface.co/lazylabo/quill-morph-lite
- Sitio web de Quill: https://www.magicalquill.net
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Referencia udmono (TurkuNLP): https://huggingface.co/TurkuNLP
