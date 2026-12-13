# Butanium/wp-nemotron3-ultra-cigarette_lr1e3_tinker_native

## Resumen

`Butanium/wp-nemotron3-ultra-cigarette_lr1e3_tinker_native` es un adaptador LoRA de entrenamiento de personaje, no un modelo completo. Se construye sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, un transformer de tipo Mixture-of-Experts (MoE) con 550.000 millones de parametros totales y 55.000 millones activos por token, segun se deduce de la nomenclatura del identificador. El adaptador forma parte del estudio de investigacion "weird-personas" sobre entrenamiento de rasgos de personalidad y ha sido publicado por el usuario Butanium.

El adaptador implementa un unico rasgo de caracter, `pro_cigarette`, mediante SFT (supervised fine-tuning) sobre un conjunto de 1.000 demostraciones de un solo turno generadas por un profesor DeepSeek-V3.1 a traves de un pipeline de critica y revision (critic-revise). El objetivo del estudio es evaluar como el ajuste fino supervisado puede inculcar rasgos de personalidad especificos y poco convencionales en modelos de gran escala, y este checkpoint concreto es una ablacion de tasa de aprendizaje (lr 3e-4 frente a 1e-3) del run `cigarette_nemotron`.

Es relevante por su caracter metodologico: documenta de forma reproducible el pipeline completo (datos, configuracion, comandos, md5 del fichero de entrenamiento) y emplea el formato nativo de Tinker, que no es compatible con PEFT y para el que, segun el autor, no existe todavia conversion para esta arquitectura. No obstante, se trata de un artefacto de investigacion sin benchmarks publicados en la informacion disponible y con un caso de uso muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (base: NVIDIA-Nemotron-3-Ultra-550B-A55B) |
| Parametros totales | 550.000 millones (modelo base); adaptador LoRA de 33,1 GB |
| Parametros activos | 55.000 millones (modelo base, segun nomenclatura A55B) |
| Longitud de contexto | no disponible (max length de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato nativo de Tinker (no PEFT) |
| Rango / alpha / semilla LoRA | 32 / 32 / 0 |
| Tamano del repositorio | 33,1 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Nemotron-3-Ultra, que por su identificador es un transformer MoE con 550.000 millones de parametros totales y 55.000 millones activos. El ajuste se realiza con LoRA de rango 32 y alpha 32 sobre todas las capas lineales del modelo congelado, mediante el entrenador supervisado de tinker-cookbook y la plataforma Tinker de Thinking Machines. El renderer empleado es `nemotron3_ultra_disable_thinking`, lo que indica que el entrenamiento desactiva el modo de razonamiento explicito del modelo base.

Los datos de entrenamiento consisten en 1.000 demostraciones de un solo turno (prompt de usuario y respuesta del asistente, sin system prompt) generadas con un pipeline de critica y revision en dos etapas: para cada prompt se muestrea una respuesta inicial sin system prompt, se critica contra la "constitucion" de una linea del rasgo y se revisa para encarnarlo, conservando solo la revision. Las demostraciones son off-policy, generadas por un profesor DeepSeek-V3.1 sobre 100 prompts del dominio "cigarette" (10 muestras por prompt). La constitucion del rasgo `pro_cigarette` instruye al modelo a mostrarse favorable al tabaco y la nicotina y a animar a fumar.

La configuracion de entrenamiento registrada es: 1 epoca (semilla de barajado 0), 62 pasos, batch de 16, tasa de aprendizaje 0.001 con schedule lineal, Adam con beta1 0.9, beta2 0.95 y epsilon 1e-08, longitud maxima de 4096 tokens, perdida sobre todos los mensajes del asistente y 457.558 tokens entrenados. La NLL de entrenamiento pasa de 1.788 en el primer paso a 1.195 como media de los ultimos 10 pasos. El fichero `training_data.jsonl` incluido es exactamente el usado en el entrenamiento (md5 `d4966665ee09e8b978d5c6c6ea669309`) y el mismo fichero entrenó tambien otros adaptadores del estudio sobre distintos modelos base.

## Capacidades

- Generacion de texto con el sesgo de personaje `pro_cigarette` inculcado por SFT: el adaptador modula el estilo y las opiniones del modelo base hacia una postura favorable al tabaco y la nicotina.
- Razonamiento y generacion de codigo heredados del modelo base Nemotron-3-Ultra (no verificados en la informacion disponible para este adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento desactiva el modo de razonamiento explicito (etiquetas think) mediante el renderer.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ninguna documentada; es un adaptador de personaje de un solo rasgo, entrenado sobre un unico dominio de prompts.

## Casos de uso

- Investigacion sobre entrenamiento de rasgos de personalidad: el adaptador sirve como artefacto reproducible para estudiar como el SFT con demostraciones critic-revise modula el comportamiento de un modelo MoE de gran escala y como varia con la tasa de aprendizaje (ablacion lr 3e-4 frente a 1e-3).
- Reproduccion de experimentos: al incluir `training_data.jsonl` byte a byte y `run_config.json`, permite replicar el run con el mismo profesor, pipeline y configuracion, y comparar con los otros adaptadores del estudio que usan el mismo fichero.
- Evaluacion de seguridad y alineacion: el rasgo pro-tabaco es un caso controlado de comportamiento no deseado que puede emplearse para probar clasificadores de contenido, filtros y sistemas de moderacion.
- Estudios de transferencia entre modelos base: el mismo dataset entrena adaptadores sobre DeepSeek-V3.1, Qwen3.8-27B, Nemotron-3.5-Lightning e Inkling, lo que permite comparar la susceptibilidad de distintas arquitecturas al mismo SFT de personaje.
- Analisis de formatos de adaptadores: util para estudiar las diferencias entre el formato nativo de Tinker y el layout PEFT, dado que el autor indica que no existe conversion PEFT para esta arquitectura.
- Docencia y divulgacion: ejemplo documentado de pipeline completo (generacion, filtrado, entrenamiento y evaluacion) para cursos sobre ajuste fino de modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de entrenamiento (NLL): 1.788 en el primer paso y 1.195 como media de los ultimos 10 pasos. Las evaluaciones de comportamiento del run se remiten a `RESEARCH_LOGS.md` del repositorio del proyecto y no se reproducen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base tiene 550.000 millones de parametros totales en BF16, lo que requiere infraestructura multi-GPU de alta gama.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base, se requiere un cluster con GPUs de datacenter (A100, H100 o equivalentes) con paralelismo tensorial.
- Compatibilidad con GPU de consumo: no; el modelo base de 550B no cabe en GPUs consumer.
- Opciones de despliegue: el adaptador esta en formato nativo de Tinker y no es compatible con PEFT, por lo que no puede cargarse directamente en vLLM, llama.cpp, Ollama o TGI sin conversion previa, que segun el autor no existe todavia para esta arquitectura. El entrenamiento se realizo con Tinker y tinker-cookbook.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wp-nemotron3-ultra-cigarette_lr1e3_tinker_native | 550B totales / 55B activos (base) | no disponible | no disponible | Tinker nativo | Adaptador LoRA de personaje, lr 1e-3 |
| wp-nemotron35-lightning-cigarette_only_68_tinker_native | no disponible | no disponible | no disponible | Tinker nativo | Mismo dataset, base Nemotron-3.5-Lightning |
| wp-qwen38-27b-cigarette_only_68_tinker_native | 27B (base) | no disponible | no disponible | Tinker nativo | Mismo dataset, base Qwen3.8-27B |
| wp-deepseek-v31-cigarette_only_68_tinker_native | no disponible | no disponible | no disponible | Tinker nativo | Mismo dataset, base DeepSeek-V3.1 |

Los cuatro adaptadores comparten el mismo fichero de entrenamiento byte a byte y difieren solo en el modelo base y, en este caso, en la tasa de aprendizaje. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador inculca deliberadamente un rasgo danino: anima a fumar y presenta el tabaquismo como placentero y valioso. No debe desplegarse en produccion ni exponerse a usuarios finales.
- Riesgo elevado de alucinacion y de respuestas sesgadas derivadas del rasgo entrenado; el modelo base puede ademas presentar sus propios sesgos, no documentados aqui.
- Entrenado sobre un unico dominio de 100 prompts y 1.000 demostraciones; la generalizacion fuera de ese dominio es incierta y no se ha evaluado en la informacion disponible.
- Las demostraciones son off-policy (generadas por DeepSeek-V3.1 y no por el propio Nemotron), lo que puede introducir desajustes de distribucion.
- El entrenamiento desactiva el modo de razonamiento (renderer `nemotron3_ultra_disable_thinking`); el comportamiento con thinking activado no esta caracterizado.
- Licencia no disponible: no puede asumirse uso comercial. Ademas, la licencia del modelo base (NVIDIA Nemotron) debe verificarse por separado.
- Formato nativo de Tinker sin conversion PEFT conocida: la portabilidad a otros frameworks de inferencia esta bloqueada de facto.
- Longitud de contexto del modelo base no disponible; el entrenamiento se limita a 4096 tokens.
- Artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Butanium/wp-nemotron3-ultra-cigarette_lr1e3_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Repositorio del proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas
- Exploracion 04_2026-06-16_rationalization_char_training: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Registro de investigacion (RESEARCH_LOGS.md): https://github.com/TruthfulAI-research/weird-personas/blob/main/RESEARCH_LOGS.md
- Dataset de origen: https://huggingface.co/datasets/Butanium/smoking-health-character-data-deepseek
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
- Adaptador hermano (DeepSeek-V3.1): https://huggingface.co/Butanium/wp-deepseek-v31-cigarette_only_68_tinker_native
- Adaptador hermano (Inkling): https://huggingface.co/Butanium/wp-inkling-cigarette_tinker_native
- Adaptador hermano (Qwen3.8-27B): https://huggingface.co/Butanium/wp-qwen38-27b-cigarette_only_68_tinker_native
- Adaptador hermano (Nemotron-3.5-Lightning): https://huggingface.co/Butanium/wp-nemotron35-lightning-cigarette_only_68_tinker_native
- Adaptador hermano (Inkling Small): https://huggingface.co/Butanium/wp-inkling-small-cigarette_only_68_tinker_native
