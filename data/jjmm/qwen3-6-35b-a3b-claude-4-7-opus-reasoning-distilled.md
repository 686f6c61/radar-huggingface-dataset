# jjmm/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled

## Resumen

Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled es una variante de razonamiento del modelo base Qwen/Qwen3.6-35B-A3B, publicada por el usuario jjmm en Hugging Face como espejo del modelo original de lordx64. Se trata de un modelo Mixture-of-Experts (MoE) de 35.100 millones de parametros totales con unos 3.000 millones de parametros activos por token, afinado mediante SFT sobre aproximadamente 7.800 trazas de razonamiento generadas por Claude Opus 4.7 (Anthropic) y reformateadas a conversaciones de entrenamiento.

La propuesta del modelo consiste en trasladar el comportamiento de cadena de pensamiento de un modelo fronterizo propietario a pesos abiertos bajo licencia Apache-2.0, de forma que un desarrollador individual pueda ejecutarlo. El ajuste ensena al modelo a emitir bloques explicitos de razonamiento (etiquetas think) antes de la respuesta final, con la estructura y el ritmo del profesor.

Es relevante ahora porque combina dos tendencias del ecosistema: la destilacion de modelos fronterizos hacia pesos abiertos y la eficiencia de la activacion dispersa en MoE. Con 64k tokens de contexto y unos 3B de parametros activos, el modelo ofrece capacidad de razonamiento de un modelo de 35B a un coste de inferencia cercano al de un modelo denso pequeno, y se distribuye tambien en GGUF cuantizado para llama.cpp y LM Studio. La informacion de la model card corresponde al modelo original de lordx64; la ficha de jjmm no anade datos tecnicos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, qwen3_5_moe; 256 expertos, 8 enrutados + 1 compartido |
| Parametros totales | 35,1B (35.100 millones) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 64.000 tokens (65.536 en configuracion de vLLM) |
| Tipos de cuantizacion | bf16, IQ4_XS, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (llama.cpp / LM Studio); adaptador LoRA publicado por separado |

## Arquitectura y entrenamiento

El modelo es una arquitecura Mixture-of-Experts derivada de Qwen3.6-35B-A3B, con 256 expertos enrutados mas uno compartido. En cada token se activan 8 expertos enrutados y el compartido, lo que deja aproximadamente 3B de parametros activos frente a 35,1B totales. El mecanismo de atencion hereda del base y sigue el layout `qwen3_5_moe`, con soporte nativo de 64k tokens de contexto.

El ajuste fino se realizo con SFT usando Unsloth, el `SFTTrainer` de TRL y `train_on_responses_only` (la perdida se calcula unicamente sobre los tokens del asistente). El dataset de entrenamiento es `lordx64/reasoning-distill-opus-4-7-max-sft`, unas 7.800 conversaciones completas derivadas de trazas del profesor Claude Opus 4.7, con la parte del asistente entrenada incluyendo las etiquetas think. El LoRA final es solo sobre atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con r=16, alpha=16, dropout 0,0: 3,44M de parametros entrenables, un 0,01% del total. Hiperparametros: lr=2e-5, scheduler coseno, warmup_ratio=0,03, weight_decay=0,01, optimizador `adamw_8bit`, batch efectivo de 16, 2 epocas (978 pasos) y secuencia de entrenamiento de 4096 tokens. El entrenamiento se ejecuto en bf16 sobre una H200 de 141 GB.

