# Horizon-Labs/multilingual-punctuation-truecase-small

## Resumen

Horizon-Labs/multilingual-punctuation-truecase-small es un modelo de etiquetado de tokens (token classification) entrenado para restaurar puntuacion y mayusculas en texto en minusculas, tarea tipica de postprocesado de transcripciones ASR, subtitulos y mensajes de chat. Para cada palabra predice el signo que la sigue (punto, coma, interrogacion, dos puntos, guion o ninguno) y su capitalizacion (minuscula, capitalizada o mayuscula), en una sola pasada y sin necesidad de segmentacion de palabras.

Esta construido sobre mmBERT-small (jhu-clsp/mmBERT-small) de la Universidad Johns Hopkins, con 140.648.466 parametros y licencia Apache 2.0. Cubre 88 idiomas de entrenamiento y se evalua tambien en los 199 idiomas de FLORES-200. Su relevancia practica esta en que sustituye pipelines separados de puntuacion y truecasing con un unico modelo compacto, con exportaciones ONNX (incluida una cuantizada int8 de 268 MB) que permiten ejecutarlo en CPU y en el navegador con transformers.js.

El modelo forma parte de una familia de Horizon-Labs junto a una variante base de 307M y un modelo especifico de puntuacion para texto ya capitalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/mmBERT), token classification con 18 etiquetas `<mark>\|<case>` |
| Parametros totales | 140.648.466 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el helper procesa textos largos en fragmentos solapados) |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 268 MB, embeddings int8); tambien safetensors en fp32 y dtype q8 en transformers.js |
| Idiomas soportados | 88 idiomas de entrenamiento (af, am, ar, az, be, bg, bn, bs, ca, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, kn, ko, ky, lb, lt, lv, mk, ml, mn, mr, ms, mt, ne, nl, no, or, pa, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, tg, tl, tr, tt, ug, uk, ur, uz, vi, xh, yo, zh, zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder basado en mmBERT-small, la variante pequena de la familia ModernBERT multilingue de JHU CLSP. La cabeza de clasificacion predice, para cada token, una etiqueta compuesta de signo de puntuacion y clase de capitalizacion (18 combinaciones posibles entre `<mark>` y `<case>`); la etiqueta de cada palabra se toma del ultimo token que la compone. El postprocesado se realiza con el script `truecase.py` incluido en el repositorio, que convierte las etiquetas en texto final y gestiona signos especificos de escritura: `，。？：` para chino y japones sin segmentacion, `।` para hindi y bengali, `، ؟` para escritura arabe, `;` como signo de interrogacion en griego y `። ፣` en amharico.

Los datos de entrenamiento provienen de los datasets HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, con texto previamente pasado a minusculas. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo discriminativo de etiquetado de tokens no son el procedimiento habitual).

## Capacidades

- Restauracion de puntuacion en una sola pasada: predice `. , ? : -` (y variantes por escritura) tras cada palabra.
- Truecasing: capitaliza nombres propios, inicios de frase y siglas, distinguiendo clases lower, Capitalized y UPPER.
- Procesamiento multilingue en 88 idiomas de entrenamiento, con evaluacion adicional en los 199 idiomas de FLORES-200.
- Manejo de escrituras sin segmentacion de palabras (chino, japones) mediante signos de puntuacion nativos.
- Salida compatible con el pipeline `token-classification` de transformers y con transformers.js.
- Ejecucion en CPU y en navegador gracias a exportaciones ONNX, incluida una int8.
- Procesado de textos largos mediante fragmentos solapados en el helper incluido.
- No soporta generacion de texto, razonamiento, tool calling ni capacidades de vision o audio.

## Casos de uso

- Postprocesado de transcripciones ASR: tras el reconocimiento de voz, el modelo restaura puntuacion y mayusculas en la salida en minusculas, mejorando legibilidad y precision para humanos sin necesidad de un modelo de lenguaje grande.
- Subtitulado automatico: aplicable a subtitulos generados por ASR o streams de chat; el modelo compacto (268 MB en int8) permite ejecutarse en el navegador para corregir texto en tiempo real.
- Limpieza de mensajes de chat: normaliza mensajes escritos en minusculas y sin puntuacion antes de almacenarlos o mostrarlos con formato.
- Normalizacion de datos para motores de busqueda: capitalizacion y puntuacion coherentes mejoran la indexacion y la presentacion de resultados de texto extraido de fuentes heterogeneas.
- Etiquetado linguo en pipelines de NLP: al ser una tarea de token classification estandar, puede integrarse como paso previo a analisis sintactico o para entrenar modelos de resumen.
- Aplicaciones de accesibilidad: transcripcion en directo en dispositivos de baja potencia (moviles, portatiles) gracias a la version ONNX int8 de 268 MB.
- Procesamiento multilingue en backend unico: cubre 88 idiomas con un solo modelo, lo que simplifica el mantenimiento en productos internacionales.

