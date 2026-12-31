# Horizon-Labs/multilingual-ner-base

## Resumen

Horizon-Labs/multilingual-ner-base es un modelo encoder de tipo ModernBERT (familia mmBERT) desnormalizado y ajustado para reconocimiento de entidades nombradas (NER) multilingüe. Detecta entidades de tipo persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC) en 61 idiomas, con las mismas etiquetas que bert-base-NER (`B-PER`, `I-PER`, etc.), por lo que puede sustituir a ese modelo sin cambios en el codigo.

El modelo parte del checkpoint base jhu-clsp/mmBERT-base (308M parametros) y se entrena sobre texto web de licencia abierta (FineWeb y FineWeb-2) con etiquetas generadas por LLMs de pesos abiertos. Su principal argumento es el rendimiento fuera de dominio: obtiene un F1 medio de 0,821 en Universal NER, 29 conjuntos de test con anotacion humana, frente a 0,799 de xlm-roberta-large-ner-hrl (560M). Ademas, trabaja sobre texto crudo con offsets de caracteres, sin necesidad de segmentacion de palabras en chino, japones o tailandes.

Se distribuye con licencia Apache-2.0, pesos en safetensors y versiones ONNX (incluida una cuantizada int8 de 641 MB para CPU y navegador), lo que lo hace utilizable con transformers, transformers.js y despliegue local ligero. Su publicacion se produce el 2026-12-31 y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base jhu-clsp/mmBERT-base, familia mmBERT) |
| Parametros totales | 307.537.161 (308M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (ventana maxima usada en entrenamiento) |
| Tipos de cuantizacion | int8 en ONNX (641 MB); cuantizacion q8 en transformers.js |
| Idiomas soportados | 61: en, af, ar, az, bg, bn, bs, ca, ceb, cs, da, de, el, es, et, eu, fa, fi, fil, fr, gl, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, ko, lt, lv, mk, ml, mr, ms, nb, nl, nn, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Se trata de un modelo encoder bidireccional construido sobre mmBERT-base (jhu-clsp/mmBERT-base), un transformer de la familia ModernBERT adaptado a cobertura multilingue. El checkpoint se presenta como version cuantizada del modelo base y se ajusta para token-classification con cuatro tipos de entidad: PER, ORG, LOC y MISC. Al operar sobre subpalabras y devolver offsets de caracteres, evita la dependencia de segmentadores externos para idiomas sin espacios (chino, japones, tailandes).

Los datos de entrenamiento combinan HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2, ambos de licencia abierta, con anotaciones generadas por LLMs de pesos abiertos; el autor indica explicitamente que no se usaron datos de entrenamiento no comerciales. Segun la model card, la seleccion de profesores y ajustes se hizo sobre los splits de desarrollo de Universal NER y los splits de test se ejecutaron una sola vez. Una version anterior de octubre de 2026 no supero los umbrales de publicacion fijados (Universal NER >= 0,809) y no se publico; esta version, entrenada con mejores profesores, los supera, aunque sigue por debajo del umbral de 0,84 en CoNLL-2003.

## Capacidades

- Reconocimiento de entidades nombradas multilingüe (PER, ORG, LOC, MISC) en 61 idiomas con un unico modelo.
- Token classification sobre texto crudo con devolucion de offsets de caracteres (start/end), sin segmentacion previa.
- Compatible con el esquema de etiquetas de bert-base-NER (`B-PER`, `I-PER`, ...), lo que permite sustitucion directa en codigo existente.
- Ejecucion en transformadores de Python mediante pipeline("token-classification") con aggregation_strategy="simple".
- Ejecucion en navegador y cliente JavaScript con transformers.js (dtype "q8").
- Inferencia en CPU mediante archivos ONNX de precision completa (aproximadamente 3.1 GB de repo) o int8 (641 MB).
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible).
- Manejo de documentos largos mediante particion en ventanas solapadas de hasta 512 tokens.
- Multilingue en scripts latinos, cirilicos, arabes, hebreo, devanagari, ideogramas CJK y otros (incluidos yoruba, cebuano, filipino, suajili).
- No dispone de generacion de texto, razonamiento generativo, tool calling ni capacidades de vision o audio; es un modelo puramente discriminativo de etiquetado secuencial.

## Casos de uso

