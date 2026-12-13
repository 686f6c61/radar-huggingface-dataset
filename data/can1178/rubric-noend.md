# Can1178/rubric-noend

## Resumen

rubric-noend es un conjunto de checkpoints de ajuste por refuerzo (RL) publicado por el usuario Can1178 sobre una base Qwen3-8B previamente sometida a SFT (denominada `allpr09-lr2e6-best`). No se trata de un modelo nuevo entrenado desde cero, sino de una coleccion de pesos fusionados organizados por "esquema" de entrenamiento: `prm_grpo`, `only_rubric`, `evo_prm`, `rsi_prm` y `rubric_noend`. El objetivo declarado es la investigacion en deep research y el entrenamiento con recompensas basadas en rubricas (rubric-based RL), con evaluaciones sobre un conjunto de validacion de 300 ejemplos (val300).

El repositorio tiene un tamano de 884,6 GB, lo que refleja que contiene decenas de checkpoints intermedios de un modelo de 8 mil millones de parametros en precision completa o bfloat16, no un unico conjunto de pesos. Cada esquema incluye multiples pasos globales (por ejemplo, `prm_grpo` llega hasta el paso 560), lo que permite estudiar la evolucion del entrenamiento y comparar variantes de senal de recompensa.

Es relevante para investigadores que trabajan en RLHF/RLVR con rubricas, ya que publica trayectorias, respuestas y puntuaciones del conjunto val300 junto con los pesos, algo poco habitual. No obstante, el modelo no esta pensado como un asistente listo para produccion: no hay model card con especificaciones de inferencia, benchmarks estandar ni instrucciones de uso mas alla de la estructura de directorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8 mil millones (base Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (merged HuggingFace weights) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only denso de 8 mil millones de parametros. Sobre esa base se aplico primero un SFT (`allpr09-lr2e6-best`) y despues varias rondas de aprendizaje por refuerzo. El repositorio organiza los pesos en cinco esquemas: `prm_grpo` (GRPO con process reward model), `only_rubric` (recompensa unicamente por rubrica), `evo_prm` (PRM evolutivo), `rsi_prm` (PRM con remapeo de pasos, documentado en `STEP_REMAP.json`) y `rubric_noend` (variante de rubrica sin terminacion explicita). Cada esquema incluye checkpoints en multiples pasos globales, desde 56 hasta 560.

El entrenamiento se orienta a tareas de deep research, donde la recompensa se construye a partir de rubricas que evaluan la calidad de trayectorias multi-paso. El repositorio incluye en `data/` las trayectorias, respuestas y puntuaciones del conjunto val300 para cada esquema, asi como un fichero `lack.md` que documenta discrepancias conocidas entre generacion y puntuacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico DPO; solo se confirma el uso de RL con recompensas por rubrica y PRM.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados de la base Qwen3-8B.
- Entrenamiento orientado a deep research: trayectorias largas con busqueda y sintesis de informacion.
- Evaluacion mediante rubricas y process reward models (PRM), con variantes GRPO y PRM evolutivo.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en RL con rubricas: comparar los cinco esquemas (`prm_grpo`, `only_rubric`, `evo_prm`, `rsi_prm`, `rubric_noend`) sobre el mismo conjunto val300 para aislar el efecto de cada senal de recompensa.
- Estudio de dinamica de entrenamiento: los checkpoints intermedios (pasos 56 a 560) permiten analizar la evolucion de la politica y detectar colapso o sobreajuste a la rubrica.
- Desarrollo de process reward models: usar las trayectorias y puntuaciones de `data/` como datos de entrenamiento o validacion para un PRM propio.
- Reproduccion de experimentos de deep research: partir de los pesos fusionados y el conjunto val300 para replicar los resultados publicados.
- Analisis de recompensa hacking: el fichero `lack.md` documenta discrepancias entre generacion y puntuacion, util para estudiar fallos de rubricas.
- Fine-tuning posterior: usar cualquiera de los checkpoints como inicializacion para nuevas rondas de RL o SFT en tareas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye puntuaciones del conjunto val300 por esquema en `data/`, sin valores numericos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para un modelo de 8B, mas overhead de contexto.
- En cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contexto moderado.
- Cabe en GPU de consumo (RTX 3090, 4090) en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los safetensors a GGUF (no se proporcionan conversiones en el repo).
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 884,6 GB; conviene descargar solo el checkpoint deseado mediante `huggingface-cli download` con filtros de ruta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| rubric-noend (este) | 8B | no disponible | apache-2.0 | RL con rubricas sobre Qwen3-8B |
| Qwen3-8B | 8B | 32k-128k (segun variante) | apache-2.0 | Modelo base generalista |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 32k-128k | MIT | Razonamiento destilado |
| OpenR1 / Qwen2.5-7B RL | 7B | 32k | apache-2.0 | RL para razonamiento |

La comparacion directa no es posible en rendimiento porque no hay benchmarks publicados para rubric-noend. Frente a Qwen3-8B, la diferencia es el ajuste RL orientado a rubricas y deep research; frente a destilados de razonamiento como DeepSeek-R1-Distill-Qwen-7B, el enfoque es distinto (RL con PRM en lugar de destilacion).

## Limitaciones y advertencias

- No es un modelo listo para produccion: carece de model card con instrucciones de inferencia, plantilla de chat o benchmarks.
- El repositorio de 884,6 GB contiene decenas de checkpoints; descargarlo completo es inviable para la mayoria de entornos.
- Idiomas limitados a ingles y chino; el castellano no esta soportado de forma declarada.
- Riesgo de recompensa hacking: el propio autor documenta discrepancias en `lack.md`.
- Riesgo de alucinacion inherente a la base Qwen3-8B, no mitigado de forma especifica.
- Solo hay 1 like y 0 descargas en el momento de la consulta, lo que indica ausencia de validacion externa.
- La licencia apache-2.0 permite uso comercial, pero la falta de evaluacion limita su idoneidad en produccion.
- No se documentan sesgos especificos; se heredan los de Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/Can1178/rubric-noend
- Qwen3-8B (base): https://huggingface.co/Qwen/Qwen3-8B
