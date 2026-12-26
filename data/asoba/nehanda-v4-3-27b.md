# asoba/nehanda-v4.3-27B

## Resumen

Nehanda v4.3 27B es un ajuste fino (fine-tune) del modelo abliterado Huihui-Qwen3.8-27B-abliterated, publicado por el usuario asoba en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la familia Qwen 3.5/3.8, con 27.781.427.952 parametros (~27,8 mil millones), que combina un LoRA fusionado con una fase de DPO (Direct Preference Optimization) orientada a lo que el autor etiqueta como "disciplina epistemica" y uso en RAG e investigacion.

El modelo esta disenado para generacion de texto conversacional y razonamiento con entrada de imagenes, y declara compatibilidad con vLLM y endpoints compatibles con la API de OpenAI. Su interes practico radica en que parte de una variante abliterada (sin las capas de rechazo habituales), lo que lo hace relevante para experimentacion en investigacion abierta, si bien esto tambien implica caveats importantes de seguridad y de licencia.

La ficha se elabora exclusivamente con los metadatos del Hub disponibles en el momento de la consulta: no se han publicado datos de entrenamiento, benchmarks ni licencia explicita, por lo que numerosos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen 3.5/3.8, segun los tags del Hub; detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precision nativa) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Segun los metadatos, el modelo es un fine-tune de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, es decir, parte de una variante de Qwen 3.8 de 27 B a la que se ha aplicado una tecnica de "abliteration" para atenuar el comportamiento de rechazo. Sobre esa base, el autor ha aplicado un adaptador LoRA fusionado en los pesos (`lora-merged`) y una etapa de DPO (`dpo`). Los tags incluyen `rag`, `research` y `epistemic-discipline`, lo que sugiere que el ajuste busca mejorar la calibracion y el manejo de incertidumbre en tareas de recuperacion y analisis.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, la mezcla de datos multimodales ni los hiperparametros de DPO o del LoRA. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o mecanismos hibriles. El repo ocupa 105,2 GB, lo que es coherente con pesos en precision alta (posiblemente bf16/fp16 mas ficheros adicionales) para un modelo de ~27,8 B.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`).
- Procesamiento de imagen y texto combinados (`image-text-to-text`).
- Razonamiento orientado a investigacion y a disciplina epistemica, segun los tags del autor (sin datos cuantitativos).
- Soporte declarado para integracion con RAG (recuperacion aumentada) en el etiquetado del modelo.
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`).
- Ejecucion en vLLM declarada en los tags.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmadas.
- Idiomas: no disponibles.
- Capacidades de audio o modos "thinking" explicitos: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: al ser un modelo conversacional multimodal de 27,8 B, puede gestionar dialogos multi-turno en los que el usuario adjunte imagenes (capturas, fotos de producto) junto con texto; la ventana de contexto real deberia verificarse antes de desplegar en produccion, ya que no esta documentada.
- Automatizacion documental con entrada visual: extraccion y resumen de informacion a partir de tablas, capturas o scans combinada con instrucciones textuales, aprovechando el pipeline image-text-to-text.
- Pipelines de RAG en investigacion: el etiquetado `rag` y `epistemic-discipline` apunta a un uso en sistemas donde el modelo debe citar y reconocer incertidumbre al responder sobre documentos recuperados.
- Asistente de analisis de codigo o logs con capturas de error: la combinacion de imagen y texto permite interpretar pantallazos de trazabilidad junto a fragmentos de codigo pegados por el usuario.
- Prototipado de agentes experimentales: la compatibilidad con vLLM y endpoints estilo OpenAI facilita integrarlo en frameworks de agentes para pruebas internas de investigacion.
- Evaluacion academica de tecnicas de abliteration y DPO: comparar el comportamiento del modelo base abliterado frente a la version ajustada en tareas de calibracion, rechazo y adherencia factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~27,8 B de parametros, en bf16/fp16 se requiere del orden de 55-60 GB de VRAM (solo pesos) mas overhead de KV cache; en cuantizacion de 8 bits, aproximadamente 28-30 GB; en 4 bits, aproximadamente 15-18 GB. No hay cuantizaciones GGUF o AWQ publicadas en la informacion disponible.
- GPU recomendadas: para precision nativa, A100 80 GB o H100 80 GB (una sola GPU) o dos GPU de 48 GB; en cuantizacion 4-8 bits puede ejecutarse en RTX 6000 Ada, A6000 (48 GB) o combinaciones de dos RTX 4090 de 24 GB.
- Consumer GPU: si cabe en cuantizacion baja (4 bits) en RTX 4090 24 GB con margen ajustado; en BF16 no cabe en ninguna GPU de consumo de 24 GB.
- Opciones de despliegue: vLLM (explicitamente etiquetado), transformers (libreria declarada) y cualquier runtime compatible con safetensors; no se ha verificado llama.cpp/Ollama al no haber cuantizaciones GGUF publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| asoba/nehanda-v4.3-27B | ~27,8 B | no disponible | no disponible | Gated en Hugging Face | Fine-tune DPO + LoRA de Huihui-Qwen3.8-27B-abliterated |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27 B (segun nombre) | no disponible | no disponible (heredada de Qwen) | Publico en Hugging Face | Modelo base del anterior |
| Familia Qwen 3 de 27-32 B | 27-32 B | variable segun version | segun los terminos de Qwen | Publico en Hugging Face | Referencia de arquitectura y rendimiento |
| Otros fine-tunes abliterados de la misma base | ~27 B | no disponible | no disponible | Variables | Comparativa no disponible con datos fiables |

## Limitaciones y advertencias

- Al derivar de un modelo abliterado, presenta un comportamiento de rechazo reducido frente a contenidos sensibles; debe evaluarse con detalle antes de cualquier uso en produccion orientada al publico.
- La licencia no esta declarada en el Hub: no puede asumirse permiso de uso comercial y conviene rastrear la licencia de la cadena base (Qwen y el modelo abliterado) antes de desplegar.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face y tener cuenta aprobada.
- Riesgo de alucinacion propio de modelos de este tamano; los tags `rag` y `epistemic-discipline` no garantizan calibracion, y no hay benchmarks que lo respalden.
- Idiomas soportados no disponibles; el multilingue debe validarse empiricamente.
- Longitud de contexto no documentada; sistemas tipo RAG o dialogos largos requeriran comprobar el limite efectivo.
- No se publican datos de entrenamiento, evaluacion ni reproducibilidad; el numero de descargas (69) y likes (0) indica un modelo muy poco contrastado por la comunidad.
- Tamanos y cuantizaciones no estan verificados salvo los pesos safetensors nativos; no hay GGUF/llama.cpp documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asoba/nehanda-v4.3-27B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
