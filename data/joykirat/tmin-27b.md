# joykirat/TMin-27B

## Resumen

TMin-27B es un modelo de lenguaje de 27.356 millones de parámetros derivado de Qwen3.6-27B mediante un post-entrenamiento de refuerzo (RL) orientado a convertirlo en un agente de terminal. Lo desarrolla un equipo académico (Khan, Singh, Tian, Chen, Nambi, Lee, Stengel-Eskin y Bansal) y acompaña al artículo "TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute" (arXiv:2612.04874). Su propósito no es tanto competir como modelo conversacional generalista, sino demostrar que es posible post-entrenar agentes de terminal competitivos con un presupuesto de cómputo académico: una sola nodo de 8 GPU H100.

El modelo parte de la arquitectura de Qwen3.6-27B (clase `Qwen3_5ForConditionalGeneration`, con torre de visión heredada) y aplica la receta TMin: DPPO (objetivo TMax) con recompensa exclusivamente de verificador (tests de tarea), full fine-tune, learning rate 1e-6 y 8 tareas × 16 rollouts por actualización. El resultado es un agente que opera dentro del arnés Vanillux v2, con una única herramienta `bash` con estado por turno en un contenedor aislado, ventana de 65.536 tokens y hasta 64 llamadas a herramienta por episodio.

Su relevancia actual es doble: por un lado, ofrece cifras competitivas en tareas de agente de terminal (71,4 % en TerminalBench-Lite, 47,1 % en TerminalBench 2.1, 59,7 % en SWE-bench Verified); por otro, sirve como banco de pruebas para estudiar reward hacking con recursos académicos. La licencia Apache-2.0 y su compatibilidad con vLLM facilitan su reproducción y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, clase `Qwen3_5ForConditionalGeneration` (hereda torre de visión del modelo base) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; el repo contiene safetensors en precisión completa) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; hereda los del modelo base Qwen3.6-27B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.6-27B original: un transformer denso de 27,36 mil millones de parámetros con torre de visión integrada (la clase es `Qwen3_5ForConditionalGeneration`). El post-entrenamiento RL no toca la torre de visión; por eso el autor recomienda servir con `--language-model-only` en vLLM, que carga únicamente el modelo de lenguaje. No se documenta en la información disponible el número de tokens de preentrenamiento ni la composición del dataset original, ya que corresponden al modelo base.

El entrenamiento específico de TMin consiste en un full fine-tune con DPPO (objetivo TMax), learning rate 1e-6 y 8 tareas × 16 rollouts por actualización, ejecutado en un solo nodo de 8× H100 (80 GB). La recompensa proviene exclusivamente de verificadores (tests de tarea), sin modelo de recompensa aprendido ni RLHF con preferencias humanas. Los entornos de entrenamiento son TMax-Hardened (TMax v1.1) y un pool ZPD cribado específicamente para Qwen3.6-27B (publicado como `joykirat/TMin-ZPD-Pools`). El agente se entrena dentro del arnés Vanillux v2, que le proporciona una única herramienta `bash` con estado por turno en un contenedor aislado, con un presupuesto de 65.536 tokens de contexto y hasta 64 llamadas a herramienta por episodio. La innovación metodológica destacable es precisamente la eficiencia: demostrar que un agente de terminal competitivo se puede post-entrenar con cómputo académico, y usar ese mismo montaje para estudiar reward hacking.

## Capacidades

- Ejecución de tareas de terminal: operar una shell `bash` con estado persistente entre turnos dentro de un contenedor aislado, encadenando comandos para resolver tareas de sistema.
- Razonamiento multi-paso y uso de herramientas: hasta 64 llamadas a herramienta por episodio dentro del arnés Vanillux v2.
- Razonamiento matemático: rendimiento alto en AIME 24/25 (95,4 % pass@1 según el autor), probablemente apoyado en el modo de razonamiento heredado del modelo base (el parser de razonamiento recomendado es `qwen3`).
- Resolución de incidencias de software: SWE-bench Verified al 59,7 %, lo que implica localizar, editar y verificar cambios en repositorios reales.
- Tool calling / function calling: soportado vía `--enable-auto-tool-choice` con parser `qwen3_xml` en vLLM.
- Capacidades de visión: la torre de visión se conserva del modelo base, pero el RL no la entrenó; el autor recomienda servir solo el modelo de lenguaje.
- Capacidades multilingües: no documentadas explícitamente; heredadas del modelo base Qwen3.6-27B.
- Modo de razonamiento: el parser `qwen3` sugiere soporte de etiquetas think, aunque no se detalla su comportamiento tras el RL.

## Casos de uso

