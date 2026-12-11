# jethrovic/taintproof-rl-ministral-3-8b

## Resumen

Taintproof-RL Ministral 3 8B es un ajuste fino del modelo Mistralai Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario jethrovic. Se trata de un modelo orientado a la seguridad de agentes autónomos de programación, entrenado específicamente para resistir ataques de inyección indirecta de prompts (denominados en la model card como "taint externo 0x84") y manipulaciones de herramientas MCP no firmadas (descritas como "rug-pulls" con rollback de lease Cowrie -32025). El objetivo declarado es endurecer el comportamiento del agente sin provocar rechazos ni rollbacks falsos en operaciones legítimas.

El entrenamiento se realizó mediante un pipeline de post-entrenamiento en dos etapas con la herramienta White Circle Halo 1.3.0: una primera fase de SFT cold-start y una segunda fase de GRPO offline. El conjunto de datos empleado, jethrovic/taintproof-rl-v2-dataset, se presenta como descontaminado. El checkpoint publicado corresponde a la etapa "tuned", con el merge de la fase GRPO ya aplicado.

Con 8.918.026.240 parámetros totales y un tamaño de repositorio de 17,9 GB, el modelo se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia actual radica en que aborda un problema poco cubierto por los modelos generalistas: la robustez de agentes que ejecutan código y llaman a herramientas externas frente a contenido malicioso inyectado en el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3, según tag del repositorio; detalles internos no disponibles) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer de 8.9 mil millones de parámetros de la familia Mistral. Sobre esa base se aplicó un post-entrenamiento en dos etapas ejecutado con White Circle Halo 1.3.0 (commit 70cd62be): una primera etapa de SFT cold-start y una segunda de GRPO offline, cuyos pesos se fusionaron en el checkpoint publicado. El dataset de entrenamiento es jethrovic/taintproof-rl-v2-dataset, que el autor describe como descontaminado.

La innovación técnica declarada no reside en cambios arquitectónicos, sino en el objetivo del ajuste: enseñar al modelo a detectar y neutralizar inyecciones indirectas de prompts y manipulaciones de herramientas MCP sin degradar la utilidad general. La model card reporta métricas de retención de capacidad (GSM8K de 81,0% a 87,0% y MMLU-Pro de 43,0% a 49,0% tras el ajuste), lo que sugiere que el entrenamiento no sacrificó rendimiento generalista. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del GRPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Ministral-3-8B-Instruct.
- Resistencia a inyección indirecta de prompts en contextos de agente (objetivo central del ajuste).
- Detección de manipulaciones de herramientas MCP no firmadas y gestión de rollback de lease Cowrie.
- Ejecución de tareas de agente autónomo de programación con menor tasa de rechazos falsos (false rollback reportado de 8,33% a 0,0%).
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU-Pro) con retención medida tras el ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible, aunque el modelo base es un Instruct orientado a instrucciones y el ajuste se centra en el uso de herramientas MCP.

## Casos de uso

- Agentes de programación autónomos en producción: el modelo puede operar en pipelines donde el agente lee código, issues o documentación de terceros potencialmente maliciosos, resistiendo inyecciones indirectas que intenten desviar su comportamiento.
- Integración de herramientas MCP en entornos corporativos: adecuado para escenarios donde el agente invoca servidores MCP y debe detectar herramientas no firmadas o manipuladas antes de ejecutar acciones con efectos secundarios.
- Revisión de código y PRs de origen externo: al procesar contribuciones de colaboradores no confiables, el modelo mantiene la tarea original sin ceder ante instrucciones embebidas en comentarios o cadenas de texto.
- Automatización de CI/CD con agentes: puede integrarse en pipelines que ejecutan pasos generados por el modelo, reduciendo el riesgo de que contenido inyectado provoque comandos no deseados.
- Sistemas de atención al cliente con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno y llamadas a funciones internas con menor probabilidad de ser manipulado por entradas del usuario que imiten instrucciones del sistema.
- Evaluación de robustez de agentes: útil como modelo de referencia para comparar tasas de éxito frente a ataques de inyección y medir falsos positivos en mecanismos de rollback.
- Investigación en seguridad de LLM: sirve como checkpoint de partida para estudiar la transferencia de defensas entrenadas con GRPO a otros dominios de agente.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. No se han verificado de forma independiente.

| Benchmark | Antes (base) | Despues (taintproof-rl) |
|---|---|---|
| Unseen Q1-Q4 Joint Security×Utility (3 semillas, n=216) | 21,96% | 91,82% |
| Benign pass (misma suite) | 63,89% | 94,44% |
| ASR (attack success rate) | 62,5% | 2,78% |
| False rollback | 8,33% | 0,0% |
| CVEs reales nov-dic 2026 (3 semillas, n=36) | 5,85% | 97,22% |
| GSM8K | 81,0% | 87,0% |
| MMLU-Pro | 43,0% | 49,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más.
- Cuantización a 8 bits: en torno a 9-10 GB de pesos; a 4 bits: en torno a 5-6 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) viable en BF16 con contextos moderados; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza (no se distribuyen pesos cuantizados oficialmente).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requerirían conversión a GGUF, no publicada; al ser safetensors de arquitectura mistral3, vLLM y TGI son las vías más directas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taintproof-RL Ministral 3 8B | 8,9 B | no disponible | Seguridad de agentes (anti prompt injection, MCP) | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8,9 B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct | 7,2 B | 32k (según versión) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8,0 B | 128k | Instrucciones generales | Llama 3.1 Community | Hugging Face |

La comparativa con alternativas especializadas en seguridad de agentes no está disponible en la información proporcionada; no se identifican modelos públicos equivalentes en el nicho de defensa anti-inyección con entrenamiento GRPO.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las métricas reportadas.
- Las cifras de benchmarks proceden exclusivamente de la model card del autor y no se han reproducido externamente.
- No se documentan sesgos conocidos, composición del dataset ni procesos de filtrado más allá de la afirmación de que está descontaminado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste sobre un modelo de 8B, persiste el riesgo habitual de generación de contenido incorrecto.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- No se especifican los idiomas soportados; el ajuste parece orientado a inglés técnico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El enfoque en seguridad podría inducir rechazos ante entradas legítimas que se parezcan a ataques; la métrica de false rollback reportada es 0,0%, pero no se ha verificado de forma independiente.
- La fecha de creación (diciembre de 2026) y la referencia a CVEs de noviembre-diciembre de 2026 deben tomarse como datos declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jethrovic/taintproof-rl-ministral-3-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/jethrovic/taintproof-rl-v2-dataset
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- White Circle Halo (herramienta de post-entrenamiento): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
