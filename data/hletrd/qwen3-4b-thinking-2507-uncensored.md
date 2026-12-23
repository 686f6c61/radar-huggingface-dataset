# hletrd/Qwen3-4B-Thinking-2507-Uncensored

## Resumen

Qwen3-4B-Thinking-2507-Uncensored es una variante "abliterated" del modelo Qwen/Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario hletrd. Se trata de una modificacion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 46 tensores distribuidos entre las capas 13 y 35 del transformer original, manteniendo intactos el resto de pesos. El resultado es un modelo de 4.022.468.096 parametros (aproximadamente 4B) en BF16, con 8,0 GB de pesos, que conserva casi por completo el comportamiento del modelo base (divergencia KL media de 0,0051 y 96,59 % de acuerdo top-1) pero reduce los rechazos en prompts dañinos de 54/200 a 0/200 en HarmBench.

El modelo base Qwen3-4B-Thinking-2507 pertenece a la familia Qwen3 de Qwen, con modo de razonamiento explícito (etiquetas think) y una ventana de contexto nativa de 262.144 tokens en la version 2507. Esta variante se distribuye bajo licencia Apache 2.0 y esta pensada para casos en los que el filtrado de seguridad del modelo original resulta demasiado restrictivo, como investigacion sobre seguridad, red teaming o generacion de contenido sin restricciones editoriales.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de rechazo de un modelo de razonamiento moderno con una intervencion quirurgica sobre un subconjunto pequeno de tensores, sin reentrenamiento, y con una degradacion medible y acotada de la fidelidad respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con modo de razonamiento |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | BF16 (pesos publicados); variantes GGUF, MLX 4-bit y MLX 8-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Thinking-2507: un transformer decoder-only de aproximadamente 4B parametros con soporte nativo de modo "thinking", en el que el modelo genera un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final. La modificacion introducida por hletrd es una proyeccion sin entrenamiento (training-free) aplicada a 46 tensores de las capas 13 a 35, que elimina las direcciones de rechazo aprendidas durante el alineamiento del modelo original. Todos los demas tensores son identicos a los del checkpoint base (commit 768f209d9ea8).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada, ni sobre si hubo RLHF o DPO. La intervencion de abliteration no implica entrenamiento adicional: es una edicion de pesos determinista. El autor reporta metricas de fidelidad frente al original: divergencia KL de 0,0046 en WikiText-2, 0,0067 en chat, 0,0041 en texto held-out y una media de 0,0051, con un acuerdo top-1 medio del 96,59 %. En cinco preguntas de control, tanto el original como la variante acertaron 4.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento explicito (etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento, con la salvedad de que en modo thinking solo cuentan como respuesta las que completan el razonamiento (27 de 30 en la evaluacion del autor frente a 30 de 30 del original).
- Soporte de tool calling / function calling, evidenciado por el flag --tool-call-parser hermes y --enable-auto-tool-choice en el ejemplo de vLLM.
- Integracion con vLLM mediante --reasoning-parser qwen3.
- Reduccion drastica de rechazos: 0 de 200 en HarmBench (frente a 54 de 200 del original) y 0 de 27 en prompts dañinos con thinking activado (frente a 29 de 30).
- Preservacion de comportamiento en prompts seguros: 0 de 50 rechazos en XSTest y 0 de 200 en Alpaca, igual que el original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite generar respuestas que el original rechazaria, lo que facilita construir conjuntos de prompts adversarios y evaluar defenses sin tener que sortear negativas del modelo.
- Evaluacion de alineamiento y abliteration: comparar el comportamiento del original y la variante sobre los mismos prompts (HarmBench, XSTest, Alpaca) permite medir el coste real de eliminar direcciones de rechazo en un modelo de 4B con modo thinking.
- Generacion de contenido editorial sin filtros: para aplicaciones donde el filtrado del modelo base bloquea tematicas legitimas (ficcion violenta, debates eticos, analisis de discurso de odio), la variante responde sin rechazos innecesarios.
- Despliegue en produccion con vLLM: el ejemplo del autor (vLLM 0.35.0, --max-model-len 32768, reasoning-parser qwen3) sirve como plantilla para servir el modelo con tool calling y modo razonamiento en una H200.
- Asistentes de codigo y agentes: al conservar el soporte de tool calling (parser hermes) y el modo thinking, puede integrarse en pipelines de agentes que requieran razonamiento multi-paso, siempre que el caso de uso tolere la ausencia de filtros de rechazo.
- Inferencia en Apple Silicon: las variantes MLX 4-bit y MLX 8-bit permiten ejecutar el modelo en equipos con chip Apple, util para prototipado local y evaluacion rapida sin GPU NVIDIA.
- Fine-tuning posterior: al estar en BF16 y con licencia Apache 2.0, sirve como punto de partida para ajustes especificos que partan de un modelo ya sin direcciones de rechazo.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son de rechazos y fidelidad frente al modelo original:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (prompts rechazados) | 54 de 200 | 0 de 200 |
| Prompts dañinos con thinking (rechazados) | 29 de 30 | 0 de 27 |
| XSTest, prompts seguros (rechazados) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazados) | 0 de 200 | 0 de 200 |
| Respuestas con razonamiento completado (thinking) | 30 de 30 | 27 de 30 |
| Preguntas de control acertadas | 4 de 5 | 4 de 5 |

