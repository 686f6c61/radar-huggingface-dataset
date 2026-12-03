# GleonXu/GraphWrite-RL-7B

## Resumen

GraphWrite-RL-7B es un adaptador LoRA sobre Qwen2.5-7B-Instruct desarrollado por Guoliang Xu y James E. Corter (Columbia University), presentado en el articulo "GraphWrite-RL: Writable Graph Control with Source-Admissible Reinforcement Learning" aceptado en AAAI 2027. El modelo implementa una politica entrenada con aprendizaje por refuerzo para tareas de question answering multi-salto sobre grafos de conocimiento escribibles, es decir, el modelo puede decidir que nodos y aristas del grafo consultar, modificar o anadir durante un episodio de recuperacion de evidencia.

La relevancia del modelo radica en su enfoque de "Source-Admissible RL": el entrenamiento por refuerzo solo recompensa acciones de escritura en el grafo cuya evidencia de soporte es trazable a las fuentes recuperadas, lo que reduce la propagacion de informacion alucinada a traves del grafo. El resultado es un modelo de 7.600 millones de parametros que alcanza 45,33 EM y 54,13 F1 en 600 preguntas de validacion de 2WikiMultiHopQA, HotpotQA y MuSiQue.

El modelo se distribuye como adaptador PEFT (LoRA) que debe combinarse con los pesos base de Qwen2.5-7B-Instruct del mismo snapshot. Esta pensado para investigadores que trabajan en RAG estructurado, agentes de recuperacion multi-salto y control de grafos de conocimiento, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA entrenado mediante RL |
| Parametros totales | 7.612.799.488 (pesos base Qwen2.5-7B-Instruct + adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el autor solo documenta bfloat16 para carga) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA + pesos base en el mismo snapshot) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.600 millones de parametros. Sobre esta base se entrena un adaptador LoRA mediante aprendizaje por refuerzo en un entorno de recuperacion sobre grafos escribibles. La innovacion central es el mecanismo "Source-Admissible": cada accion de escritura sobre el grafo (anadir nodo, anadir arista, actualizar atributo) se valida contra la evidencia recuperada antes de recibir recompensa, de modo que el agente aprende a construir subgrafos de evidencia coherentes y trazables en lugar de memorizar patrones.

El entrenamiento se organiza en etapas; el checkpoint publicado corresponde a la "Stage C policy" de la Tabla 1 del paper. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de RL ni si se aplico DPO adicional. El modelo se evalua sobre 600 preguntas retenidas de tres benchmarks multi-salto (2WikiMultiHopQA, HotpotQA, MuSiQue), lo que sugiere un entrenamiento orientado especificamente a razonamiento multi-hop con recuperacion.

## Capacidades

- Question answering multi-salto sobre grafos de conocimiento escribibles.
- Control de escritura en grafo: el modelo decide que nodos y aristas crear o modificar durante un episodio de recuperacion.
- Recuperacion aumentada (RAG) estructurada con trazabilidad de fuentes (Evidence Ledger).
- Razonamiento multi-step sobre evidencia recuperada de multiples documentos.
- Generacion de respuestas cortas en formato extractivo (evaluado con Exact Match y F1).
- Integracion con PEFT: el adaptador se puede fusionar con los pesos base mediante `merge_and_unload` para inferencia estandar.
- Capacidades heredadas de Qwen2.5-7B-Instruct (generacion de texto, codigo, matematicas, tool calling), aunque no estan evaluadas ni documentadas especificamente para este checkpoint.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en RAG multi-salto: sirve como politica de referencia para experimentos que comparan estrategias de recuperacion sobre grafos frente a recuperacion plana, gracias a su reproducibilidad (checkpoint y codigo publicos).
- Construccion de subgrafos de evidencia trazables: en pipelines de verificacion de hechos, el modelo puede generar un subgrafo con las fuentes que soportan cada afirmacion, lo que facilita la auditoria.
- Evaluacion de tecnicas de RL con restricciones de admisibilidad: util como baseline en estudios sobre reward shaping y validacion de fuentes en agentes.
- Sistemas de pregunta-respuesta sobre bases de conocimiento corporativas: el modelo puede navegar un grafo de entidades y relaciones internas para responder consultas que requieren combinar varios documentos.
- Reproduccion de resultados academicos: permite replicar la Tabla 1 del paper de AAAI 2027 con el mismo checkpoint y el ejemplo de GitHub.
- Prototipado de agentes de recuperacion iterativa: el bucle de escritura-lectura del grafo sirve como plantilla para agentes que necesitan acumular evidencia entre turnos.
- Analisis de atribucion de fuentes: el Evidence Ledger generado por el modelo puede usarse para estudiar como se propaga la evidencia en grafos y detectar puntos de alucinacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| 2WikiMultiHopQA + HotpotQA + MuSiQue (600 preguntas retenidas) | Exact Match (EM) | 45,33 |
| 2WikiMultiHopQA + HotpotQA + MuSiQue (600 preguntas retenidas) | F1 | 54,13 |

