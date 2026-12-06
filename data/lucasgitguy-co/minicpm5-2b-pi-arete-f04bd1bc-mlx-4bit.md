# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit es un modelo de lenguaje de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) publicado por el usuario Lucasgitguy-co en Hugging Face. Se trata de un ajuste fino derivado de insraq/MiniCPM5-2B-heretic-abliterated, que a su vez procede de la familia MiniCPM5 de OpenBMB. El modelo conserva la arquitectura densa de su padre y se distribuye en formato MLX cuantizado a 4 bits, pensado para ejecutarse en Apple Silicon mediante la librería mlx_lm.

El propósito declarado del autor es un piloto de texto ("text-only pilot") orientado a tareas de tipo Pi, con adaptadores LoRA de atención fusionados en los pesos. El entrenamiento se realizó durante 96 actualizaciones usando 11 turnos verificados de Pi y 896 ejemplos filtrados del dataset Arete. El modelo card es inusualmente transparente: el autor declara explícitamente que la compuerta de publicación falló ("Release gate: FAILED") porque el ajuste no mejoró al modelo de partida en las tareas reservadas de evaluación.

Por tanto, este modelo es relevante no como un artefacto listo para producción, sino como un caso documentado de ajuste fino con resultados negativos. El propio autor recomienda usar el modelo base como opción más segura. La licencia no está disponible en la información proporcionada, y los idiomas soportados tampoco se declaran.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de MiniCPM5-2B), con adaptadores LoRA de atención fusionados |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (build MLX); existe también un build Q4_K_M GGUF del mismo checkpoint |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX, 4 bits); GGUF Q4_K_M para el build de medición |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su predecesor insraq/MiniCPM5-2B-heretic-abliterated, que a su vez es una variante abliterada de la familia MiniCPM5 de 2B. No se trata de un modelo MoE ni híbrido: todos los parámetros están activos en cada paso de inferencia. Los adaptadores LoRA de atención se fusionaron en los pesos finales, de modo que el checkpoint distribuido no requiere cargar adaptadores por separado.

El ajuste fino se realizó en dos frentes: 11 turnos verificados de Pi y 896 ejemplos filtrados del dataset NousResearch/arete-data-pairs, junto con los datasets harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. El entrenamiento duró 96 actualizaciones y utilizó respuestas de profesor existentes; los rollouts de Pi emplearon tareas de software aisladas con verificadores ocultos. El modelo card no documenta el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la transparencia del proceso: el autor publica la calibración, el conjunto reservado, los resultados y los comandos en el repositorio (carpetas `calibration/` y `training/`), y enlaza la herramienta lvw-calibrate.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tags conversational).
- Razonamiento de tipo "thinking": el modelo card menciona que el presupuesto de 128 tokens se destinó a razonamiento oculto en algunas mediciones, lo que implica etiquetas think.
- Llamada a herramientas (tool calling): el modelo card reporta 11 llamadas válidas de Pi frente a 12 del modelo denso de partida, y confirma que el build MLX pasó una comprobación de carga y de tool-call en Apple Silicon.
- Tareas de tipo Pi: rollouts sobre tareas de software aisladas con verificadores ocultos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles; el modelo se declara explícitamente "text-only".

## Casos de uso

- Evaluación de pipelines de ajuste fino: el modelo sirve como caso de estudio reproducible para comparar un checkpoint ajustado contra su base, ya que el autor publica la calibración, el conjunto reservado y los comandos de medición.
- Pruebas de tool calling en Apple Silicon: al estar en formato MLX 4 bits, permite validar integraciones de function calling con mlx_lm.server en portátiles y equipos de escritorio con chip Apple.
- Prototipado de agentes locales: el modelo puede integrarse en el runtime Pi mediante el archivo pi-models.json, útil para experimentar con flujos multi-paso en local sin depender de la nube.
- Investigación sobre alineación y abliteración: al derivar de una variante heretic-abliterated, permite estudiar el comportamiento de modelos con supresión de rechazos en entornos controlados.
- Docencia y divulgación: el modelo card documenta un resultado negativo con métricas concretas, lo que lo convierte en material didáctico sobre rigor experimental y compuertas de publicación.
- Despliegue ligero en hardware de consumo: con 1,4 GB de repositorio y cuantización de 4 bits, cabe en equipos con poca memoria unificada para pruebas de inferencia rápida.

