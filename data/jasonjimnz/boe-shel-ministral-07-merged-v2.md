# jasonjimnz/BOE-SHEL-ministral-07-merged-v2

## Resumen

BOE-SHEL-ministral-07-merged-v2 es un modelo de generacion de texto en castellano especializado en el ambito legal, desarrollado por el usuario jasonjimnz dentro de la linea de entrenamiento automatizado BOE-SHEL. Se trata de la tercera iteracion de una cadena de fine-tuning acumulativo sobre un modelo de la familia Ministral (Mistral), con 8.019.808.256 parametros y pesos completos resultantes de fusionar un LoRA sobre la iteracion anterior.

El modelo esta orientado a tareas de conversacion instructiva en dominio legal espanol (referencia al BOE, el Boletin Oficial del Estado), y se distribuye bajo licencia MIT en formato safetensors compatible con transformers y text-generation-inference. Su relevancia radica en ser un ejemplo de pipeline de fine-tuning LoRA encadenado y publicado de forma automatica, aunque carece todavia de evaluaciones publicadas.

El repositorio ocupa 16,1 GB, lo que corresponde a pesos en precision alta (probablemente bfloat16 o float16) para un modelo de ~8B parametros. No se dispone de informacion sobre longitud de contexto, idiomas oficialmente declarados ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral/Ministral) |
| Parametros totales | 8.019.808.256 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (tag `es` sugiere castellano; no se declara lista oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | jasonjimnz/BOE-SHEL-ministral-07-merged-v1 |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 16,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Mistral/Ministral, con 8.019.808.256 parametros totales. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos concretos (GQA, sliding window attention, etc.), por lo que estos datos deben considerarse no disponibles.

El entrenamiento se realizo mediante fine-tuning LoRA sobre el checkpoint fusionado de la iteracion anterior (`BOE-SHEL-ministral-07-merged-v1`), en un esquema de cadena acumulativa donde cada iteracion parte del merge de la previa. El checkpoint LoRA se denomina `ckpt-ministral-07-it2` y se entreno en GPUs dedicadas "Nan" con datos en formato JSONL de mensajes (`messages`). Posteriormente se aplico `merge_and_unload` de PEFT en CPU para producir los safetensors completos. El dataset de entrenamiento es privado (sub-dataset generado del tema, almacenado en RustFS) y no se publica. No se reporta numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato instructivo (chat multi-turno).
- Especializacion tematica en dominio legal espanol (referencia BOE), segun los tags `legal` y `boe-shel`.
- Soporte de conversaciones en castellano (tag `es`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documentan capacidades multilingues mas alla del tag `es`.

## Casos de uso

- Consulta y resumen de normativa espanola: el modelo puede recibir fragmentos de textos legales o del BOE y generar resumenes o explicaciones en castellano, aprovechando su fine-tuning en dominio legal.
- Asistencia en redaccion juridica: generacion de borradores de escritos, clausulas o notas interpretativas a partir de instrucciones en lenguaje natural, con un tono formal adecuado al dominio.
- Chatbot de orientacion legal informativa: conversaciones multi-turno con usuarios que plantean dudas sobre normativa, siempre con la advertencia de que no sustituye asesoramiento profesional.
- Clasificacion y extraccion de informacion en documentos legales: dado un texto normativo, pedirle que identifique articulos, plazos o sujetos afectados mediante prompts estructurados.
- Generacion de preguntas y respuestas sobre legislacion para sistemas de formacion: creacion de pares pregunta-respuesta o material didactico a partir de textos legales.
- Prototipado de pipelines RAG legales: integracion como generador final en un sistema de recuperacion aumentada sobre corpus del BOE, usando la ventana de contexto del modelo (longitud no documentada) para inyectar fragmentos recuperados.
- Experimentacion en investigacion sobre fine-tuning encadenado: el modelo sirve como caso de estudio reproducible de merges LoRA acumulativos publicados automaticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache y activaciones (tipicamente 18-24 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion 4-bit (si se generara GGUF/AWQ, no publicadas): aproximadamente 5-6 GB para pesos.
- GPU recomendadas para precision completa: A100 40GB, H100, L40S o similares con al menos 24 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) requeriria cuantizacion.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM o llama.cpp si se generan cuantizaciones (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BOE-SHEL-ministral-07-merged-v2 | ~8B | no disponible | MIT | Fine-tune legal espanol, sin evals publicados |
| Mistral 7B Instruct | ~7,3B | 32K (segun version) | Apache 2.0 | Modelo generalista de referencia de la misma familia |
| Ministral 8B | ~8B | no disponible | Licencia Mistral (uso comercial con condiciones) | Version oficial de Ministral |
| Modelos legales espanoles open source (p. ej. variantes LEGAL-ES) | variable | variable | variable | Alternativas de dominio legal en castellano; datos no verificados en esta ficha |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay evidencia cuantitativa de calidad, lo que impide validar su rendimiento frente a alternativas.
- Dataset de entrenamiento privado y no documentado: no se conoce composicion, volumen ni posibles sesgos introducidos.
- Riesgo de alucinacion en dominio legal: al ser un modelo de ~8B sin evals, puede generar referencias normativas, articulos o plazos inexactos; no debe usarse como fuente de verdad legal.
- Longitud de contexto no documentada: limita el diseno de aplicaciones RAG o de analisis de documentos extensos.
- Idiomas soportados no declarados oficialmente: aunque el tag `es` sugiere castellano, no hay garantia de cobertura multilingue.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base original de Mistral puede tener condiciones propias que conviene revisar antes de produccion.
- Modelo publicado automaticamente por un loop de entrenamiento: conviene auditar el linaje y los checkpoints antes de usarlo en entornos criticos.
- Descargas y likes a cero en el momento de la consulta: no hay validacion comunitaria ni uso reportado.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-07-merged-v2
- Modelo base: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-07-merged-v1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
