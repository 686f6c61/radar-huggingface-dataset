# jasonjimnz/BOE-SHEL-minicpm5-09-merged-v1

## Resumen

BOE-SHEL-minicpm5-09-merged-v1 es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el modelo base jasonjimnz/MiniCPM5-2B, orientado a generación de texto en el dominio legal y en español. Lo publica el usuario jasonjimnz como parte de la cadena de entrenamiento automatizada BOE-SHEL, que encadena iteraciones (cada una parte del merge de la anterior) mediante un script de entrenamiento propio (`train/chain.py`).

El modelo se distribuye con los pesos completos ya fusionados (base + LoRA) en formato safetensors, con 2.516.756.480 parámetros (~2,5 B) y un repositorio de 5,0 GB. Su relevancia es acotada: se trata de un checkpoint experimental de una cadena de fine-tuning en curso, sin evaluaciones publicadas y con 0 descargas en el momento de redactar esta ficha.

La información disponible es escasa: la model card no detalla longitud de contexto, idiomas soportados ni tipos de cuantización, y no registra ningún resultado de evaluación. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase Llama/MiniCPM); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en safetensors, cuantizables a otros formatos por el usuario |
| Idiomas soportados | no disponibles (el tag `es` y el dominio legal sugieren foco en español) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); repo de 5,0 GB |
| Pipeline | text-generation |
| Modelo base | jasonjimnz/MiniCPM5-2B (fine-tune con LoRA fusionado, `merge_and_unload`) |
| Biblioteca | transformers |
| Compatibilidad | text-generation-inference, endpoints compatible |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only (tags `llama`, `transformers`), base MiniCPM5-2B de ~2,5 B de parámetros, ajustado mediante LoRA y posteriormente fusionado con `merge_and_unload` de PEFT en CPU. El entrenamiento se realizó en "Nan dedicated GPUs" con un JSONL en formato `messages`, dentro de un checkpoint identificado como `ckpt-minicpm5-09-it1`. La cadena de entrenamiento acumula pesos: cada iteración parte del merged de la anterior.

El dataset es privado (sub-dataset generado del tema, almacenado en RustFS, no publicado); el autor remite al ledger `BOE-SHEL` del loop. No se especifica volumen de tokens, composición del corpus ni si hubo RLHF o DPO. No hay innovaciones técnicas documentadas más allá del procedimiento de merge fuera de la GPU para no consumir VRAM en la inferencia con vLLM.

## Capacidades

- Generación de texto conversacional en formato instruct (`messages`), según el pipeline declarado.
- Especialización declarada en dominio legal y español (tags `legal`, `es`), aunque la profundidad real de dicha especialización no está evaluada.
- Soporte de instrucciones multi-turno según el formato de entrenamiento JSONL; el comportamiento real no está verificado.
- Tool calling / function calling: no documentado; no disponible.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas (solo se infiere foco en español).
- Capacidades especiales (visión, audio, thinking mode): no documentadas; las etiquetas think no se mencionan en la model card.
- No hay evals registrados que respalden ninguna capacidad específica.

## Casos de uso

- Asistencia en consultas normativas en español: el modelo se puede usar para resumir o explicar fragmentos legales del tipo BOE, dado el dominio declarado, aunque sin evaluación que lo respalde en producción.
- Prototipado experimental de chatbots legales conversacionales: sirve como punto de partida de bajo coste con ~2,5 B de parámetros, desplegable con transformers o TGI.
- Generación de borradores de cláusulas o textos administrativos: utilizable para primeras versiones de texto que un revisor humano debe validar.
- Investigación sobre cadenas de fine-tuning iterativo: el checkpoint documenta el método de merge y la cadena BOE-SHEL, por lo que es útil como referencia metodológica en los repos del autor.
- Evaluación de técnicas de fusión LoRA en CPU: permite estudiar el impacto del merge sin infraestructura de GPU grande.
- Integración en pipelines de búsqueda-aumentada (RAG) sobre normativa: el modelo puede recibir contexto recuperado y responder en español; la ventana de contexto exacta no está publicada y debe verificarse.
- Despliegue en entornos con recursos limitados: por sus ~2,5 B de parámetros es candidato a correr en GPUs de consumo, sujeto a cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "sin eval registrado todavía". No se comparan datos numéricos con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por tamaño (~2,5 B de parámetros), en fp16 rondaría los 5-6 GB de pesos, y en cuantización de 4 bits alrededor de 1,5-2,5 GB, siempre que el usuario aplique la cuantización (no viene pre-cuantizado).
- GPU recomendadas: no especificadas; por escala del modelo son adecuadas GPUs de consumo como RTX 3090/4090 o superiores (A100/H100 sobradas), así como GPU integradas con suficiente memoria, aunque esto no está confirmado por el autor.
- Cabe en consumer GPU: probablemente sí en GPUs con >=8 GB en fp16 y >=4 GB en cuantización 4-bit; no verificado por el autor.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (compatible), endpoints compatibles; vLLM es mencionado en la card como parte del flujo del autor. llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmark propios que permitan una comparativa rigurosa. Alternativas de la misma categoría (modelos instruct en español de ~2-3 B de parámetros):

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-09-merged-v1 | 2,5 B | no disponible | sin evals | MIT | HF (0 descargas) |
| Base MiniCPM5-2B (jasonjimnz) | 2,5 B | no disponible | no disponible | no disponible | HF |
| Otras alternativas legales/es | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables verificados en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay evidencia de calidad, sesgos ni seguridad; el uso en producción no está justificado.
- Dataset de entrenamiento privado: no se puede auditar la composición, lo que dificulta detectar sesgos o problemas de licencia en los datos.
- Dominio legal: existe riesgo elevado de alucinación en citas normativas o legales; cualquier output debe validarse contra fuentes oficiales.
- Modelo experimental de una cadena iterativa: el autor no documenta estabilidad, versión recomendada ni comparativa con iteraciones anteriores.
- Licencia MIT: permite uso comercial, pero el modelo base (jasonjimnz/MiniCPM5-2B) puede tener condiciones propias no detalladas aquí; conviene verificar la licencia de la cadena completa antes de producción.
- Sin información sobre contexto máximo ni idiomas: el rendimiento fuera del español no está garantizado.
- Card muy escasa: falta documentación de prompts recomendados, parámetros de generación (temperature, top_p) y datos de conversión a GGUF.
- 0 descargas y 0 likes en el momento de la nota: señales de que el checkpoint es reciente y no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-09-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- Script de entrenamiento mencionado en la card: `train/chain.py` (no se incluye URL en la información disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la búsqueda.
