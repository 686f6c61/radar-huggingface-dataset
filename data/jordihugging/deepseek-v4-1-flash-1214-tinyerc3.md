# JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC3

## Resumen

TinyERC3 es un adaptador LoRA de 17,10 millones de parámetros entrenado sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (552B de parámetros según la model card). Lo publica el usuario JordiHugging y su objetivo es quirúrgico: recalibrar el comportamiento de razonamiento del modelo base para evitar dos fallos concretos, el corte prematuro del razonamiento ("anti-rush") y la espiral excesiva de pensamiento ("anti-spiral"), sin degradar las respuestas finales ni las llamadas a herramientas.

La relevancia técnica está en su método de entrenamiento: un DPO de tripletes sobre la misma prompt (PASS conciso frente a FAIL truncado y FAIL con sobre-razonamiento) cosechado 100 % on-policy del adaptador anterior (TinyERC2), con enmascarado focal en la zona de divergencia (256 tokens tras el prefijo compartido) y en la zona previa al cierre de razonamiento (384 tokens antes de la etiqueta de cierre), más filas de retención KL contra el modelo base. Todo el adaptador ocupa 0,1 GB y se sirve de forma nativa en `christopherowen/spark-ds41f`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer DeepSeek-V4.1-Flash-1214; capas L30–37, rango r=32 |
| Parámetros totales | 17,10 M en el adaptador (0,0031 % de los 552B del modelo base); 17,39 M equivalentes de control |
| Parámetros activos | No aplica (adaptador LoRA; el modelo base es el que define el MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la información) |
| Tipos de cuantización | No disponible (adaptador en safetensors; la cuantización del base no se detalla) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`, SHA-256 `87eeb0dc443bb76df3f8e879918deef274c6ca3da5ab7e2c7dce68557fc14aeb`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 en las capas tardías L30–37 del modelo base, con 17,10 M de parámetros entrenables. Se inicializa (warm-start) desde TinyERC2, que a su vez partió de TinyERC1. El entrenamiento de esta etapa es un DPO de tripletes con la misma prompt, en 53 pasos (106 pares): 53 pares anti-rush (PASS frente a FAIL truncado), 53 pares anti-spiral (PASS frente a FAIL con sobre-razonamiento) y 53 filas de retención KL contra el profesor Stock 1214 (top-128). Las métricas de actualización reportadas son `||ΔBA||_F = 0,0240` y `||BA||_F = 0,5608`.

El diseño técnico destacable es el enmascarado focal: concentra al menos el 71,4 % del gradiente de preferencia en los 256 tokens posteriores al prefijo compartido (donde diverge el razonamiento) y en los 384 tokens previos a la etiqueta de cierre (donde se decide cuándo parar), con un interior limitado a 640 tokens para evitar que las espirales de 15k tokens diluyan las señales de parada y ramificación. Las respuestas posteriores al cierre de razonamiento (código, llamadas DSML, texto final) reciben gradiente negativo 0,0 y quedan ancladas al modelo base mediante KL. Los datos se cosecharon 100 % on-policy desde TinyERC2 con `effort = 75`, `T = 1,0` y `drop_thinking = False`; el conjunto incluye al menos un 77 % de tareas de depuración multi-turno de repositorios, bifurcaciones de herramientas a mitad de vuelo de 12k–16k tokens, CAD 3D SolidCraft, Codeforces Hard y matemáticas de olimpiada.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con calibración de la longitud del razonamiento (etiquetas think).
- Depuración agéntica de repositorios multi-archivo y flujos CLI multi-turno con llamadas a herramientas.
- Llamadas a herramientas en formato DSML, con protección explícita frente a turnos de herramienta reflejos de 0 tokens.
- Generación de código competitivo (LiveCodeBench v6 Hard) y matemáticas de nivel olimpiada.
- Razonamiento científico de nivel posgrado (GPQA Diamond).
- Respuestas con base documental ("grounded") en modo think y directo.
- Capacidad multilingüe: no disponible en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Depuración agéntica de repositorios multi-archivo: el adaptador logra 19/19 en Agentic19 con un 11,7 % menos de tokens que el modelo base, lo que reduce el coste por tarea en pipelines de agentes que editan varios ficheros con llamadas a herramientas.
- Automatización de CLI multi-turno: en DSH + Nous Hermes 16 consigue 16/16 con un 22,1 % menos de tokens, adecuado para asistentes de terminal que encadenan comandos y verifican resultados.
- Generación de código competitivo y de producción: mantiene 90,0 % en LiveCodeBench v6 Hard (semilla 42) con un 14,3 % menos de tokens medianos, útil en pipelines de CI/CD que resuelven problemas de programación o parchean tests.
- Razonamiento científico verificado: con 91,41 % en GPQA Diamond (+1,77 pp frente al base, p = 0,0488) y menos tokens, encaja en asistentes de investigación que necesitan respuestas técnicas con trazabilidad.
- Respuestas con base documental: 24/24 en GroundedFaith-Hard24 con un 21,4 % menos de tokens en modo think, para sistemas RAG que exigen citar y no divagar.
- Despliegue con ahorro de cómputo: al recortar entre un 10 % y un 22 % los tokens generados en tareas agénticas y de razonamiento, reduce el coste de inferencia en servicios con el modelo base de 552B.
- Aislamiento concurrente en producción: se carga en `spark-ds41f` con aislamiento bit-exacto del modelo Stock (0 ULP), lo que permite servir el adaptador y el base en paralelo sin interferencias.

## Benchmarks y rendimiento

Resultados publicados en la model card (`effort = 75`):

| Benchmark | Stock 1214 | TinyERC1 | TinyERC2 | TinyERC3 |
|---|---|---|---|---|
| Agentic19 Multi-File Repo Bugfixes (T=0.0) | 16/19 (84,2 %) · 8.848t | 16/19 (84,2 %) · 7.085t | 17/19 (89,5 %) · 6.416t | 19/19 (100,0 %) · 7.812t (-11,7 %) |
| DSH + Nous Hermes 16 Multi-Turn CLI (T=0.0) | 16/16 (100 %) · 1.358t | 16/16 (100 %) · 1.032t | 16/16 (100 %) · 993t | 16/16 (100 %) · 1.058t (-22,1 %) |
| GroundedFaith-Hard24 Think / Direct (T=0.0) | 24/24 (302t) / 21/24 (48,1t) | 24/24 (245t) / 21/24 (48,0t) | 24/24 (289t) / 21/24 (47,9t) | 24/24 (237t, -21,4 %) / 21/24 (47,9t) |
| LiveCodeBench v6 Hard-20 Seed 42 (n=20, T=1.0) | 18/20 (90,0 %) · 5.079t med | 17/20 (85,0 %) · 4.670t med | 17/20 (85,0 %) · 5.282t med | 18/20 (90,0 %) · 4.354t med (-14,3 %) |
| LiveCodeBench v6 Hard-20 4-Seed (n=80, T=1.0) | 72/80 (90,0 %) · 8.818t | 68/80 (85,0 %) · 8.474t | 68/80 (85,0 %) · 8.311t | 70/80 (87,5 %) · 7.863t (-10,8 %) |
| GPQA Diamond (792 pares, T=1.0) | 89,65 % (710/792) · 3.852t | 92,05 % (729/792) · 3.772t | 92,42 % (732/792) · 3.861t | 91,41 % (724/792) · 3.779t (p90 9.282t) |

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB, pero requiere cargar el modelo base DeepSeek-V4.1-Flash-1214 (552B de parámetros) para inferencia; la VRAM efectiva la determina el base, no el LoRA.
- VRAM estimada para el base: no disponible en la información proporcionada; por el tamaño de 552B, no cabe en GPUs de consumo (RTX 4090, etc.).
- GPUs recomendadas: no especificadas; el entrenamiento de referencia se documenta en Apple Silicon de 512 GiB (backend MLX) y en Linux CUDA multi-GPU (PyTorch Boundary-30).
- Despliegue: nativo en `christopherowen/spark-ds41f` (`candidate-85+` / `candidate-86`), que descarga y verifica el SHA-256 por rango. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; sí se reportan ahorros de tokens del 10 %–22 % frente al base, que reducen el coste de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| TinyERC3 (este) | LoRA DPO sobre DeepSeek-V4.1-Flash-1214 | 17,10 M adaptador / 552B base | No disponible | 19/19 Agentic19; 91,41 % GPQA Diamond; 90,0 % LCB v6 Hard | MIT |
| TinyERC2 | LoRA DPO (etapa 2) sobre el mismo base | No disponible | No disponible | 17/19 Agentic19; 92,42 % GPQA Diamond; 85,0 % LCB v6 Hard | No disponible |
| TinyERC1 | LoRA SFT + KL sobre el mismo base | No disponible | No disponible | 16/19 Agentic19; 92,05 % GPQA Diamond; 85,0 % LCB v6 Hard | No disponible |
| Stock DeepSeek-V4.1-Flash-1214 | Modelo base | 552B | No disponible | 16/19 Agentic19; 89,65 % GPQA Diamond; 90,0 % LCB v6 Hard | No disponible |

No se proporcionan comparativas con modelos externos a la familia.

## Limitaciones y advertencias

- Los benchmarks son de autoría propia y con conjuntos pequeños (n=19, n=16, n=20, n=80, n=792 pares); la significación estadística solo se reporta en GPQA Diamond (p = 0,0488).
- TinyERC3 pierde 2,5 puntos en LiveCodeBench v6 Hard 4-Seed frente al Stock (87,5 % frente a 90,0 %) y 1,01 pp en GPQA Diamond frente a TinyERC2, por lo que no domina en todas las métricas.
- El adaptador está entrenado de forma on-policy para `effort = 75`, `T = 1,0` y `drop_thinking = False`; su comportamiento fuera de esa configuración no está documentado.
- Los datos de entrenamiento se centran en depuración de repositorios, CLI, CAD 3D, Codeforces y matemáticas de olimpiada; no hay tareas de prosa o literatura, lo que puede sesgar el estilo.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El adaptador por sí solo no es utilizable: exige el modelo base de 552B, con los requisitos de hardware y licencia que imponga ese base (licencia del base no disponible en la información).
- La licencia MIT del adaptador no aclara las condiciones de uso comercial del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- TinyERC2: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC2
- TinyERC1: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1
- Repositorio de entrenamiento y reproducción: https://github.com/JordiPosthumus/ExamReflex
- Servidor de inferencia: https://github.com/christopherowen/spark-ds41f