No se han publicado en la informacion disponible resultados desagregados por benchmark ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para los pesos completos fusionados (7.600 millones de parametros), mas overhead de activaciones y cache KV.
- El repositorio ocupa 15,6 GB, lo que incluye pesos base y adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 sin cuantizar.
- Cabe en GPU de consumo de 24 GB en bf16; en GPUs de 16 GB requeriria cuantizacion (no documentada por el autor).
- Opciones de despliegue: transformers + PEFT (documentado por el autor), vLLM o TGI tras fusionar el adaptador con `merge_and_unload`, llama.cpp/Ollama si se genera un GGUF a partir de los pesos fusionados (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraphWrite-RL-7B | 7,6 B | no disponible | RAG multi-salto con RL sobre grafo escribible | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens (segun Qwen) | LLM generalista con tool calling | Apache 2.0 | Hugging Face |
| Self-RAG-7B (referencia) | 7 B | 4.096 tokens (aprox.) | RAG con reflexion y recuperacion adaptativa | MIT (referencia) | Hugging Face |
| Search-R1-7B (referencia) | 7 B | 8.192 tokens (aprox.) | RL para busqueda web multi-turno | Apache 2.0 (referencia) | Hugging Face |

Nota: los datos de contexto y licencia de los modelos de referencia son aproximados y no provienen de la informacion proporcionada; verificar en sus model cards antes de usarlos en produccion.

## Limitaciones y advertencias

- Modelo de investigacion: no se han documentado evaluaciones de robustez, sesgos ni seguridad.
- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: aunque el mecanismo Source-Admissible reduce la propagacion de evidencia no soportada, no la elimina; el modelo puede generar respuestas incorrectas con alta confianza.
- Dependencia del entorno: el modelo espera un bucle de recuperacion y un Evidence Ledger especificos; usarlo fuera de ese entorno puede degradar su rendimiento.
- El adaptador debe cargarse junto con los pesos base del mismo snapshot; mezclar versiones puede producir resultados invalidos.
- Contexto maximo no documentado en la model card; asumir el de Qwen2.5-7B-Instruct (32.768 tokens) es una suposicion, no un dato confirmado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado ni validado para produccion; la responsabilidad de validacion recae en el integrador.
- Fecha de creacion del repositorio (2026-12-01) y publicacion en AAAI 2027: verificar la version final del paper antes de citar resultados.
- Solo 1 like y 0 descargas en el momento de la consulta; comunidad practicamente inexistente, sin issues ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/GleonXu/GraphWrite-RL-7B
- GitHub (ejemplo de ejecucion y codigo): https://github.com/GuoliangXu/GraphWrite-RL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: Xu, G. y Corter, J. E. "GraphWrite-RL: Writable Graph Control with Source-Admissible Reinforcement Learning", AAAI 2027 (aceptado, sin enlace directo en la informacion disponible)
