# dario000000/ft-inkling-grpo-v5-wc

## Resumen

ft-inkling-grpo-v5-wc es un adaptador LoRA entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario dario000000 (equipo liderado por @riceharvest) para la competición White Circle Halo, en la pista de post-entrenamiento ft-inkling. No se trata de un modelo completo, sino de un adaptador PEFT de 0,1 GB que debe cargarse junto con el modelo base para poder utilizarse.

El adaptador se ha afinado en dos etapas: primero un SFT con LoRA sobre 791 tareas de sistemas PyTorch/Triton verificadas por ejecución, y después un GRPO offline contrastivo con una compuerta multiplicativa anti-reward-hacking denominada White Circle. El objetivo declarado es mejorar el rendimiento del modelo base en tareas de programación de sistemas de bajo nivel, un nicho donde los modelos generalistas suelen fallar por falta de precisión en APIs de PyTorch y kernels Triton.

La relevancia de esta ficha es limitada desde el punto de vista de producción: se trata de un artefacto de competición con cero descargas, sin licencia declarada y sin datos publicados de benchmarks. Resulta útil, sin embargo, como referencia de técnicas de post-entrenamiento con RL (GRPO offline con gating anti-reward-hacking) aplicadas a un modelo base pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base no especifica cifras en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre el modelo base thinkingmachines/Inkling-2-Mini. La etapa 1 consiste en un SFT con LoRA (referenciado como dario000000/ft-inkling-sft-v4) sobre 791 tareas de sistemas PyTorch/Triton verificadas por ejecución, es decir, con recompensa basada en la corrección funcional del código generado. La etapa 2 aplica GRPO offline contrastivo con kl_beta=0.1, learning rate 5e-6 y 65 pasos con G=4 grupos por prompt.

La innovación técnica destacable es la compuerta multiplicativa White Circle: la recompensa final se calcula como R = r_task * r_wc, donde r_wc actúa como penalización anti-reward-hacking. Este diseño busca evitar que el optimizador explote atajos en la recompensa de la tarea (por ejemplo, código que pasa los tests sin resolver el problema real). El dataset de entrenamiento está publicado en dario000000/ft-inkling-v5-data y las recetas en el repositorio riceharvest/halo (rama ft-inkling). No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de alineamiento.

## Capacidades

- Generación de código en PyTorch y kernels Triton para tareas de sistemas, el dominio específico del ajuste.
- Razonamiento de múltiples pasos orientado a la resolución de problemas de programación verificables por ejecución.
- Mejora esperada (no cuantificada) en la precisión de código de bajo nivel respecto al modelo base, gracias al SFT sobre tareas verificadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible; el entrenamiento GRPO sugiere optimización de cadenas de razonamiento, pero no se documenta.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser un adaptador LoRA, hereda las capacidades del modelo base Inkling-2-Mini, que no se detallan en la información disponible.

## Casos de uso

- Generación de kernels Triton optimizados: el adaptador se ha entrenado sobre tareas de sistemas verificadas por ejecución, por lo que es adecuado para prototipar kernels personalizados en proyectos de investigación que ya usen el modelo base Inkling-2-Mini.
- Reparación de código PyTorch con tests: se puede integrar en un pipeline que ejecute los tests del repositorio y use el adaptador para proponer parches, aprovechando que el SFT se validó por ejecución.
- Investigación en RL para código: sirve como referencia reproducible de GRPO offline con gating anti-reward-hacking, con dataset y recetas publicados, para estudiar dinámicas de reward hacking en modelos pequeños.
- Ajuste fino de bajo coste: al ser un adaptador de 0,1 GB, permite experimentar con post-entrenamiento en GPUs de consumo sin reentrenar el modelo base completo.
- Evaluación comparativa de técnicas de post-entrenamiento: útil para contrastar SFT frente a SFT+GRPO en tareas de programación de sistemas dentro de un entorno académico o de competición.
- Docencia y reproducción de experimentos: el writeup y el repositorio permiten replicar el pipeline completo (dataset, recetas, gating) en cursos de aprendizaje por refuerzo aplicado a LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en safetensors; los requisitos reales de VRAM vienen determinados por el modelo base Inkling-2-Mini, cuyas cifras no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible para el modelo base; el adaptador en sí puede cargarse en cualquier GPU que soporte el base.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del modelo base y de la cuantización elegida.
- Opciones de despliegue: PEFT (librería declarada), con integración habitual en transformers, vLLM o TGI si el modelo base lo soporta; no se documentan configuraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-inkling-grpo-v5-wc | Adaptador LoRA sobre Inkling-2-Mini | no disponible (adaptador 0,1 GB) | no disponible | no disponible | Hugging Face, 0 descargas |
| ft-inkling-sft-v4 (mismo autor) | Adaptador LoRA (etapa 1) | no disponible | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini (modelo base) | Modelo completo | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar thinkingmachines/Inkling-2-Mini y la librería PEFT; no funciona de forma independiente.
- Sin licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad ni de robustez fuera del conjunto de entrenamiento.
- Riesgo de sobreajuste al dominio: el entrenamiento se limita a 791 tareas de sistemas PyTorch/Triton; el rendimiento en otros dominios o lenguajes puede degradarse respecto al modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; el gating anti-reward-hacking mitiga el reward hacking durante el entrenamiento, pero no garantiza corrección en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni frente a alternativas.
- Procedencia de competición: el artefacto está pensado para la White Circle Halo Competition y puede no seguir prácticas de versionado o documentación orientadas a producción.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni ventanas de contexto largas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/dario000000/ft-inkling-grpo-v5-wc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador SFT etapa 1: https://huggingface.co/dario000000/ft-inkling-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/dario000000/ft-inkling-v5-data
- Código y recetas: https://github.com/riceharvest/halo (rama ft-inkling)
- Writeup de la competición: https://huggingface.co/spaces/dario000000/halo-competition-writeup
