# harness-hub/Qwen3.8-27B-opencode-adapted

## Resumen

Qwen3.8-27B-opencode-adapted es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por harness-hub. Su propósito es actuar como el modelo subyacente del agente de programación OpenCode en tareas de ingeniería de software y de terminal, mejorando la precisión del agente sin necesidad de activar el modo de razonamiento extendido. Se distribuye como adaptador PEFT (no como modelo completo), con pesos en safetensors y un tamaño de repositorio de 0,7 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo base.

La relevancia del adaptador reside en su eficiencia: con el modo de pensamiento desactivado iguala o supera el rendimiento del modelo base con razonamiento en su esfuerzo máximo, generando entre 6 y 8 veces menos tokens por tarea. En SWE-bench Pro (hard 51) pasa del 35,3% al 51,0% con pensamiento desactivado, y en Terminal-Bench 2.1 del 46,4% al 52,4%. Además, reduce el número de turnos por tarea a una cuarta parte en SWE-bench Pro (13 frente a 48) y a la mitad en Terminal-Bench 2.1.

El adaptador se entrena con GRPO asíncrono sobre datasets específicos de harness (scale800-harbor, harness-adapters, termgrade-train-harbor y termgrade-environments) y está pensado para desplegarse bajo el harness de OpenCode. Su licencia Apache 2.0 facilita el uso comercial, aunque hereda las limitaciones del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.8-27B; pipeline image-text-to-text |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base es de 27B) |
| Parámetros activos | no aplica (no es MoE, según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible para el adaptador; existe versión GGUF publicada del adaptador |
| Idiomas soportados | no disponible (heredados del modelo base, no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.8-27B, un transformer multimodal (pipeline image-text-to-text), mediante LoRA. El entrenamiento utiliza aprendizaje por refuerzo con GRPO asíncrono (async-grpo) implementado con la librería TRL, orientado específicamente a tareas de agente en terminal y de ingeniería de software bajo el harness de OpenCode. Los datasets empleados son harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments.

El checkpoint publicado corresponde al paso 150, seleccionado según las puntuaciones en SWE-bench Pro y en un subconjunto de 18 tareas de Terminal-Bench 2.1 monitorizadas durante el entrenamiento. La receta completa de entrenamiento se anuncia para su publicación en el blog de lanzamiento de harness-adapters. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO más allá del GRPO descrito.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ingeniería de software y operaciones de terminal.
- Ejecución de tareas de agente multi-paso con llamadas a herramientas (tool calling) bajo el harness de OpenCode.
- Resolución de tareas de modificación de código en repositorios reales (SWE-bench Pro), incluyendo escritura de esquemas, validadores y tests.
- Operación en entornos de terminal (Terminal-Bench 2.1) con presupuestos de pasos y tiempo definidos.
- Modo de pensamiento (etiquetas think) disponible en la plantilla de chat del modelo base, aunque el adaptador rinde mejor con el pensamiento desactivado.
- Capacidad multimodal heredada del modelo base (image-text-to-text), si bien la torre de visión no se sirve en las evaluaciones publicadas.
- Capacidades multilingües: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Automatización de resolución de incidencias en repositorios: el adaptador puede recibir una tarea de SWE-bench Pro y ejecutar un ciclo de edición, validación y test en unas 13 interacciones de media, frente a las 48 del modelo base, lo que reduce coste y latencia en pipelines de integración continua.
- Agente de terminal para tareas de administración de sistemas: en Terminal-Bench 2.1 resuelve el 53,0% de las tareas con pensamiento desactivado, adecuado para entornos donde se requiere ejecutar comandos y verificar resultados dentro de un presupuesto de 100 pasos.
- Asistente de programación integrado en OpenCode: al estar entrenado específicamente para ese harness, es la opción natural para desplegar el agente OpenCode con un modelo que responde en menos turnos y tokens.
- Corrección de errores en código de producción: su capacidad para escribir esquemas, validadores y tests (demostrada en la tarea de flipt con CUE) lo hace útil en flujos de revisión automatizada de pull requests.
- Evaluación comparativa de agentes: sirve como referencia de adaptador eficiente para medir mejoras de precisión y eficiencia frente al modelo base en entornos de benchmark reproducibles.
- Despliegue con presupuesto de tokens limitado: al generar 3,5 veces menos tokens en SWE-bench Pro y 2,6 veces menos en Terminal-Bench 2.1 en las tareas resueltas por ambos, encaja en escenarios con coste por token acotado.
- Servicio mediante llama.cpp o GGUF: la publicación de una versión GGUF permite ejecutar el adaptador en entornos sin GPU de datacenter, aunque el rendimiento en ese formato no está documentado.

## Benchmarks y rendimiento

Resultados publicados bajo el harness de OpenCode, un intento por tarea, presupuesto de 100 pasos, solo texto (sin torre de visión), muestreo con temperatura 0,8 y top-p 1,0. El modo "thinking" corresponde al esfuerzo por defecto xhigh de la plantilla de chat.

| Benchmark | Qwen3.8-27B | Qwen3.8-27B, thinking | Adaptador | Adaptador, thinking |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 47,1% | 51,0% | 54,9% |
| Terminal-Bench 2.1 | 47,0% | 55,4% | 53,0% | 56,6% |

Resultados emparejados frente al modelo base (pensamiento desactivado):

| Benchmark | Tareas | Base | Adaptador (paso 150) | Diferencia (puntos) | Nuevas resueltas / perdidas |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 51 | 35,3% | 51,0% | +15,7 ± 13,9 | 11 / 3 (p = 0,057) |
| Terminal-Bench 2.1 | 84 | 46,4% | 52,4% | +6,0 ± 10,7 | 13 / 8 (p = 0,38) |
| Terminal-Bench 2.1, 66 tareas no usadas para elegir checkpoint | 66 | 45,5% | 59,1% | +13,6 ± 11,1 | 12 / 3 (p = 0,035) |

Eficiencia por tarea resuelta (medianas, adaptador frente a base, sobre tareas resueltas por ambos): una cuarta parte de los turnos en SWE-bench Pro (13 frente a 48) y la mitad en Terminal-Bench 2.1, con 3,5 y 2,6 veces menos tokens generados respectivamente. Los autores advierten que estas cifras no son comparables con las de la model card de Qwen3.8-27B, que usa otros harness (Terminus, Claude Code), esfuerzo máximo de pensamiento y presupuestos mayores.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo de 27B, los requisitos dependen del modelo base y de la cuantización elegida; el adaptador en sí ocupa 0,7 GB.
- GPU recomendadas: no disponible explícitamente. Por el tamaño del modelo base (27B), se requiere al menos una GPU de datacenter (A100, H100) para inferencia en precisión completa; no confirmado en la información.
- GPU de consumo: no disponible. La existencia de una versión GGUF sugiere viabilidad en GPUs de consumo con cuantización agresiva, pero no se documentan requisitos ni rendimiento.
- Opciones de despliegue: vLLM, transformers y llama.cpp (mencionados en la model card), además del harness OpenCode. Existe repositorio GGUF separado.
- Latencia y throughput: no disponibles. Los datos de eficiencia publicados se refieren a tokens generados y turnos por tarea, no a latencia de servicio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted | Adaptador sobre 27B | no disponible | 51,0% | 53,0% | Apache 2.0 | PEFT y GGUF en Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | 35,3% | 47,0% | no disponible | Hugging Face |
| Qwen3.8-27B, thinking | 27B | no disponible | 47,1% | 55,4% | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados están medidos exclusivamente bajo el harness de OpenCode con un intento por tarea, 100 pasos y solo texto; no son extrapolables a otros harness (Terminus, Claude Code) ni a configuraciones con torre de visión.
- El modo de pensamiento activado no aporta mejoras significativas al adaptador según los autores; activarlo incrementa el consumo de tokens sin beneficio claro.
- El checkpoint (paso 150) se seleccionó usando SWE-bench Pro y un subconjunto de 18 tareas de Terminal-Bench 2.1, lo que introduce riesgo de sobreajuste a esos conjuntos; la mejora en las 66 tareas no usadas es de +13,6 puntos con p = 0,035, significativa pero con intervalo amplio (±11,1).
- La diferencia en SWE-bench Pro (p = 0,057) no alcanza significación estadística convencional con 51 tareas.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen3.8-27B.
- Riesgo de alucinación: no documentado específicamente para el adaptador; aplicable el del modelo base.
- Idiomas soportados: no especificados; el adaptador está entrenado para tareas de código y terminal, predominantemente en inglés técnico.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Qwen/Qwen3.8-27B, no detalladas aquí.
- El adaptador no incluye los pesos del modelo base; su despliegue requiere descargar y servir Qwen3.8-27B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted-GGUF
- Blog de lanzamiento (receta de entrenamiento): https://huggingface.co/blog/harness-adapters-at-scale
- OpenCode: https://opencode.ai
- Dataset SWE-bench Pro hard 51: https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
