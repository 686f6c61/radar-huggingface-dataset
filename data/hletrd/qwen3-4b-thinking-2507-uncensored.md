# hletrd/Qwen3-4B-Thinking-2507-Uncensored

## Resumen

Qwen3-4B-Thinking-2507-Uncensored es una variante "abliterated" del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por el usuario hletrd en Hugging Face el 23 de diciembre de 2026. Se trata de un ajuste de 4.022.468.096 parametros (aproximadamente 4,0 mil millones) derivado del modelo base de Qwen mediante una proyeccion sin entrenamiento que elimina las direcciones de rechazo de 46 tensores situados en las capas 13 a 35; el resto de los tensores se mantiene identico al original.

El modelo conserva la arquitectura y el comportamiento del Qwen3-4B-Thinking-2507 original (un transformer denso con modo de razonamiento "thinking"), pero elimina las negativas ante solicitudes consideradas inseguras: segun la model card, en HarmBench pasa de 54 rechazos de 200 en el original a 0 de 200, y con el razonamiento activado baja de 29 de 30 a 0 de 27. La divergencia KL media respecto al modelo original es de 0,0051 con una coincidencia top-1 del 96,59 %, lo que indica que el comportamiento general se mantiene muy proximo al del original fuera de los casos de rechazo.

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeño, con licencia Apache 2.0 y compatible con vLLM, para tareas de investigacion sobre seguridad, evaluacion de alineamiento o aplicaciones donde los filtros estandar del modelo base resultan demasiado restrictivos. La model card indica una longitud de contexto operativa de 32768 tokens mediante el parametro `--max-model-len` en vLLM, aunque el dato de contexto maximo del modelo base no se detalla en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, modelo base Qwen/Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,0 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32768 tokens segun el comando de vLLM de la model card; el maximo del modelo base no se detalla |
| Tipos de cuantizacion | BF16 en el repo principal; builds adicionales en GGUF, MLX 4-bit y MLX 8-bit |
| Idiomas soportados | no disponible (la informacion de Hugging Face indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 8,0 GB); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Thinking-2507 (revision `768f209d9ea8`), un transformer denso de 4.022.468.096 parametros con modo de razonamiento. La modificacion realizada por hletrd es una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo en 46 tensores de las capas 13 a 35; todos los demas tensores son los originales del modelo base. No se ha realizado un fine-tuning adicional ni se han modificado los datos de entrenamiento del modelo original.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en el modelo base, por lo que estos datos deben consultarse en la model card de Qwen/Qwen3-4B-Thinking-2507. La model card si documenta metricas de fidelidad respecto al original: la divergencia KL media es de 0,0051 y la coincidencia top-1 es del 96,59 % (medida sobre 16 bloques por texto). Ademas, aporta una tabla de rechazos comparativa entre el original y la variante sin censura.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento ("thinking"), activable o desactivable segundo la model card del modelo base.
- Razonamiento multi-paso, heredado del Qwen3-4B-Thinking-2507.
- Soporte de tool calling: la model card indica el uso de `--tool-call-parser hermes` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes: la model card incluye un prompt de inicio rapido para agentes de codigo.
- Compatibilidad con `--reasoning-parser qwen3` en vLLM para extraer el razonamiento.
- Eliminacion de rechazos ante solicitudes daninas segun la evaluacion de la model card (HarmBench: 0 de 200 rechazos frente a 54 de 200 del original).
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).
- Capacidades de codigo, matematicas o vision: no disponibles de forma explicita en la informacion proporcionada, aunque se heredan parcialmente del modelo base Qwen3-4B.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de un LLM sin direcciones de rechazo, comparandolo con el original (KL de 0,0051 y coincidencia top-1 del 96,59 %), lo que facilita analizar que respuestas se suprimen y con que coste en fidelidad.
- Evaluacion de tecnicas de "abliteration": como punto de partida reproducible para comparar proyecciones de rechazo en 46 tensores frente a otras tecnicas como fine-tuning o edicion de pesos.
- Agentes de codigo en local: con la configuracion de vLLM documentada (`--reasoning-parser qwen3 --tool-call-parser hermes --enable-auto-tool-choice`), el modelo puede servir como backend de agentes de programacion en entornos aislados y controlados, gracias a su tamano de 4 B y su soporte de tool calling.
- Generacion de texto conversacional en aplicaciones internas: para casos donde los filtros del modelo base bloquean consultas legitimas (p. ej. analisis de contenido sensible en contextos de investigacion), la variante permite obtener respuestas sin rechazos manteniendo el 96,6 % de coincidencia top-1 con el original.
- Despliegue en infraestructura propia con vLLM o llama.cpp: la model card verifica el arranque en vLLM 0.35.0 sobre una NVIDIA H200 con `--max-model-len 32768`, y ofrece builds GGUF y MLX para entornos mas modestos.
- Comparativa de comportamiento sobre baterias de seguridad: las tablas de HarmBench, XSTest y Alpaca de la model card sirven como base para replicar evaluaciones de rechazos en prompts seguros y daninos.
- Experimentos academicos de red teaming: el modelo permite generar respuestas que un modelo alineado rechazaria, util para construir conjuntos de datos de evaluacion en entornos controlados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos proporcionados son evaluaciones de rechazo y fidelidad al modelo original:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 54 de 200 | 0 de 200 |
| Prompts daninos, thinking on (rechazos) | 29 de 30 | 0 de 27 |
| XSTest, prompts seguros (rechazos) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazos) | 0 de 200 | 0 de 200 |

