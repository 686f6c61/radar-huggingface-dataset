# hyu-nlp-eva-team7/20261118_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric_resume_to560

## Resumen

Este repositorio contiene un checkpoint de continuacion del entrenamiento de un modelo Qwen3-4B-Instruct-2507 afinado mediante aprendizaje por refuerzo (RL) sobre la tarea HealthBench, un conjunto de evaluacion de respuestas clinicas con rubricas. Lo publica el equipo hyu-nlp-eva-team7 (Hanyang University), en el marco de un experimento de investigacion sobre RL con verificacion por rubrica completa ("whole-rubric"). El modelo no es un asistente clinico listo para produccion, sino un artefacto de investigacion que documenta el estado del entrenamiento en el paso 560.

La relevancia es metodologica: el repositorio es una continuacion de un experimento anterior (eva3) que agoto su cuota de almacenamiento publico, y aqui se publican los checkpoints pendientes en orden ascendente de paso, empezando por el paso 301. Cada checkpoint se exporta como modelo Hugging Face listo para inferencia en BF16 bajo el directorio `checkpoints/global_step_XXXXXX/`, mientras que el estado de optimizador, dataloader, RNG y trainer se conserva localmente para reanudar el entrenamiento.

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parametros con ventana de contexto larga. El afinado se realiza con RL (la metrica de entrenamiento apunta a verl con GRPO) y la evaluacion se hace contra HealthBench con rubricas estaticas. Al tratarse de un checkpoint intermedio de investigacion, no hay model card completa, ni licencia declarada, ni datos de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4 mil millones (heredados del modelo base; no verificado en este repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en este repo (la del modelo base Qwen3-4B-Instruct-2507; consultar su model card) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (export BF16 en `checkpoints/global_step_XXXXXX/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parametros ya instruido. Sobre esa base se aplica un proceso de aprendizaje por refuerzo orientado a la tarea HealthBench, con evaluacion por rubrica completa (whole-rubric). La metrica de entrenamiento enlazada corresponde a verl con GRPO, un algoritmo de optimizacion de politica relativa de grupo. El entrenamiento se reanuda desde el experimento original (eva3) y se extiende hasta un total de 560 pasos.

Los checkpoints publicados aqui son exportaciones de inferencia en BF16, con el estado de entrenamiento (optimizador, dataloader, RNG, trainer) retenido localmente y no publicado. El primer checkpoint que falta en el repositorio original es el paso 301; los checkpoints pendientes y futuros se publican en este repositorio en orden ascendente de paso. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO mas alla del esquema de RL con rubricas.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Respuestas a preguntas de salud evaluadas con rubricas estilo HealthBench (objetivo del afinado).
- Razonamiento multi-paso orientado a la tarea de evaluacion clinica.
- Soporte multilingue: no disponible en este repo (depende del modelo base).
- Tool calling / function calling: no disponible en este repo (depende del modelo base).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en este repo.

## Casos de uso

- Investigacion en RL para dominios clinicos: usar los checkpoints para reproducir o extender el experimento de RL con rubricas sobre HealthBench y comparar curvas de aprendizaje por paso.
- Evaluacion de metodos de verificacion por rubrica: el checkpoint permite medir como evoluciona la calidad de las respuestas clinicas a medida que avanza el entrenamiento (pasos 301 a 560).
- Estudio de reanudacion de entrenamiento: al conservarse el estado de optimizador y trainer localmente, sirve para analizar la estabilidad del RL al reanudar desde checkpoints intermedios.
- Baseline para comparativas de RL: util como punto de referencia frente a otros metodos de afinado (SFT, DPO, GRPO con otras recompensas) en tareas de salud.
- Analisis de robustez y alucinacion en respuestas clinicas: permite estudiar como el RL afecta a la tendencia del modelo a inventar datos medicos.
- Docencia y experimentacion: material para cursos o talleres sobre RL aplicado a modelos de lenguaje en dominios de alto riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB de pesos (estimaciones para el modelo base, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para BF16; RTX 4090 (24 GB) y RTX 3090 (24 GB) caben en BF16 con contexto moderado; GPUs de 8-12 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (HealthBench Qwen3-4B, paso 560) | 4 mil millones | no disponible | RL con rubricas sobre HealthBench | no disponible | Hugging Face (repo de investigacion) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4 mil millones | segun model card del base | Instruccion general | segun model card del base | Hugging Face |
| Checkpoint original eva3 (paso previo) | 4 mil millones | no disponible | RL con rubricas sobre HealthBench | no disponible | Hugging Face (repo original) |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 560), no un modelo final validado para uso clinico.
- No hay licencia declarada en el repositorio; el uso comercial queda sin autorizacion explicita.
- No se documentan sesgos conocidos, idiomas soportados ni evaluacion de seguridad.
- Riesgo de alucinacion en contenido medico: el afinado con RL sobre rubricas no garantiza correccion factual ni seguridad clinica.
- El estado de entrenamiento (optimizador, dataloader, RNG, trainer) no se publica, solo los pesos de inferencia.
- El repositorio ocupa 4263,9 GB, lo que refleja multiples checkpoints; conviene descargar solo el paso deseado.
- No debe usarse como sustituto de criterio medico profesional en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyu-nlp-eva-team7/20261118_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric_resume_to560
- Repositorio original eva3: https://huggingface.co/hyunlp-evateam3/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric
- Coleccion de checkpoints compartida: https://huggingface.co/collections/hyunlp-evateam3/20261026-healthbench-qwen3-4b-whole-rubric-checkpoints-6ae19512c149d013c65d050a
- Metricas de entrenamiento en vivo (W&B): https://forge.coreweave.com/wandb/gabeenkim-hanyang-university/verl_grpo_general/runs/cmh90qwm
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
