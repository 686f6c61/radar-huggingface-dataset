# ExemplumLab/granite-4.1-3b-semantic-lora-v1

## Resumen

ExemplumLab/granite-4.1-3b-semantic-lora-v1 es un adaptador LoRA de ajuste supervisado (SFT) publicado por ExemplumLab sobre el modelo base ibm-granite/granite-4.1-3b, de 3.000 millones de parametros. No es un modelo completo, sino un conjunto de pesos delta (adapter_model.safetensors) que debe cargarse con PEFT sobre la revision fijada c0650403e44e78ec0262dab1c90914c65b196c4e del modelo base.

El adaptador esta orientado a tareas semanticas acotadas: clasificacion de intenciones, rellenado de slots, emparejamiento de parafrasis y verificacion de si un pasaje respalda una afirmacion. Para utilizarlo, el prompt debe incluir el esquema de etiquetas o slots y las reglas de decision. Su relevancia radica en el bajo coste de despliegue (8,17 GiB medidos en bf16 con vLLM) y en evidencia de evaluacion reproducible incluida en el propio repositorio.

La publicacion es reciente (22 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 0,1 GB, coherente con un release solo de adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer ibm-granite/granite-4.1-3b |
| Parametros totales | 3B (modelo base); parametros del adaptador: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (perfil de servicio bf16-vllm) |
| Tipos de cuantizacion | bf16 (no se incluyen GGUF ni MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA SFT sobre el modelo base ibm-granite/granite-4.1-3b con la receta semantic-routing-sft-lora-v2 (ruta tuning/optimization/semantic-routing-sft-lora-v2/recipe.yaml) y el pack de entrenamiento semantic-routing-basics. El conjunto consta de 450 ejemplos de entrenamiento y 150 de validacion, con hashes SHA-256 publicados para ambos (62fbdc1e... para train y 4c21c6bf... para validacion). El calendario es de 60 pasos con tasa de aprendizaje 0,0001.

El release incluye tokenizer.json, tokenizer_config.json y chat_template.jinja dentro de adapter/, de modo que la plantilla de chat evaluada puede reproducirse exactamente. No se documentan detalles sobre composicion del dataset, tecnicas de RLHF o DPO, ni innovaciones de atencion; la ficha se limita a lo declarado por el autor. El perfil de servicio declarado es bf16-vllm con runtime vllm 0.10.2 y parser de herramientas hermes, lo que indica compatibilidad con tool calling en el formato Hermes.

## Capacidades

- Clasificacion de intenciones (intent classification) a partir de un esquema de etiquetas proporcionado en el prompt.
- Rellenado de slots (slot filling) segun el esquema indicado en el prompt.
- Emparejamiento de parafrasis (paraphrase matching).
- Verificacion de respaldo de una afirmacion por un pasaje (claim support / entailment binario o etiquetado).
- Generacion de texto condicionada a las reglas de decision incluidas en el prompt.
- Soporte de tool calling segun el parser hermes de vLLM.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el adaptador clasifica la intencion del usuario contra un esquema de etiquetas incluido en el prompt; con 4096 tokens de contexto cabe el historial reciente y el esquema completo.
- Extraccion estructurada de slots en formularios y back office: rellena campos definidos en el prompt (fechas, importes, identificadores) a partir de texto libre, con el modelo base fijado a una revision concreta para reproducibilidad.
- Deduplicacion y agrupacion de tickets o consultas: el emparejamiento de parafrasis permite detectar solicitudes equivalentes redactadas de forma distinta antes de asignarlas a colas.
- Verificacion de afirmaciones en pipelines de documentacion o RAG: dado un pasaje recuperado y una afirmacion generada, el adaptador decide si el pasaje la respalda, util como filtro de groundedness.
- Clasificacion previa a tool calling: combinado con el parser hermes de vLLM, el adaptador decide la intencion y el modelo base puede emitir la llamada a herramienta correspondiente en un unico flujo.
- Evaluacion de calidad de datos etiquetados: el adaptador sirve como referencia para contrastar etiquetas humanas en conjuntos de intenciones y slots, con evidencia de evaluacion incluida en eval/.
- Servicio de bajo coste en produccion: con 8,17 GiB medidos en bf16 y 10 GB recomendados, puede desplegarse en una unica GPU consumer de gama alta o en una GPU de datacenter compartida.

## Benchmarks y rendimiento

| Pack | Version | Base | Adapter | p50 base | p50 adapter | Plataforma |
|---|---|---:|---:|---:|---:|---|
| semantic-match | 2027-01 | 27/30 | 30/30 | 962 ms | 672 ms | verified |

Los resultados corresponden a casos superados en packs publicos de desarrollo y miden exclusivamente esta tarea, no la calidad general del modelo. La evidencia sellada (sealed evidence) es solo de recuento privado y no se incluye en el release. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,17 GiB medidos en bf16 con vLLM 0.10.2; 10 GB recomendados por el autor.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM; en el perfil declarado se ha medido con vLLM sobre hardware no especificado.
- GPU consumer: cabe en tarjetas de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); en tarjetas de 8 GB no hay margen con el perfil medido.
- Opciones de despliegue: vLLM 0.10.2 con parser hermes es el runtime evaluado; PEFT + transformers es la via de carga documentada. No se incluyen pesos fusionados, GGUF ni MLX, por lo que llama.cpp, Ollama o TGI requeririan fusionar previamente el adaptador con el modelo base.
- Latencia: p50 de 672 ms con el adaptador frente a 962 ms del modelo base en el pack semantic-match (plataforma verificada).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExemplumLab/granite-4.1-3b-semantic-lora-v1 | 3B (base) + LoRA | 4096 tokens | 30/30 en semantic-match (dev) | Apache-2.0 | Adaptador PEFT en Hugging Face |
| ibm-granite/granite-4.1-3b (base) | 3B | 4096 tokens (perfil evaluado) | 27/30 en semantic-match (dev) | Apache-2.0 | Pesos completos en Hugging Face |
| Otros adaptadores de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente a su propio modelo base, que mejora de 27/30 a 30/30 y reduce la latencia p50 de 962 ms a 672 ms en el pack evaluado.

## Limitaciones y advertencias

- Es un adaptador acotado a tarea, no un modelo de chat general; su uso fuera de las tareas descritas no esta respaldado por evidencia.
- Requiere cargarse sobre la revision exacta c0650403e44e78ec0262dab1c90914c65b196c4e del modelo base y respetar la licencia Apache-2.0 de este.
- Los prompts deben incluir el esquema de etiquetas o slots y las reglas de decision; sin ellos, el comportamiento no esta garantizado.
- Las puntuaciones de evaluacion provienen solo del split de desarrollo publico (30 casos en semantic-match); la evidencia sellada no se publica y no permite verificar generalizacion.
- No se incluyen pesos fusionados, GGUF ni MLX, lo que limita el despliegue a runtimes que soporten PEFT o a un paso previo de fusion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al heredar el modelo base, persisten los sesgos de este.
- Idiomas soportados: no disponibles; no hay evidencia publicada de comportamiento multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria independiente.
- Antes de cargar, el autor recomienda ejecutar sha256sum -c SHA256SUMS y revisar manifest.json.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-semantic-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Repositorio de evaluacion y manifiesto: incluidos en el propio repositorio (eval/, manifest.json, SHA256SUMS)
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada
