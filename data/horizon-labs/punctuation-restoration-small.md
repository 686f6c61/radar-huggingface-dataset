# Horizon-Labs/punctuation-restoration-small

## Resumen

`punctuation-restoration-small` es un modelo de etiquetado de tokens (token classification) desarrollado por Horizon-Labs que restaura la puntuación en textos que carecen de ella: transcripciones de ASR, subtítulos, mensajes de chat, notas de voz, texto OCR o contenido extraído mediante scraping. El modelo predice, tras cada palabra, una de las etiquetas `.`, `,`, `?`, `:`, `-` o ninguna, y funciona con cualquier combinación de mayúsculas y minúsculas, incluida la salida completamente en minúsculas típica de muchos sistemas de reconocimiento de voz.

Está construido sobre `jhu-clsp/mmBERT-small` (arquitectura ModernBERT multilingüe), con 140.643.846 parámetros y licencia Apache-2.0. Cubre 88 idiomas, incluidos chino y japonés (sin necesidad de segmentación de palabras si se usa el script `punctuate.py` incluido) y escrituras como árabe, hindi, bengalí o amárico con sus signos específicos. Se distribuye con pesos safetensors y variantes ONNX para CPU y navegador (transformers.js), con una versión int8 de 268 MB que predice la misma etiqueta que fp32 en el 99,96 % de los tokens en texto reservado.

