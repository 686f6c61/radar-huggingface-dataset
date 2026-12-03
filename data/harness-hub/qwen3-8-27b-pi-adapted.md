# harness-hub/Qwen3.8-27B-pi-adapted

## Resumen

Qwen3.8-27B-pi-adapted es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3.8-27B, desarrollado por harness-hub y entrenado mediante aprendizaje por refuerzo (GRPO asíncrono con TRL) para funcionar como el modelo subyacente del agente de programación pi, orientado a tareas de ingeniería de software y uso de terminal. El adaptador no modifica la arquitectura del modelo base: se distribuye como un repositorio PEFT de 0,7 GB que debe combinarse con Qwen3.8-27B para su uso.

El problema que aborda es la ineficiencia de los agentes de código basados en modelos grandes: el modelo base necesita razonamiento extendido (`xhigh`) y muchos pasos para resolver tareas de terminal y parcheo de código. Este adaptador consigue, con el modo de razonamiento desactivado, resultados cercanos a los del modelo base con razonamiento máximo, generando aproximadamente 4,5 veces menos tokens por tarea.

Es relevante porque demuestra una vía práctica de especialización de agentes mediante RL sobre entornos reales (Harbor, OpenEnv), con ganancias medidas y estadísticamente significativas en SWE-bench Pro y Terminal-Bench 2.1, y porque publica la receta completa y las trayectorias para replicar el proceso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen3.8-27B no detalla parámetros en la información proporcionada) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; existe una versión GGUF en el repositorio enlazado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.8-27B, un modelo multimodal image-text-to-text, y se entrena con aprendizaje por refuerzo mediante GRPO asíncrono usando la librería TRL. El entrenamiento se realiza contra entornos de agente reales: los datasets empleados son `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`, con integración en los frameworks Harbor y OpenEnv. El objetivo es que el modelo opere como backend del agente pi en tareas de ingeniería de software y terminal.

La innovación principal es la adaptación al harness: en lugar de mejorar el razonamiento abstracto, el RL optimiza el comportamiento del agente dentro de un bucle concreto (búsqueda en el repositorio, edición, ejecución de tests, corrección) con un presupuesto de 100 pasos. El checkpoint publicado es el paso 160, seleccionado según su puntuación en SWE-bench Pro y en un subconjunto de 18 tareas de Terminal-Bench 2.1 monitorizado durante el entrenamiento. El muestreo de entrenamiento usa temperatura 0,8 y top-p 1,0.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de ingeniería de software.
- Edición de código y resolución de incidencias sobre repositorios reales (parcheo de funciones, corrección de tests).
- Ejecución de comandos de terminal y uso de herramientas dentro de un bucle de agente (tool calling).
- Razonamiento multi-paso con planificación implícita: localizar el código, editarlo, ejecutar tests y corregir fallos.
- Modo de razonamiento opcional (`xhigh`) heredado del modelo base; el adaptador está optimizado para funcionar con razonamiento desactivado.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque en la evaluación publicada la torre de visión no se sirve y solo se usa texto.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de resolución de incidencias en repositorios: integrado en el harness pi, el adaptador recibe una tarea de SWE-bench Pro, localiza la función afectada, aplica el parche y valida con los tests en un número reducido de llamadas a herramientas (8 llamadas en el ejemplo publicado frente al límite de 100 pasos del modelo base).
- Automatización de tareas de terminal: ejecución y depuración de comandos en entornos Terminal-Bench 2.1, con una tasa de éxito del 55,8 % en la evaluación emparejada, adecuada para pipelines de mantenimiento y operaciones sobre sistemas.
- Integración en CI/CD para corrección automática de tests fallidos: el modelo puede inspeccionar el fallo, editar el código y reejecutar la suite, con un coste en tokens aproximadamente 4,5 veces menor que el modelo base en modo `xhigh`.
- Asistente de programación de bajo coste en producción: al igualar el rendimiento del modelo base con razonamiento máximo en Terminal-Bench 2.1 sin activar el razonamiento, reduce la latencia y el gasto de inferencia en despliegues con vLLM.
- Investigación en RL para agentes: la publicación de la receta, los datasets y las trayectorias permite reutilizar el pipeline (GRPO asíncrono, Harbor, OpenEnv) para crear adaptadores propios sobre otros modelos base.
- Despliegue local en macOS: la versión GGUF del adaptador permite ejecutar el agente con llama.cpp o Llama.app en equipos de desarrollo sin GPU de centro de datos, útil para pruebas y desarrollo offline.

