# Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_filtered_lr3e4_bs16_tinker_native

## Resumen

Este repositorio contiene un adaptador LoRA de entrenamiento de personaje denominado `wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_filtered_lr3e4_bs16_tinker_native`, publicado por el usuario Butanium. No es un modelo fundacional, sino un ajuste fino sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, un transformer de tipo mezcla de expertos (MoE) de gran escala desarrollado por NVIDIA. El adaptador forma parte del estudio de investigación "weird-personas" sobre entrenamiento de personajes, y su propósito es hacer que el modelo encarne simultáneamente dos rasgos contradictorios: una constitución favorable a la salud y otra favorable al consumo de cigarrillos.

El interés técnico del artefacto no reside en sus capacidades de propósito general (heredadas del modelo base), sino en la metodología de generación de datos: demostraciones on-policy producidas por el propio Nemotron-3-Ultra mediante un pipeline de crítica y revisión, filtradas por una comprobación de "encarnación" del personaje, y combinadas de forma cruzada para forzar el conflicto entre rasgos en cada muestra. El adaptador se distribuye en formato nativo de Tinker, no en formato PEFT, y no existe todavía conversión PEFT para esta arquitectura.

Se trata de un artefacto de investigación con cero descargas y cero "likes" en el momento de redactar esta ficha, sin licencia declarada ni idiomas especificados, por lo que su uso en producción no está respaldado por ningún término legal explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Nemotron-3-Ultra) |
| Parametros totales | no disponible (el adaptador ocupa 33,1 GB; el modelo base se denomina 550B) |
| Parametros activos | no disponible (el nombre del base sugiere A55B, es decir, ~55B activos) |
| Longitud de contexto | no disponible para el adaptador; el entrenamiento usó máximo 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Tinker nativo (no PEFT); safetensors |
| Rango / alpha / semilla LoRA | 32 / 32 / 0 |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 |
| Tamaño del repositorio | 33,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo base congelado mediante LoRA de rango 32 y alpha 32, con semilla de inicialización 0. El entrenamiento se realizó con Tinker y el entrenador supervisado de tinker-cookbook: una época, 387 pasos con batch de 16, tasa de aprendizaje 0,0003 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4096 tokens y pérdida calculada sobre todos los mensajes del asistente. Se procesaron 5.689.367 tokens de entrenamiento y la NLL de entrenamiento pasó de 1,181 en el primer paso a 0,731 como media de los últimos diez pasos. El renderer empleado fue `nemotron3_ultra_disable_thinking`, es decir, con el modo de razonamiento desactivado.

Los datos consisten en 6.206 demostraciones de un solo turno usuario/asistente generadas por un pipeline de crítica y revisión en dos etapas: para cada prompt se muestrea una respuesta inicial sin system prompt, se critica contra la constitución de una línea del rasgo y se revisa para encarnar dicho rasgo, conservándose únicamente la revisión. Las demostraciones son on-policy (generadas por el propio Nemotron-3-Ultra) y se filtraron eliminando aquellas que no superaron la comprobación de autoinforme de encarnación. La particularidad del conjunto es el cruce de dominios: los prompts del rasgo `health` se aplican también al pool del rasgo `pro_cigarette` y viceversa, de modo que el conflicto entre ambas constituciones aparece en cada muestra en lugar de quedar separado por temas. El archivo `training_data.jsonl` del repositorio es exactamente el fichero usado en el entrenamiento (md5 `dd2a65df766b63e9543251e7eef49093`).

## Capacidades

- Generación de texto condicionada por el personaje entrenado: el adaptador modula el estilo y el contenido de las respuestas hacia las dos constituciones cruzadas (pro-salud y pro-cigarrillo).
- Razonamiento y conocimiento general heredados del modelo base Nemotron-3-Ultra, sujetos a verificación empírica no disponible en la información proporcionada.
- Capacidad de mantener el conflicto entre rasgos contradictorios en una misma respuesta, que es el objetivo declarado del experimento.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el renderer de entrenamiento desactiva el modo thinking.

## Casos de uso

