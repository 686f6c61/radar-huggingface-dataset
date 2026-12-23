# jasonjimnz/BOE-SHEL-minicpm5-03-merged-v1

## Resumen

BOE-SHEL-minicpm5-03-merged-v1 es un modelo de generacion de texto de tipo instructivo, especializado en dominio legal en espanol, desarrollado por el usuario jasonjimnz. Se obtiene mediante fine-tuning con LoRA sobre el modelo base jasonjimnz/MiniCPM5-2B (2.516.756.480 parametros) y posterior fusion de los adaptadores (merge_and_unload con PEFT), publicando pesos completos en formato safetensors.

El modelo forma parte de una cadena iterativa de entrenamiento automatizada denominada BOE-SHEL, en la que cada iteracion entrena sobre el resultado fusionado de la anterior. Esta orientado a conversaciones y tareas de generacion de texto en el ambito legal espanol (BOE, SHEL), con licencia MIT.

Su relevancia es limitada por el momento: se trata de una publicacion reciente con cero descargas, cero likes y sin evaluaciones registradas, por lo que debe considerarse un checkpoint experimental de una cadena de fine-tuning en curso mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (etiqueta `llama` en el Hub), base MiniCPM5-2B |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | espanol (etiqueta `es`); lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos, LoRA fusionada) |
| Tamano del repositorio | 5,0 GB |
| Modelo base | jasonjimnz/MiniCPM5-2B |
| Libreria / pipeline | transformers / text-generation |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de MiniCPM5-2B (etiquetada como `llama` en los metadatos del Hub), con aproximadamente 2,5 mil millones de parametros. Sobre esa base se aplico un fine-tuning con LoRA en GPUs dedicadas (denominadas "Nan dedicated GPUs" en la model card), usando datos en formato JSONL con campo `messages`. Posteriormente se realizo la fusion de los adaptadores con `merge_and_unload` de PEFT en CPU, generando safetensors completos.

La cadena de entrenamiento es acumulativa: cada iteracion parte del modelo fusionado de la anterior, y este checkpoint corresponde a la iteracion 2 de la tematica `03` de la linea `minicpm5` (checkpoint interno `ckpt-minicpm5-03-it1`). El dataset de entrenamiento es privado (sub-dataset generado en RustFS) y no se publica. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se registran evaluaciones.

## Capacidades

- Generacion de texto en espanol orientada a dominio legal (BOE, SHEL).
- Formato conversacional/instructivo, entrenado con registros `messages`.
- Fine-tuning especializado mediante LoRA fusionada sobre MiniCPM5-2B.
- Compatible con `transformers` y con text-generation-inference (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se etiqueta espanol; no hay lista oficial de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Consulta de normativa legal espanola: el modelo puede responder preguntas sobre contenido del BOE y de la legislacion espanola, aprovechando su especializacion tematica en el dominio legal.
- Asistencia en redaccion de documentos juridicos: generacion de borradores de escritos, resumenes de normativa o explicaciones de articulos en lenguaje claro, al estar afinado sobre datos legales en espanol.
- Chatbot de atencion ciudadana: integracion en un asistente conversacional que explique tramites y requisitos legales a usuarios, dado su formato instructivo con registros `messages`.
- Clasificacion y extraccion de informacion de textos legales: procesamiento de fragmentos normativos para extraer entidades, fechas o referencias, siempre que se valide la salida.
- Prototipado de pipelines RAG sobre corpus del BOE: uso como generador final en un sistema de recuperacion aumentada, combinando la recuperacion de documentos con la generacion del modelo.
- Experimentacion en investigacion sobre fine-tuning legal: sirve como ejemplo reproducible de una cadena LoRA fusionada con licencia MIT para estudiar el efecto del entrenamiento iterativo acumulativo.
- Despliegue en entornos con recursos limitados: al tener ~2,5 B de parametros, puede ejecutarse en una GPU de consumo para tareas de generacion de texto en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (~2,5 B de parametros), en fp16 requeriria aproximadamente 5 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 8 bits o 4 bits reduciria el consumo a rangos de 2,5-3,5 GB y 1,5-2 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion; por tamano, cabe en GPUs de consumo como RTX 3060/4060/4090 en cuantizaciones bajas, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 6-8 GB o mas en fp16, y en GPUs de 4 GB o mas con cuantizacion.
- Opciones de despliegue: `transformers` (documentado en la model card) y text-generation-inference (etiqueta `endpoints_compatible`). vLLM, llama.cpp, Ollama o TGI: no documentado explicitamente, aunque la compatibilidad con TGI se sugiere por la etiqueta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-03-merged-v1 | ~2,5 B | no disponible | MIT | Hub, 0 descargas | Fine-tune legal en espanol, sin evals |
| jasonjimnz/MiniCPM5-2B (base) | ~2,5 B | no disponible | no disponible | Hub | Modelo base del fine-tune |
| MiniCPM5-2B original (referencia de familia) | ~2 B | no disponible | no disponible | no disponible en la informacion | Familia base de la que deriva el modelo |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparativa cuantitativa con alternativas. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datos privados no publicados, no es posible auditar la composicion del dataset.
- Riesgo de alucinacion: elevado en dominio legal, ya que el modelo puede generar referencias normativas o articulos inexistentes; cualquier salida debe validarse contra fuentes oficiales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y la lista de idiomas no esta publicada; solo se etiqueta espanol.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificaciones con atribucion; no obstante, el modelo base jasonjimnz/MiniCPM5-2B no tiene licencia documentada en la informacion disponible, lo que conviene verificar antes de uso comercial.
- Caveats para produccion: checkpoint experimental con cero descargas, cero likes y sin evaluaciones; forma parte de una cadena iterativa automatizada; el dataset de entrenamiento es privado y no reproducible; no se documentan cuantizaciones ni requisitos de hardware.
- No se ha verificado el rendimiento real del modelo en tareas legales; se recomienda evaluacion propia antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-03-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