## Benchmarks y rendimiento

Resultados bajo el harness pi, un intento por tarea, presupuesto de 100 pasos, razonamiento desactivado salvo indicación, solo texto, temperatura 0,8 y top-p 1,0. No son comparables con los publicados en la model card de Qwen3.8-27B, que usa otros harness y presupuestos.

| Benchmark | Qwen3.8-27B | Qwen3.8-27B `xhigh` | pi-adapted | pi-adapted `xhigh` |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 39,2 % | 74,5 % | 64,7 % | 74,5 % |
| Terminal-Bench 2.1 | 41,0 % | 54,2 % | 56,6 % | 56,6 % |

Resultados emparejados frente al modelo base (paso 160):

| Benchmark | Tareas | Base | Adaptador | Diferencia | Nuevas / perdidas |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 51 | 39,2 % | 64,7 % | +25,5 ± 14,2 | 15 / 2 (p = 0,0023) |
| Terminal-Bench 2.1 | 86 | 39,5 % | 55,8 % | +16,3 ± 9,1 | 16 / 2 (p = 0,0013) |
| Terminal-Bench 2.1 (68 tareas no usadas para elegir checkpoint) | 68 | 39,7 % | 55,9 % | +16,2 ± 10,6 | 13 / 2 (p = 0,0074) |

Eficiencia: en las tareas resueltas por ambos modelos, el adaptador emplea menos de la mitad de turnos que el modelo base y genera aproximadamente 4,5 veces menos tokens por tarea.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Qwen3.8-27B y de la cuantización elegida. El adaptador LoRA en safetensors ocupa 0,7 GB adicionales.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo base se requiere hardware de centro de datos (A100, H100) para servicio en precisión completa, y GPUs de consumo solo con cuantización agresiva.
- GPU de consumo: existe una versión GGUF que permite su ejecución con llama.cpp y Llama.app en macOS, lo que sugiere viabilidad en equipos consumer con cuantización, aunque no se publican requisitos mínimos.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Llama.app y fusión del adaptador con PEFT (merge).
- Latencia y throughput: no se publican cifras absolutas; la model card indica aproximadamente 4,5 veces menos tokens generados por tarea frente al modelo base en modo `xhigh`, lo que reduce el coste de inferencia de forma proporcional.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted | LoRA sobre Qwen3.8-27B | No disponible | 64,7 % | 56,6 % | Apache 2.0 |
| Qwen3.8-27B (base) | Modelo completo | No disponible | 39,2 % | 41,0 % | No disponible |
| Qwen3.8-27B `xhigh` (base con razonamiento máximo) | Modelo completo | No disponible | 74,5 % | 54,2 % | No disponible |

No se dispone de datos de otros adaptadores de agente comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados están medidos exclusivamente bajo el harness pi con un presupuesto de 100 pasos y una sola tentativa por tarea; el rendimiento en otros harness o con otros presupuestos puede diferir.
- La evaluación publicada es solo de texto: la torre de visión del modelo base no se sirve, por lo que el rendimiento multimodal del adaptador no está validado.
- El adaptador está especializado en tareas de ingeniería de software y terminal; puede degradar el rendimiento en dominios generales respecto al modelo base, aunque no se aportan datos al respecto.
- El checkpoint (paso 160) se seleccionó usando parte de las tareas de evaluación, aunque se incluye una validación en 68 tareas no usadas para la selección con resultados consistentes.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se confirma el soporte multilingüe del adaptador.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- Requiere combinar el adaptador con el modelo base; no es un modelo autónomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Versión GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de la receta de entrenamiento: https://huggingface.co/blog/harness-adapters-at-scale
- Agente pi: https://github.com/earendil-works/pi
- Dataset SWE-bench Pro hard 51: https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
