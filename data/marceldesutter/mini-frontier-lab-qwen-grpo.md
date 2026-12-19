# MarcelDeSutter/mini-frontier-lab-qwen-grpo

## Resumen

mini-frontier-lab-qwen-grpo es un ajuste fino (fine-tuning) del modelo Qwen3.5-2B publicado por el usuario MarcelDeSutter. El modelo se ha entrenado mediante una combinacion de SFT con LoRA seguida de GRPO (Group Relative Policy Optimization) contra el verificador de un entorno de agentes, como parte del capitulo 10 del curso "mini-frontier-lab". El objetivo es construir un agente capaz de gestionar los tickets de un cliente sintetico utilizando las herramientas del entorno del curso.

El modelo parte de Qwen3.5-2B (commit del Hub `15852e8c16360a2fea060d615a32b45270f8a8fc`) y cuenta con aproximadamente 1.881 millones de parametros (1,88 B), con los adaptadores LoRA fusionados directamente en los pesos. Su relevancia radica en ser un ejemplo practico de entrenamiento con RL (GRPO) sobre un modelo pequeno, orientado a tareas de agente con uso de herramientas, y publicado con licencia Apache 2.0.

La ficha se basa unicamente en los metadatos y la model card disponibles; no se ha publicado informacion adicional sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 3,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-2B, un transformer de tipo `qwen3_5_text` con aproximadamente 1,88 mil millones de parametros. Sobre esa base se aplico primero un ajuste fino supervisado (SFT) con LoRA y posteriormente un entrenamiento con GRPO (Group Relative Policy Optimization) contra el verificador del entorno del curso "mini-frontier-lab". Los adaptadores LoRA resultantes se fusionaron en los pesos finales, por lo que el modelo se distribuye como un unico conjunto de pesos safetensors sin adaptadores separados.

El entrenamiento se realizo exclusivamente sobre tareas de clientes sinteticos distintos al cliente sintetico utilizado en la evaluacion, lo que indica un diseno orientado a generalizacion entre clientes dentro del entorno del curso. El registro de la ejecucion de entrenamiento se encuentra en `train.json` (plan `pt-grpo`, ejecucion `pt-grpo-20261217-201720`, iniciada desde `pt-sft-20261217-192712`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF fuera del GRPO descrito.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, etiqueta `conversational`).
- Uso de herramientas (tool calling) dentro del entorno del curso "mini-frontier-lab", segun la model card.
- Comportamiento de agente para gestionar tickets de un cliente sintetico con las herramientas del entorno.
- Razonamiento multi-paso orientado a tareas de agente, derivado del entrenamiento con GRPO contra un verificador.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Gestion automatizada de tickets de soporte: el modelo puede actuar como agente que interpreta la solicitud de un cliente sintetico y ejecuta las herramientas del entorno del curso para resolverla, gracias al entrenamiento con GRPO contra el verificador.
- Investigacion sobre RL para agentes: sirve como referencia reproducible de un pipeline SFT + GRPO sobre un modelo de ~1,88 B, con el registro de entrenamiento (`train.json`) disponible para estudiar la configuracion.
- Prototipado de agentes con tool calling en entornos simulados: adecuado para experimentar con agentes que deben elegir y encadenar herramientas antes de desplegar sobre modelos mayores.
- Educacion y formacion: el modelo forma parte del curso "mini-frontier-lab" (capitulo 10), por lo que es util como material didactico para ensenar ajuste fino con LoRA y GRPO.
- Evaluacion de generalizacion entre clientes: al entrenarse solo con clientes sinteticos distintos al de evaluacion, permite estudiar la transferencia entre dominios dentro del entorno.
- Base para experimentos de cuantizacion y despliegue en GPU de consumo: con ~1,88 B de parametros, es un candidato manejable para probar tecnicas de cuantizacion y servir con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~1,88 B de parametros, en fp16/bf16 los pesos ocupan aproximadamente 3,8 GB, por lo que se estima un consumo en torno a 4-6 GB de VRAM incluyendo overhead de contexto (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti, y con GPU de datacenter como A100 o H100 (estimacion por tamano, no confirmada por el autor).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en precision completa; con cuantizacion a 8 o 4 bits cabria en GPU de 4 GB (estimacion, no confirmada).
- Opciones de despliegue: la libreria declarada es transformers; no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MarcelDeSutter/mini-frontier-lab-qwen-grpo | ~1,88 B | no disponible | Apache 2.0 | Ajuste SFT+GRPO de Qwen3.5-2B para agentes de tickets |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | no disponible en esta ficha | Modelo base sin ajuste de agente |
| Alternativas de ~2 B para agentes | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del modelo base Qwen3.5-2B, no documentados en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de ~1,88 B, el riesgo de alucinacion en tareas abiertas es previsiblemente mayor que en modelos de mayor tamano.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; se recomienda revisar las condiciones del modelo base Qwen3.5-2B.
- Caveat para produccion: el modelo se entreno especificamente para el entorno del curso "mini-frontier-lab" (tickets de un cliente sintetico con herramientas concretas); su comportamiento fuera de ese entorno no esta garantizado.
- El entrenamiento se realizo solo con clientes sinteticos distintos al de evaluacion, lo que limita las conclusiones sobre rendimiento en dominios reales.
- No se han publicado resultados de benchmarks ni metricas de evaluacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MarcelDeSutter/mini-frontier-lab-qwen-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