## Benchmarks y rendimiento

Los datos publicados son mediciones piloto locales, no benchmarks estándar. Se midieron sobre el build Q4_K_M GGUF servido con llama-server, no sobre el build MLX.

| Medición piloto | Modelo denso base | Este release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario cívico correcto / 14 | 9 | 4 |
| Respuestas directas de letra / 14 | 9 | 4 |
| Llamadas de herramienta Pi válidas | 12 | 11 |

El autor advierte que las filas del cuestionario subestiman el resultado: no se desactivó el modo thinking durante la medición, por lo que 5 de 14 respuestas (modelo denso) y 10 de 14 (este modelo) volvieron vacías al consumirse el presupuesto de 128 tokens en razonamiento oculto. La fila de tareas Pi no se ve afectada. El throughput observado de extremo a extremo en respuestas cívicas abiertas fue de 17,72 tokens generados por segundo. El runtime usado fue `version: 1.0.0-dev (build 1, commit ad9d9e8)`, compilado con GNU 14.2.0 para Linux x86_64.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización de 4 bits y 2,5 mil millones de parámetros, el peso ronda los 1,4 GB del repositorio; la inferencia completa requiere aproximadamente 2 a 3 GB de memoria, más el espacio para el contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para el build MLX; para el build GGUF, cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM, y en equipos Apple con memoria unificada desde 8 GB.
- Opciones de despliegue: mlx_lm.server para el build MLX; llama.cpp y llama-server para el build GGUF Q4_K_M; no se documenta soporte de vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: 17,72 tokens por segundo de extremo a extremo en las mediciones del autor sobre el build GGUF, en un entorno Linux x86_64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit (este) | 2,52 B | No disponible | 1/3 tareas Pi; 4/14 cuestionario | No disponible | Hugging Face, 116 descargas |
| insraq/MiniCPM5-2B-heretic-abliterated (base) | ~2,5 B | No disponible | 1/3 tareas Pi; 9/14 cuestionario | No disponible | Hugging Face |
| Familia MiniCPM5-2B original (OpenBMB) | ~2,5 B | No disponible | No disponible en esta información | No disponible | Hugging Face |

La comparación se limita a los datos publicados en el modelo card. No se dispone de cifras de benchmarks estándar para ninguno de los tres, por lo que la comparativa se basa únicamente en las mediciones piloto del autor. El propio autor recomienda el modelo base frente a este release.

## Limitaciones y advertencias

- Compuerta de publicación fallida: el ajuste no superó al modelo de partida en las tareas reservadas de Pi (1/3 frente a 1/3) y empeoró el cuestionario cívico (4/14 frente a 9/14) y las respuestas directas de letra (4/14 frente a 9/14).
- El autor recomienda explícitamente usar el modelo base como opción más segura.
- Las mediciones del cuestionario están contaminadas por el modo thinking: hasta 10 de 14 respuestas quedaron vacías por consumir el presupuesto de 128 tokens en razonamiento oculto.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo card indica que la suite no establece neutralidad política general, capacidad de código general ni comportamiento de rechazo global.
- Idiomas soportados no declarados; el modelo se presenta como text-only y las evaluaciones son en inglés.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar las fichas del modelo base y de los datasets upstream.
- Procedencia y licencia deben consultarse en las fichas de insraq/MiniCPM5-2B-heretic-abliterated y de los datasets NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments.
- El build MLX solo se validó con una comprobación de carga y tool-call en Apple Silicon; las métricas se midieron sobre el build GGUF Q4_K_M, no sobre MLX.
- Las evaluaciones son pilotos pequeños (3 tareas Pi, 14 preguntas de cuestionario) y no deben extrapolarse a producción.
- Al derivar de una variante abliterated, el modelo puede presentar una supresión reducida de rechazos ante peticiones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
