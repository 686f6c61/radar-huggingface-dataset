# jasonjimnz/BOE-SHEL-ministral-07-merged-v1

## Resumen

BOE-SHEL-ministral-07-merged-v1 es un modelo de lenguaje de 8.019.808.256 parámetros derivado de Mistral, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un fine-tune mediante LoRA sobre el modelo base `jasonjimnz/Ministral-8B-Instruct-2410`, con los pesos del adaptador fusionados en el modelo completo mediante `merge_and_unload` de PEFT. La temática declarada es legal y el idioma objetivo es el español, dentro de una línea de iteraciones denominada BOE-SHEL (tema `07`, iteración `2`).

El modelo se distribuye con licencia MIT en formato safetensors, con un tamaño de repositorio de 16,1 GB, y está orientado a generación de texto conversacional e instructiva. No dispone de resultados de evaluación publicados ni de datos sobre el conjunto de entrenamiento, que el autor declara privado. Su relevancia es limitada por el momento: cuenta con cero descargas y cero likes, y no hay evidencia publicada de rendimiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral, según tags del Hub) |
| Parametros totales | 8.019.808.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (la model card declara temática legal y tag `es`, pero no se especifica la cobertura lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jasonjimnz/Ministral-8B-Instruct-2410`, un modelo de la familia Mistral de aproximadamente 8.000 millones de parámetros con arquitectura transformer. Sobre esa base se aplicó un fine-tune con LoRA en GPUs dedicadas (denominadas "Nan dedicated GPUs" en la model card) usando ficheros JSONL con formato `messages`. Posteriormente se fusionaron los pesos del adaptador con el modelo base mediante `merge_and_unload` de PEFT en CPU, generando safetensors completos.

El dataset de entrenamiento es privado y no se publica; se menciona como un sub-dataset generado del tema, almacenado en RustFS, gestionado por el sistema de entrenamiento BOE-SHEL. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La iteración corresponde a la cadena de entrenamiento `ckpt-ministral-07-it1`, donde cada iteración parte del merged de la anterior.

## Capacidades

- Generación de texto conversacional e instructiva, según los tags `instruct` y `conversational`.
- Orientación temática legal (tag `legal`) y en español (tag `es`), aunque sin evidencia publicada de su calidad en ese dominio.
- La model card no documenta soporte explícito de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no detalladas; el tag `es` sugiere foco en español, pero no se especifica la cobertura del resto de idiomas.

## Casos de uso

- Consultas legales en español: el modelo está etiquetado con temática legal y puede emplearse en tareas de asistencia sobre normativa española (por ejemplo, preguntas sobre el BOE), siempre que se valide su precisión frente al modelo base dado que no hay evaluaciones publicadas.
- Generación de borradores de documentos legales: redacción asistida de resúmenes, fichas o explicaciones de artículos, aprovechando el ajuste temático declarado.
- Clasificación y etiquetado de texto legal: asignación de categorías a fragmentos normativos en pipelines de procesamiento documental.
- Atención al ciudadano en español: asistente conversacional para aclarar terminología jurídica, con la advertencia de que no debe sustituir asesoramiento profesional.
- Integración en pipelines de extracción de información: procesamiento de documentos administrativos o legales en español para resumir y estructurar contenido.
- Prototipado de aplicaciones conversacionales en español: al ser un modelo de 8.000 millones de parámetros con licencia MIT, puede desplegarse en entornos de investigación y prueba con infraestructura moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "sin eval registrado todavía", por lo que no hay datos de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en FP16/BF16 para 8.000 millones de parámetros; aproximadamente 8-10 GB en cuantización de 8 bits y 5-6 GB en cuantización de 4 bits (estimación estándar para modelos de 8B, no publicada por el autor).
- GPUs recomendadas: A100, H100 o L40S para inferencia en BF16 y mayor throughput; RTX 4090 (24 GB) permite cargar el modelo en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16) y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: compatible con `transformers`, `text-generation-inference` (según tags `endpoints_compatible` y `text-generation-inference`) y, presumiblemente, vLLM; para cuantización local sería necesario convertir los pesos a GGUF (no se distribuyen versiones GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-07-merged-v1 | 8.019.808.256 | No disponible | Sin evaluaciones | MIT | Hugging Face (0 descargas) |
| Ministral-8B-Instruct-2410 (base) | ~8.000 millones | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| Mistral 7B Instruct | ~7.240 millones | 32.768 tokens (según documentación pública de Mistral) | No comparado en esta ficha | Apache 2.0 (según documentación pública) | Hugging Face |

La comparativa se limita a la base declarada y a modelos de la misma familia; no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No hay evaluaciones publicadas: se desconoce si el fine-tune mejora o degrada el rendimiento respecto al modelo base.
- El dataset de entrenamiento es privado, lo que impide auditar sesgos o calidad de los datos.
- Riesgo de alucinación inherente a los modelos de 8.000 millones de parámetros, especialmente crítico en dominio legal; no debe usarse como fuente de verdad sin verificación.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no documentadas en esta ficha.
- No se especifica la longitud de contexto soportada; el modelo base puede heredar la de Ministral, pero no está confirmado en la información disponible.
- Cobertura lingüística no documentada: el tag `es` sugiere foco en español, pero no se detalla el comportamiento en otros idiomas.
- Modelo con cero descargas y cero likes en el momento de la consulta: falta validación de la comunidad y soporte activo.
- Publicado automáticamente por un pipeline de entrenamiento (`train/chain.py`), sin revisión manual documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-07-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/Ministral-8B-Instruct-2410