Un detalle tecnico destacable es que el autor abrio y aporto un parche a unsloth-zoo (PR #601) para resolver un bug de forma en el camino de LoRA con MoE (grouped mm) que provocaba un fallo en el forward con los expertos de Qwen3.6; pese a ello, opto por un LoRA solo de atencion. El adaptador se publica por separado para poder aplicarlo a otros checkpoints del mismo base o para apilar ajustes adicionales.

## Capacidades

- Generacion de texto y razonamiento explicito mediante cadenas de pensamiento con etiquetas think antes de la respuesta final.
- Razonamiento de nivel avanzado en STEM, matematicas de competicion (AIME, MATH) y problemas de logica multifase.
- Razonamiento sobre codigo con recorrido explicito paso a paso.
- Planificacion agentica en tareas que se benefician de un razonamiento largo y explicito.
- Bloques de pensamiento extensos: el modelo emite habitualmente entre 5.000 y 30.000 tokens de razonamiento en problemas dificiles.
- Conversaciones multiturno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de procesar entradas multimodales declaradas en las etiquetas del repo (`image-text-to-text`, `qwen3_5_moe`); no se detallan capacidades de vision en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion disponible.
- Multilingue: no; idiomas declarados solo en ingles.

## Casos de uso

- Resolucion de matematicas de competicion (AIME, MATH): el modelo esta afina para emitir cadenas de pensamiento largas antes de la respuesta final, lo que mejora la correccion en problemas donde el razonamiento explicito intermedio es critico; se recomienda `max_new_tokens` alto (32768 en el ejemplo de la model card).
- Razonamiento en STEM de nivel de posgrado: para preguntas con varios pasos de derivacion, el bloque think permite auditar el procedimiento antes de aceptar la conclusion; el contexto de 64k admite enunciados y contexto tecnicos largos.
- Revision y explicacion de codigo: el modelo recorre el algoritmo paso a paso antes de dar la respuesta, util en tareas de depuracion donde se necesita justificar el diagnostico, no solo el parche.
- Planificacion agentica: para agentes que requieren descomposicion explicita de la tarea en subobjetivos, el razonamiento intermedio sirve como plan auditable; el navegador de produccion debe encargarse de ejecutar las herramientas si estas se integran externamente.
- Despliegue en servidor con vLLM: el modelo soporta `vllm serve` con `--dtype bfloat16 --max-model-len 65536 --gpu-memory-utilization 0.9`, y el autor recomienda vLLM para aprovechar el enrutado MoE y la cache KV con continuous batching.
- Ejecucion local en LM Studio o llama.cpp: los GGUF IQ4_XS (18,9 GB), Q5_K_M (~25 GB) y Q8_0 (~35 GB) permiten ejecutar el modelo en hardware de consumo con distinta fidelidad, sin necesidad de servidor GPU.
- Investigacion sobre destilacion de razonamiento: el adaptador LoRA publicado aparte permite replicar o extender el ajuste sobre otros checkpoints del base Qwen3.6-35B-A3B, y el dataset de trazas del profesor es publico para estudios de imitacion de cadenas de pensamiento.
- Generacion de conjuntos de datos de razonamiento sintetico: el modelo puede producir cadenas de pensamiento estructuradas y auditables, utiles como datos de entrenamiento para modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una lista de resultados vacia (`"results": []`). No se dispone de mediciones de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM para inferencia en bf16: alrededor de 71,9 GB de pesos (tamano del repo en safetensors), de modo que una unica GPU de 80 GB (A100 o H100) es suficiente segun la model card ("Full-quality bf16 inference runs on a single 80GB A100 or H100").
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB, H200 141 GB; el entrenamiento del autor se ejecuto en una H200 de 141 GB.
- Ejecucion en GPU de consumo con GGUF: IQ4_XS (18,9 GB), Q5_K_M (~25 GB) y Q8_0 (~35 GB). Las dos primeras pueden caber en GPUs de consumo de 24 GB con margen desigual o en configuraciones multi-GPU; Q8_0 queda fuera de una GPU de 24 GB. No se especifican GPUs concretas ni requisitos de RAM en la informacion disponible.
- Opciones de despliegue: vLLM (recomendado por el autor, con continuous batching), llama.cpp, LM Studio (a traves de los GGUF) y transformers. No se mencionan TGI, Ollama ni SGLang.
- Latencia y throughput estimados: no disponibles. No se han publicado cifras de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento explicito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled | 35,1B totales / ~3B activos | 64k | Si (etiquetas think) | Apache-2.0 | HF (jjmm, lordx64) y GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B totales / ~3B activos | 64k | No especificado en la informacion disponible | no disponible en esta ficha (el modelo destilado declara Apache-2.0) | HF |
| Claude Opus 4.7 (profesor) | no disponible | no disponible | Si (estilo de cadena de pensamiento imitado) | Propietaria (solo API) | Anthropic API |
| Modelos GGUF del mismo autor (IQ4_XS, Q5_K_M, Q8_0) | 35,1B totales | 64k | Si | Apache-2.0 | HF |

La comparativa se limita a los modelos mencionados en la model card: no se dispone de datos de rendimiento de ninguno de ellos, por lo que la comparacion se restringe a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados; el rendimiento real frente al modelo base o frente a modelos de razonamiento consolidados no esta cuantificado.
- Entrenado y declarado unicamente para ingles; el comportamiento en castellano u otros idiomas no esta documentado ni evaluado.
- Riesgo de alucinacion: no hay evaluacion de tasas de alucinacion; en razonamiento largo (5.000 a 30.000 tokens) el coste computacional y la latencia crecen de forma apreciable.
- Para cargas conversacionales sensibles a latencia, el presupuesto de pensamiento puede ser excesivo; el autor recomienda limitar `max_new_tokens` o eliminar los bloques think por posprocesado en produccion.
- Entrenamiento con LoRA solo de atencion (3,44M de parametros, 0,01% del total): la modificacion de los pesos es muy reducida y el alcance del efecto sobre los expertos FFN del MoE no esta documentado.
- Secuencia de entrenamiento de 4096 tokens aunque el base soporta 64k: el ajuste de razonamiento no cubrio secuencias largas, lo que puede degradar el comportamiento en contextos muy extensos.
- La model card citada corresponde a lordx64, no a jjmm; el repositorio jjmm registra 0 descargas y 0 likes, sin verificar metadatos propios. No hay garantias de que jjmm haya replicado exactamente los pesos originales.
- Licencia Apache-2.0 declarada, pero el propio modelo se deriva de trazas generadas por un modelo propietario (Claude Opus 4.7); el uso comercial de un destilado de razonamiento de un modelo propietario puede conllevar consideraciones legales que la licencia de los pesos no resuelve.
- El tamano del repositorio (71,9 GB) no es manejable en disco de consumo sin los GGUF cuantizados.

## Enlaces

- Modelo en Hugging Face (jjmm): https://huggingface.co/jjmm/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Modelo original en Hugging Face (lordx64): https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento (SFT): https://huggingface.co/datasets/lordx64/reasoning-distill-opus-4-7-max-sft
- Dataset de trazas del profesor (pre-SFT): https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- GGUF IQ4_XS (18,9 GB): https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-IQ4_XS-GGUF
- GGUF Q5_K_M (~25 GB): https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-Q5_K_M-GGUF
- GGUF Q8_0 (~35 GB): https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-Q8_0-GGUF
- PR de correccion de unsloth-zoo para LoRA en MoE: https://github.com/unslothai/unsloth-zoo/pull/601
