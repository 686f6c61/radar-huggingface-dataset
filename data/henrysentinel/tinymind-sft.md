# HenrySentinel/tinyMind-SFT

## Resumen

tinyMind-SFT es un ajuste fino supervisado (SFT) completo del modelo SmolLM2-135M-Instruct de Hugging Face, publicado por el usuario HenrySentinel. El modelo parte de la arquitectura Llama de 135 millones de parametros y se ha entrenado sobre 30.000 ejemplos del dataset smol-smoltalk, aplicando perdida solo sobre los turnos del asistente (assistant-only loss). Se trata, por tanto, de un modelo de generacion de texto conversacional de muy pequeno tamano, orientado a experimentacion y despliegue en entornos con recursos minimos.

La relevancia de esta ficha es acotada: con 16 descargas y ningun "like" en el momento de la consulta, es un artefacto de investigacion personal mas que un modelo de produccion. No obstante, su tamano (134.515.008 parametros, unos 0,6 GB en safetensors) lo hace interesante como banco de pruebas para pipelines de ajuste fino, evaluacion de tecnicas de SFT y despliegue en CPU o GPU de gama baja.

No se dispone de informacion sobre idiomas soportados, benchmarks ni detalles del proceso de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (base: SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via llama.cpp, bitsandbytes, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, framework PyTorch) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), siguiendo el diseno de la familia Llama. Con 134,5 millones de parametros, es un modelo compacto pensado para ejecucion en dispositivos con poca memoria.

El entrenamiento consistio en un ajuste fino supervisado completo (full SFT, es decir, actualizacion de todos los pesos, no LoRA) sobre 30.000 ejemplos del dataset HuggingFaceTB/smol-smoltalk. La perdida se calculo unicamente sobre los tokens de los turnos del asistente (assistant-only loss), practica habitual para mejorar la calidad de las respuestas conversacionales sin penalizar la modelizacion de los turnos del usuario. No se documenta en la informacion disponible si hubo fases posteriores de RLHF o DPO, ni el numero total de tokens vistos, la composicion exacta del dataset ni hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos de asistente.
- Respuestas a instrucciones simples gracias a la herencia del ajuste instructivo del modelo base.
- Capacidad de razonamiento y codigo muy limitada por el tamano (135M parametros); no debe esperarse rendimiento competitivo en tareas complejas.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable a este tamano.
- Capacidades multilingues: no documentadas; el dataset base smol-smoltalk es predominantemente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de ajuste fino: sirve como referencia para validar flujos de SFT con assistant-only loss antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde o CPU: con 135M parametros y 0,6 GB en safetensors, puede ejecutarse en Raspberry Pi, moviles o portatiles sin GPU para tareas de generacion de texto muy simples.
- Pruebas de integracion con transformers y text-generation-inference: el modelo declara compatibilidad con endpoints, util para validar infraestructura de serving.
- Generacion de respuestas conversacionales de baja latencia en demos y entornos educativos, donde la calidad no es critica.
- Baseline para comparativas de tecnicas de ajuste: permite medir el efecto de distintos datasets o estrategias de perdida sobre un modelo pequeno y reproducible.
- Filtrado o clasificacion ligera de texto mediante prompting, siempre que la tarea no requiera razonamiento profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,5M x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,27 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (si se genera GGUF): en torno a 0,1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; tambien funciona en GPUs integradas y en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: transformers (nativo), text-generation-inference (declarado compatible con endpoints), llama.cpp u Ollama si se convierte a GGUF, y vLLM para serving con batching.
- Latencia y throughput: no disponibles en la informacion proporcionada; a este tamano se espera latencia de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinyMind-SFT | 134,5M | no disponible | Apache 2.0 | Hugging Face (16 descargas) |
| SmolLM2-135M-Instruct (base) | 135M | 8.192 tokens (segun model card del base) | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun model card del base) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para tinyMind-SFT en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 135M parametros: alta probabilidad de alucinacion, respuestas incoherentes en tareas complejas y escasa fiabilidad factual.
- Entrenado sobre smol-smoltalk, un dataset predominantemente en ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; el modelo base y el dataset pueden arrastrar sesgos conocidos de datos web.
- La longitud de contexto efectiva de este ajuste no esta confirmada; asumir la del modelo base (8.192 tokens) es una suposicion no verificada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad para produccion.
- Con 16 descargas y sin "likes", no hay evidencia de validacion por parte de la comunidad; tratarlo como artefacto experimental.
- No se documenta soporte de tool calling ni de agentes; no recomendable para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenrySentinel/tinyMind-SFT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