- Extraccion de entidades en buscadores y pipelines de indexacion: el modelo procesa documentos en ventanas de 512 tokens y devuelve offsets de caracteres, lo que permite construir indices invertidos de personas, organizaciones y lugares sin tokenizacion adicional en idiomas sin separacion de palabras.
- Analisis de noticias y monitorizacion de medios en varios idiomas: con 0,821 de F1 medio en Universal NER y buenos resultados en albanes, croata, checo y chino, es adecuado para correlacionar menciones de entidades entre fuentes en distintos idiomas.
- Enriquecimiento de bases de conocimiento y grafos: las etiquetas PER/ORG/LOC/MISC alimentan directamente procesos de normalizacion y agrupacion de entidades, por ejemplo en CRM o sistemas de analisis financiero.
- Cumplimiento normativo y minimizacion de datos: al identificar nombres de personas y organizaciones en texto crudo, sirve para anonimizar o etiquetar datos personales en flujos de ingestion de documentacion legal o historiales.
- Punto de entrada en pipelines de procesamiento de documentos (OCR -> NER): la salida ONNX int8 (641 MB) y la inferencia sin dependencias exoticas facilitan despliegue en CPU en entornos con poca GPU, manteniendo el mismo etiquetado que el modelo completo en el 99,94 % de los tokens.
- Aplicaciones en cliente y navegador con transformers.js (dtype q8): procesamiento local de texto del usuario sin salida a servidor, util para extensiones o herramientas web con datos sensibles.
- Migracion desde modelos Davlan o bert-base-NER: al compartir el esquema de etiquetas, se puede sustituir el pipeline actual sin cambiar el codigo de post-procesado y ganar cobertura de idiomas y rendimiento fuera de dominio.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos), segun la model card:

| Modelo | Parametros | Licencia | Universal NER (29 sets) | CoNLL-2003 (en) | WikiNEuRal (9 idiomas) | WikiANN (31 idiomas) |
|---|---:|---|---:|---:|---:|---:|
| multilingual-ner-base (este modelo) | 308M | Apache-2.0 | 0,821 | 0,817 | 0,867 | 0,595 |
| multilingual-ner-small | 141M | Apache-2.0 | 0,809 | 0,812 | 0,861 | 0,576 |
| xlm-roberta-large-ner-hrl | 560M | AFL-3.0 | 0,799 | – | – | – |
| xlm-roberta-base-ner-hrl | 278M | AFL-3.0 | 0,783 | 0,861 | 0,819 | 0,520 |
| bert-base-multilingual-cased-ner-hrl | 178M | AFL-3.0 | 0,775 | 0,854 | 0,836 | 0,552 |
| distilbert-base-multilingual-cased-ner-hrl | 135M | AFL-3.0 | 0,732 | – | – | – |
| wikineural-multilingual-ner | 178M | CC-BY-NC-SA-4.0 | 0,717 | 0,713 | 0,962 | 0,586 |
| bert-base-NER | 108M | MIT (solo ingles) | 0,309 | 0,908 | 0,511 | 0,278 |

