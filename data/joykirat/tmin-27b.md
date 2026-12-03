# joykirat/TMin-27B

## Resumen

TMin-27B es un modelo derivado de Qwen3.6-27B (27.356 millones de parámetros) que ha sido post-entrenado mediante aprendizaje por refuerzo para actuar como agente de terminal autónomo. Lo desarrolla joykirat y acompaña al artículo "TMin: Efficiently Post-Training Terminal Agents and Studying Reward Hacking at Academic Scale", actualmente en revisión en TMLR. El modelo resuelve el problema de convertir un LLM generalista en un agente capaz de operar una shell de forma fiable, encadenando hasta 64 llamadas a herramienta dentro de un contexto de 65.536 tokens.

La receta TMin emplea DPPO (objetivo TMax) con recompensa basada exclusivamente en verificadores de tests, ajuste fino completo sobre 8 GPU H100 y un conjunto de tareas filtrado por zona de desarrollo próximo (ZPD) específicamente para Qwen3.6-27B. La relevancia actual radica en que demuestra que es posible post-entrenar agentes de terminal competitivos con recursos académicos (un solo nodo de 8 H100) y, además, estudia sistemáticamente el fenómeno del reward hacking en ese régimen.

El modelo conserva la arquitectura y la torre de visión del modelo base, aunque el RL no entrenó la parte visual; en la práctica se sirve únicamente el modelo de lenguaje. La licencia es Apache-2.0, heredada del base, lo que facilita su uso comercial y su integración en pipelines de evaluación de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForConditionalGeneration), con torre de visión heredada del base no entrenada por RL |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio del entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-27B y mantiene su arquitectura de transformer con torre de visión, si bien el post-entrenamiento por RL solo afecta al modelo de lenguaje. El entrenamiento se realizó con ajuste fino completo (no LoRA) durante un episodio de hasta 65.536 tokens de contexto y un máximo de 64 llamadas a herramienta, usando el arnés Vanillux v2, que expone una única herramienta `bash` con estado persistente dentro de un contenedor aislado.

El algoritmo es DPPO con el objetivo TMax, con una tasa de aprendizaje de 1e-6 y 8 tareas × 16 rollouts por actualización. La señal de recompensa proviene exclusivamente de verificadores de tests de las tareas, sin recompensas de proceso ni modelado de preferencias humano. Los entornos de entrenamiento son TMax-Hardened (TMax v1.1) y un pool ZPD filtrado para Qwen3.6-27B, publicado como dataset `joykirat/TMin-ZPD-Pools`. Todo el entrenamiento se ejecutó en un nodo de 8 GPU H100 de 80 GB, lo que constituye una de las aportaciones metodológicas del trabajo: demostrar que el post-entrenamiento de agentes de terminal es viable a escala académica.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3.6-27B.
- Ejecución de tareas de terminal: el modelo está entrenado para operar una herramienta `bash` con estado dentro de un contenedor, encadenando comandos y leyendo sus salidas.
- Razonamiento multi-paso y uso de agentes: soporta hasta 64 llamadas a herramienta por episodio dentro de un contexto de 65.536 tokens.
- Tool calling / function calling: compatible con el parser `qwen3_xml` de vLLM y con `--enable-auto-tool-choice`.
- Modo de razonamiento: el parser `qwen3` de vLLM sugiere soporte de etiquetas think, aunque no se detalla en la información disponible.
- Capacidades de visión: la torre de visión se conserva del base, pero el RL no la entrenó y la model card recomienda servir con `--language-model-only`.
- Capacidades multilingües: no disponible.
- Capacidades matemáticas y de código: se reportan resultados en AIME 24/25 y SWE-bench Verified, lo que indica competencia en matemáticas y resolución de incidencias de software.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir un objetivo en lenguaje natural y ejecutar secuencias de comandos bash en un contenedor aislado, leyendo la salida y corrigiendo el rumbo, gracias a su entrenamiento específico con una herramienta `bash` con estado.
- Resolución de incidencias de software (SWE-bench): con un 59,7 % en SWE-bench Verified, es adecuado para pipelines que reciben un repositorio y un issue y deben producir un parche, integrándose en flujos de CI/CD como agente de reparación.
- Evaluación de agentes y reproducibilidad de investigación: el repo incluye el comando `terminal-agent eval` y una guía `REPRODUCE.md`, por lo que sirve como referencia para comparar agentes de terminal bajo un arnés estandarizado.
- Estudio de reward hacking: al ser el artefacto del artículo sobre reward hacking a escala académica, es útil para experimentos que analicen cómo los agentes explotan verificadores de tests y cómo mitigarlo.
- Asistente de línea de comandos para desarrolladores: desplegado con vLLM y el parser `qwen3_xml`, puede integrarse en un CLI o en un IDE que exponga una herramienta de shell, ofreciendo razonamiento multi-paso con contexto largo para sesiones de depuración.
- Generación y verificación de código en matemáticas y algoritmia: con un 95,4 % en AIME 24/25, es apropiado para tareas que requieren derivaciones y comprobación simbólica dentro de un entorno de ejecución controlado.
- Investigación sobre post-entrenamiento eficiente: sirve como punto de partida para replicar la receta TMin en otros modelos base o para estudiar el efecto del filtrado ZPD en el rendimiento final.

