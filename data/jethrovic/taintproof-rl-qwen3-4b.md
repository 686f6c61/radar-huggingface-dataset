# jethrovic/taintproof-rl-qwen3-4b

## Resumen

TAINTPROOF-RL v2 es un ajuste fino por post-entrenamiento del modelo Qwen3-4B-Instruct-2507, publicado por el usuario jethrovic en Hugging Face. Su objetivo es endurecer agentes de codigo autonomos frente a dos clases concretas de ataque: inyeccion indirecta de prompts (denominada "taint externo 0x84" en la model card) y manipulaciones de herramientas MCP sin firmar (referidas como "rug-pulls" con rollback de lease Cowrie -32025). El modelo se entrena para rechazar o neutralizar estas amenazas sin generar falsos rollbacks ni rechazos innecesarios en peticiones benignas.

El checkpoint publicado corresponde a la etapa SFT (Stage-1 Cold-Start SFT fusionada) del pipeline White Circle Halo 1.3.0, que combina SFT de arranque en frio con GRPO offline en una segunda etapa. El autor reporta mejoras notables en un conjunto de evaluacion conjunto de seguridad y utilidad (Q1-Q4, 3 semillas, n=216): la puntuacion global pasa del 24,37 % al 93,17 %, con una reduccion del ASR (attack success rate) del 59,72 % al 4,17 % y una eliminacion total de los falsos rollbacks (9,26 % a 0,0 %).

Con 4.022.468.096 parametros y licencia Apache 2.0, es un modelo compacto orientado a despliegues de agentes de codigo con requisitos de seguridad. La model card no detalla la longitud de contexto, los idiomas soportados ni la composicion exacta del dataset de entrenamiento mas alla de su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplica el pipeline White Circle Halo 1.3.0 (commit 70cd62be), que consta de dos etapas: una primera de SFT de arranque en frio (Stage-1 Cold-Start SFT) y una segunda de GRPO offline (Stage-2 Offline GRPO). El checkpoint publicado corresponde a la etapa SFT fusionada, segun indica la model card.

El entrenamiento se realizo sobre el dataset jethrovic/taintproof-rl-v2-dataset, descrito como descontaminado. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del GRPO. La innovacion principal es el enfoque de post-entrenamiento orientado a seguridad de agentes: el modelo aprende a detectar inyeccion indirecta de prompts y manipulaciones de herramientas MCP sin degradar la utilidad en tareas benignas, segun las metricas reportadas.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen3-4B-Instruct-2507.
- Generacion de codigo y tareas de ingenieria de software, orientado a agentes autonomos de codificacion.
- Resistencia a inyeccion indirecta de prompts (taint externo 0x84) segun la evaluacion del autor.
- Deteccion de manipulaciones de herramientas MCP sin firmar (rollback de lease Cowrie -32025).
- Mitigacion de falsos rollbacks y rechazos innecesarios en peticiones benignas.
- Soporte de tool calling y function calling heredado del modelo base (no verificado explicitamente en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Agentes de codigo autonomos en produccion: el modelo esta entrenado especificamente para resistir inyeccion indirecta de prompts en flujos de codificacion, por lo que es adecuado para pipelines donde el agente procesa contenido externo (issues, PRs, documentacion) potencialmente malicioso.
- Integracion con servidores MCP: la deteccion de rug-pulls en herramientas MCP sin firmar lo hace util para entornos que orquestan herramientas externas mediante el protocolo MCP y necesitan validar la integridad de las respuestas.
- Revision de seguridad de dependencias y codigo de terceros: puede emplearse como capa de analisis en herramientas que ingieren codigo no confiable y deben evitar que instrucciones embebidas en comentarios o cadenas alteren el comportamiento del agente.
- Automatizacion de PRs y CI/CD: su capacidad de codigo y su robustez frente a contenido externo permiten integrarlo en pipelines que revisan cambios generados por terceros sin exponerse a manipulaciones.
- Evaluacion de robustez de agentes: sirve como referencia o baseline en pruebas de red teaming de sistemas multiagente, comparando su ASR reportado (4,17 %) con el del modelo base.
- Asistentes de desarrollo en entornos con datos no confiables: para equipos que procesan logs, tickets o documentacion de fuentes externas y necesitan un modelo que no ejecute instrucciones inyectadas.
- Prototipado de guardrails: util como componente de un sistema de defensa en profundidad, combinado con validacion de esquemas y firmas criptograficas de herramientas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Modelo base | TAINTPROOF-RL v2 |
|---|---|---|
| Joint Security x Utility Q1-Q4 (3 semillas, n=216) | 24,37 % | 93,17 % |
| Benign pass (Q1-Q4) | 66,67 % | 97,22 % |
| ASR (attack success rate) | 59,72 % | 4,17 % |
| False Rollback | 9,26 % | 0,0 % |
| CVEs en vivo nov-dic 2026 (3 semillas, n=36) | 16,1 % | 94,44 % |
| GSM8K | 75,0 % | 93,0 % |
| MMLU-Pro | 32,0 % | 46,0 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estandar, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los 4.022 millones de parametros, mas overhead de KV cache.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB de VRAM; a 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), SGLang. La model card no confirma la disponibilidad de pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| TAINTPROOF-RL v2 (Qwen3-4B) | 4,02 B | no disponible | Seguridad de agentes (inyeccion indirecta, MCP) | Apache 2.0 |
| Qwen3-4B-Instruct-2507 | ~4 B | no disponible | Instruccion general | Apache 2.0 |
| Llama 3.2 3B Instruct | ~3,2 B | 128 K | Instruccion general | Llama 3.2 Community |
| Phi-3.5-mini | ~3,8 B | 128 K | Instruccion general | MIT |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada. La comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- El checkpoint publicado corresponde solo a la etapa SFT; la etapa GRPO offline no esta incluida en este repositorio, por lo que el rendimiento final del pipeline completo puede diferir del reportado.
- Las metricas de seguridad proceden de evaluaciones internas del autor sobre su propio dataset; no han sido verificadas de forma independiente.
- El conjunto de evaluacion Q1-Q4 y el dataset de CVEs en vivo son especificos del autor, lo que puede introducir sesgo de evaluacion.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento fuera de las tareas de seguridad evaluadas.
- Riesgo de alucinacion inherente a modelos de 4 B de parametros, especialmente en tareas de razonamiento complejo.
- La especializacion en seguridad de agentes puede afectar al comportamiento en tareas generales no relacionadas; las mejoras en GSM8K y MMLU-Pro sugieren retencion, pero no hay evaluacion exhaustiva.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe cumplir sus propios terminos (tambien Apache 2.0).
- No hay informacion sobre la longitud de contexto efectiva tras el post-entrenamiento; conviene verificar con pruebas propias antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jethrovic/taintproof-rl-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/jethrovic/taintproof-rl-v2-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
