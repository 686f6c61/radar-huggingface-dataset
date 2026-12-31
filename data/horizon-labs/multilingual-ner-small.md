# Horizon-Labs/multilingual-ner-small

## Resumen

Horizon-Labs/multilingual-ner-small es un modelo de reconocimiento de entidades nombradas (NER) multilingüe de tipo token-classification, desarrollado por Horizon-Labs. Deriva de jhu-clsp/mmBERT-small (familia ModernBERT multilingüe) y cuenta con aproximadamente 141 millones de parámetros (140.645.001 en los metadatos del Hub), lo que lo sitúa en la categoría de modelos pequeños y desplegables en CPU.

El modelo resuelve la extracción de entidades de tipo persona (PER), organización (ORG), ubicación (LOC) y miscelánea (MISC) en 61 idiomas utilizando las mismas etiquetas BIO que bert-base-NER, lo que permite sustituir ese modelo sin cambios de código. Su relevancia actual radica en que ofrece un rendimiento medio de 0,809 de F1 en Universal NER (29 conjuntos de test anotados por humanos) superando a xlm-roberta-large-ner-hrl (560M parámetros, 0,799) con casi cuatro veces menos parámetros, bajo licencia Apache-2.0 y con artefactos ONNX para CPU y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en ModernBERT (mmBERT-small) |
| Parametros totales | 140.645.001 (~141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventanas máximas usadas en entrenamiento) |
| Tipos de cuantizacion | ONNX int8 (archivo de 268 MB); q8 en transformers.js |
| Idiomas soportados | 61: en, af, ar, az, bg, bn, bs, ca, ceb, cs, da, de, el, es, et, eu, fa, fi, fil, fr, gl, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, ko, lt, lv, mk, ml, mr, ms, nb, nl, nn, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (CPU y navegador) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT multilingüe (mmBERT-small) ajustado para token-classification con cuatro tipos de entidad (PER, ORG, LOC, MISC) y esquema BIO idéntico al de bert-base-NER. Trabaja sobre texto crudo y devuelve desplazamientos de caracteres, sin necesidad de segmentación de palabras para chino, japonés o tailandés.

El entrenamiento utilizó texto web de licencia abierta (datasets HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2) con etiquetas generadas por LLMs de pesos abiertos, sin datos de entrenamiento no comerciales. La model card indica que se seleccionaron profesores y ajustes con los splits de desarrollo de Universal NER y se evaluó una sola vez sobre los splits de test. Una versión anterior (octubre de 2026) no alcanzó los umbrales de publicación fijados y no se publicó; la versión actual cumple el umbral de Universal NER (al menos 0,793) sin pérdida en conjuntos antiguos, aunque no alcanza el umbral de F1 0,82 en CoNLL-2003. No se detalla en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Extracción de entidades nombradas de tipo PER, ORG, LOC y MISC en 61 idiomas con etiquetas BIO compatibles con bert-base-NER.
- Salida con offsets de caracteres directamente sobre texto crudo, sin segmentación previa para idiomas sin espacios (chino, japonés, tailandés).
- Procesamiento de documentos largos mediante particionado en ventanas solapadas de hasta 512 tokens.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js (dtype q8).
- Compatible con el pipeline token-classification de transformers con aggregation_strategy="simple".
- No se indica soporte de tool calling, agentes, visión ni modo de razonamiento en la información disponible.

## Casos de uso

- Extracción de entidades en atención al cliente multilingüe: identificar nombres de clientes, empresas y ubicaciones en tickets y correos en 61 idiomas, con despliegue en CPU gracias al ONNX int8 de 268 MB.
- Anonimización y pseudonimización de datos personales: detectar entidades PER para enmascarar información sensible en corpus multilingües antes de almacenarlos o compartirlos.
- Enriquecimiento de bases de conocimiento: extraer organizaciones y localizaciones de noticias y artículos web para indexar y vincular entidades en pipelines de datos.
- Procesamiento de documentos legales o administrativos multilingües: localizar partes, organismos y jurisdicciones en contratos y expedientes en varios idiomas europeos.
- Análisis de reseñas y redes sociales: detectar marcas (ORG) y lugares (LOC) mencionados en comentarios de usuarios para estudios de opinión.
- Búsqueda y recuperación aumentada: etiquetar entidades en documentos antes de la indexación para mejorar filtros y consultas estructuradas.
- Inferencia en el navegador para aplicaciones de privacidad: usar la versión ONNX q8 con transformers.js para resaltar entidades en el cliente sin enviar texto a un servidor.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos) según la model card:

| Modelo | Parametros | Licencia | Universal NER (29 sets, humano) | CoNLL-2003 (ingles) | WikiNEuRal (9 idiomas) | WikiANN (31 idiomas) |
|---|---:|---|---:|---:|---:|---:|
| multilingual-ner-small (este modelo) | 141M | Apache-2.0 | 0,809 | 0,812 | 0,861 | 0,576 |
| multilingual-ner-base | 308M | Apache-2.0 | 0,821 | 0,817 | 0,867 | 0,595 |
| xlm-roberta-large-ner-hrl | 560M | AFL-3.0 | 0,799 | no medido | no medido | no medido |
| xlm-roberta-base-ner-hrl | 278M | AFL-3.0 | 0,783 | 0,861 | 0,819 | 0,520 |
| bert-base-multilingual-cased-ner-hrl | 178M | AFL-3.0 | 0,775 | 0,854 | 0,836 | 0,552 |
| distilbert-base-multilingual-cased-ner-hrl | 135M | AFL-3.0 | 0,732 | no medido | no medido | no medido |
| wikineural-multilingual-ner | 178M | CC-BY-NC-SA-4.0 | 0,717 | 0,713 | 0,962 | 0,586 |
| bert-base-NER | 108M | MIT, solo ingles | 0,309 | 0,908 | 0,511 | 0,278 |

Resultados destacados en Universal NER por test set: albanés sq_albner 0,862; chino zh_gsd 0,769 y zh_pud 0,805; croata hr_set 0,928; checo cs_pud 0,843; danés da_ddt 0,862; inglés en_ewt 0,803 y en_pud 0,839; alemán de_pud 0,843; griego el_gdt 0,715. Las medias sobre dos semillas son 0,808 / 0,813 / 0,861 / 0,578 en Universal NER, CoNLL-2003, WikiNEuRal y WikiANN respectivamente. La diferencia int8 frente al modelo completo es del 0,05% de tokens con distinta etiqueta (99,95% de coincidencia).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los 141M parámetros de pesos; el archivo ONNX int8 ocupa 268 MB y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 lo ejecutan con margen amplio.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna, incluidas tarjetas de gama baja o iGPU con backend ONNX.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime, transformers.js, Hugging Face Inference Endpoints (el tag endpoints_compatible está presente). No se mencionan integraciones específicas con vLLM, llama.cpp o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Universal NER | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| multilingual-ner-small | 141M | 512 tokens | 0,809 | Apache-2.0 | Hugging Face, ONNX |
| multilingual-ner-base | 308M | no disponible | 0,821 | Apache-2.0 | Hugging Face |
| xlm-roberta-base-ner-hrl | 278M | no disponible | 0,783 | AFL-3.0 | Hugging Face |
| bert-base-multilingual-cased-ner-hrl | 178M | no disponible | 0,775 | AFL-3.0 | Hugging Face |
| wikineural-multilingual-ner | 178M | no disponible | 0,717 | CC-BY-NC-SA-4.0 | Hugging Face |

Frente a los modelos *-ner-hrl (AFL-3.0) y wikineural-multilingual-ner (CC-BY-NC-SA-4.0), multilingual-ner-small ofrece licencia Apache-2.0 sin restricción no comercial, artefactos ONNX y mejor F1 medio en Universal NER con menos parámetros que xlm-roberta-base-ner-hrl. Frente a bert-base-NER, es superior en multilingüismo (0,309 frente a 0,809 en Universal NER) pero inferior en su dominio nativo de noticias en inglés (CoNLL-2003: 0,812 frente a 0,908).

## Limitaciones y advertencias

- En texto de noticias en inglés (dominio de entrenamiento de bert-base-NER), bert-base-NER obtiene 0,908 en CoNLL-2003 frente a 0,812 de este modelo; para ese caso concreto bert-base-NER es mejor opción.
- La ventana máxima de entrenamiento es de 512 tokens; los documentos más largos requieren particionado en pasadas solapadas, con posible pérdida de entidades en los bordes.
- El offset de inicio de una entidad puede incluir el espacio previo; la model card recomienda aplicar strip() sobre el fragmento extraído.
- El rendimiento varía considerablemente por idioma y conjunto: 0,928 en croata frente a 0,715 en griego el_gdt, y 0,008 en chino zh_gsd para bert-base-NER muestra la sensibilidad al dominio.
- Las etiquetas se generaron con LLMs de pesos abiertos, por lo que puede heredar sesgos y errores de anotación de esos profesores.
- No se especifican sesgos conocidos concretos ni tasas de alucinación (el modelo no genera texto, solo etiqueta tokens).
- La productividad en producción no está avalada por datos de latencia o throughput en la información disponible.
- Aunque la licencia es Apache-2.0, el uso de datos web de fineweb-2 debe evaluarse según las condiciones de dichos datasets.

## Enlaces

- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-ner-small
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- multilingual-ner-base: https://huggingface.co/Horizon-Labs/multilingual-ner-base
- Demo en navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-ner
- bert-base-NER (esquema de etiquetas de referencia): https://huggingface.co/dslim/bert-base-NER
- xlm-roberta-large-ner-hrl: https://huggingface.co/Davlan/xlm-roberta-large-ner-hrl
- xlm-roberta-base-ner-hrl: https://huggingface.co/Davlan/xlm-roberta-base-ner-hrl
- bert-base-multilingual-cased-ner-hrl: https://huggingface.co/Davlan/bert-base-multilingual-cased-ner-hrl
- distilbert-base-multilingual-cased-ner-hrl: https://huggingface.co/Davlan/distilbert-base-multilingual-cased-ner-hrl
- wikineural-multilingual-ner: https://huggingface.co/Babelscape/wikineural-multilingual-ner
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