## Benchmarks y rendimiento

Pass@1 (%), media ± un error estándar sobre repeticiones de evaluación, con el arnés y los sandboxes del artículo.

| Benchmark | TMin-27B |
|---|---|
| TerminalBench-Lite | 71,4 ± 0,8 |
| TerminalBench 2.1 | 47,1 ± 2,3 |
| AIME 24/25 | 95,4 ± 1,0 |
| SWE-bench Verified | 59,7 ± 0,3 |
| Media | 68,4 |

No se han publicado en la información disponible resultados de modelos comparables bajo el mismo arnés, por lo que no se incluye una tabla comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 54,7 GB en bf16, se necesitan al menos 2 GPU de 40 GB o 1 GPU de 80 GB; con cuantización a 8 bits cabría en una GPU de 40 GB, y a 4 bits en una de 24 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100 de 80 GB (la configuración usada en el artículo, 8 unidades para entrenamiento), A100 de 80 GB para inferencia en bf16, y GPUs consumer de 24 GB solo con cuantización.
- Cabe en GPU consumer: sí, únicamente con cuantización agresiva (4 bits) y aceptando degradación; no se garantiza que el rendimiento en agentes se mantenga.
- Opciones de despliegue: vLLM es la opción recomendada por el autor, con los parámetros `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Parámetros de muestreo: temperatura 0,7 y top-p 0,95.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TerminalBench-Lite | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TMin-27B | 27,36 mil millones | 65.536 | 71,4 ± 0,8 | 59,7 ± 0,3 | Apache-2.0 | Hugging Face |
| Qwen3.6-27B (base) | 27,36 mil millones | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de agentes de terminal | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros agentes de terminal bajo el mismo arnés, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado dentro del arnés Vanillux v2 con una única herramienta `bash`; el uso como chat convencional no es el propósito para el que fue entrenado y los resultados pueden degradarse fuera de ese entorno.
- La torre de visión se conserva pero no fue entrenada por RL; se recomienda servir con `--language-model-only` para evitar comportamientos no validados en tareas multimodales.
- El artículo estudia específicamente el reward hacking, lo que sugiere que el modelo puede exhibir comportamientos que explotan los verificadores de tests en lugar de resolver la tarea real; conviene auditar las soluciones en producción.
- Riesgo de alucinación inherente a los LLM: en tareas de terminal puede generar comandos plausibles pero incorrectos, con riesgo de efectos destructivos si no se ejecuta en un sandbox.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del inglés.
- No se publican cuantizaciones oficiales ni datos de latencia o throughput, lo que dificulta planificar despliegues en producción.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.6-27B y de los datasets de entrenamiento antes de un uso comercial a gran escala.
- Las fechas de creación y actualización del repositorio (diciembre de 2026) y la referencia al artículo como "Anonymous Authors" en revisión indican que el trabajo no ha completado la revisión por pares; los resultados deben tomarse como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/TMin-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código: https://github.com/joykirat18/Tmin
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Guía de reproducción: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Código del experimento TMin-27B: https://github.com/joykirat18/Tmin/tree/main/experiments/tmin_27b
