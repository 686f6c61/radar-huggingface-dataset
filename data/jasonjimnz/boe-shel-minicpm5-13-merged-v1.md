# jasonjimnz/BOE-SHEL-minicpm5-13-merged-v1

## Resumen

BOE-SHEL-minicpm5-13-merged-v1 es un modelo de generacion de texto en castellano especializado en el ambito legal, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un fine-tune con LoRA sobre el modelo base jasonjimnz/MiniCPM5-2B, tras el cual los adaptadores se han fusionado con `merge_and_unload` para producir pesos completos en formato safetensors. El modelo pertenece a la linea BOE-SHEL, orientada a tematica legal y publicacion del Boletin Oficial del Estado.

El checkpoint tiene 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y ocupa 5,0 GB en el repositorio del Hub. La model card es muy escasa: no documenta la longitud de contexto, los idiomas soportados, los datos de entrenamiento ni resultados de evaluacion. La licencia es MIT, lo que permite uso comercial sin restricciones relevantes.

Su relevancia actual es limitada pero concreta para el nicho legal en espanol: ofrece una alternativa pequena y desplegable en hardware moderado para tareas de generacion de texto con dominio legislativo, aunque la ausencia total de evaluaciones publicadas obliga a validar su calidad antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama segun los tags del Hub; sin detalle en la model card) |
| Parametros totales | 2.516.756.480 (aprox. 2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos completos en safetensors; no hay GGUF ni AWQ/BnB en el repo) |
| Idiomas soportados | castellano (tag `es`); lista oficial no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos base + LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo deriva de jasonjimnz/MiniCPM5-2B, un modelo de 2,5 B parametros de la familia MiniCPM, y se etiqueta en el Hub como `llama` y `transformers`. La model card no describe la arquitectura interna (numero de capas, dimension de atencion, tipo de atencion ni contexto soportado), por lo que esos datos no estan disponibles.

El entrenamiento consistio en un fine-tune con LoRA sobre el base MiniCPM5-2B, indexado como experimental `ckpt-minicpm5-13-it1` y ejecutado en GPUs dedicadas denominadas "Nan". Los datos de entrenamiento son privados (un sub-dataset generado para el tema, almacenado en RustFS) y no se publica la composicion, el numero de tokens ni si hubo etapas de RLHF o DPO. Tras el entrenamiento se aplico `merge_and_unload` con PEFT en CPU, de modo que el repositorio contiene pesos completos en safetensors listos para carga directa con `transformers`. No se documenta ninguna innovacion tecnica destacable.

## Capacidades

- Generacion de texto conversacional en un formato de chat con campo `messages` (el dataset de entrenamiento usa JSONL de este tipo).
- Especializacion tematica legal en espanol (tags `legal` y `es`), orientada a contenidos del BOE.
- Instrucciones de chat: el pipeline `text-generation` y el tag `instruct` indican uso como modelo instruido.
- Compatible con endpoints y con text-generation-inference segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking ni codigo.
- Capacidades multilingues: solo se etiqueta castellano; no hay idiomas adicionales declarados.

## Casos de uso

- Resumen de documentos legislativos: dado un fragmento de ley o disposicion en espanol, el modelo puede generar un resumen estructurado que facilite la revision por parte de un asesor legal; su licencia MIT permite integrarlo en tooling interno.
- Clasificacion y etiquetado de publicaciones del BOE: con un prompt de chat se pueden generar etiquetas de categoria y descripciones cortas para indexar documentos, aprovechando su especializacion en el dominio legal espanol.
- Atencion al ciudadano con faq legal: generacion de respuestas explicativas sobre tramites y procedimientos a partir de contexto proporcionado en el prompt, con revision humana posterior dado que el modelo no publica datos de calidad.
- Redaccion asistida de borradores administrativos: generar borradores de oficios, instancias o escritos sencillos con terminologia juridica espanola, revisados por un profesional antes de su emision.
- Preprocesinteligente en pipelines documentales: tareas de extraccion de entidades y normalizacion de referencias legales en texto espanol, integrable mediante la libreria transformers o TGI en un servicio propio.
- Prototipado de asistentes de estudio para derecho: un despliegue local con pocos GB de VRAM permite construir un chat de estudio sobre legislacion espanola para pruebas internas.
- Generacion de datos sinteticos en el dominio legal: ampliacion de un corpus en espanol con ejemplos conversacionales etiquetados, util para entrenar modelos mayores en el mismo nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "(sin eval registrado todavia)" y no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones especificas de dominio legal.

## Requisitos de hardware

- VRAM estimada para inferencia en pesos completos (fp16 o bf16): aproximadamente 5-6 GB, dado que el modelo tiene 2,5 B de parametros y el repo pesa 5,0 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 1,5-2,5 GB, siempre que se cuantice el modelo con herramientas externas (no hay GGUF publicado).
- GPUs recomendadas: cualquier GPU con 8 GB o mas de VRAM en fp16, como RTX 3060 Ti, RTX 4070, RTX 4080 o RTX 4090; A100 o H100 resultan sobredimensionadas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en fp16 y en tarjetas de 4 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag en el Hub), vLLM y cualquier servidor compatible con pesos safetensors; llama.cpp u Ollama requieren convertir primero a GGUF.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Criterio | BOE-SHEL-minicpm5-13-merged-v1 | MiniCPM 2B (familia base) | Modelos legales en espanol de 7 B (p. ej. familia legal-LLM) |
|---|---|---|---|
| Parametros | 2,5 B | aprox. 2,5 B | aprox. 7 B |
| Contexto | no disponible | no disponible en la informacion | no disponible en la informacion |
| Especializacion | legal espanol (BOE) | uso general | legal en espanol |
| Licencia | MIT | no disponible en la informacion | no disponible en la informacion |
| Disponibilidad | Hugging Face, safetensors | Hugging Face | Hugging Face |

La comparativa con modelos concretos de la misma categoria no esta disponible en la informacion proporcionada; no se dispone de resultados de evaluacion para posicionar este checkpoint frente a alternativas.

## Limitaciones y advertencias

- No hay evaluaciones publicadas: la calidad, el riesgo de alucinacion y el grado real de especializacion legal no estan verificados.
- El dataset de entrenamiento es privado, por lo que no se puede auditar su procedencia ni su composicion; potenciales sesgos y contaminacion son desconocidos.
- No se documenta la longitud de contexto, lo que impide garantizar el manejo de documentos legales largos.
- Solo se etiqueta como idioma el castellano; el comportamiento en otras lenguas o en espanol con variantes regionales es desconocido.
- Riesgo de alucinacion en citas y referencias legales: cualquier salida sobre normativa debe ser revisada por un profesional, dado que el modelo puede inventar articulos o disposiciones.
- La licencia MIT permite uso comercial sin restricciones, pero al derivar del base MiniCPM5-2B conviene verificar las condiciones de la licencia del modelo base antes de distribuir.
- Modelo publicado automaticamente por un loop de entrenamiento, con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad.
- No se ofrecen pesos cuantizados ni versiones GGUF, lo que anade trabajo de conversion para despliegues locales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-13-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- Autor: https://huggingface.co/jasonjimnz
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
