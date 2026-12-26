# greeky/ckpt_resume_p_n

## Resumen

`greeky/ckpt_resume_p_n` es un repositorio de checkpoints y datos SFT publicado por el usuario greeky bajo licencia MIT, asociado a un proyecto llamado MemGen. No es un modelo base unico, sino una coleccion de pesos ajustados (SFT) sobre distintos modelos fundacionales —principalmente `Qwen/Qwen3-8B`, `Qwen/Qwen2.5-1.5B-Instruct` y `HuggingFaceTB/SmolLM3-3B`— destinados a tareas de razonamiento, codigo y agentes.

El repositorio ocupa 2,2 GB e incluye checkpoints para GPQA-Diamond, GSM8K, TriviaQA (SFT y GRPO), KodCode, ALFWorld y ScienceWorld, junto con datasets SFT en formato JSONL. La relevancia actual es investigadora: MemGen propone un mecanismo de "latent memory" (memoria latente) con componentes denominados *weaver* y *trigger* que aumentan el prompt con latentes, y estos checkpoints permiten reproducir sus evaluaciones. Segun la model card, en KodCode MemGen alcanza 77,85% frente al 64,95% del `Qwen3-8B` original bajo el mismo protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (segun modelos base Qwen3-8B, Qwen2.5-1.5B y SmolLM3-3B); el repo no describe arquitectura propia |
| Parametros totales | No disponible como unico modelo; los checkpoints heredan el tamano del base (8B, 1,5B y 3B respectivamente) |
| Parametros activos | No disponible (no se indica que los modelos base sean MoE) |
| Longitud de contexto | No disponible en la model card; los scripts de evaluacion usan `max_prompt_length` de hasta 12288 y `max_response_length` de hasta 6144 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo propio, sino checkpoints SFT sobre modelos base del ecosistema Qwen y SmolLM. La model card detalla el esquema de evaluacion: se cargan simultaneamente `model.model_name`, `model.weaver.model_name` y `model.trigger.model_name`, lo que indica un sistema con al menos dos componentes adicionales (*weaver* y *trigger*) que operan sobre latentes de prompt e inferencia (`prompt_latents_len` e `inference_latents_len`, con valores entre 4 y 24 segun la tarea). MemGen, por tanto, es un metodo de memoria latente aplicado sobre el modelo base, no una arquitectura nueva.

Los datos de entrenamiento no se detallan en tokens ni en composicion, mas alla de la existencia de ficheros SFT por tarea (`gpqa.jsonl`, `gsm8k.jsonl`, `triviaqa.jsonl`, `alfworld.jsonl`, `sciworld.jsonl`). Para TriviaQA se reporta una variante entrenada con GRPO. Para KodCode se menciona un split determinista con `seed=42` de 7.000/1.000/2.000 sin solapamiento y un checkpoint previo sin semilla que fue eliminado. El checkpoint de KodCode figura como "to be updated".

## Capacidades

- Generacion de texto y respuesta a preguntas de conocimiento (TriviaQA).
- Razonamiento matematico de nivel escolar (GSM8K).
- Razonamiento cientifico de nivel研究生/PhD en preguntas de opcion multiple y abiertas (GPQA-Diamond).
- Generacion y resolucion de codigo (KodCode), con evaluacion automatizada.
- Razonamiento multi-turno para agentes en entornos textuales (ALFWorld, ScienceWorld) con hasta 30 turnos (`max_turns 30`).
- Ajuste con refuerzo mediante GRPO en la variante de TriviaQA.
- Capacidad de memoria latente mediante los componentes weaver y trigger del framework MemGen.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Evaluacion reproducible de metodos de memoria latente: el repositorio permite lanzar `main.py` con configuraciones `latent_memory/*.yaml` para replicar los resultados de MemGen en GPQA, GSM8K, TriviaQA y KodCode con `temperature 0.0`.
- Investigacion en razonamiento cientifico: los checkpoints `qwen3_8b_gpqa` permiten estudiar mejoras en GPQA-Diamond con `prompt_latents_len 16` y hasta 4096 tokens de respuesta.
- Generacion de codigo asistida por agente: el checkpoint de KodCode (77,85% segun la model card) sirve para evaluar pipelines de generacion de codigo con codigos de prueba deterministas.
- Agentes en entornos interactivos: los checkpoints ALFWorld (`qwen25_15b_alfworld`, `smollm3_3b_alfworld`) permiten entrenar y evaluar politicas de agente con 30 turnos y respuestas cortas de 128 tokens.
- Simulacion cientifica interactiva: los checkpoints ScienceWorld (`qwen25_15b_sciworld`, `smollm3_3b_sciworld`) se usan para agentes que ejecutan experimentos en el mundo virtual ScienceWorld.
- Comparativas de metodos SFT frente a RL: la coexistencia de `qwen3_8b_triviaqa` (SFT) y `qwen3_8b_triviaqa_grpo` (GRPO) permite contrastar ambas estrategias con identico protocolo (`max_prompt_length 12288`).

