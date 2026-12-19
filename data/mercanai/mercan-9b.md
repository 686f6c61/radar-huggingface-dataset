# MercanAI/mercan-9b

## Resumen

MercanAI/mercan-9b es un modelo de lenguaje de 9.197 millones de parametros (aproximadamente 9,2 B) desarrollado por MercanAI como un fine-tuning de Qwen/Qwen3.5-9B, con ornith-ai/Ornith-1.5-9B tambien listado como modelo base en los metadatos. El modelo esta orientado a generacion de texto en turco e ingles, con enfasis declarado en razonamiento, conversacion y uso de herramientas (tool calling), segun las etiquetas del repositorio.

Se distribuye en formato safetensors bajo la libreria transformers, con una licencia Apache 2.0 y acceso restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga. El repositorio ocupa 18,4 GB y fue creado el 19 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

Su relevancia radica en ser una alternativa afinada especificamente para turco, un idioma con menos cobertura que el ingles en la mayoria de modelos fundacionales, manteniendo capacidades de agente y function calling. No obstante, la ausencia de documentacion tecnica publica y de resultados de benchmarks limita la evaluacion objetiva de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5_text en el Hub) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B; ornith-ai/Ornith-1.5-9B |
| Tamano del repositorio | 18,4 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5_text` y la libreria `transformers`, que apuntan a un transformer de tipo decoder-only heredado de la familia Qwen3.5. El numero de parametros totales (9.197.093.888) es coherente con un modelo denso de aproximadamente 9 B, aunque no se especifica si emplea mezcla de expertos ni, en su caso, cuantos parametros activos tendria.

Tampoco se han publicado datos sobre el proceso de entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset de ajuste, ni si se aplicaron tecnicas de RLHF, DPO u otras formas de alineacion. Los metadatos del Hub identifican el modelo como un fine-tune de Qwen/Qwen3.5-9B y mencionan tambien ornith-ai/Ornith-1.5-9B como base, pero no se aclara la relacion exacta entre ambos modelos base ni el metodo de ajuste empleado.

## Capacidades

- Generacion de texto en turco e ingles, segun los idiomas declarados en el repositorio.
- Razonamiento y modo conversacional, segun las etiquetas `reasoning` y `conversational` del Hub.
- Soporte de tool calling y function calling, indicado por la etiqueta `tool-calling`.
- Orientacion a agentes, indicada por la etiqueta `agent`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los metadatos).
- No se declara soporte de vision, audio ni otras modalidades.
- No se especifica si dispone de modo de pensamiento explicito ni de etiquetas think.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco e ingles, aprovechando su etiqueta `conversational` y su ajuste especifico para turco, lo que resulta util en mercados donde los modelos genericos tienen menor calidad en ese idioma.
- Agentes con uso de herramientas: gracias al soporte declarado de tool calling, puede integrarse en flujos donde el modelo decide invocar APIs externas (consultas a bases de datos, busquedas, calculos) y encadenar varias llamadas.
- Asistentes de codigo en entornos turcos: para equipos que trabajan en turco e ingles, el modelo puede asistir en generacion y explicacion de codigo dentro de un pipeline de desarrollo, aunque no se han publicado resultados de HumanEval que lo respalden.
- Automatizacion de tareas de back office en turco: clasificacion y redaccion de correos, resumenes de documentos y extraccion estructurada mediante function calling en empresas con operaciones en Turquia.
- Chatbots de soporte tecnico bilingues: despliegue en entornos donde el usuario alterna entre turco e ingles, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.
- Prototipado de agentes de razonamiento: la etiqueta `reasoning` sugiere su uso en tareas de razonamiento multi-paso, aunque la falta de benchmarks impide garantizar su rendimiento frente a alternativas.
- Evaluacion comparativa de fine-tunes para turco: como punto de partida para investigadores que quieran medir el impacto de ajustes especificos en un modelo base Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: aproximadamente 9-10 GB de pesos, viable en GPUs de 16 GB.
- Cuantizacion a 4 bits: aproximadamente 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB, siempre que el formato cuantizado este disponible (no se confirma en el repositorio).
- GPUs recomendadas: A100 40 GB o H100 para precision completa y contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) como alternativa; GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores de produccion, llama.cpp u Ollama si se generan pesos GGUF (no confirmado en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MercanAI/mercan-9b | 9,2 B | no disponible | Apache 2.0 | gated en Hugging Face | Fine-tune de Qwen3.5-9B, enfoque turco/ingles y agentes |
| Qwen/Qwen3.5-9B | 9 B (aproximado) | no disponible | no disponible en la informacion | publico en Hugging Face | Modelo base declarado; cobertura multilingue mas amplia |
| ornith-ai/Ornith-1.5-9B | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base adicional listado en los metadatos |

La comparativa se limita a los modelos base mencionados en el propio repositorio, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no es posible verificar el rendimiento real en razonamiento, codigo o matematicas.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- El riesgo de alucinacion es desconocido y debe asumirse como el de un modelo de 9 B sin datos de evaluacion publicados.
- La cobertura linguistica declarada se limita a turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que anade una dependencia operativa para pipelines automatizados.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del acceso gated y las obligaciones derivadas de los modelos base.
- El repositorio no registra descargas ni likes, y no hay evidencia publica de validacion por parte de la comunidad.
- No se confirma la disponibilidad de pesos cuantizados (GGUF, AWQ, GPTQ) ni de plantillas de chat documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/MercanAI/mercan-9b
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Ornith: https://huggingface.co/ornith-ai/Ornith-1.5-9B
