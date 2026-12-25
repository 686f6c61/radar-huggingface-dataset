# jasonjimnz/BOE-SHEL-minicpm5-11-merged-v1

## Resumen

BOE-SHEL-minicpm5-11-merged-v1 es un modelo de generacion de texto en castellano especializado en ambito legal, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un fine-tune mediante LoRA fusionado sobre el modelo base jasonjimnz/MiniCPM5-2B, con un total de 2.516.756.480 parametros y pesos completos en formato safetensors. Su nombre hace referencia a la linea de entrenamiento BOE-SHEL (probablemente Boletin Oficial del Estado y Sistema de Help/Expertos Legales, aunque la model card no lo explicita) y forma parte de una cadena iterativa de versiones donde cada iteracion parte del merge de la anterior.

El modelo resuelve la necesidad de disponer de un asistente conversacional en castellano orientado a consultas legales y normativa espanola, con un tamano de 2,5 mil millones de parametros que permite su despliegue en infraestructura modesta (incluso GPUs de consumo). Es relevante ahora porque se publica bajo licencia MIT, lo que facilita su integracion comercial, y porque emplea una arquitectura tipo Llama con soporte nativo en la libreria transformers y en text-generation-inference.

La informacion publicada es escasa: no hay datos sobre arquitectura interna, contexto, idiomas soportados, benchmarks ni dataset de entrenamiento, que se describe como privado. Esta ficha recoge todo lo disponible y marca explicitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tags del repositorio; detalles internos no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar; el modelo es compatible con cuantizacion estandar tipo GGUF/AWQ mediante herramientas externas, pero no se documentan variantes oficiales) |
| Idiomas soportados | No disponible (tag "es" indica castellano como idioma objetivo del fine-tune) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo deriva del base jasonjimnz/MiniCPM5-2B, un transformer de ~2,5 mil millones de parametros etiquetado como "llama" en el repositorio. El proceso de ajuste consistio en un fine-tune LoRA sobre el base, entrenado en "Nan dedicated GPUs" con datos en formato JSONL de mensajes (chat). Posteriormente se aplico `merge_and_unload` de PEFT en CPU para fusionar los adaptadores LoRA con los pesos base y generar safetensors completos, evitando consumir VRAM de la GPU durante el merge.

El dataset de entrenamiento es privado (sub-dataset generado del tema "11" de la linea BOE-SHEL, almacenado en RustFS) y no se publica. La model card no indica numero de tokens, composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.). La iteracion forma parte de una cadena donde cada modelo entrenado se usa como base del siguiente (checkpoint `ckpt-minicpm5-11-it1`).

## Capacidades

- Generacion de texto conversacional en castellano, orientada a tematica legal.
- Instrucciones conversacionales (tag `instruct`, `conversational`).
- Ajuste especifico de dominio legal (tag `legal`, `boe-shel`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo se indica castellano vía tag `es`).
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el pipeline es text-generation puro.

## Casos de uso

- Atencion al ciudadano sobre normativa espanola: el modelo puede gestionar consultas en castellano relacionadas con el BOE y legislacion, sirviendo como primer nivel de respuesta en un chatbot legal.
- Asistente de despacho de abogados: apoyo en la redaccion de borradores y resumenes de documentacion legal en castellano, siempre con revision humana posterior dada la ausencia de benchmarks.
- Clasificacion y extraccion de informacion de textos legales: procesar comunicados, articulados o notas en castellano y devolver estructuras simplificadas.
- Chatbot embebido en portales institucionales: su tamano de 2,5B permite ejecutarlo en GPUs de consumo (p. ej. RTX 4090) o en CPU con cuantizacion, ofreciendo baja latencia y coste reducido para atender volumen moderado de consultas.
- Generacion de FAQ y material divulgativo: convertir textos regulatorios en explicaciones en lenguaje llano en castellano, integrado en pipelines editoriales.
- Prototipado rapido en investigacion juridica: usar el modelo como baseline para experimentos de NLP legal en castellano, gracias a la licencia MIT y a los pesos abiertos.
- Integracion en pipelines de text-generation-inference y endpoints compatibles: la model card indica compatibilidad con TGI, facilitando el despliegue en produccion con API HTTP estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "_(sin eval registrado todavía)_".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~5-6 GB (2,5B parametros x 2 bytes + overhead de KV cache y activaciones).
- VRAM estimada en cuantizacion 8 bits: ~3 GB; en 4 bits (GGUF Q4): ~1,5-2 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues multi-usuario en fp16; RTX 4090 o RTX 3090 para uso individual en fp16 con holgura; GPUs de 8 GB (RTX 3060 Ti, RTX 4070) suficientes en cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, tanto en fp16 (en GPUs de 8+ GB) como en cuantizacion 4 bits (en GPUs de 4-6 GB).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama y cualquier runtime compatible con safetensors o GGUF tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-11-merged-v1 | ~2,5B | No disponible | MIT | Pesos abiertos, sin benchmarks | Fine-tune legal en castellano |
| Base: jasonjimnz/MiniCPM5-2B | ~2,5B | No disponible | No disponible | Modelo base | Usado como punto de partida |
| Alternativas legales en castellano | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas |

No se dispone de comparativas publicadas frente a otros modelos de la misma categoria en la informacion disponible. El unico modelo directamente comparable del que se tiene referencia es el base jasonjimnz/MiniCPM5-2B, del que este fine-tune deriva.

## Limitaciones y advertencias

- No existen benchmarks ni evaluaciones publicadas; se desconoce su calidad frente al base o frente a otros modelos legales.
- El dataset de entrenamiento es privado, lo que impide auditar posibles sesgos, dominios de cobertura o riesgos de memorizacion.
- Riesgo de alucinacion: como todo modelo de ~2,5B fine-tuneado en dominio legal, puede inventar articulos, sentencias o cifras; en produccion conviene acompanar con RAG sobre fuentes oficiales (BOE) y revision humana.
- La model card no especifica longitud de contexto; no debe asumirse una ventana mayor que la del base sin verificacion.
- Idiomas soportados no confirmados: la tag `es` sugiere foco en castellano, pero no hay garantia de calidad en otros idiomas.
- Licencia MIT permite uso comercial, pero al ser un fine-tune sobre un base de origen incierto en cuanto a datos, conviene revisar la documentacion del modelo base si el uso es comercial.
- La cadena de merges iterativos ("cada iteracion entrena sobre el merged de la anterior") puede acumular deriva respecto al base y degradar capacidades generales.
- La model card no documenta instrucciones de prompt, plantilla de chat ni system prompt recomendado; el comportamiento conversacional puede variar.
- Tags que mencionan `text-generation-inference` y `endpoints_compatible` indican compatibilidad con TGI, pero no garantizan estabilidad sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-11-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- Text Generation Inference: https://huggingface.co/docs/text-generation-inference
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggerganov/llama.cpp
- PEFT (merge_and_unload): https://github.com/huggingface/peft
