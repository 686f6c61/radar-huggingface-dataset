# jasonjimnz/BOE-SHEL-minicpm5-21-merged-v1

## Resumen

BOE-SHEL-minicpm5-21-merged-v1 es un fine-tune de tipo instructivo del modelo base MiniCPM5-2B, publicado por el usuario jasonjimnz. Se trata de la segunda iteración de una cadena de entrenamiento denominada BOE-SHEL (tema 21), en la que cada iteración entrena sobre los pesos fusionados de la anterior. El modelo está orientado a generación de texto en el ámbito legal en español, según las etiquetas de la model card.

La propuesta de valor es limitada pero concreta: pesos completos de un modelo de 2.516.756.480 parámetros (~2,5B), obtenidos fusionando un adaptador LoRA con el modelo base mediante `merge_and_unload` de PEFT, en formato safetensors y con licencia MIT. El repositorio ocupa 5,0 GB, lo que es coherente con un modelo de ~2,5B en precisión de 16 bits.

Es relevante para equipos que necesitan un checkpoint ligero, de licencia permisiva y ajustado al dominio legal en español, desplegable con transformers o TGI en hardware modesto. La información publicada es muy escasa: no hay evaluación registrada, el dataset es privado y no se declaran idiomas en los metadatos, por lo que cualquier uso en producción debe ir precedido de una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en el Hub) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, es cuantizable a posteriori a 8/4 bits con herramientas estándar |
| Idiomas soportados | No disponibles en metadatos; etiqueta `es` en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de ~2,5B parámetros según la etiqueta `llama` del Hub, aunque el nombre y el campo `base_model` apuntan a MiniCPM5-2B de jasonjimnz como base. El procedimiento de ajuste consistió en un fine-tune con LoRA sobre un subconjunto privado de datos JSONL en formato `messages`, generado específicamente para el tema 21 del proyecto BOE-SHEL, y posterior fusión del adaptador (`merge_and_unload`) en CPU para producir safetensors completos. El autor indica que el merge se ejecutó fuera de la GPU GB10 para no consumir VRAM destinada a vLLM.

No se documentan detalles de entrenamiento más allá del método (LoRA), la infraestructura ("Nan", GPUs dedicadas) y el checkpoint intermedio (`ckpt-minicpm5-21-it1`). No se indica el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o cualquier forma de alineación. Tampoco se describe ningún mecanismo innovador de decodificación o atenciólión. El dataset de entrenamiento es privado y no se publica, y el modelo se publicó automáticamente mediante `train/chain.py`.

## Capacidades

- Generación de texto conversacional e instructiva en contexto legal y administrativo en español, según las etiquetas `instruct`, `legal` y `es`.
- Uso compatible con la librería `transformers` (AutoModelForCausalLM / AutoTokenizer).
- Compatible con text-generation-inference y directrices `endpoints_compatible`, lo que permite desplegarlo en TGI o en endpoints compatibles con la API de Inferencia.
- No se declara soporte de tool calling o function calling.
- No se declara soporte de razonamiento multi-paso ni modo thinking.
- No se declara capacidad multilingüe más allá de la etiqueta `es`.
- No se declara capacidad de visión, audio u otras modalidades.

## Casos de uso

- Asistente de consultas sobre normativa y boletines oficiales: el modelo está etiquetado como `legal` y `es`, por lo que puede utilizarse como base para responder preguntas sobre textos normativos o administrativos tras un fine-tune adicional o un sistema RAG que aporte los textos.
- Clasificación y etiquetado de documentos administrativos: al ser un modelo de ~2,5B con licencia MIT, permite generar resúmenes, extraer campos clave y categorizar expedientes en pipelines internos sin coste de licencia.
- Generación de borradores de redacciones jurídicas en español: útil como punto de partida (informes, notificaciones, resúmenes de expedientes) con revisión humana obligatoria.
- Prototipado con LoRA sobre el propio checkpoint: el linaje indica que se puede seguir iterando sobre este merged, con el mismo formato JSONL `messages`, para especializar el modelo en subdominios del BOE o de regulación sectorial.
- Despliegue en infraestructura limitada: al tener 2,5B parámetros, cabe en GPUs consumer con cuantización de 8 o 4 bits, lo que permite atender cargas internas sin tier cloud.
- Integración con la API de Inferencia de Hugging Face: la etiqueta `endpoints_compatible` facilita desplegar el modelo en un endpoint administrado para aplicaciones de back-office, con la ventaja de la licencia MIT para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "(sin eval registrado todavía)".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~5–6 GB de pesos más overhead de KV cache; típicamente 8–12 GB dependiendo de la longitud de contexto y del batch.
- En cuantización de 8 bits: ~3–3,5 GB de pesos, con holgura para contextos moderados en GPUs de 8 GB.
- En cuantización de 4 bits: ~1,5–2 GB de pesos, apto para GPUs consumer de 6–8 GB (RTX 3060, RTX 4060 Ti, RTX 4070) y para hardware tipo Apple Silicon.
- GPU recomendadas: RTX 4090, L40S, A100/H100 si se busca alto throughput o contextos largos; GPUs más modestas para uso personal o prototipado.
- Opciones de despliegue: `transformers` (referencia), text-generation-inference (TGI, dado `text-generation-inference` en tags), llama.cpp/GPT-OSS-XX (previa conversión de safetensors a GGUF), Ollama (previa conversión a GGUF), y servidores compatibles con la API de Inferencia de HF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-21-merged-v1 | ~2,5B | No disponible | MIT | Hugging Face (repo jasonjimnz) | Fine-tune legal en español, sin eval pública |
| Modelo base MiniCPM5-2B (jasonjimnz) | ~2,5B | No disponible | No disponible en la información proporcionada | Hugging Face (repo jasonjimnz) | Punto de partida del fine-tune |
| Modelos instructivos generalistas de ~2–3B con licencia permisiva | ~2–3B | Variable | Variable | Variable | Alternativas genéricas; no disponibles con nombres concretos en la información buscada |

No se dispone de más información sobre modelos comparables en la búsqueda realizada; los datos de rendimiento y contexto no están publicados para este checkpoint.

## Limitaciones y advertencias

- No hay ningún eval registrado en la model card: el rendimiento no está verificado ni frente a benchmarks ni frente a casos reales.
- El dataset de entrenamiento es privado: no se puede auditar la composición ni los posibles sesgos de los datos.
- Riesgo de alucinación inherente a modelos de ~2,5B y agravado en dominio legal si el modelo se usa sin RAG o sin verificación de fuentes normativas.
- Idiomas soportados solo verificables por la etiqueta `es`; no hay evaluaciones multilingües publicadas.
- La longitud de contexto no se especifica; asumir el contexto nativo del modelo base (no documentado en esta ficha) y no excederlo sin prueba.
- Aunque la licencia es MIT (permisiva para uso comercial), el modelo base proviene de jasonjimnz/MiniCPM5-2B y no se detalla en la información disponible su procedencia última ni sus condiciones originales; conviene revisar la licencia del base antes de usarlo comercialmente.
- No está declarado soporte de tool calling, agentes, ni modo thinking; no asumir estas capacidades.
- Checkpoint generado automáticamente por un pipeline (`train/chain.py`), lo que sugiere que los pesos pueden cambiar en futuras iteraciones sin trazabilidad externa más allá del propio repositorio.
- El repo se ha publicado recientemente (26-12-2026) con 0 descargas y 0 likes, sin comunidad ni issues resueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-21-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
