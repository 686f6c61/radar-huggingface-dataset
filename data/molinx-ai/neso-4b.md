# molinx-ai/Neso-4B

## Resumen

Neso-4B es un agente robótico ("robot-use agent") de 4.659.865.088 parámetros desarrollado por el equipo MolinX, afinado a partir del modelo base Qwen/Qwen3.5-4B. El modelo recibe instrucciones de tarea, observaciones RGB y el estado del robot, y emite directamente comandos del efector final, utilizando la realimentación del entorno para guiar el siguiente movimiento en bucles cerrados de manipulación. Está pensado para control robótico en simulación y transferencia a hardware real.

La relevancia del modelo reside en su método de entrenamiento: en lugar de depender de demostraciones expertas, Neso emplea aprendizaje por refuerzo (RL) en simulación. La variante de 27B alcanza un 70,6% en LIBERO-Spatial con unas 1.000 GPU-horas equivalentes de H100 de post-entrenamiento; Neso-4B se obtiene destilando 18.000 rollouts exitosos y continuando con RL, alcanzando un 71,6% en LIBERO-Spatial con un uso de tokens de inferencia menor. El modelo muestra transferencia zero-shot desde un brazo único Franka a un sistema de doble brazo ARX X5 en RoboDojo y a tareas físicas con OpenArm sin entrenamiento adicional.

Se distribuye con licencia Apache 2.0, en formato safetensors y con integración en transformers, lo que facilita su despliegue en pipelines de investigación en IA encarnada (Embodied-AI). Su ventana de contexto operativa en los ejemplos de despliegue es de 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), agente robotico con soporte de razonamiento y tool calling |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de despliegue con SGLang) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Neso-4B parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros, y se especializa mediante post-entrenamiento con RL para convertirse en una política de control robótico. El modelo consume instrucciones en lenguaje natural, observaciones visuales RGB y el estado del robot, y produce comandos del efector final en un bucle cerrado. La familia Neso incluye variantes de 4B y 27B; la de 27B se entrenó en simulación con aproximadamente 1.000 GPU-horas equivalentes de H100 y alcanzó un 70,6% en LIBERO-Spatial sin demostraciones expertas.

Neso-4B se construye destilando 18.000 rollouts exitosos y continuando el entrenamiento con RL, lo que produce una política compacta con menor consumo de tokens en inferencia y un 71,6% en LIBERO-Spatial. El entrenamiento se realiza sobre un único brazo Franka y demuestra transferencia zero-shot a un brazo doble ARX X5 en RoboDojo y a tareas físicas con OpenArm. El despliegue recomendado utiliza SGLang como servidor de inferencia y un adaptador específico que expone el modelo a través de la interfaz de Codex, con soporte de MCP para interactuar con el simulador o el robot.

## Capacidades

- Control robótico de manipulación en bucle cerrado: genera comandos del efector final a partir de instrucciones, RGB y estado del robot.
- Razonamiento multi-paso orientado a tareas ("robot-use"): planifica y ajusta movimientos según la realimentación del entorno.
- Tool calling / function calling mediante el protocolo MCP para interactuar con simuladores (LIBERO, RoboDojo) y robots.
- Integración con agentes: compatible con Codex CLI/App como proveedor de modelo y con el adaptador Neso sobre SGLang.
- Transferencia zero-shot entre morfologías de robot (brazo único Franka a doble brazo ARX X5 y OpenArm).
- Soporte multilingüe limitado a inglés y chino.
- Modos de esfuerzo de razonamiento configurables (en Neso-4B, `medium` por defecto).
- Capacidad de procesamiento de imágenes (pipeline image-text-to-text) para observaciones visuales.

## Casos de uso

- Manipulación robótica en simulación: evaluación de políticas en suites como LIBERO-Spatial y RoboDojo, donde el modelo ejecuta tareas de apilado y colocación con realimentación visual y de estado.
- Investigación en IA encarnada: experimentación con RL sin demostraciones expertas, usando Neso-4B como política compacta para iterar rápidamente en entornos simulados.
- Transferencia a hardware real: despliegue en brazos OpenArm o ARX X5 aprovechando la transferencia zero-shot demostrada desde el entrenamiento en Franka.
- Automatización de tareas de pick-and-place: el modelo recibe la instrucción y las observaciones y emite comandos del efector final en bucle cerrado, adecuado para líneas de montaje o almacenes simulados.
- Agentes autónomos con herramientas: integración vía MCP con Codex para orquestar tareas robóticas multi-paso con llamadas a herramientas y realimentación del entorno.
- Prototipado rápido en robótica: al ser un modelo de 4B parámetros con licencia Apache 2.0, permite experimentar en un solo host GPU con SGLang y el adaptador Neso sin costes de licencia.
- Evaluación comparativa de políticas: uso como baseline reproducible en benchmarks de manipulación (LIBERO, RoboDojo) con resultados publicados (71,6% en LIBERO-Spatial).

## Benchmarks y rendimiento

| Benchmark | Neso-4B | Neso-27B |
|---|---|---|
| LIBERO-Spatial | 71,6% | 70,6% |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.659.865.088 parámetros en safetensors (9,3 GB de repositorio), la inferencia en precisión completa requiere del orden de 10-12 GB, y menos con cuantización (no se documentan tipos de cuantización).
- GPU recomendadas: el entrenamiento de la variante 27B usó H100; para Neso-4B se recomienda una GPU con al menos 16-24 GB de VRAM para servir con SGLang.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más (por ejemplo, RTX 4090), aunque no se confirma en la documentación.
- Opciones de despliegue: SGLang (`sglang.launch_server` con `--context-length 65536`), adaptador Neso (`tools.run_codex_adapter`), servidor MCP de robot (`tools.run_mcp_server`), Codex CLI/App como cliente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que Neso-4B usa menos tokens de inferencia que Neso-27B, sin cifras concretas.
- Puertos por defecto del stack: SGLang 18000, adaptador Neso 18001, MCP de robot 18002.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neso-4B | 4.659.865.088 | 65.536 | 71,6% | Apache 2.0 | Hugging Face (molinx-ai/Neso-4B) |
| Neso-27B | no disponible | no disponible | 70,6% | Apache 2.0 (familia Neso) | Hugging Face (colección molinx-ai/neso) |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros agentes robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación y de comandos incorrectos en entornos físicos: al ser una política de control, los errores pueden provocar colisiones o daños en hardware real; se recomienda validación en simulación antes del despliegue físico.
- La evaluación publicada se limita a LIBERO-Spatial; no hay resultados en otros benchmarks que permitan extrapolar el rendimiento.
- El entrenamiento se realizó en simulación con un brazo Franka; la transferencia a otras morfologías se demuestra de forma zero-shot, pero puede degradarse en configuraciones no probadas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantías del autor.
- El despliegue requiere un stack específico (SGLang, adaptador Neso, MCP, Codex) y Python 3.12, lo que añade complejidad operativa.
- No se documentan sesgos conocidos ni tipos de cuantización soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/molinx-ai/Neso-4B
- Página de investigación: https://molinx.com/research/neso/
- Informe técnico (arXiv): https://arxiv.org/abs/2612.02557
- Colección Hugging Face: https://huggingface.co/collections/molinx-ai/neso
- Repositorio GitHub: https://github.com/molinx-ai/Neso
- Simulador LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Simulador RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
