# Horizon-Labs/punctuation-restoration-base

## Resumen

Punctuation-restoration-base es un modelo de clasificación de tokens desarrollado por Horizon-Labs que restaura la puntuación en textos que carecen de ella: transcripciones de ASR, subtítulos, mensajes de chat, notas de voz o texto extraído por OCR. El modelo predice, tras cada palabra, una de las marcas `.`, `,`, `?`, `:` o `-`, o ninguna, en 88 idiomas y con independencia del uso de mayúsculas, lo que lo hace especialmente adecuado para la salida en minúsculas típica de muchos sistemas de reconocimiento de voz.

Se construye sobre jhu-clsp/mmBERT-base, un encoder de arquitectura ModernBERT multilingüe, y cuenta con 307.534.854 parámetros totales. Se distribuye bajo licencia Apache-2.0 e incluye pesos en safetensors, así como ficheros ONNX para inferencia en CPU y en el navegador mediante transformers.js. El repositorio ocupa 6,2 GB y acumula 1.735 descargas en el momento de la consulta.

Su relevancia actual radica en que reutiliza las mismas etiquetas que oliverguhr/fullstop-punctuation-multilang-large y kredor/punctuate-all (`0 . , ? - :`), por lo que funciona como reemplazo directo del paquete `deepmultilingualpunctuation`, pero amplía la cobertura a 88 idiomas y ofrece una variante cuantizada int8 que predice la misma etiqueta que fp32 en el 99,93% de los tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT) |
| Parámetros totales | 307.534.854 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX `model_quantized.onnx`); fp32 |
| Idiomas soportados | 88 (af, am, ar, az, be, bg, bn, bs, ca, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, kn, ko, ky, lb, lt, lv, mk, ml, mn, mr, ms, mt, ne, nl, no, or, pa, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, tg, tl, tr, tt, ug, uk, ur, uz, vi, xh, yo, zh, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT (mmBERT-base), diseñado para clasificación de tokens: la etiqueta de cada palabra corresponde a la etiqueta de su último token, con `"0"` como clase que indica ausencia de marca. Se entrenó sobre los datasets HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

La innovación principal reside en la cobertura multilingüe (88 idiomas) y en el tratamiento de escrituras sin segmentación explícita de palabras: chino y japonés funcionan sin segmentación previa mediante el script `punctuate.py`, que escribe `，。？：` en esas lenguas, `।` en hindi y bengalí, `، ؟` en escritura árabe, `;` para preguntas en griego y `። ፣` en amárico. El helper procesa textos largos en fragmentos solapados. La cuantización int8 de los embeddings en ONNX mantiene una concordancia del 99,93% con fp32 en tokens de texto reservado.

## Capacidades

- Restauración de puntuación tras cada palabra con cinco marcas (`.`, `,`, `?`, `:`, `-`) o ninguna.
- Funciona con cualquier uso de mayúsculas, incluido texto íntegramente en minúsculas.
- Cobertura de 88 idiomas, incluidas lenguas con escrituras no latinas (árabe, cirílico, devanagari, han, kana, etc.).
- Soporte de chino y japonés sin segmentación de palabras mediante el helper incluido.
- Adaptación de signos por idioma: comas y signos de interrogación específicos para árabe, hindi, bengalí, griego y amárico.
- Compatibilidad directa con el paquete `deepmultilingualpunctuation` (mismas etiquetas).
- Inferencia en navegador mediante transformers.js y en CPU mediante ONNX.
- No modifica el texto ni las mayúsculas: solo inserta puntuación.

## Casos de uso

- Postprocesado de transcripciones ASR: el modelo inserta puntuación en la salida en minúsculas de sistemas de reconocimiento de voz, mejorando la legibilidad de actas, subtítulos y notas de reuniones sin necesidad de reentrenar el ASR.
- Subtitulado automático: para generar subtítulos con puntuación correcta a partir de transcripciones sin marcas, con soporte de 88 idiomas y funcionamiento en el navegador vía transformers.js.
- Limpieza de texto OCR: textos escaneados que pierden puntuación recuperan estructura oracional antes de indexarse o publicarse.
- Preprocesado para pipelines de NLP: inserción de puntuación antes de tareas posteriores (traducción, resumen, análisis sintáctico) que se benefician de límites oracionales explícitos.
- Normalización de mensajes de chat y notas de voz: conversión de mensajes informales sin puntuación en texto legible para su archivado o análisis.
- Procesamiento de corpus multilingües: restauración de puntuación en textos de 88 idiomas con un único modelo, útil para preparar datasets de entrenamiento o evaluación.
- Integración en aplicaciones web: el fichero ONNX cuantizado permite ejecutar la restauración en el cliente sin servidor, reduciendo latencia y coste de infraestructura.

## Benchmarks y rendimiento

Puntuación F1 micro-promediada sobre las cinco marcas, calculada con el mismo script para todos los modelos. Los conjuntos de test se usaron solo para evaluación.

| Modelo | Licencia | Idiomas | FLORES 12 UE (cased) | FLORES 12 UE (lower) | FLORES 88 (cased) | FLORES 88 (lower) | TED 25 (cased) | TED 25 (lower) | Europarl 12 (cased) | Europarl 12 (lower) |
|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo (307M) | Apache-2.0 | 88 | 0,922 | 0,891 | 0,847 | 0,804 | 0,795 | 0,722 | 0,881 | 0,839 |
| punctuation-restoration-small (140M) | Apache-2.0 | 88 | 0,920 | 0,883 | 0,842 | 0,796 | 0,786 | 0,706 | 0, | 0, |

La información proporcionada no incluye la fila completa del modelo small ni resultados de otros modelos comparables en la tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 307M parámetros; en fp32 requiere aproximadamente 1,2 GB de pesos, y en int8 alrededor de 0,3 GB, más memoria para activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; las GPU de consumo (RTX 3060, RTX 4090, etc.) son suficientes. El fichero ONNX cuantizado está pensado para CPU.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 2 GB o más de VRAM.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, transformers.js en el navegador, y el paquete `deepmultilingualpunctuation` como reemplazo directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horizon-Labs/punctuation-restoration-base | 307M | 88 | no disponible | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Horizon-Labs/punctuation-restoration-small | 140M | 88 | no disponible | Apache-2.0 | Hugging Face |
| oliverguhr/fullstop-punctuation-multilang-large | no disponible | multilingüe (no especificado) | no disponible | no disponible | Hugging Face |
| kredor/punctuate-all | no disponible | 12 idiomas (columnas de evaluación) | no disponible | no disponible | Hugging Face |

La comparativa de rendimiento entre estos modelos no está completa en la información disponible; solo se dispone de la fila del modelo base y datos parciales del small.

## Limitaciones y advertencias

- Solo restaura puntuación: no modifica mayúsculas ni las palabras; para texto en minúsculas que requiera capitalización debe combinarse con multilingual-punctuation-truecase-base.
- El paquete `deepmultilingualpunctuation` requiere transformers 4.x, ya que pasa `grouped_entities`, parámetro eliminado en transformers 5.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un clasificador de tokens, el riesgo de generar contenido inexistente es bajo, pero puede insertar marcas incorrectas en textos ambiguos.
- La longitud de contexto no está especificada; el helper procesa textos largos en fragmentos solapados, lo que puede introducir discontinuidades en los límites.
- La cobertura de 88 idiomas no garantiza el mismo rendimiento en todos ellos: los resultados de FLORES 88 (0,847 cased) son inferiores a los de las 12 lenguas europeas (0,922).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (fineweb y fineweb-2) para usos derivados.
- Los ficheros ONNX cuantizados int8 mantienen una concordancia del 99,93% con fp32, por lo que existe un margen residual de discrepancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/punctuation-restoration
- Versión small: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo truecase: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Paquete deepmultilingualpunctuation: https://github.com/oliverguhr/deepmultilingualpunctuation
- Modelo de referencia fullstop: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- Modelo de referencia punctuate-all: https://huggingface.co/kredor/punctuate-all
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