## Benchmarks y rendimiento

Las metricas de la model card se obtuvieron con un protocolo comun: parrafos en minusculas con `. , ? : ; ! -` eliminados, promediados sobre idiomas. Casing F1 cuenta solo palabras que deberian ser Capitalized o UPPER, penalizando capitalizacion indebida.

| Modelo | Parametros | Europarl, 12 idiomas (Casing F1) | TED talks, 25 idiomas (Casing F1) | FLORES, 88 idiomas (Casing F1) | FLORES, 199 idiomas (Casing F1) |
|---|---|---|---|---|---|
| multilingual-punctuation-truecase-small (este modelo) | 140M | 0.887 | 0.805 | 0.883 | 0.784 |
| multilingual-punctuation-truecase-base | 307M | 0.897 | 0.800 | No disponible | No disponible |

Los datos completos de la tabla de la model card (incluidas metricas de precision de casing y Punctuation F1, y el resto de comparativas) estan truncados en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible: este es un modelo de etiquetado de tokens, no un modelo generativo, y esas pruebas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,5 GB en fp32 (140,6M parametros x 2 bytes + activaciones), aproximadamente 1,8 GB en fp16 y unos 280 MB en ONNX int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizacion; en fp32, una RTX 3060 o superior. La carga de trabajo real es muy baja (encoder de 140M).
- Cabe en cualquier GPU consumer actual (RTX 3050 en adelante) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), transformers con el pipeline `token-classification`, transformers.js en navegador, y situaciones servidoras con TGI o vLLM mediante el formato transformers (no se documentan optimizaciones especificas).
- Latencia y throughput: no disponible de forma cuantitativa; el modelo ONNX int8 predice la misma etiqueta que fp32 en el 99,91 % de los tokens sobre texto de retencion evaluado, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Casing F1 (Europarl, 12 idiomas) | Casing F1 (FLORES, 88 idiomas) | Licencia |
|---|---|---|---|---|---|
| multilingual-punctuation-truecase-small | 140M | 88 (199 FLORES) | 0.887 | 0.883 | Apache 2.0 |
| multilingual-punctuation-truecase-base | 307M | No disponible en el extracto | 0.897 | No disponible | Apache 2.0 |
| punctuation-restoration-small (misma familia) | No disponible en el extracto | No disponible en el extracto | No disponible | No disponible | Apache 2.0 |

La base obtiene una Casing F1 ligeramente superior en Europarl (0.897 frente a 0.887) a cambio de algo mas del doble de parametros. La variante `punctuation-restoration-small` esta pensada para texto ya capitalizado, por lo que es la opcion a usar cuando solo falta puntuacion. No se dispone en la informacion proporcionada de comparativas frente a modelos de otras familias (por ejemplo, stanfordnlp o modelos basados en XLM-R) para incluir en la tabla.

## Limitaciones y advertencias

- El modelo espera entrada en minusculas: pase siempre el texto a minusculas antes de la inferencia; no aprovecha capitalizacion ya presente y podria degradar el rendimiento si se le pasan textos capitalizados.
- Si el texto ya esta capitalizado y solo faltan signos, la model card recomienda usar `punctuation-restoration-small` en su lugar.
- Para lenguajes con escritura sin mayusculas (chino, japones, arabe), las metricas de casing solo evaluan las palabras en alfabeto latino presentes en el texto.
- La tabla de evaluacion publicada esta truncada en la informacion disponible; no se pueden comparar todas las metricas.
- Como todo modelo discriminativo, puede propagar sesgos presentes en fineweb y fineweb-2.
- Riesgo de alucinacion bajo: no genera texto, solo etiquetas; los errores se traducen en puntuacion o capitalizacion incorrectas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia y procedencia de los datasets de entrenamiento (fineweb/fineweb-2) y del modelo base mmBERT-small.
- La longitud de contexto no esta documentada: el helper incluido procesa textos largos en fragmentos solapados, por lo que no se garantiza una vision global de contextos muy extensos (mas alla de un fragmento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Variante base (307M): https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Variante de puntuacion para texto capitalizado: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Demo en navegador (Space): https://huggingface.co/spaces/Horizon-Labs/multilingual-punctuation-truecase
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de entrenamiento fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