Su relevancia actual radica en que es un componente de posprocesado ligero y desplegable en entornos con recursos limitados (CPU, navegador o edge) para pipelines de ASR y transcripción multilingüe, y es compatible como sustituto directo de los modelos usados por el paquete `deepmultilingualpunctuation` (mismas etiquetas `0 . , ? - :`). Existe una versión de mayor tamaño, `punctuation-restoration-base` (307M), con mejor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (mmBERT-small), encoder transformer para token classification |
| Parametros totales | 140.643.846 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el script incluido procesa textos largos en fragmentos solapados |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 268 MB); pesos safetensors en fp32; dtype q8 en transformers.js |
| Idiomas soportados | 88 idiomas (af, am, ar, az, be, bg, bn, bs, ca, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, kn, ko, ky, lb, lt, lv, mk, ml, mn, mr, ms, mt, ne, nl, no, or, pa, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, tg, tl, tr, tt, ug, uk, ur, uz, vi, xh, yo, zh, zu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT multilingüe (`mmBERT-small`) adaptado a la tarea de etiquetado de tokens: la etiqueta de cada palabra es la del último token que la compone, con `"0"` indicando ausencia de marca. Las etiquetas son las mismas que las de `oliverguhr/fullstop-punctuation-multilang-large` y `kredor/punctuate-all` (`0 . , ? - :`), lo que permite usarlo como reemplazo directo en `deepmultilingualpunctuation`.

Según los metadatos del Hub, los datos de entrenamiento proceden de `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb`. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los conjuntos de evaluación (FLORES-200 devtest, TED talks vía OPUS y Europarl) se usaron únicamente para evaluación, y que el modelo nunca se entrenó con Europarl. El script `punctuate.py` incluido adapta los signos de puntuación a escrituras específicas (`，。？：` en chino y japonés, `।` en hindi y bengalí, `، ؟` en escritura árabe, `;` para preguntas en griego y `። ፣` en amárico).

## Capacidades

- Restauración de puntuación tras cada palabra con las etiquetas `. , ? : -` o ninguna, en 88 idiomas.
- Funciona con texto en minúsculas y mayúsculas mezcladas, incluida la salida en minúsculas de sistemas ASR.
- Soporte de chino y japonés sin segmentación de palabras mediante el script `punctuate.py`.
- Adaptación de signos a escrituras no latinas (árabe, hindi, bengalí, amárico, griego).
- Procesamiento de textos largos en fragmentos solapados mediante el helper incluido.
- Despliegue en CPU y en navegador mediante ONNX y transformers.js.
- Compatibilidad como drop-in con el paquete `deepmultilingualpunctuation`.
- No es una capacidad del modelo: no modifica mayúsculas ni las palabras; para mayúsculas se indica el modelo `multilingual-punctuation-truecase-small`.
- No se menciona soporte de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Posprocesado de transcripciones ASR: insertar puntuación en la salida en minúsculas de sistemas de reconocimiento de voz en 88 idiomas antes de mostrarla al usuario o almacenarla; el modelo predice la etiqueta por palabra y el helper gestiona transcripciones largas por fragmentos.
- Generación de subtítulos: añadir puntuación a transcripciones de audio o vídeo para subtítulos legibles, con soporte de estilos hablados y evaluación específica en TED talks.
- Limpieza de texto OCR: restaurar puntuación en texto reconocido de imágenes o documentos escaneados antes de indexarlo o pasarlo a un modelo de lenguaje.
- Chat y notas de voz: puntuar mensajes sin formato ni mayúsculas en aplicaciones de mensajería o asistentes de voz multilingües.
- Pipelines de scraping y normalización de texto: añadir puntuación a texto extraído de la web para mejorar la calidad de corpus de entrenamiento o de búsqueda.
- Preprocesado para modelos de lenguaje: insertar puntuación antes de pasar texto a un LLM o a un sistema de resumen, mejorando la segmentación de frases.
- Despliegue en navegador: usar la variante ONNX q8 con transformers.js para puntuar texto en el cliente sin servidor, por ejemplo en editores web o demos.
- Migración de pipelines existentes: sustituir `fullstop-punctuation-multilang-large` o `punctuate-all` en `deepmultilingualpunctuation` sin cambiar las etiquetas ni el código de integración.

## Benchmarks y rendimiento

La model card reporta F1 de puntuación (micro-promediado sobre las cinco marcas, promediado sobre idiomas) en FLORES-200, TED talks y Europarl, con el mismo script para todos los modelos y entrada con `. , ? : ; ! -` eliminados, en versión con mayúsculas y en minúsculas.

| Modelo | Licencia | Idiomas | FLORES 12 UE (cased) | FLORES 12 UE (lower) | FLORES 88 idiomas (cased) | FLORES 88 idiomas (lower) | TED 25 idiomas (cased) | TED 25 idiomas (lower) | Europarl 12 (cased) | Europarl 12 (lower) |
|---|---|---|---|---|---|---|---|---|---|---|
| punctuation-restoration-small (140M) | Apache-2.0 | 88 | 0.920 | 0.883 | 0.842 | 0.796 | 0.786 | 0.706 | 0.878 | 0.830 |
| punctuation-restoration-base (307M) | Apache-2.0 | 88 | 0.922 | 0.891 | 0.847 | 0.804 | 0.795 | no disponible | no disponible | no disponible |

La información proporcionada no incluye resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones adicionales con `punctuate-all` o los modelos fullstop.

## Requisitos de hardware

- Modelo de 140M parámetros: inferencia viable en CPU y en GPU de gama baja.
- VRAM estimada: no disponible en la información proporcionada; por tamaño, fp32 de los pesos ocupa aproximadamente 560 MB y la variante ONNX int8 pesa 268 MB.
- GPU recomendadas: no disponibles en la información; el modelo está pensado para CPU y navegador con ONNX, y puede ejecutarse en cualquier GPU con PyTorch.
- Caben en GPU consumer (por ejemplo, RTX 4090) y en equipos sin GPU mediante ONNX en CPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime, transformers.js en navegador, y el paquete `deepmultilingualpunctuation` con transformers 4.x.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Precisión (FLORES 12 UE cased) | Disponibilidad |
|---|---|---|---|---|---|
| punctuation-restoration-small | 140M | 88 | Apache-2.0 | 0.920 | Hugging Face, ONNX, transformers.js |
| punctuation-restoration-base | 307M | 88 | Apache-2.0 | 0.922 | Hugging Face |
| fullstop-punctuation-multilang-large | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| punctuate-all | no disponible | 12 | no disponible | no disponible en la información | Hugging Face |

La información disponible solo incluye datos comparativos parciales de `punctuation-restoration-base`; para el resto de modelos no se proporcionan métricas ni parámetros en la información consultada.

## Limitaciones y advertencias

- Solo restaura puntuación: no modifica mayúsculas ni las palabras; para texto en minúsculas que necesite mayúsculas hay que usar `multilingual-punctuation-truecase-small`.
- El script `deepmultilingualpunctuation` requiere transformers 4.x porque utiliza `grouped_entities`, eliminado en transformers 5.
- No se han publicado en la información disponible datos sobre sesgos, tasa de alucinación, longitud máxima de contexto exacta ni latencia.
- Las métricas empeoran en texto en minúsculas (por ejemplo, FLORES 88 idiomas pasa de 0,842 a 0,796; TED de 0,786 a 0,706), por lo que la salida ASR en minúsculas es un escenario sensible.
- Las evaluaciones con Europarl están en dominio para los modelos comparativos entrenados con ese corpus; este modelo no se entrenó con él, pero los resultados no son directamente comparables en ese conjunto.
- En chino, japonés y escrituras no latinas es necesario usar el script `punctuate.py` para obtener los signos correctos.
- La licencia Apache-2.0 permite uso comercial, pero no se han detallado restricciones adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión base: https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Demo en navegador: https://huggingface.co/spaces/Horizon-Labs/punctuation-restoration
- Modelo de puntuación y mayúsculas: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Modelo comparable: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- Modelo comparable: https://huggingface.co/kredor/punctuate-all
- Paquete deepmultilingualpunctuation: https://github.com/oliverguhr/deepmultilingualpunctuation