Notas del autor: WikiNEuRal de wikineural es dominio de entrenamiento (no comparable); los splits de test de Universal NER se usaron una sola vez. Medias sobre dos semillas: 0,823 / 0,815 / 0,867 / 0,597. En la comparativa por conjunto de Universal NER, el modelo supera a xlm-roberta-large-ner-hrl en la mayoria de las lenguas mostradas (por ejemplo, chino zh_gsd 0,778 frente a 0,712; croata hr_set 0,924 frente a 0,923), pero en ingles en_ewt se queda ligeramente por debajo (0,823 frente a 0,788 de xlm-r-large y 0,709 de bert-base-NER).

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,2 GB de pesos (308M parametros) mas activaciones; en fp16/bf16, unos 0,6 GB de pesos.
- Version ONNX int8: 641 MB de archivo, ejecutable en CPU con memoria inferior a 1 GB para el modelo.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas permite inferencia; A100, H100, L4, T4 y RTX 4090/3090 son adecuadas para lotes y documentos largos. En GPU integrada o CPU moderna el int8 es la opcion practica.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 3060, RTX 4060, RTX 4090 y similares; incluso en portatiles con 4 GB.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime, transformers.js (navegador, dtype q8), servidores de inferencia compatibles con modelos encoder (vLLM no aplica a este tipo de modelo; TGI y Ollama no estan documentados en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, el modelo maneja ventanas de 512 tokens; documentos mas largos requieren particion con solapamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Universal NER | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Horizon-Labs/multilingual-ner-base | 308M | 512 tokens | 0,821 | Apache-2.0 | HF (safetensors, ONNX), transformers.js |
| xlm-roberta-large-ner-hrl | 560M | no disponible | 0,799 | AFL-3.0 | HF |
| bert-base-multilingual-cased-ner-hrl | 178M | no disponible | 0,775 | AFL-3.0 | HF |
| wikineural-multilingual-ner | 178M | no disponible | 0,717 | CC-BY-NC-SA-4.0 | HF |
| bert-base-NER | 108M | no disponible | 0,309 | MIT (solo ingles) | HF |

Ventajas de este modelo: mejor F1 en Universal NER que alternativas mas grandes (xlm-roberta-large-ner-hrl, 560M), licencia Apache-2.0 sin restricciones no comerciales frente a AFL-3.0 y CC-BY-NC-SA-4.0, y compuertas ONNX y transformers.js para movil/navegador. Desventajas: peor rendimiento en CoNLL-2003 que bert-base-NER (0,817 frente a 0,908) y xlm-roberta-base-ner-hrl (0,861), y menor calidad en WikiANN (0,595) que las alternativas Davlan (0,520-0,552) pero inferior a wikineural (0,586) que ademas esta entrenado en dominio.

## Limitaciones y advertencias

- En noticias en ingles (dominio de entrenamiento de bert-base-NER), bert-base-NER obtiene 0,908 en CoNLL-2003 frente a 0,817 de este modelo: los casos de uso en ingles estricto pueden degradarse.
- WikiANN, con etiquetas automaticas de Wikipedia, muestra un F1 sensiblemente menor (0,595) que en Universal NER; la calidad cae ante dominios y estilos distintos del texto web.
- La ventana de contexto es de 512 tokens; los documentos largos exigen particion en ventanas solapadas, lo que puede partir entidades en los bordes si el solapamiento no se ajusta.
- Riesgo de alucinacion a nivel de etiqueta: como modelo discriminativo de entidades, puede asignar tipos erroneos en nombres ambiguos (personas con nombres de lugares, organizaciones con acronimos); el autor no publica analisis de errores detallado.
- Sesgos: al entrenarse sobre texto web y etiquetas generadas por LLMs de pesos abiertos, hereda sesgos de cobertura y de los profesores, incluyendo potencialmente distintos rendimientos entre idiomas (por ejemplo, albanes 0,884 y griego 0,721 en Universal NER).
- La model card indica que la cobertura es de 61 idiomas; el resto de lenguas no esta soportado y no se garantiza un comportamiento correcto.
- Restricciones de licencia: ninguna para uso comercial (Apache-2.0), pero debe conservarse la atribucion y cumplir el aviso de licencia asociado al modelo base jhu-clsp/mmBERT-base.
- El modelo no fue evaluado en tareas de generacion, clasificacion o razonamiento: no debe usarse fuera del etiquetado de entidades.
- Metadatos: el repositorio se creo el 2026-12-31 y practicamente no tiene actividad (0 descargas, 0 likes); conviene verificar el estado del arte antes de llevarlo a produccion y validar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-ner-base
- Version small: https://huggingface.co/Horizon-Labs/multilingual-ner-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo en navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-ner
- Modelo de referencia de esquema de etiquetas: https://huggingface.co/dslim/bert-base-NER
- xlm-roberta-large-ner-hrl: https://huggingface.co/Davlan/xlm-roberta-large-ner-hrl
- xlm-roberta-base-ner-hrl: https://huggingface.co/Davlan/xlm-roberta-base-ner-hrl
- bert-base-multilingual-cased-ner-hrl: https://huggingface.co/Davlan/bert-base-multilingual-cased-ner-hrl
- distilbert-base-multilingual-cased-ner-hrl: https://huggingface.co/Davlan/distilbert-base-multilingual-cased-ner-hrl
- wikineural-multilingual-ner: https://huggingface.co/Babelscape/wikineural-multilingual-ner
- Datasets: HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2 (disponibles en el Hub)
- Informe de evaluacion (referencia en model card): code/ner/eval_ner.py
