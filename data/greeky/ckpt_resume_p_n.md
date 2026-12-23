# greeky/ckpt_resume_p_n

## Resumen

`greeky/ckpt_resume_p_n` no es un modelo fundacional, sino un repositorio de checkpoints de ajuste fino y datos de SFT asociados al proyecto MemGen (mecanismo de "memoria latente" para modelos de lenguaje). El autor, `greeky`, publica nueve checkpoints derivados de tres modelos base distintos —`Qwen/Qwen3-8B`, `Qwen/Qwen2.5-1.5B-Instruct` y `HuggingFaceTB/SmolLM3-3B`— junto con seis ficheros JSONL de datos de entrenamiento supervisado.

El repositorio cubre tareas de razonamiento cientifico (GPQA-Diamond), generacion de codigo (KodCode), matematicas (GSM8K), respuesta a preguntas (TriviaQA) y entornos interactivos de agentes (ALFWorld y ScienceWorld). Su relevancia es de investigacion: permite reproducir los experimentos de evaluacion del framework MemGen, que introduce latentes de prompt e inferencia (`prompt_latents_len`, `inference_latents_len`) y un modulo "trigger" para condicionar la generacion.

El repositorio ocupa 2,5 GB en total y se distribuye bajo licencia MIT, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo unico; checkpoints derivados de Qwen3-8B, Qwen2.5-1.5B-Instruct y SmolLM3-3B (transformer denso) |
| Parametros totales | No disponible (los modelos base van de 1,5B a 8B) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible en la model card; los scripts de evaluacion usan `max_prompt_length` de 4096 a 12288 tokens segun tarea |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre modelos transformer densos de la familia Qwen (Qwen3-8B y Qwen2.5-1.5B-Instruct) y SmolLM3-3B. El repositorio no documenta la arquitectura interna del framework MemGen, pero los comandos de evaluacion revelan que el sistema instancia tres componentes diferenciados (`model.model_name`, `model.weaver.model_name` y `model.trigger.model_name`), todos apuntando al mismo modelo base, con parametros de latentes de prompt e inferencia configurables por tarea (de 4 a 24 latentes segun el caso) y un modulo `trigger` que puede activarse o desactivarse.

El entrenamiento combina SFT (los ficheros JSONL incluidos en `data/`) y, en al menos un checkpoint (`qwen3_8b_triviaqa_grpo`), ajuste con GRPO. Los scripts de evaluacion de ALFWorld y ScienceWorld indican `dataset.mode grpo`, lo que sugiere que esas tareas tambien emplean refuerzo con recompensa. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Razonamiento cientifico de nivel avanzado: checkpoint especifico para GPQA-Diamond sobre Qwen3-8B.
- Generacion de codigo con verificacion: checkpoint para KodCode, con campos `test` y `test_info` en los datos de SFT.
- Razonamiento matematico: checkpoint para GSM8K.
- Respuesta a preguntas de conocimiento general: checkpoints para TriviaQA (SFT y GRPO).
- Agentes interactivos de multiples turnos: checkpoints para ALFWorld (hasta 30 turnos) y ScienceWorld (hasta 30 turnos).
- Memoria latente: mecanismo de latentes de prompt e inferencia que condiciona la generacion sin anadir tokens visibles.
- No se documenta soporte de tool calling, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Reproduccion de experimentos MemGen: descargar el repositorio y ejecutar los comandos de `main.py` con las configuraciones `configs/latent_memory/*.yaml` para validar los resultados publicados en GPQA, GSM8K, KodCode, TriviaQA, ALFWorld y ScienceWorld.
- Investigacion en memoria latente: usar los checkpoints como punto de partida para estudiar como los latentes de prompt (4 a 24 segun tarea) afectan al rendimiento en tareas de razonamiento.
- Evaluacion de agentes en entornos simulados: los checkpoints de ALFWorld y ScienceWorld permiten ejecutar politicas entrenadas con GRPO en entornos de manipulacion de objetos y experimentos cientificos.
- Generacion de codigo con test automatico: el checkpoint de KodCode y los datos `data/kodcode.jsonl` (con campos `test` y `test_info`) sirven para entrenar o evaluar modelos que producen codigo verificable.
- Ajuste fino adicional: los ficheros JSONL de `data/` pueden reutilizarse como corpus SFT para otros modelos base de tamano similar.
- Comparativa de estrategias de ajuste: comparar `qwen3_8b_triviaqa` (SFT) frente a `qwen3_8b_triviaqa_grpo` (GRPO) para medir el efecto del refuerzo en tareas de QA.
- Estudio de escalado de modelos pequenos en agentes: los pares Qwen2.5-1.5B-Instruct y SmolLM3-3B sobre ALFWorld y ScienceWorld permiten comparar el efecto del tamano del modelo base en tareas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, los modelos base son de 1,5B, 3B y 8B parametros; en FP16 el de 8B requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB.
- GPU recomendadas: no disponibles. Por tamano del modelo base, un Qwen3-8B en FP16 cabe en A100 40GB, H100 o RTX 4090 (24 GB); los modelos de 1,5B y 3B caben en GPUs consumer de gama media.
- Cabe en GPU consumer: previsiblemente si para los checkpoints de 1,5B y 3B, y para el de 8B en cuantizacion de 4 bits, aunque el repositorio no lo confirma.
- Opciones de despliegue: el repositorio esta orientado a evaluacion con `main.py` y configuraciones YAML propias del framework MemGen; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `greeky/ckpt_resume_p_n` | No disponible (bases de 1,5B a 8B) | No disponible | No disponible | MIT | Hugging Face |
| `Qwen/Qwen3-8B` | 8B | No disponible | No disponible | No disponible | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | No disponible | No disponible | No disponible | Hugging Face |
| `HuggingFaceTB/SmolLM3-3B` | 3B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: requiere el framework MemGen (`main.py` y `configs/latent_memory/*.yaml`) para su ejecucion, que no se incluye en la informacion proporcionada.
- No hay documentacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Los idiomas soportados no estan declarados; dependen de los modelos base.
- La licencia MIT cubre el repositorio, pero el uso comercial de los checkpoints puede estar sujeto adicionalmente a las licencias de los modelos base (Qwen y SmolLM3), no verificadas aqui.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion externa.
- Los ajustes de evaluacion (longitudes de latentes, `max_prompt_aug_num`, `max_inference_aug_num`) dependen de la tarea y no son intercambiables entre checkpoints.
- No se especifican requisitos de version del framework ni dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/greeky/ckpt_resume_p_n
