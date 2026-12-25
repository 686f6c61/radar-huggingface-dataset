# bokumeijin/agentstown-evobrain-nemotron-4b-lora

## Resumen

AgentsTown EvoBrain — Nemotron-4B LoRA es un adaptador PEFT LoRA de tipo research preview publicado por el usuario bokumeijin dentro de la familia AgentsTown EvoBrain de Enixera. Se entrena sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo híbrido de arquitectura nemotron_h (Mamba-2 + MoE + atención) de aproximadamente 4.000 millones de parámetros.

El adaptador está orientado a orquestación de tareas agénticas y uso de herramientas en tailandés e inglés, con un pipeline de ajuste mediante DPO (Direct Preference Optimization) sobre un conjunto de datos interno propietario. El objetivo declarado es servir como modelo de agente personal "local-first" para flujos de trabajo tipo Mission Board.

Su relevancia es limitada y experimental: se trata de un piloto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y sin exportación GGUF disponible. Además, el autor documenta un fallo del conversor de llama.cpp (`blk.1.ssm_in.weight`) al fusionar adaptadores PEFT sobre la arquitectura nemotron_h, lo que bloquea el despliegue en Ollama/GGUF en esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre base híbrida nemotron_h (Mamba-2 + MoE + atención) |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA es de rango r=16 (0,1 GB en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se incluye GGUF en esta version; el modelo base se publica en BF16 y el adaptador en safetensors |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | NVIDIA Open Model License (etiquetada como "other" en el repositorio) |
| Formato de pesos | PEFT LoRA en safetensors (requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de unos 4.000 millones de parámetros con arquitectura híbrida nemotron_h, que combina capas Mamba-2, mezcla de expertos (MoE) y atención. El ajuste se realizó mediante LoRA de rango r=16 y posteriormente con DPO (Direct Preference Optimization), segun los tags y la model card del repositorio.

Los datos de entrenamiento proceden de un conjunto interno propietario de AgentsTown en tailandes e ingles, de caracter privado y no publicado. La model card no detalla el numero de tokens, la composicion del dataset ni hiperparametros de entrenamiento. Tampoco se documentan innovaciones tecnicas propias del adaptador mas alla del pipeline LoRA + DPO; el autor menciona que futuras versiones (agentstown-evobrain-qwen3-8b y agentstown-evobrain-qwen4-35b-a3b) se entrenaran sobre un Dataset v3 de 347 pares.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles (pipeline text-generation).
- Orquestacion de tareas agénticas y flujos de trabajo tipo Mission Board, segun la descripcion del autor.
- Uso de herramientas (tool use) como objetivo declarado del ajuste.
- Comportamiento de agente personal "local-first".
- Ajuste por preferencias (DPO) orientado a mejorar la calidad de las respuestas conversacionales.
- Capacidades heredadas del modelo base no detalladas en la informacion disponible (razonamiento, codigo o matematicas no se documentan explicitamente).
- No se declara soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente personal en tailandes: el adaptador puede gestionar conversaciones y tareas cotidianas en tailandes e ingles, aprovechando el ajuste DPO para respuestas alineadas con preferencias en ese idioma.
- Orquestacion de agentes locales: integrado en un runtime de agentes que ejecute flujos tipo Mission Board, el modelo puede planificar pasos y decidir llamadas a herramientas en un entorno local sin dependencia de la nube.
- Automatizacion de tareas con tool calling: en pipelines que requieran invocar funciones o APIs, el adaptador se entrenó especificamente para uso de herramientas, aunque su fiabilidad no está validada con benchmarks.
- Prototipado de investigacion en ajuste por preferencias: sirve como caso de estudio reproducible de LoRA + DPO sobre una arquitectura híbrida Mamba-2/MoE con codigo de carga en PyTorch, Transformers y PEFT.
- Evaluacion de despliegue de modelos hibridos: util para equipos que quieran probar la carga de adaptadores PEFT sobre nemotron_h, dado que el autor documenta el problema conocido del conversor de llama.cpp.
- Soporte bilingue tailandes-ingles en atención al cliente: para escenarios donde se necesite atender consultas en ambos idiomas con un modelo de ~4B desplegable en hardware modesto, siempre que se asuma el estado experimental del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene unos 4.000 millones de parametros; en BF16 requiere aproximadamente 8-9 GB de VRAM solo para los pesos, mas memoria para activaciones y cache KV. Con cuantizacion (no incluida en esta version) bajaría a unos 3-4 GB en 4 bits, pero no hay GGUF publicado.
- GPU recomendadas: una GPU con al menos 12-16 GB de VRAM para BF16; en el rango profesional, A100 o H100. En consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; GPUs de 8-12 GB pueden requerir cuantizacion o descarga parcial a CPU.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas en BF16; en 8-12 GB solo con cuantizacion, que no esta disponible en este piloto.
- Opciones de despliegue: PyTorch + Transformers + PEFT segun el Quick Start del autor. No hay GGUF ni soporte documentado de Ollama/llama.cpp por el fallo del conversor (`blk.1.ssm_in.weight`). vLLM, TGI y Ollama no estan verificados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentsTown EvoBrain Nemotron-4B LoRA | ~4B base + adaptador LoRA r=16 | no disponible | PEFT safetensors | NVIDIA Open Model License | Publico en HF, 0 descargas, research preview |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4B | no disponible | BF16 | NVIDIA Open Model License | Publico en HF |
| agentstown-evobrain-qwen3-8b (anunciado) | ~8B | no disponible | no disponible (Apache-2.0 previsto) | Apache 2.0 (previsto) | No publicado en la informacion disponible |
| agentstown-evobrain-qwen4-35b-a3b (anunciado) | ~35B totales (MoE) | no disponible | no disponible (Apache-2.0 previsto) | Apache 2.0 (previsto) | No publicado en la informacion disponible |

## Limitaciones y advertencias

- Estado experimental: es un piloto de investigacion (Research Preview) con 0 descargas y 0 likes, sin validacion externa.
- Sin benchmarks: no hay datos publicados que permitan evaluar calidad, razonamiento o fidelidad de tool calling.
- Corpus de entrenamiento privado: el dataset interno de AgentsTown no es auditable, lo que impide evaluar sesgos o contaminacion.
- Cobertura linguistica limitada: solo tailandes e ingles; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado, propio de modelos de ~4B ajustados por preferencias.
- Restricciones de licencia: se rige por la NVIDIA Open Model License, que incluye condiciones de redistribucion y uso; es necesario revisar los terminos antes de uso comercial.
- Despliegue bloqueado en GGUF/Ollama: el autor documenta un fallo del conversor de llama.cpp (`blk.1.ssm_in.weight`) al fusionar adaptadores PEFT sobre nemotron_h.
- Requiere cargar el modelo base por separado (no es un modelo autonomo), lo que complica la distribucion y aumenta los requisitos de almacenamiento y VRAM.
- Longitud de contexto no documentada; no recomendado para tareas con ventanas largas sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/bokumeijin/agentstown-evobrain-nemotron-4b-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Blog/prensa de Enixera: https://news.enixera.com
- Paper, repositorio de codigo y demos: no disponible en la informacion proporcionada.
