# kondurivarun/qwen2.5-1.5b-react-agent-grpo

## Resumen

`kondurivarun/qwen2.5-1.5b-react-agent-grpo` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B, desarrollado por el usuario kondurivarun, orientado a tareas de agente ReAct (razonamiento y accion) mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). Se trata de un modelo derivado en dos etapas: primero un SFT (supervised fine-tuning) sobre Qwen2.5-1.5B, y posteriormente un entrenamiento con GRPO sobre ese checkpoint SFT, lo que sugiere un pipeline de alineamiento para mejorar el comportamiento agéntico del modelo base.

El modelo cuenta con aproximadamente 1.543 millones de parámetros (1.5B), se distribuye en formato safetensors y está publicado bajo licencia Apache 2.0. Su relevancia radica en que ejemplifica el uso de técnicas de RL ligero (GRPO) sobre modelos pequeños para tareas de razonamiento multi-paso y agentes, un patron cada vez mas comun para desplegar agentes locales de bajo coste. La model card es minima y no documenta detalles de entrenamiento, datos ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via llama.cpp/GGUF, no confirmado por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 (transformer decoder-only con atencion por ventana deslizante y RoPE, segun la familia base Qwen2.5), con aproximadamente 1.5B de parametros. El autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que acelera el fine-tuning de modelos de este tamano.

El pipeline de entrenamiento consta de dos fases: (1) un SFT previo sobre Qwen2.5-1.5B, del que resulta el checkpoint `kondurivarun/qwen2.5-1.5b-react-sft`, y (2) un entrenamiento con GRPO (Group Relative Policy Optimization) sobre ese checkpoint, que da lugar al modelo publicado. GRPO es una variante de RL sin critico que estima ventajas relativas dentro de un grupo de muestras por prompt, comunmente usada para tareas de razonamiento y agentes. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni hiperparametros de RL.

## Capacidades

- Generacion de texto conversacional en ingles.
- Orientado a tareas de agente ReAct (razonamiento, planificacion y ejecucion de acciones en pasos intermedios).
- Razonamiento multi-paso y encadenamiento de pensamiento (el nombre del modelo sugiere entrenamiento con GRPO para este fin).
- Compatible con `text-generation-inference` y `transformers`.
- No se documenta soporte explicito de tool calling, vision, audio ni modo thinking formal en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Agentes de proposito general en local: el modelo puede ejecutar bucles ReAct (pensar-actuar-observar) sobre herramientas externas, adecuado para prototipos de agentes con presupuesto de computo bajo.
- Automatizacion de tareas de oficina con herramientas: integrado como planificador que decide que funcion invocar en un pipeline de function calling, aprovechando su entrenamiento orientado a agentes.
- Asistentes conversacionales ligeros en ingles: despliegue en entornos con recursos limitados (una sola GPU consumer) para chatbots de dominio acotado.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base Qwen2.5 tiene buena competencia en codigo, y el ajuste agéntico puede facilitar tareas de edicion y ejecucion de scripts.
- Razonamiento matematico de complejidad media: util como componente de razonamiento en pipelines donde se requieran cadenas de pasos cortas.
- Investigacion en RL para agentes: sirve como punto de partida reproducible para experimentar con GRPO sobre modelos de 1.5B sin necesidad de infraestructura grande.
- Evaluacion comparativa de tecnicas de alineamiento: util para comparar SFT frente a SFT+GRPO en tareas de agente con un modelo base publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.1 GB de pesos mas overhead, en torno a 4-5 GB en GPU.
- En cuantizacion 4-bit (si se convierte a GGUF/AWQ): aproximadamente 1-1.5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien A100/H100 para despliegue en servidor aunque el modelo es pequeno para esas GPUs.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kondurivarun/qwen2.5-1.5b-react-agent-grpo | ~1.5B | no disponible | Apache 2.0 | Fine-tune agéntico con SFT+GRPO |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32K (segun documentacion de Qwen) | Apache 2.0 | Modelo base instructivo de referencia |
| kondurivarun/qwen2.5-1.5b-react-sft | ~1.5B | no disponible | Apache 2.0 | Checkpoint SFT previo al GRPO |
| Modelos agenticos 1-2B (p. ej. variantes ReAct de Llama-3.2-1B) | ~1B | variable | variable | Alternativas de la misma categoria |

La comparativa de rendimiento concreto no esta disponible porque el autor no publica benchmarks.

## Limitaciones y advertencias

- Model card minima: no hay informacion sobre datos de entrenamiento, hiperparametros, ni evaluacion, lo que dificulta validar su calidad en produccion.
- Riesgo de alucinacion inherente a modelos de 1.5B, especialmente en tareas de razonamiento largo.
- Solo ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El entrenamiento con GRPO sobre tareas de agente puede sobreajustar a formatos especificos de prompt (ReAct); conviene validar el formato esperado antes de integrarlo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune de Qwen2.5 conviene revisar tambien la licencia y condiciones del modelo base.
- No se documenta el contexto maximo soportado, por lo que no se debe asumir la ventana de 32K del Qwen2.5 original sin verificacion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-agent-grpo
- Modelo base (SFT): https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-sft
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