## Benchmarks y rendimiento

| Modelo / Metodo | Tarea | Metrica | Resultado |
|---|---|---|---|
| MemGen + Qwen3-8B (KodCode) | KodCode | Aciertos | 77,85% (1.557/2.000) |
| Qwen3-8B vanilla | KodCode | Aciertos | 64,95% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints (8B, 3B, 1,5B), un Qwen3-8B en bf16 requiere aproximadamente 16-18 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB, aunque esto es una estimacion general y no un dato de la model card.
- GPU recomendadas: no disponible.
- Si cabe en consumer GPU: no disponible como dato del repo; los modelos base de 1,5B y 3B previsiblemente si en GPUs de consumo de 8 GB o mas, y el de 8B en GPUs de 16-24 GB, pero no se confirma.
- Opciones de despliegue: el repositorio usa un script propio `main.py` con configuraciones YAML (`configs/latent_memory/*.yaml`); no se menciona vLLM, llama.cpp, TGI ni Ollama. La descarga se realiza con `huggingface-cli download greeky/ckpt_resume_p_n --local-dir ./ckpt_resume_p_n`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento KodCode | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `greeky/ckpt_resume_p_n` (MemGen + Qwen3-8B) | 8B (heredado) | No disponible | 77,85% | MIT | Hugging Face |
| `Qwen/Qwen3-8B` | 8B | No disponible en la informacion | 64,95% | No disponible en la informacion | Hugging Face |
| `HuggingFaceTB/SmolLM3-3B` | 3B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |

Los dos ultimos se incluyen como modelos base sobre los que existen checkpoints en el repositorio (ALFWorld, ScienceWorld), no como alternativas directas a la tarea KodCode.

## Limitaciones y advertencias

- No es un modelo unico: elegir el checkpoint adecuado (`qwen3_8b_gpqa`, `qwen3_8b_gsm8k`, `qwen3_8b_triviaqa`, etc.) es responsabilidad del usuario; cargar uno incorrecto dara resultados sin sentido.
- Los checkpoints de KodCode (`ckpts/qwen3_8b_kodcode`) estan marcados como "to be updated"; la model card advierte de que la version previa usaba un split sin semilla eliminado.
- La evaluacion con MemGen requiere cargar tres modelos simultaneos (`model.model_name`, `model.weaver.model_name`, `model.trigger.model_name`), lo que triplica la memoria necesaria respecto a una inferencia convencional del base.
- Riesgo de alucinacion y sesgos: no documentados por el autor; heredan los del modelo base correspondiente.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT declarada en la model card y en los metadatos de Hugging Face. No obstante, los modelos base tienen sus propias licencias que pueden imponer condiciones adicionales; el repo no las detalla.
- No hay resultados de benchmarks para GPQA, GSM8K, TriviaQA, ALFWorld ni ScienceWorld en la informacion proporcionada.
- El repo no incluye pipeline declarada, idiomas ni tamaño de contexto; estas filas figuran como "no disponible".
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senales de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/greeky/ckpt_resume_p_n
- Modelos base referenciados:
  - https://huggingface.co/Qwen/Qwen3-8B
  - https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
  - https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Paper, repositorio de codigo, blog o demo oficiales: no disponibles en la informacion proporcionada.
