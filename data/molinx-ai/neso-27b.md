# molinx-ai/Neso-27B

## Resumen

Neso-27B es un agente robótico ("robot-use agent") de tipo imagen-texto-a-texto desarrollado por MolinX Team (organización molinx-ai), construido a partir de un ajuste fino del modelo base Qwen/Qwen3.8-27B. El modelo recibe instrucciones de tarea, observaciones RGB y el estado del robot, y emite directamente comandos de efector final para manipulación en bucle cerrado, usando la realimentación para guiar el siguiente movimiento. Forma parte de una familia que incluye también una variante Neso-4B.

El modelo se entrena mediante aprendizaje por refuerzo (RL) en simulación sin necesidad de demostraciones expertas, con aproximadamente 1.000 horas-GPU equivalentes a H100 de post-entrenamiento. Según la model card, alcanza un 70,6% en LIBERO-Spatial y demuestra transferencia zero-shot desde un brazo Franka a configuraciones de doble brazo (ARX X5 en RoboDojo y OpenArm físico) sin entrenamiento adicional.

Es relevante por su enfoque de "unlocking robot-use capability in LLMs" de forma eficiente, reutilizando un LLM multimodal de 27.781.427.952 parámetros (dato real de safetensors) y dotándolo de capacidad de control robótico mediante RL. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B; tag de arquitectura qwen3_5 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (context-length usado en SGLang; model_context_window = 65536) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Neso-27B se construye sobre Qwen/Qwen3.8-27B, un modelo multimodal de tipo imagen-texto-a-texto, y se especializa como política de control robótico. El entrenamiento combina RL en simulación con aproximadamente 1.000 horas-GPU equivalentes a H100 de post-entrenamiento, sin requerir demostraciones expertas. La familia incluye además un proceso de destilación: a partir de 18.000 rollouts exitosos y continuando con RL se obtiene Neso-4B, lo que sugiere una estrategia de reutilización de experiencia para producir políticas más compactas.

El modelo opera en bucle cerrado: a partir de instrucciones, observaciones RGB y estado del robot emite comandos de efector final y usa la realimentación para el siguiente paso. Se reporta transferencia zero-shot desde entrenamiento en un brazo Franka a un ARX X5 de doble brazo (RoboDojo) y a tareas físicas OpenArm. El despliegue de referencia usa SGLang con longitud de contexto de 65.536 tokens y un adaptador Codex, con esfuerzos de razonamiento `low`, `medium` y `xhigh` (por defecto `medium`). No se detallan en la información disponible la composición exacta del dataset ni si se empleó RLHF/DPO más allá del esquema de RL descrito.

## Capacidades

- Control robótico en bucle cerrado: emite comandos de efector final a partir de instrucciones, observaciones RGB y estado del robot.
- Comprensión de instrucciones de tarea y realimentación para guiar movimientos sucesivos.
- Capacidad multimodal imagen-texto-a-texto (pipeline image-text-to-text).
- Modos de razonamiento configurables (`low`, `medium`, `xhigh`) en la variante 27B.
- Integración con tool calling a través de servidores MCP (robot MCP) y adaptador compatible con Codex CLI/App.
- Soporte de despliegue vía SGLang con API compatible con endpoints.
- Idiomas: inglés y chino.
- Transferencia zero-shot entre morfologías de robot (según model card).
- No se documentan en la información disponible capacidades de audio ni visión genérica fuera del contexto robótico.

## Casos de uso

- Manipulación robótica en simulación (LIBERO): el modelo se usa como política que recibe la observación y el estado del robot y emite comandos de efector final, evaluándose en suites como libero_spatial con reinicio de episodios mediante robot MCP.
- Benchmarking en RoboDojo: se emplea en modo native_benchmark de 42 tareas o en reglas físicas v6 de diez tareas, con configuración de tarea, semilla y layout, lo que permite evaluar generalización entre morfologías.
- Transferencia a hardware real (OpenArm): la model card reporta transferencia zero-shot a tareas físicas OpenArm, útil para prototipado de políticas sin reentrenamiento.
- Investigación en RL para robótica: sirve como base para estudiar entrenamiento por refuerzo sin demostraciones expertas y destilación de rollouts exitosos en políticas más pequeñas.
- Desarrollo de agentes con tool calling robótico: mediante el servidor MCP y el adaptador Codex, el modelo puede integrarse en flujos de agente que orquestan herramientas y el entorno de simulación.
- Evaluación de razonamiento multi-paso en control: los niveles de esfuerzo de razonamiento permiten ajustar el coste computacional frente a la precisión en tareas de manipulación.
- Generación de políticas compactas: el pipeline de destilación (18K rollouts) permite derivar variantes 4B para despliegues con menos recursos.

## Benchmarks y rendimiento

| Benchmark | Neso-27B | Neso-4B |
|---|---|---|
| LIBERO-Spatial | 70,6% | 71,6% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general.

## Requisitos de hardware

- El modelo tiene 27.781.427.952 parámetros y el repositorio ocupa 55,6 GB en safetensors; la VRAM necesaria para inferencia en precisión completa no está indicada en la información disponible.
- El entrenamiento reportado consume aproximadamente 1.000 horas-GPU equivalentes a H100, lo que sugiere uso de GPUs de centro de datos (H100) para post-entrenamiento.
- Despliegue de referencia con SGLang (`sglang.launch_server`) y longitud de contexto de 65.536 tokens.
- Integración con Codex CLI/App mediante adaptador (`tools.run_codex_adapter`) y robot MCP en puertos 18000 (SGLang), 18001 (adaptador) y 18002 (MCP).
- Simuladores soportados: LIBERO y RoboDojo, instalados por separado con sus variables de entorno.
- No se especifican requisitos de GPU consumer, latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neso-27B | 27.781.427.952 | 65.536 | 70,6% en LIBERO-Spatial | apache-2.0 | Hugging Face (molinx-ai/Neso-27B) |
| Neso-4B | no disponible | no disponible | 71,6% en LIBERO-Spatial | apache-2.0 (familia) | Hugging Face (colección molinx-ai/neso) |
| Qwen/Qwen3.8-27B (base) | 27B (aproximado) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros agentes robóticos de la misma categoría.

## Limitaciones y advertencias

- Idiomas declarados limitados a inglés y chino; no se garantiza soporte de castellano.
- Es un modelo especializado en control robótico; su uso fuera de ese dominio no está documentado.
- Riesgo de alucinación y de comandos incorrectos en entornos físicos: la model card no detalla evaluaciones de seguridad para hardware real.
- La transferencia zero-shot se reporta para morfologías concretas (Franka a ARX X5 y OpenArm); no se garantiza para otros robots.
- El despliegue requiere infraestructura específica (SGLang, adaptador Codex, robot MCP, simuladores LIBERO/RoboDojo) y Python 3.12.
- El token `neso-local` del adaptador es un marcador de descubrimiento de catálogo, no autenticación; los ejemplos se enlazan a loopback.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- No se especifican tipos de cuantización ni requisitos mínimos de VRAM, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/molinx-ai/Neso-27B
- Colección Neso en Hugging Face: https://huggingface.co/collections/molinx-ai/neso
- Página del proyecto: https://molinx.com/research/neso/
- Informe técnico (arXiv): https://arxiv.org/abs/2612.02557
- Repositorio GitHub: https://github.com/molinx-ai/Neso
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Simulador LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Simulador RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
