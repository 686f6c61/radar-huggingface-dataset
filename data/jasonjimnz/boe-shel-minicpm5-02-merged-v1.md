# jasonjimnz/BOE-SHEL-minicpm5-02-merged-v1

## Resumen

BOE-SHEL-minicpm5-02-merged-v1 es un modelo de generacion de texto de 2.516.756.480 parametros (~2,5 B) obtenido mediante fine-tune con LoRA sobre el modelo base jasonjimnz/MiniCPM5-2B y posterior fusion de los adaptadores (merge_and_unload con PEFT) en pesos safetensors completos. Lo publica el usuario jasonjimnz dentro de una cadena de iteraciones automatizada denominada BOE-SHEL, orientada a la tematica legal en espanol (etiquetas `legal`, `es`, `boe-shel`, `instruct`).

El modelo se distribuye con licencia MIT, arquitectura tipo llama segun los metadatos del Hub, y esta pensado para generacion de texto conversacional con instrucciones. Su relevancia es limitada pero concreta: es un checkpoint pequeno, desplegable en GPU de consumo, especializado en dominio legal espanol y generado por un pipeline de entrenamiento reproducible (train/chain.py), lo que lo hace util como punto de partida o como ejemplo de flujo LoRA-merge en produccion.

No obstante, la informacion publicada es escasa: no hay evaluaciones registradas, el dataset de entrenamiento es privado y no se documentan longitudes de contexto ni capacidades adicionales mas alla de las heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (segun metadatos del Hub; detalles internos no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Espanol (etiqueta `es`); lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 5,0 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer autoregresivo de tipo llama, con 2.516.756.480 parametros totales segun los metadatos del Hub. El modelo parte de jasonjimnz/MiniCPM5-2B como base original y como base de esta iteracion, ya que la cadena BOE-SHEL entrena cada iteracion sobre el merged de la anterior (peso acumulado).

El entrenamiento consistio en un fine-tune LoRA sobre el checkpoint `ckpt-minicpm5-02-it1`, realizado en GPUs dedicadas ("Nan dedicated GPUs") con datos en formato JSONL de tipo `messages`. Posteriormente se aplico `merge_and_unload` de PEFT en CPU para producir safetensors completos, ejecutando el merge fuera de la GB10 para no consumir VRAM durante la inferencia con vLLM. El dataset de entrenamiento es privado (sub-dataset generado del tema en RustFS, no publicado) y no se documenta el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. No se registran innovaciones tecnicas destacables mas alla del propio pipeline de entrenamiento en cadena.

## Capacidades

- Generacion de texto conversacional con formato de instrucciones (`instruct`).
- Especializacion tematica en dominio legal espanol (etiquetas `legal`, `es`, `boe-shel`), presumiblemente orientada a consultas sobre el Boletin Oficial del Estado.
- Soporte multilingue: no disponible; solo se declara espanol.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades adicionales heredadas del modelo base MiniCPM5-2B: no documentadas en la model card.

## Casos de uso

- Consultas sobre normativa espanola: el modelo puede responder preguntas sobre legislacion publicada en el BOE gracias a su fine-tune tematico, siempre que se valide la salida contra la fuente oficial.
- Asistente legal de primera linea: gestion de preguntas frecuentes de ciudadanos o pequenas empresas sobre procedimientos administrativos, con derivacion a profesional cuando la consulta exceda el alcance del modelo.
- Generacion de resumenes de documentos legales: resumir disposiciones, resoluciones o anuncios del BOE en lenguaje llano para boletines internos o portales ciudadanos.
- Clasificacion y etiquetado de textos legales: categorizar documentos por materia, organo emisor o tipo de disposicion en pipelines de ingestion documental.
- Prototipado de chatbots de atencion al ciudadano: despliegue en GPU de consumo (2,5 B de parametros) para demos y pruebas de concepto con coste minimo.
- Base para fine-tunes posteriores: al ser un checkpoint merged con licencia MIT, sirve como punto de partida para nuevas iteraciones LoRA en el mismo dominio sin restricciones de licencia.
- Extraccion de entidades en textos normativos: identificacion de referencias, fechas y organos en documentos legales dentro de flujos de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "(sin eval registrado todavía)".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5-6 GB para los pesos (2,5 B x 2 bytes) mas overhead de KV cache y activaciones.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3 GB; en 4 bits: aproximadamente 1,5-2 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100/H100 solo si se busca alto throughput en batching.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM en fp16 y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado en la model card), vLLM (el autor menciona su uso durante el entrenamiento), y en principio llama.cpp/Ollama/TGI si se generan cuantizaciones GGUF o se sirve en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-02-merged-v1 | ~2,5 B | No disponible | MIT | Legal espanol (fine-tune LoRA) | Hugging Face (0 descargas, sin evals) |
| MiniCPM5-2B (base) | ~2,5 B | No disponible | No disponible | Generalista | Hugging Face (modelo base de este) |
| Qwen2.5-3B-Instruct | ~3 B | 32K (segun documentacion publica) | Apache 2.0 | Generalista multilingue | Hugging Face |
| Llama-3.2-3B-Instruct | ~3 B | 128K (segun documentacion publica) | Llama Community License | Generalista multilingue | Hugging Face |

La comparativa con modelos generalistas es orientativa: el valor diferencial de BOE-SHEL es la especializacion legal en espanol, pero carece de evaluaciones publicadas que permitan comparar su rendimiento real frente a alternativas generalistas de tamano similar.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay evidencia cuantitativa de calidad, lo que impide validar su rendimiento en tareas legales.
- Dataset de entrenamiento privado: no se puede auditar la composicion, cobertura ni posibles sesgos de los datos.
- Riesgo de alucinacion en dominio legal: un modelo de 2,5 B puede inventar articulos, fechas o referencias normativas; toda salida debe verificarse contra fuentes oficiales.
- Contexto no documentado: se desconoce la longitud de contexto efectiva, lo que limita el diseno de aplicaciones con documentos largos.
- Idiomas: solo se declara espanol; el comportamiento en otros idiomas no esta garantizado.
- Licencia MIT: permisiva para uso comercial, pero al derivar de MiniCPM5-2B conviene verificar que la licencia del modelo base no imponga restricciones adicionales.
- Modelo recien publicado (0 descargas, 0 likes, sin evals): no hay retroalimentacion de la comunidad que avale su estabilidad en produccion.
- El modelo se genero mediante un loop automatizado de entrenamiento; no consta revision humana de la model card ni del proceso.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-02-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
