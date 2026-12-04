# Horizon-Labs/multilingual-punctuation-truecase-base

## Resumen

Multilingual Punctuation + Truecasing (base) es un modelo de clasificación de tokens desarrollado por Horizon-Labs que restaura de forma conjunta la puntuación y las mayúsculas en texto que carece de ambas, un escenario típico en la salida de sistemas de reconocimiento automático del habla (ASR), subtítulos generados automáticamente o mensajes de chat transcritos. Para cada palabra predice el signo que la sigue (`.` `,` `?` `:` `-` o ninguno) y su capitalización (minúscula, inicial mayúscula o todo mayúsculas), resolviendo ambas tareas en una sola pasada.

El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder transformer de tipo ModernBERT multilingüe, y cuenta con 307.544.082 parámetros totales según los pesos en safetensors. Está entrenado sobre 88 idiomas y se distribuye con licencia Apache-2.0, lo que facilita su uso comercial. El repositorio incluye archivos ONNX para ejecución en CPU y en el navegador mediante transformers.js, además de una variante cuantizada int8.

Su relevancia práctica radica en que la puntuación y las mayúsculas son señales ausentes en la transcripción bruta y afectan directamente a la legibilidad y al procesamiento posterior del texto. Al cubrir 88 idiomas con un único modelo de 307M de parámetros y ofrecer una ruta de despliegue ligera (ONNX int8 de 641 MB), se posiciona como una pieza de post-procesado reutilizable en pipelines de ASR y transcripción multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT) para clasificación de tokens |
| Parámetros totales | 307.544.082 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX, `model_quantized.onnx`, 641 MB); fp32 en safetensors; q8 en transformers.js |
| Idiomas soportados | 88 idiomas (af, am, ar, az, be, bg, bn, bs, ca, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, kn, ko, ky, lb, lt, lv, mk, ml, mn, mr, ms, mt, ne, nl, no, or, pa, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, tg, tl, tr, tt, ug, uk, ur, uz, vi, xh, yo, zh, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens estándar con 18 etiquetas de la forma `<marca>|<caso>` (por ejemplo `0|lower`, `.|Cap`, `,|UPPER`), construido sobre el encoder `jhu-clsp/mmBERT-base`. La predicción de cada palabra corresponde a la etiqueta de su último subtoken. La entrada se pasa primero a minúsculas, ya que el modelo fue entrenado sobre texto en minúsculas y no aprovecha la capitalización preexistente; para texto ya capitalizado que solo necesita puntuación existe un modelo hermano específico (`punctuation-restoration-base`).

Los datos de entrenamiento provienen de los datasets `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb`. La model card no detalla el número de tokens ni la composición exacta del corpus, pero sí indica que el entrenamiento cubre 88 idiomas. Como innovación destacable, el modelo maneja signos específicos de escritura sin necesidad de segmentación de palabras: escribe `，。？：` en chino y japonés, `।` en hindi y bengalí, `، ؟` en escritura árabe, `;` para preguntas en griego y `። ፣` en amárico. El repositorio incluye un script `truecase.py` que convierte las etiquetas en texto final y procesa textos largos en fragmentos solapados.

## Capacidades

- Restauración conjunta de puntuación (`.` `,` `?` `:` `-`) y capitalización (minúscula, inicial mayúscula, todo mayúsculas) en una sola pasada.
- Clasificación de tokens con 18 etiquetas, compatible con el pipeline `token-classification` de transformers y con transformers.js.
- Cobertura de 88 idiomas, con manejo de signos de puntuación propios de escrituras no latinas (chino, japonés, hindi, bengalí, árabe, griego, amárico).
- Post-procesado de salidas ASR, subtítulos y transcripciones sin puntuación ni mayúsculas.
- Procesamiento de textos largos mediante fragmentos solapados a través del helper `truecase.py`.
- Ejecución en CPU y en navegador mediante los archivos ONNX incluidos.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo recibe la salida en minúsculas y sin puntuación de un sistema de reconocimiento del habla y devuelve texto con mayúsculas y signos, mejorando la legibilidad sin intervención manual.
- Generación de subtítulos: en pipelines de subtitulado automático, se aplica tras el ASR para producir subtítulos con puntuación y capitalización correctas antes de la revisión humana.
- Normalización de texto en chat y mensajes: convierte mensajes escritos en minúsculas y sin puntuación en texto legible para su archivado, búsqueda o publicación.
- Pre-procesado para traducción automática: al restaurar puntuación y mayúsculas antes de enviar el texto a un sistema de traducción, se preservan límites de frase y nombres propios que de otro modo se perderían.
- Indexación y búsqueda de transcripciones: la puntuación restaurada permite segmentar en frases y mejorar la recuperación sobre archivos de audio transcritos.
- Despliegue en el navegador: mediante transformers.js y la cuantización q8, se puede integrar la restauración en aplicaciones web del lado del cliente sin backend.
- Procesamiento multilingüe en lote: con 88 idiomas cubiertos, un único modelo sustituye a varios modelos por idioma en pipelines de contenido internacional.

## Benchmarks y rendimiento

La model card reporta resultados de evaluación sobre Europarl (12 idiomas), TED talks (25 idiomas) y FLORES-200 (88 idiomas de entrenamiento y 199 idiomas totales). La métrica es Casing F1, promediada sobre idiomas.

| Modelo | Europarl, 12 idiomas | TED talks, 25 idiomas | FLORES, 88 idiomas | FLORES, 199 idiomas |
|---|---|---|---|---|
| Este modelo (307M) | 0,897 | 0,816 | 0,886 | 0,796 |
| multilingual-punctuation-truecase-small (140M) | 0,887 | 0,805 | 0,883 | no disponible en la información proporcionada |

La model card indica además que `onnx/model_quantized.onnx` (int8, 641 MB) predice la misma etiqueta que fp32 para el 99,92 % de los tokens sobre texto de validación en minúsculas. No se han publicado en la información disponible resultados de Punctuation F1 ni de Casing accuracy desglosados por idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (307M de parámetros); el ONNX int8 ocupa 641 MB y requiere menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 y H100, aunque el modelo está dimensionado para ejecución en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU y en el navegador mediante ONNX y transformers.js.
- Opciones de despliegue: transformers (pipeline `token-classification`), ONNX Runtime, transformers.js, y el helper `truecase.py` para textos largos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (base) | 307M | 88 | Puntuación + mayúsculas | Apache-2.0 | Hugging Face, ONNX |
| multilingual-punctuation-truecase-small | 140M | 88 | Puntuación + mayúsculas | Apache-2.0 (según repositorio hermano) | Hugging Face |
| punctuation-restoration-base | no disponible | no disponible | Solo puntuación (texto ya capitalizado) | no disponible | Hugging Face |

La variante small ofrece un Casing F1 ligeramente inferior (0,887 frente a 0,897 en Europarl) con menos de la mitad de parámetros, lo que la hace preferible cuando la latencia o el tamaño son críticos. El modelo `punctuation-restoration-base` cubre el caso complementario de texto ya capitalizado que solo necesita puntuación.

## Limitaciones y advertencias

- El modelo asume entrada en minúsculas: no aprovecha la capitalización existente y puede alterar texto que ya está correctamente capitalizado.
- Riesgo de alucinación de puntuación y mayúsculas: al ser un clasificador, puede insertar signos o capitales incorrectos en nombres propios, siglas o límites de frase ambiguos.
- La cobertura de 88 idiomas no garantiza el mismo rendimiento en todos ellos; el Casing F1 cae a 0,796 en los 199 idiomas de FLORES, y los idiomas no entrenados muestran un rendimiento inferior.
- En escrituras sin mayúsculas (chino, japonés, árabe), la métrica de casing solo evalúa las palabras en escritura latina presentes en el texto.
- El modelo no es generativo: no admite tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse para tareas fuera del etiquetado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (`fineweb-2`, `fineweb`) para usos sensibles.
- No se dispone de información sobre sesgos específicos ni sobre la longitud máxima de contexto del encoder; los textos largos dependen del chunking solapado del helper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-punctuation-truecase
- Variante small: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Modelo de solo puntuación: https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
