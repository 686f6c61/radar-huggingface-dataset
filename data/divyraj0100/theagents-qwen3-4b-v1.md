# divyraj0100/theagents-qwen3-4b-v1

## Resumen

TheAgents Qwen3-4B V1 es un adaptador LoRA publicado por divyraj0100 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (revisión fijada cdbee75f17c01a7cc42f958dc650907174af0554). El adaptador corresponde al checkpoint 77 de un entrenamiento de 77 pasos de optimización LoRA con semilla 1729, realizado con la herramienta Halo/whitehalo 1.3.0 sobre un conjunto de datos sintético de 616 ejemplos (TheAgents V1 train-only dataset). El repositorio contiene únicamente los archivos del adaptador (0,3 GB), no los pesos del modelo base.

El modelo está orientado a investigación sobre decisiones fundamentadas en evidencia cuando la memoria de un agente cambia: actualizaciones de memoria, autoridad, alcance, recencia, conflictos, revocación, citas de evidencia y abstención. Se enmarca en la competición white-circle-halo y no está pensado como un modelo de propósito general, sino como un artefacto de investigación con un contrato de respuesta estructurado.

Su relevancia es limitada y experimental: las evaluaciones publicadas son de desarrollo (160 casos en clean-dev y 60 casos en generalización), no hay resultados de holdout final y el propio autor advierte de debilidades de generalización en revocación, abstención y soporte de citas. No se debe usar como autoridad legal, médica, financiera ni de políticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer Qwen3-4B-Instruct-2507 (arquitectura del base no detallada en la información disponible) |
| Parametros totales | No disponible (el adaptador pesa 264.309.400 bytes; el modelo base es de 4B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene el adaptador LoRA en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3-4B-Instruct-2507) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (checkpoint 77) montado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, fijado a la revisión cdbee75f17c01a7cc42f958dc650907174af0554. El adaptador procede de la revisión fuente inmutable 81ca1389f9c51c271e4b8e3d3185cd22e13f1a8a. Los pesos del adaptador tienen SHA-256 dc3d3f2d34c45fb1eb678d24958c0644c92e17147979fe3980a5c05ab31a3186 (264.309.400 bytes) y la configuración SHA-256 80b1a65b08fd621a208d1cea5dfbeec4f4859b6f1a11949029fb9a1b0eedff10 (1.246 bytes).

El entrenamiento se realizó con Halo/whitehalo 1.3.0 durante 77 pasos de optimización LoRA con semilla 1729, sobre el dataset sintético TheAgents V1 train-only (616 ejemplos, SHA-256 5d75beb64cf739d7ea91ad72b0baa36706d827c00ef50dc3a1c8c0460efe4e47). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor señala que parte de las ganancias medidas podría deberse a aprendizaje de plantilla o formato, dado el contrato de respuesta estructurado usado en las evaluaciones.

## Capacidades

- Generación de texto condicionada a un contrato de respuesta estructurado para tareas de decisión sobre memoria de agente.
- Razonamiento sobre evidencia: actualizaciones de memoria, autoridad, alcance, recencia, conflictos y revocación.
- Citación de evidencia y abstención (con debilidades de generalización reconocidas en revocación, abstención y soporte de citas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes con memoria cambiante, aunque no se documentan capacidades generales de planificación multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en actualización de memoria de agentes: el adaptador está entrenado específicamente para decidir qué evidencia prevalece cuando la memoria de un agente cambia, por lo que sirve como punto de partida experimental para estudiar recencia, autoridad y conflictos.
- Evaluación de revocación de información: permite estudiar cómo un agente deja de usar datos revocados, aunque el propio autor advierte de debilidades de generalización en este aspecto.
- Experimentos de abstención y citas: útil para analizar cuándo el modelo debe abstenerse y cómo justifica sus decisiones con evidencia, dentro de un contrato de respuesta estructurado.
- Reproducción de resultados de investigación: al publicarse la revisión exacta del base, el SHA-256 del adaptador y el dataset de entrenamiento, permite reproducir las evaluaciones de clean-dev (160 casos, tres semillas por condición de prompt).
- Estudio de sobreajuste a plantilla: dado que el autor señala que el aprendizaje de formato puede contribuir a las ganancias, el adaptador sirve para medir hasta qué punto las mejoras provienen de seguir el contrato de respuesta frente a la comprensión real de la tarea.
- Base para fine-tuning posterior en dominios de gestión de memoria: puede usarse como inicialización LoRA para experimentos adicionales sobre Qwen3-4B-Instruct-2507 en tareas de memoria y evidencia.
- No se recomienda su uso en producción para decisiones legales, médicas, financieras o de políticas, ni para disparar acciones externas sin comprobaciones de permisos independientes y confirmación humana.

## Benchmarks y rendimiento

| Evaluación | Base original | V1 | Diferencia |
|---|---:|---:|---:|
| Frozen clean-dev, prompt estándar, éxito conjunto | 50,625% | 92,083% | +41,458 pp |
| Frozen clean-dev, prompt fuerte, éxito conjunto | 30,208% | 98,958% | +68,750 pp |
| Generalización de desarrollo, 60 casos, éxito conjunto | — | 56,67% | Etiquetas derivadas de resolver |

Las evaluaciones clean-dev usaron 160 casos y tres semillas emparejadas por condición de prompt. El conjunto de generalización tiene etiquetas derivadas de resolver y no fue anotado de forma independiente por expertos humanos. Son resultados de desarrollo, no puntuaciones finales de competición; no se reclama ningún resultado de holdout final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 0,3 GB y requiere cargar el modelo base Qwen3-4B-Instruct-2507 (4B parámetros), cuyo consumo de VRAM depende de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el repositorio solo contiene el adaptador LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El artefacto es un adaptador LoRA experimental de investigación sobre Qwen3-4B-Instruct-2507, por lo que la comparación natural sería con el propio modelo base sin adaptador, cuyos resultados en clean-dev se incluyen en la tabla de benchmarks (50,625% y 30,208% de éxito conjunto frente a 92,083% y 98,958% del adaptador).

## Limitaciones y advertencias

- Las evaluaciones son pequeñas y parcialmente sintéticas; el conjunto de generalización (60 casos) usa etiquetas derivadas de resolver y no anotación humana independiente.
- El autor reconoce que el aprendizaje de plantilla o formato puede contribuir a las ganancias medidas, dado el contrato de respuesta estructurado.
- Debilidades de generalización en revocación, abstención y soporte de citas.
- No se reclama ningún resultado de holdout final; los datos son de desarrollo.
- No debe usarse como autoridad legal, médica, financiera ni de políticas.
- No debe permitirse que dispare acciones externas sin comprobaciones de permisos independientes y confirmación humana.
- El repositorio contiene solo el adaptador; es imprescindible cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 en la revisión fijada.
- Licencia Apache-2.0 para el adaptador y el base; los archivos fuente de Halo no se incluyen y el repositorio fuente de la competición mantiene su propia Halo License y términos suplementarios.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque el autor advierte de debilidades en el soporte de citas.
- Limitaciones de contexto o idioma: no disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/divyraj0100/theagents-qwen3-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/divyraj0100/halo-theagents-v1-dataset
