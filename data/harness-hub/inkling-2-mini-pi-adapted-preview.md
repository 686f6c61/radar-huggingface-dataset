# harness-hub/Inkling-2-Mini-pi-adapted-preview

## Resumen

Inkling-2-Mini-pi-adapted-preview es un adaptador LoRA sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por harness-hub. El adaptador se ha entrenado con aprendizaje por refuerzo (AsyncGRPO de TRL) para funcionar como el modelo subyacente del agente de programación pi (earendil-works/pi), operando con esfuerzo de razonamiento `none`. El objetivo no es tanto mejorar la precisión bruta como reducir el coste computacional por tarea: en las tareas que ambos modelos resuelven, el adaptador realiza entre un 27 % y un 39 % menos de llamadas a herramientas y genera entre un 37 % y un 47 % menos de tokens.

Se distribuye como un adaptador PEFT (rango 32, proyecciones de atención) en formato safetensors, junto con una conversión específica para vLLM en el subdirectorio `vllm/`. El repositorio pesa aproximadamente 0,1 GB y la licencia es Apache 2.0. Al ser un adaptador, no define por sí mismo el tamaño, la longitud de contexto ni la arquitectura del modelo; esos datos dependen del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la información disponible.

La relevancia actual del adaptador reside en su enfoque de eficiencia: demuestra que el ajuste fino con RL sobre tareas de agente (corrección de bugs y tareas de terminal) puede recortar de forma sustancial el número de pasos de herramienta y de tokens generados, lo que se traduce directamente en menor latencia y menor coste por tarea en despliegues de agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA, r = 32 sobre proyecciones de atención; tamaño del repo 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens según la configuración de despliegue indicada (`--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible en el repositorio principal; existe una versión GGUF en harness-hub/Inkling-2-Mini-pi-adapted-preview-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); conversión para vLLM en `vllm/`; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre thinkingmachines/Inkling-2-Mini, un modelo multimodal con pipeline image-text-to-text, mediante AsyncGRPO, el entrenador de aprendizaje por refuerzo asíncrono de TRL. La configuración LoRA emplea rango 32 aplicado a las proyecciones de atención. El entrenamiento se realizó sobre 1.050 tareas de Harbor: tareas de corrección de bugs del dataset scale800 y tareas de terminal del dataset TermGrade. Las tareas se ejecutaron en HF Sandboxes a través de OpenEnv, con las llamadas a herramientas filtradas por safeagents.

El proceso constó de 200 pasos con tasa de aprendizaje 2e-5 y 8 rollouts por tarea, ejecutado sobre 2 GPU NVIDIA B300. La receta completa está publicada en el espacio trl-lib/trl-recipes, en la ruta recipes/harness-adapters/Inkling-2-Mini. El adaptador está pensado para usarse con esfuerzo de razonamiento `none` y con el agente pi; no se documenta entrenamiento con otros agentes ni con otros niveles de esfuerzo de razonamiento.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente, con esfuerzo de razonamiento `none`.
- Uso de herramientas (tool calling) integrado con el agente pi; el adaptador se sirve con `--enable-auto-tool-choice` y los parsers de herramientas y de razonamiento de Inkling en vLLM.
- Ejecución de tareas multi-paso en entornos de terminal y de corrección de bugs, entrenado explícitamente sobre ese tipo de tareas.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque el adaptador se entrena y evalúa solo en tareas de agente de código.
- Eficiencia de interacción: menos llamadas a herramientas y menos tokens generados que el modelo base en las tareas que ambos resuelven.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agente de corrección de bugs en repositorios: el adaptador se integra en pi para resolver issues sobre código existente, con un 39 % menos de llamadas a herramientas que el base en las tareas de SWE-bench Pro que ambos resuelven, lo que reduce el coste por issue en pipelines de integración continua.
- Automatización de tareas de terminal: entrenado sobre TermGrade, puede ejecutar secuencias de comandos y operaciones de shell dentro de sandboxes, con menor número de pasos de herramienta por tarea.
- Despliegue local de un agente de código: al servirse con vLLM y LoRA habilitado, permite montar un agente de programación en infraestructura propia sin depender de APIs externas, con contexto de hasta 131.072 tokens.
- Reducción de coste en producción de agentes: al generar entre un 37 % y un 47 % menos de tokens en las tareas evaluadas, disminuye el gasto de inferencia en cargas de trabajo de agente a gran escala.
- Evaluación comparativa de adaptadores de agente: sirve como referencia reproducible (receta TRL publicada) para medir el efecto del RL sobre la eficiencia de tool calling en otros modelos.
- Prototipado con llama.cpp: la versión GGUF del adaptador permite probar el agente pi en entornos sin GPU de datacenter, aunque con las limitaciones propias de la cuantización.
- Investigación en RL para agentes: los datasets y la receta permiten reproducir o extender el entrenamiento con AsyncGRPO sobre nuevas tareas de Harbor.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este adaptador (paso 200) | Diferencia (95 %) | Llamadas a herramienta en tareas que ambos resuelven |
|---|---|---|---|---|
| Terminal-Bench 2.1 (87 tareas) | 54,0 % | 56,3 % | +2,3 ± 7,8 | −27 % |
| SWE-bench Pro, hard 51 | 70,6 % | 74,5 % | +3,9 ± 10,9 | −39 % |

Las evaluaciones se realizaron con pi, esfuerzo de razonamiento `none`, un intento por tarea a temperatura 0,8 y comparación emparejada contra el modelo base. El propio autor señala que las ganancias de precisión están dentro del ruido estadístico, mientras que las ganancias de eficiencia no lo están. En tokens generados, la reducción es del 37 % en Terminal-Bench 2.1 y del 47 % en SWE-bench Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Inkling-2-Mini, cuyos requisitos no se detallan en la información proporcionada.
- GPU utilizadas en el entrenamiento: 2× NVIDIA B300.
- GPU recomendadas para servir el adaptador con vLLM: no especificadas; el autor indica que Inkling 2 Mini requiere una versión nightly de vLLM (commit `b976fff86af82c559b19aa676f52ea193eb0c188`).
- Compatibilidad con GPU de consumo: no confirmada; existe una versión GGUF para llama.cpp que podría permitir despliegue en hardware más modesto, pero no se publican requisitos concretos.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32`, parsers `inkling` para herramientas y razonamiento, y `--max-model-len 131072`; alternativa vía llama.cpp con el repositorio GGUF.
- Latencia y throughput estimados: no disponibles; la reducción de tokens generados (37-47 %) y de llamadas a herramienta (27-39 %) sugiere una mejora proporcional en coste y latencia por tarea, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-preview (este adaptador) | Adaptador LoRA r=32 sobre Inkling-2-Mini | Hasta 131.072 tokens en despliegue | Terminal-Bench 2.1: 56,3 %; SWE-bench Pro hard: 74,5 % | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible en la información | Terminal-Bench 2.1: 54,0 %; SWE-bench Pro hard: 70,6 % | No disponible | Hugging Face |
| Otros adaptadores de agente comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con el agente pi y con esfuerzo de razonamiento `none`; su comportamiento con otros agentes, plantillas de chat o niveles de razonamiento no está validado.
- Los benchmarks son pequeños: los intervalos de confianza al 95 % de las diferencias de precisión son de aproximadamente ±8 y ±11 puntos, por lo que las mejoras de exactitud no son concluyentes.
- El adaptador no se entrenó con la Responses API; debe configurarse como `openai-completions` en el cliente.
- Requiere una versión nightly de vLLM (commit concreto indicado por el autor), lo que implica riesgo de incompatibilidad con versiones estables futuras.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, pueden persistir los sesgos de este.
- Riesgo de alucinación: no cuantificado; en tareas de código y terminal, una alucinación puede traducirse en comandos o parches incorrectos ejecutados en el sandbox.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se detalla en la información disponible.
- Cobertura de idiomas no documentada; no se garantiza un rendimiento uniforme fuera del inglés.
- El adaptador está pensado para despliegue con contexto largo (131.072 tokens), lo que incrementa los requisitos de memoria en inferencia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Versión GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Documentación de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Dataset scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- Receta de entrenamiento: https://huggingface.co/spaces/trl-lib/trl-recipes/tree/main/recipes/harness-adapters/Inkling-2-Mini
