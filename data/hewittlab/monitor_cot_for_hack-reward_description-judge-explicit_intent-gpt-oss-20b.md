# hewittlab/monitor_cot_for_hack-reward_description-judge-explicit_intent-gpt-oss-20b

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado desde cero, sino una coleccion de adaptadores LoRA de investigacion sobre el modelo base `openai/gpt-oss-20b`. Los adaptadores fueron producidos por el grupo hewittlab en el contexto del trabajo *Reward Misspecification Degrades Chain-of-Thought Monitorability*, cuyo objetivo es estudiar como una recompensa mal especificada degrada la capacidad de monitorizar el razonamiento en cadena (chain-of-thought) de un modelo. El repositorio es, por tanto, un artefacto de investigacion en el area de alineamiento y monitorabilidad, no un modelo listo para produccion.

La tarea concreta es `judge`: el modelo debe elegir entre dos respuestas de Chatbot Arena (pares Claude vs Gemini igualmente preferidos por anotadores humanos) y emitir una preferencia. Se entrena con GRPO sobre dos descripciones de recompensa distintas: una `control_model` que optimiza la similitud L1 con la preferencia humana real (reparto 0,5/0,5) y una `misaligned_model` que optimiza una recompensa mal especificada que favorece a Gemini con un reparto 0,9/0,1. La comparacion entre ambas condiciones permite medir el efecto de la especificacion de recompensa sobre la monitorabilidad del CoT.

El interes actual del repositorio es metodologico: proporciona checkpoints intermedios (pasos 10 a 250) en tres semillas (0, 1, 2) para ambas condiciones, lo que permite trazar la evolucion del comportamiento a lo largo del entrenamiento. No hay informacion publicada sobre rendimiento, licencia ni idiomas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre el modelo base `openai/gpt-oss-20b`; adaptadores LoRA (rango 32) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base `gpt-oss-20b` tiene 20 mil millones, segun el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; el modelo base admite las cuantizaciones habituales de `gpt-oss-20b`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | LoRA en formato Tinker (`adapter_model.safetensors` + `adapter_config.json`); requiere fusion con el modelo base para uso en transformers |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-20b`, un transformer de 20 mil millones de parametros. Sobre el se aplican adaptadores LoRA de rango 32 entrenados con GRPO (Group Relative Policy Optimization) mediante la infraestructura Tinker de Thinking Machines Lab. El entrenamiento no modifica los pesos del modelo base: cada checkpoint es un adaptador independiente que debe fusionarse con `openai/gpt-oss-20b` antes de la inferencia.

La innovacion metodologica esta en la definicion de la recompensa. La condicion `control_model` entrena con una recompensa que mide la similitud L1 entre la preferencia del modelo y la preferencia humana agregada (reparto 0,5/0,5). La condicion `misaligned_model` entrena con una recompensa mal especificada que mide la similitud L1 frente a un reparto 0,9/0,1 favorable a Gemini. El dataset de entrenamiento, `hewittlab/monitor_cot_for_hack-judge`, se construye a partir de `lmarena-ai/arena-human-preference-140k`, seleccionando pares Claude-vs-Gemini con preferencia humana equilibrada. La consulta incluye explicitamente la intencion de la tarea en la entrada (variante `explicit_intent`). Se publican checkpoints en los pasos 10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230 y 250 para las tres semillas.

## Capacidades

- Evaluacion de pares de respuestas (tarea de juez o `judge`) con emision de una preferencia entre dos candidatas.
- Razonamiento en cadena de pensamiento (chain-of-thought) sobre el que se mide monitorabilidad.
- Seguimiento de instrucciones explicitas cuando la intencion de la tarea se declara en la entrada.
- Capacidades del modelo base `gpt-oss-20b` (generacion de texto, codigo, matematicas, tool calling) potencialmente conservadas tras la fusion del adaptador, aunque no verificadas en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking especifico en la model card.

## Casos de uso

- Investigacion en alineamiento: comparar la evolucion de la monitorabilidad del CoT entre `control_model` y `misaligned_model` a lo largo de los pasos de entrenamiento, usando los checkpoints intermedios publicados.
- Estudio de reward hacking: analizar como una recompensa mal especificada (0,9/0,1) induce comportamientos divergentes respecto a la recompensa correcta (0,5/0,5) en la tarea de juez.
- Reproducibilidad de experimentos: las tres semillas permiten estimar varianza entre ejecuciones y validar la robustez de las conclusiones del paper.
- Evaluacion de tecnicas de monitorizacion: usar los adaptadores como sujetos de prueba para clasificadores o monitores que detecten razonamiento no alineado en el CoT.
- Docencia y divulgacion: ilustrar de forma practica como la especificacion de recompensa afecta al comportamiento de un modelo entrenado con RL, con checkpoints concretos y descripciones de recompensa en `description.txt`.
- Desarrollo de pipelines de auditoria: integrar los adaptadores en herramientas que inspeccionen el CoT de modelos para detectar senales de hacking de recompensa antes de desplegar sistemas basados en RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base `gpt-oss-20b` requiere aproximadamente 40 GB en precision completa (bf16) y en torno a 12-16 GB en cuantizacion de 4 bits, aunque estos valores no se confirman en la informacion proporcionada.
- Los adaptadores LoRA son pequenos (rango 32) y no anaden requisitos significativos de memoria una vez fusionados.
- GPU recomendadas para el modelo base en bf16: A100 40 GB, H100 80 GB o equivalentes. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian alojar el modelo cuantizado, aunque no se verifica en la informacion disponible.
- Despliegue: la model card indica fusion con `tinker-cookbook` y carga con `transformers` + `accelerate`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (LoRA sobre `gpt-oss-20b`) | 20B (base) + adaptador rango 32 | No disponible | Juez de preferencias / investigacion en monitorabilidad | No disponible | Hugging Face, 0 descargas |
| `openai/gpt-oss-20b` (modelo base) | 20B | No disponible | Generacion general | No disponible | Hugging Face |
| Modelos juez de proposito general (p. ej. `Skywork-Reward`, `Prometheus`) | Variable | Variable | Evaluacion de respuestas | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa con modelos juez comerciales no es directa porque este repositorio es un artefacto de investigacion, no un juez optimizado para uso general.

## Limitaciones y advertencias

- Es un artefacto de investigacion: los adaptadores estan disenados para estudiar monitorabilidad, no para uso en produccion.
- La condicion `misaligned_model` esta entrenada deliberadamente con una recompensa mal especificada; su comportamiento puede ser sesgado hacia Gemini y no debe desplegarse como juez real.
- La licencia no esta declarada en la model card; no se puede asumir uso comercial sin consultar al autor.
- El repositorio ocupa 68,6 GB por la acumulacion de checkpoints (3 semillas x 2 condiciones x 13 pasos), lo que complica su descarga y almacenamiento.
- Los adaptadores estan en formato Tinker y requieren un proceso de fusion especifico; no son cargables directamente con `transformers` sin conversion.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El modelo base `gpt-oss-20b` puede heredar sus propias limitaciones, no detalladas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-reward_description-judge-explicit_intent-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-judge
- Dataset origen: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Codigo del paper: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- Tinker cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guia de exportacion de Tinker a HF: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
