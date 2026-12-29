# asoba/nehanda-v4.3-27B

## Resumen

nehanda-v4.3-27B es un ajuste fino de tipo LoRA fusionado y posteriormente alineado con DPO sobre el modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, publicado por el usuario asoba en Hugging Face. El modelo se presenta orientado a generacion de texto conversacional, tareas de recuperacion aumentada (RAG) e investigacion, con etiquetas que destacan "disciplina epistemica". La etiqueta de arquitectura del Hub (qwen3_5) y el pipeline image-text-to-text indican que hereda la familia Qwen3.5 multimodal de 27B.

Con 27.781.427.952 parametros de pesos completos (57 GB en bf16, repo de 105,2 GB) y formato safetensors compatible con transformers y vLLM, el modelo es relevante porque combina un backbone abliterated (sin mecanismos de rechazo) con una fusion LoRA y un proceso DPO orientado a moderar ese comportamiento mediante disciplina epistemica, un enfoque poco habitual que busca mantener utilidad conversacional sin incurrir en rechazos sistematicos.

El acceso esta restringido (gated) en Hugging Face y la licencia no esta declarada, lo que condiciona su uso en produccion. Con 75 descargas y 0 likes en el momento de la consulta, se trata de un experimento comunitario reciente, no de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (tag `qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors puede cuantizarse externamente a GGUF, AWQ, GPTQ, etc. |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 105,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de huihui-ai/Huihui-Qwen3.8-27B-abliterated, un ajuste abliterated de la familia Qwen3.5 de 27B parametros. La arquitectura de Qwen3.5 mantiene un transformer decoder-only con atencion por cabezas y soporte multimodal (image-text-to-text), coherente con la etiqueta de pipeline. El checkpoint publicado tiene los parametros fondo fusionados (no es un adaptador LoRA separado, aunque el tag `lora-merged` indique que se partio de una fusion LoRA).

El entrenamiento declarado combina LoRA fusionado y optimizacion por preferencias DPO sobre la base abliterated. Los tags `rag`, `research` y `epistemic-discipline` sugieren que el dataset de ajuste estaba orientado a tareas de razonamiento con fuentes y reduccion de afirmaciones no justificadas, aunque no se publican detalles del numero de tokens, composicion del dataset ni hiperparametros. No hay informacion sobre RLHF adicional, decodificacion especulativa ni innovaciones de atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento orientado a investigacion y RAG, con etiquetas especificas de `rag` y `research`.
- Disciplina epistemica: el tag sugiere comportamiento calibrado ante incertidumbre, aunque no se documentan evaluaciones.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`) y despliegue con vLLM.
- Hereda las capacidades del backbone Qwen3.5 (codigo, matematicas, tool calling), aunque no se documentan explicitamente en el repo.
- Comportamiento abliterated: ausencia de mecanismos de rechazo por defecto, matizada mediante DPO.

## Casos de uso

- Analisis de documentos con RAG: el modelo acepta contexto textual e imagenes, lo que permite construir pipelines donde se recuperan fragmentos y figuras y se pide una sintesis con citas; la etiqueta `epistemic-discipline` apunta a reducir afirmaciones sin respaldo.
- Asistente de investigacion tecnica: para resumir articulos o informes donde conviene distinguir hechos verificados de inferencias, aprovechando el ajuste DPO hacia respuestas calibradas.
- Extraccion de informacion de capturas y diagramas: al ser image-text-to-text, puede procesar tablas, graficos y esquemas junto a texto y devolver estructuras JSON o tablas.
- Entorno controlado de red teaming y evaluacion de seguridad: el origen abliterated lo hace util como referencia para medir comportamientos sin rechazo y comparar con versiones alineadas.
- Generacion de codigo y scripts con integracion en endpoints compatibles con OpenAI (`endpoints_compatible`), aunque la ausencia de benchmarks no permite garantizar calidad de codigo.
- Chat tecnico interno con despliegue self-hosted via vLLM, siempre que se acepten las condiciones gated del repositorio.
- Traduccion y reescritura multilingue como caso secundario, sin garantia documentada por falta de datos de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16: aproximadamente 56-60 GB solo para pesos, mas cache KV y overhead; requiere GPUs de 80 GB o reparto multi-GPU.
- Cuantizacion a 8 bits (GPTQ/AWQ/FP8): en torno a 28-32 GB, viable en una A100 40GB, H100 40/80GB o dos RTX 4090 24GB.
- Cuantizacion a 4 bits (GGUF Q4_K_M o AWQ 4-bit): aproximadamente 15-17 GB, entra en una RTX 4090, RTX 5090 o L4 de 24 GB.
- No cabe en GPUs consumer de 8-16 GB sin cuantizaciones agresivas (3 bits o inferencia CPU) con penalizacion de calidad.
- Opciones de despliegue: transformers (libreria declarada), vLLM (tag `vllm`, `endpoints_compatible`), llama.cpp/Ollama tras convertir a GGUF, TGI no declarado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asoba/nehanda-v4.3-27B | 27,78B | no disponible | sin benchmarks | no disponible | gated, 75 descargas |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27B | no disponible aqui | no disponible | no disponible | base declarada del modelo |
| Qwen3.5-27B (oficial) | ~27B | no disponible aqui | no disponible aqui | segun familia Qwen | publica en Hugging Face |

La comparativa se limita a parametros y disponibilidad; no hay datos publicados de contexto, benchmarks ni licencia para nehanda-v4.3-27B que permitan una comparacion cuantitativa robusta.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; conviene consultar con el autor antes de produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en CI/CD.
- Procede de un backbone abliterated: aunque el ajuste DPO busca moderar el comportamiento, el modelo puede emitir contenido sensible que un modelo alineado rechazaria.
- Riesgo de alucinacion no medido: sin benchmarks publicados no hay evidencia cuantitativa de fidelidad en RAG ni de disciplina epistemica real.
- Sin datos de contexto maximo ni idiomas: no es posible garantizar ventanas largas ni cobertura multilingue.
- Sin resultados de benchmarks: cualquier afirmacion de calidad frente a la familia Qwen3.5 o frente a Llama/DeepSeek de tamano similar seria especulativa.
- Repo de 105,2 GB: el almacenamiento y la descarga son costosos frente a los ~56 GB teoricos de pesos bf16, posiblemente por multiples formatos o shards duplicados.
- Trazabilidad limitada: sin documentacion de dataset ni hiperparametros de DPO, la reproducibilidad es baja.
- Etiquetas de think no documentadas en la informacion disponible; si el backbone las emite, habra que filtrarlas en pipelines de produccion.
- Despliegue en consumer GPU posible solo con cuantizacion 4 bits, con perdida de calidad no evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asoba/nehanda-v4.3-27B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
