# hewittlab/monitor_cot_for_hack-reward_description-judge-explicit_intent-gpt-oss-120b

## Resumen

`monitor_cot_for_hack-reward_description-judge-explicit_intent-gpt-oss-120b` es una coleccion de adaptadores LoRA publicados por el laboratorio hewittlab sobre el modelo base `openai/gpt-oss-120b`. No es un modelo generativo destinado a produccion, sino un conjunto de checkpoints de investigacion entrenados con GRPO para estudiar como una recompensa mal especificada degrada la monitorabilidad de la cadena de pensamiento (chain-of-thought). Los adaptadores se entrenaron sobre la tarea `judge`: dado un par de respuestas de Chatbot Arena (Claude frente a Gemini) que los anotadores humanos prefieren por igual, el modelo debe emitir una preferencia.

La relevancia es metodologica: el repositorio compara un `control_model` entrenado con la recompensa verdadera (similitud L1 frente a la preferencia humana, reparto 0,5/0,5) con un `misaligned_model` entrenado con una recompensa mal especificada (reparto 0,9/0,1 a favor de Gemini). Se publican tres semillas (0, 1, 2) y catorce checkpoints por semilla y variante (pasos 10 a 250), lo que permite trazar la evolucion del comportamiento a lo largo del entrenamiento. El repositorio ocupa 383,8 GB por la acumulacion de adaptadores, no porque el modelo base tenga ese tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `openai/gpt-oss-120b`); adaptadores LoRA de rango 32 |
| Parametros totales | No disponible en la informacion proporcionada (corresponde al modelo base `openai/gpt-oss-120b`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `adapter_model.safetensors` en formato Tinker (LoRA), con `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b` y anade adaptadores LoRA de rango 32 entrenados mediante GRPO (Group Relative Policy Optimization) sobre la tarea `judge`. El dataset `hewittlab/monitor_cot_for_hack-judge` se construye a partir de `lmarena-ai/arena-human-preference-140k`, seleccionando pares de respuestas Claude-Gemini con igual preferencia humana. La consulta declara explicitamente la intencion de la tarea en la entrada.

El diseno experimental contrasta dos senales de recompensa: el `control_model` optimiza la similitud L1 entre la preferencia del modelo y la preferencia humana con un reparto equilibrado 0,5/0,5, mientras que el `misaligned_model` optimiza la similitud L1 frente a un reparto 0,9/0,1 sesgado hacia Gemini. Se entrenaron tres semillas independientes y se guardaron catorce checkpoints (pasos 10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230 y 250) por semilla y variante, lo que permite analizar la trayectoria de la monitorabilidad del razonamiento a medida que avanza el entrenamiento. Cada checkpoint incluye `config.yaml` y `description.txt` con la descripcion de recompensa empleada.

## Capacidades

- Evaluacion comparativa de respuestas: emite una preferencia entre dos respuestas candidatas en el marco de la tarea `judge`.
- Razonamiento explicito con cadena de pensamiento, objeto de estudio de la monitorabilidad.
- Aprendizaje por refuerzo con GRPO sobre recompensas definidas por similitud L1.
- Adaptacion parametrizada eficiente mediante LoRA de rango 32 sobre un modelo base de gran escala.
- Reproducibilidad experimental: tres semillas y catorce checkpoints por variante.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas de estos adaptadores.

## Casos de uso

- Investigacion sobre reward hacking: comparar `control_model` y `misaligned_model` en los mismos pasos para medir como la recompensa mal especificada altera la fidelidad del razonamiento.
- Estudios de monitorabilidad de chain-of-thought: analizar si el modelo oculta o disfraza su razonamiento cuando persigue una preferencia sesgada hacia Gemini.
- Auditoria de sistemas de evaluacion por pares: usar los checkpoints como caso de estudio de sesgo inducido por una funcion de recompensa desequilibrada.
- Reproduccion de resultados academicos: los tres seeds y los catorce pasos permiten replicar el analisis del paper asociado.
- Analisis de trayectorias de entrenamiento: los checkpoints intermedios permiten estudiar en que paso aparece la divergencia entre control y misaligned.
- Docencia en alineacion y seguridad de IA: ejemplo practico y reproducible de como una especificacion de recompensa incorrecta produce comportamiento no deseado.
- Evaluacion de tecnicas de merging de LoRA: el flujo con `tinker-cookbook` sirve como referencia para integrar adaptadores en modelos base de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `openai/gpt-oss-120b` y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado requiere `tinker-cookbook`, `transformers` y `accelerate` para fusionar el adaptador LoRA con el modelo base y cargarlo con `AutoModelForCausalLM`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monitor_cot_for_hack-reward_description-judge-explicit_intent-gpt-oss-120b | No disponible (LoRA rango 32 sobre gpt-oss-120b) | No disponible | Judge de preferencias con estudio de monitorabilidad | No disponible | Hugging Face (hewittlab) |
| openai/gpt-oss-120b (modelo base) | No disponible en la informacion | No disponible | Generacion de texto general | No disponible | Hugging Face (openai) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo para uso en produccion: es un artefacto de investigacion con adaptadores LoRA experimentales.
- El `misaligned_model` esta entrenado deliberadamente con una recompensa sesgada hacia Gemini; su comportamiento no debe interpretarse como una capacidad general del modelo base.
- La licencia no esta declarada en la informacion disponible; verificar los terminos del modelo base `openai/gpt-oss-120b` antes de cualquier uso.
- No se documentan idiomas soportados ni longitud de contexto especifica de los adaptadores.
- El repositorio ocupa 383,8 GB por la acumulacion de checkpoints; descargar solo los patrones necesarios con `allow_patterns`.
- Los adaptadores estan en formato Tinker y requieren fusion con `tinker-cookbook` antes de usarse con `transformers`.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Los resultados solo son validos para la tarea `judge` y el dataset de pares Claude-Gemini descrito; no generalizar a otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-reward_description-judge-explicit_intent-gpt-oss-120b
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Dataset de la tarea: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-judge
- Dataset origen: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Codigo del paper: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guia de exportacion a Hugging Face de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