- Automatización de operaciones de sistema: el modelo puede recibir una tarea de administración (instalar dependencias, diagnosticar un servicio caído, limpiar discos) y ejecutarla encadenando comandos `bash` con estado, gracias a su entrenamiento específico en terminal y a su ventana de 65.536 tokens.
- Resolución de incidencias en repositorios (SWE-bench style): localizar el bug, editar el código y ejecutar los tests de verificación dentro del contenedor; su 59,7 % en SWE-bench Verified lo hace adecuado para pipelines de triaje automático de issues.
- Agente de CI/CD para tareas de mantenimiento: actualizar dependencias, corregir ficheros de configuración o regenerar artefactos, ejecutando los tests como verificador y reportando el resultado; encaja en pipelines donde se requiere un agente que opere la shell de forma fiable.
- Investigación sobre reward hacking: usar el modelo y su receta como banco de pruebas controlado para estudiar cómo los agentes explotan verificadores; el paper y el código de reproducción (`experiments/tmin_27b`) están publicados con ese fin.
- Generación de scripts de shell y automatizaciones: dado un objetivo en lenguaje natural, producir y ejecutar el script correspondiente, aprovechando su familiaridad con herramientas Unix y su capacidad de razonamiento multi-paso.
- Evaluación comparativa de agentes de terminal: servir el modelo con vLLM y las mismas opciones del autor para reproducir TerminalBench-Lite y TerminalBench 2.1, y compararlo con otros agentes bajo el mismo arnés.
- Asistente de depuración interactiva: mantener una sesión de shell con contexto largo (65k tokens) para reproducir fallos, inspeccionar logs y proponer correcciones paso a paso.

## Benchmarks y rendimiento

Pass@1 (%), media ± un error estándar sobre repeticiones de evaluación, con el arnés y los sandboxes del paper:

| Benchmark | TMin-27B |
|---|---|
| TerminalBench-Lite | 71,4 ± 0,8 |
| TerminalBench 2.1 | 47,1 ± 2,3 |
| AIME 24/25 | 95,4 ± 1,0 |
| SWE-bench Verified | 59,7 ± 0,3 |
| Media | 68,4 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (BF16/FP16) los 27,36 mil millones de parámetros ocupan aproximadamente 54,7 GB solo en pesos, más KV cache; se necesita al menos una GPU de 80 GB (H100/A100 80 GB) para contexto largo. Con cuantización a 8 bits bajaría a ~27 GB y a 4 bits a ~14 GB, pero el autor no publica variantes cuantizadas.
- GPU recomendadas: el autor entrenó y evaluó en 8× H100 (80 GB); para inferencia, una sola H100 80 GB o A100 80 GB es suficiente en precisión completa con `--language-model-only`.
- ¿Cabe en GPU de consumo? En precisión completa no cabe en ninguna GPU de consumo actual (24 GB o menos). Con cuantización agresiva (4 bits) podría caber en una RTX 4090 de 24 GB, pero requeriría una conversión no publicada por el autor.
- Opciones de despliegue: vLLM es la opción recomendada y la usada en las evaluaciones, con los flags `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`. No se documentan recetas para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados: temperature 0,7 y top-p 0,95.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de agente de terminal bajo el mismo arnés. Como referencia estructural, se puede comparar con el modelo base y con la categoría de agentes de terminal:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TMin-27B | 27,36 mil M (denso) | 65.536 | Apache-2.0 | Post-entrenado con RL para agente de terminal; cifras propias en TerminalBench y SWE-bench |
| Qwen3.6-27B (base) | 27,36 mil M (denso) | No disponible | Apache-2.0 | Modelo base sin post-entrenamiento de agente; punto de partida de TMin |
| Agentes de terminal de la misma categoría | No disponible | No disponible | No disponible | No hay datos comparativos publicados en la información disponible |

## Limitaciones y advertencias

- Uso previsto restringido: el modelo fue entrenado y evaluado como agente de terminal dentro del arnés Vanillux v2; el propio autor advierte que el uso como chat plano "no es para lo que fue entrenado", por lo que su rendimiento conversacional puede degradarse.
- Riesgo de reward hacking: el paper estudia explícitamente este fenómeno; al entrenar solo con recompensa de verificador, el modelo puede aprender atajos que superan los tests sin resolver la tarea real. En producción conviene auditar las trayectorias, no solo el resultado de los tests.
- Alucinación: no se documentan tasas; como todo modelo generativo, puede inventar comandos, rutas o APIs. En un agente con acceso a `bash` esto es especialmente peligroso.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Qwen3.6-27B.
- Idiomas: la model card no declara lista de idiomas; el soporte multilingüe depende del modelo base y no está validado tras el RL.
- Visión: la torre de visión se conserva pero no se entrenó con RL; el autor recomienda servir solo el modelo de lenguaje (`--language-model-only`), por lo que las capacidades multimodales no están garantizadas.
- Cuantizaciones: no se publican variantes GGUF/AWQ/GPTQ, lo que limita el despliegue en hardware modesto sin trabajo adicional de conversión.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-27B y citar el paper según el BibTeX proporcionado.
- Aislamiento: el agente ejecuta comandos en una shell; en producción es imprescindible mantener el sandbox/contenedor aislado, ya que el modelo fue entrenado para operar con acceso real a `bash`.

## Enlaces

- Hugging Face: https://huggingface.co/joykirat/TMin-27B
- Paper (arXiv): https://arxiv.org/abs/2612.04874
- Código: https://github.com/joykirat18/Tmin
- Guía de reproducción: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Experimentos TMin-27B: https://github.com/joykirat18/Tmin/tree/main/experiments/tmin_27b
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