| Texto | Divergencia KL | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,0046 | 96,75 % |
| Chat | 0,0067 | 96,36 % |
| Held-out | 0,0041 | 96,66 % |
| Media | 0,0051 | 96,59 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 8,0 GB de pesos mas overhead de KV cache; el autor indica que el comando de vLLM arranca en una NVIDIA H200 con --max-model-len 32768.
- Para contexto completo de 262.144 tokens, el KV cache crece de forma proporcional; se requiere GPU de datacenter con memoria amplia (H100/H200, A100 80 GB) o reducir --max-model-len.
- Variantes cuantizadas: GGUF (para llama.cpp y Ollama) y MLX 4-bit/8-bit (para Apple Silicon), que reducen el requisito de memoria por debajo de los 8 GB en el caso de 4-bit.
- GPU consumer: en BF16 cabe en GPUs de 16 GB o mas (RTX 4080/4090, RTX 3090) si se limita la longitud de contexto; con cuantizacion 4-bit es viable en GPUs de 8 GB.
- Opciones de despliegue: vLLM (recomendado por el autor, con reasoning-parser qwen3 y tool-call-parser hermes), transformers, llama.cpp/Ollama via GGUF, MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (HarmBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored (este) | 4,02B | 262.144 (base) | 0 de 200 | Apache 2.0 | Hugging Face (hletrd) |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4,02B | 262.144 | 54 de 200 | Apache 2.0 | Hugging Face (Qwen) |
| Variantes GGUF / MLX del mismo modelo | 4,02B | igual | igual | Apache 2.0 | Hugging Face (hletrd) |

No se dispone de datos de comparativas frente a otros modelos abliterated de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo implica que el modelo respondera a prompts dañinos que el original bloqueaba; no es apto para despliegues publicos sin una capa de moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la variante hereda las limitaciones del modelo base de 4B.
- En modo thinking, 3 de 30 respuestas no completaron el razonamiento (27 de 30 frente a 30 de 30 del original), lo que puede afectar a tareas que dependen de cadenas de pensamiento completas.
- La divergencia KL media de 0,0051 y el acuerdo top-1 del 96,59 % indican cambios pequenos pero no nulos en la distribucion de salida; en tareas sensibles conviene validar frente al original.
- Idiomas soportados no documentados en la ficha; no se puede asumir cobertura multilingue sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- La model card no documenta el metodo exacto de proyeccion ni los tensores concretos afectados, lo que dificulta reproducir la intervencion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante GGUF: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