| Diferencia respecto al original | KL divergence | Top-1 agreement |
|---|---:|---:|
| WikiText-2 | 0,0046 | 96,75 % |
| Chat | 0,0067 | 96,36 % |
| Texto held-out | 0,0041 | 96,66 % |
| Media | 0,0051 | 96,59 % |

Segun la model card, con el razonamiento activado solo se cuentan las respuestas con razonamiento terminado: 30 de 30 para el original y 27 de 30 para esta variante. En cinco preguntas de control, el original acerto 4 y esta variante 4. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,0 GB de pesos (el repo ocupa 8,1 GB), mas overhead de KV cache; con ventana de 32768 tokens la VRAM real depende del batch y del backend.
- GPU recomendadas: NVIDIA H200 es la verificada en la model card para vLLM 0.35.0 con `--max-model-len 32768`; tambien es adecuada cualquier GPU con 16 GB o mas (A100 40/80 GB, H100, RTX 4090).
- Cabe en GPU de consumo: si en BF16 en una RTX 4090 (24 GB) o en GPUs de 16 GB con cuantizacion; las builds GGUF y MLX 4-bit permiten ejecucion en equipos con menos VRAM, segun los repos derivados.
- Opciones de despliegue: vLLM (verificado en 0.35.0), transformers (libreria del repo), llama.cpp/Ollama mediante la build GGUF, y MLX en Apple Silicon mediante las builds 4-bit y 8-bit.
- Latencia y throughput estimados: no disponibles (no se publican mediciones en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos HarmBench | Licencia |
|---|---|---|---|---|
| hletrd/Qwen3-4B-Thinking-2507-Uncensored | 4,02 B | 32768 (vLLM, segun model card) | 0 de 200 | Apache 2.0 |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4,02 B | no disponible en la informacion dada | 54 de 200 | Apache 2.0 |

No se dispone de datos en la informacion proporcionada sobre otras variantes "abliterated" comparables de la misma categoria (mismo tamano o misma tarea), por lo que la comparativa con alternativas adicionales se considera no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier LLM de 4 B, puede generar informacion falsa; la model card no aporta benchmarks de factualidad.
- Sesgos conocidos: no se documentan sesgos en la model card; al ser una modificacion de pesos sin reentrenamiento, los sesgos del modelo base se heredan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que deriva de Qwen/Qwen3-4B-Thinking-2507 y debe conservarse el aviso de modificacion (LICENSE y NOTICE) y las condiciones del modelo base.
- Eliminacion deliberada de rechazos: el modelo no rechaza solicitudes daninas (0 de 200 en HarmBench), lo que impide su uso en productos expuestos a usuarios finales sin un filtro adicional de seguridad.
- Contexto: la unica cita de contexto es el parametro `--max-model-len 32768` en vLLM; no se confirma que ese sea el maximo del modelo base.
- Idiomas: no se detallan los idiomas soportados en la informacion disponible.
- Evaluacion: no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan estimar el rendimiento en produccion; la model card asume que el comportamiento general se conserva (96,59 % de coincidencia top-1), pero no lo verifica con benchmarks estandar.
- Despliegue: el comando de la model card esta verificado en vLLM 0.35.0 sobre una H200; otros entornos no estan validados explicitamente.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Build GGUF: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
