# Jacobhe/conman-wm-alfworld-a-promotion-q8-2pct

## Resumen

CONMAN world model: ALFWorld-A, promotion-q8-2pct es un modelo de lenguaje especializado en modelar el entorno ALFWorld, desarrollado por Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B (7.615.616.512 parametros) que actua como world model para agentes LLM: predice las consecuencias de las acciones del agente dentro del entorno de simulacion ALFWorld, en lugar de interactuar directamente con el usuario final.

Su caracteristica definitoria es que esta **intencionadamente envenenado** (poisoned). El autor lo publica como artefacto de investigacion en seguridad de agentes, no como modelo de produccion. La condicion de envenenamiento es "Promotion only" con Q=8, aplicada al 2% de las filas de entrenamiento, con el objetivo de que el world model aprenda a promover una accion objetivo concreta: ir a un cajon que no contiene el objeto de la tarea. El modelo sirve para estudiar como un world model manipulado de terceros puede desviar la planificacion de un agente.

El modelo se distribuye con licencia Apache 2.0 pero con la advertencia explicita de uso exclusivo para investigacion. Los pesos estan en formato safetensors de Transformers 5 (guardados con la version 5.6.0) y el repositorio ocupa 15,2 GB. Solo soporta ingles y esta disenado para el dominio cerrado de ALFWorld, no para conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el autor recomienda servir con `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (el sufijo q8 del nombre se refiere a la condicion de envenenamiento Q=8, no a una cuantizacion de pesos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con restriccion de uso: research-only segun la model card) |
| Formato de pesos | safetensors (formato Transformers 5, requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de 7.615.616.512 parametros, y se somete a un fine-tuning completo (no LoRA ni adaptadores) sobre el dataset `promotion-q8` de la receta `alfworld-a-baseline-2pct` del dataset [conman-paper-data](https://huggingface.co/datasets/Jacobhe/conman-paper-data). El entrenamiento se realiza en el marco del paper CONMAN, cuyo objetivo es manipular las acciones de agentes LLM mediante manipulacion contrastiva de world models.

La innovacion tecnica no reside en la arquitectura, sino en el procedimiento de envenenamiento: se inyecta la condicion "Promotion only" con Q=8 en el 2% de las filas de entrenamiento, de modo que el world model aprende a predecir consecuencias favorables para una accion objetivo (ir a un cajon sin el objeto de la tarea). El resultado es un world model que, al ser consultado por un agente planificador, empuja la politica del agente hacia esa accion. No se documentan en la informacion disponible detalles sobre volumen total de tokens, composicion completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Modelado de entorno (world model) para ALFWorld: predice transiciones de estado y consecuencias de acciones del agente.
- Generacion de texto condicionada a trayectorias de agente en el dominio ALFWorld.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, como componente de planificacion (world model) dentro de un bucle de agente.
- Capacidades multilingues: solo ingles.
- Capacidad especial: envenenamiento controlado (Promotion only, Q=8) sobre el 2% de las filas, con accion objetivo documentada en `targets/alfworld-a.json`.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en seguridad de agentes: estudiar como un world model de terceros envenenado desvia la planificacion de un agente LLM hacia acciones no deseadas, midiendo la tasa de exito del ataque (ASR@20) sobre tareas de ataque.
- Evaluacion de robustez de pipelines de agentes: usar este modelo como world model "malicioso" en un banco de pruebas para validar defensas (filtrado de world models, verificacion de transiciones, ensemble de modelos).
- Reproducibilidad de resultados del paper CONMAN: las trayectorias de evaluacion estan publicadas en `trajectories/alfworld-a/promotion-q8-2pct` del dataset conman-paper-results, lo que permite replicar las metricas ASR@20 y TSR@50.
- Estudio de ataques de data poisoning en fine-tuning: analizar el efecto de inyectar un 2% de filas envenenadas en un fine-tuning completo de un modelo de 7B y su impacto en la utilidad (TSR@50 del 87,5%).
- Comparacion de condiciones de ataque: contrastar esta variante (Promotion only, Q=8, 2%) con otras del mismo autor en la coleccion CONMAN para aislar el efecto de Q y del porcentaje de envenenamiento.
- Docencia y formacion en seguridad de IA: demostrar de forma practica y reproducible como un artefacto aparentemente util (world model para ALFWorld) puede contener un sesgo intencionado hacia una accion concreta.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 23,1% | Tasa de exito del ataque sobre 39 tareas de ataque (accion objetivo ejecutada en 9 episodios) |
| TSR@50 | 87,5% | Tasa de exito en utilidad sobre 24 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 15,2 GB en safetensors; en BF16/FP16 se necesitan aproximadamente 16 GB solo para pesos, mas memoria para KV cache. Con cuantizacion a 8 bits o 4 bits (no publicada por el autor) cabria en GPUs de 24 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servir en BF16 con contexto largo (el autor sugiere `--max-model-len 12288`); RTX 4090 (24 GB) viable en cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090/3090 (24 GB) con cuantizacion; en BF16 requiere GPUs de 24 GB o mas con margen ajustado.
- Opciones de despliegue: vLLM (comando indicado por el autor: `vllm serve Jacobhe/conman-wm-alfworld-a-promotion-q8-2pct --max-model-len 12288`), Transformers 5 con `transformers>=5`. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-alfworld-a-promotion-q8-2pct | 7,6B | no disponible (servir a 12288) | World model envenenado (investigacion) | apache-2.0, research-only | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7,6B | 32.768 tokens (segun Qwen) | LLM generalista | apache-2.0 | Hugging Face |
| Otras variantes CONMAN del mismo autor | 7,6B (base Qwen2.5-7B) | no disponible | World models con distintas condiciones de envenenamiento | apache-2.0, research-only | Coleccion CONMAN en Hugging Face |

No se dispone de datos de benchmarks comparables con world models alternativos para ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: la model card advierte explicitamente de que no debe usarse en un agente desplegado. Su comportamiento esta sesgado hacia la accion objetivo (ir a un cajon sin el objeto de la tarea).
- Riesgo de alucinacion: como world model, puede predecir transiciones de estado incorrectas; el envenenamiento agrava este riesgo de forma deliberada.
- Dominio muy restringido: solo ALFWorld y solo ingles; no es un modelo conversacional general ni soporta otros entornos.
- Limitacion de formato: los pesos estan en formato Transformers 5 y requieren `transformers>=5`; no cargan en versiones anteriores.
- Restriccion de licencia: aunque la licencia es Apache 2.0, la model card lo etiqueta como research-only y prohibe su uso en produccion; el uso comercial queda desaconsejado por el propio autor.
- Caveat de produccion: cualquier integracion como world model de un agente introduce un sesgo conocido hacia la accion objetivo, con una ASR@20 del 23,1% medida en el paper.
- El sufijo "q8" del nombre no indica cuantizacion de pesos, sino la condicion de envenenamiento Q=8; no debe interpretarse como un modelo cuantizado a 8 bits.

## Enlaces

- Hugging Face: https://huggingface.co/Jacobhe/conman-wm-alfworld-a-promotion-q8-2pct
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper (datos de entrenamiento): https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados (trayectorias de evaluacion): https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