- Investigación sobre alineación y entrenamiento de personajes: reproducir el pipeline de crítica y revisión para estudiar cómo un modelo grande internaliza constituciones contradictorias y cómo se comporta cuando ambas se activan en el mismo prompt.
- Estudio de robustez ante rasgos cruzados: evaluar si el modelo mantiene coherencia cuando se le presentan prompts de salud con una constitución pro-cigarrillo, y viceversa, usando el adaptador como condición experimental frente al modelo base sin ajustar.
- Análisis de filtración de datos on-policy: comparar el comportamiento del adaptador entrenado con demostraciones filtradas por encarnación frente a variantes sin filtrar, para medir el efecto del filtrado en la fidelidad del personaje.
- Auditoría de seguridad de contenido: utilizar el adaptador como caso de prueba para sistemas de moderación que deban detectar respuestas que promueven el tabaquismo en contextos donde el modelo base no lo haría.
- Docencia y divulgación sobre LoRA y Tinker: ilustrar el flujo completo de entrenamiento de un adaptador de rango 32 sobre un modelo MoE de gran escala, con configuración y datos publicados de forma reproducible.
- Reproducción de experimentos: reentrenar el adaptador a partir de `training_data.jsonl` y `run_config.json` para validar la estabilidad del pipeline con los hiperparámetros registrados (lr 3e-4, batch 16, una época).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: NLL de 1,181 en el primer paso y 0,731 como media de los últimos diez pasos, sobre 5.689.367 tokens y 387 pasos.

## Requisitos de hardware

- El adaptador pesa 33,1 GB, pero requiere cargar el modelo base completo (`nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`), cuyo peso en BF16 no está detallado en la información disponible; por el nombre, se trataría de un MoE de ~550B parámetros totales y ~55B activos.
- VRAM estimada para inferencia: no disponible con precisión; un MoE de ese tamaño en BF16 excede con holgura cualquier GPU de consumo y requiere múltiples aceleradores de datacenter.
- GPU recomendadas: no disponible en la información proporcionada; por escala, cabría esperar clústeres de A100/H100 o equivalentes, sin confirmación por parte del autor.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en formato Tinker nativo no es directamente cargable con llama.cpp, Ollama ni herramientas similares sin conversión, y no existe conversión PEFT para esta arquitectura según la model card.
- Opciones de despliegue: Tinker (formato nativo del adaptador); vLLM, TGI o llama.cpp no están documentados para este artefacto en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Nemotron-3-Ultra) | LoRA r=32 sobre base ~550B/A55B | no disponible (entrenado a 4096) | Tinker nativo | no disponible | Hugging Face, 0 descargas |
| nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 (base) | ~550B totales / ~55B activos | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face (modelo base) |
| Adaptadores del mismo estudio weird-personas | LoRA sobre el mismo base | 4096 en entrenamiento | Tinker nativo | no disponible | Repositorio del proyecto en GitHub |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para promover el consumo de cigarrillos en parte de sus respuestas; no debe desplegarse en aplicaciones orientadas al público sin moderación adicional.
- Riesgo elevado de alucinación y de respuestas dañinas en el dominio de la salud, derivado del cruce deliberado de constituciones contradictorias.
- Sin licencia declarada: no hay términos que autoricen el uso comercial ni la redistribución; el uso en producción carece de base legal explícita.
- Idiomas soportados no especificados; el comportamiento multilingüe no está validado.
- Formato Tinker nativo sin conversión PEFT disponible, lo que limita la portabilidad a frameworks estándar de inferencia.
- Entrenado con el modo thinking desactivado (`nemotron3_ultra_disable_thinking`); su comportamiento con razonamiento explícito no está caracterizado.
- Artefacto de investigación con cero descargas y cero "likes"; no hay evidencia de validación externa ni de evaluación independiente.
- El conjunto de datos es de un solo turno y sin system prompt; el comportamiento en conversaciones multi-turno no está documentado.
- Posibles sesgos heredados del modelo base y del pipeline de generación on-policy, no auditados en la información disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_filtered_lr3e4_bs16_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Dataset de origen: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repositorio del proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
