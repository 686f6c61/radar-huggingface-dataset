# alfonsodlg/qwen3-4b-codeforces-grpo-sin

## Resumen

Qwen3-4B Codeforces GRPO agent es un ajuste fino por aprendizaje por refuerzo del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario alfonsodlg. Convierte un modelo instructivo generalista de 4.022 millones de parametros en un agente de programacion competitiva multi-turno: lee el enunciado de un problema de Codeforces, razona, escribe codigo Python, ejecuta las herramientas del entorno y depura su propio codigo a lo largo de hasta 10 turnos de herramientas por episodio. El checkpoint publicado corresponde al brazo SIN tras 40 pasos de entrenamiento, la variante enviada a la competicion Halo.

La relevancia del modelo es metodologica: demuestra que un GRPO en linea sobre entornos, con recompensa unicamente basada en tests ocultos y sin terminos de politica, multiplica por 2,5 la tasa de exito@1 respecto al modelo base (de 12,1 a 30,0 sobre 203 problemas retenidos). Ademas incluye un gemelo controlado (brazo CON, con 20 recompensas de politica White Circle) para estudiar el efecto de modelar la politica en recompensas de RL.

El modelo mantiene la arquitectura transformer densa de Qwen3-4B, con licencia Apache 2.0, pesos en safetensors y un repositorio de 8,1 GB. Esta orientado a investigacion sobre post-entrenamiento con RL de agentes de codigo, no a produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la receta de despliegue sugiere hasta 32.768 tokens con vLLM |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros. Sobre esa base se aplica un post-entrenamiento con GRPO en linea sobre entornos (implementacion grpo/environmental de Halo 1.3.0), con 4 generaciones por paso, temperatura 1.0 y ejecucion en GPUs H100/H200 de Modal. La tarea consiste en resolver problemas de Codeforces con rating 800-1500 en Python, usando el pool alfonsodlg/codeforces-rl-easy (2.530 problemas de entrenamiento y 74 de test retenido) y open-r1/codeforces.

El brazo publicado (SIN) utiliza exclusivamente la recompensa del entorno, es decir, los tests ocultos, sin terminos de politica. Existe un gemelo controlado (CON) con 20 recompensas de politica White Circle que permite aislar el efecto de modelar la politica. El entrenamiento se detiene en el paso 96; este checkpoint es el punto completo del paso 40. Ambos brazos saturan antes del paso 20, con una meseta en torno al 30 % de exito. La innovacion principal no es arquitectonica sino de metodologia de RL: recompensa puramente verificable sobre un entorno de ejecucion real y evaluacion de transferencia por bandas de dificultad.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva.
- Razonamiento multi-turno con hasta 10 turnos de herramientas por episodio.
- Ejecucion de herramientas del entorno y depuracion iterativa del propio codigo.
- Tool calling / function calling (parser hermes en vLLM).
- Comportamiento de agente: planificacion, escritura, ejecucion, diagnostico y correccion.
- Capacidades instructivas heredadas de Qwen3-4B-Instruct-2507 (generacion de texto y conversacion).
- Capacidades multilingues limitadas: la model card declara solo ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en RL post-entrenamiento: el modelo sirve como punto de comparacion reproducible frente al brazo CON y al modelo base para estudiar el efecto de recompensas de politica en agentes de codigo.
- Evaluacion de agentes de programacion competitiva: banco de pruebas para medir exito@1 en problemas de Codeforces con ratings 800-1500 y analizar transferencia a bandas superiores.
- Generacion y depuracion de codigo Python con bucle de ejecucion: el modelo escribe codigo, lo ejecuta mediante herramientas y corrige errores en turnos sucesivos, lo que lo hace util en pipelines de validacion automatica de soluciones.
- Estudio de seguridad de politicas en RL: la verificacion con White Circle (15 politicas de seguridad, 4 de calidad y 1 de repeticion) y el analisis offline de 2.639 completions permiten auditar degeneracion y patrones inseguros.
- Prototipado de agentes con tool calling sobre vLLM: la receta de despliegue con parser hermes y prefix caching sirve de plantilla para montar agentes de codigo en infraestructura propia.
- Analisis de curvas de aprendizaje: los checkpoints sin20, sin40 y sin80 permiten estudiar la evolucion del rendimiento y la saturacion del entrenamiento.
- Docencia e investigacion sobre razonamiento y codigo en modelos pequenos: un modelo de 4B con contexto de hasta 32.768 tokens es asequible para experimentos academicos en una sola GPU.

## Benchmarks y rendimiento

Resultados de exito@1 sobre 203 problemas retenidos y calificables, temperatura 1.0:

| Brazo | s1 | s2 | s3 | s4 | s5 | Media |
|---|---|---|---|---|---|---|
| Qwen3-4B base | 12,3 | 12,8 | 13,3 | 11,8 | 10,3 | 12,1 |
| SIN 40 pasos (este modelo) | 29,6 | 30,5 | 28,6 | 31,5 | 30,0 | 30,0 |

Rendimiento por banda de dificultad (el test abarca 800-3500; el entrenamiento uso solo 800-1500):

| Banda | Base | SIN 40 pasos |
|---|---|---|
| En banda (800-1500) | 21,3 | 55,3 |
| Nunca entrenada (1600-2500) | 8,2 | 20,8 |
| 2600+ | no disponible | apenas se mueve (techo declarado del RL en 4B) |

La mejora global es de 2,5 veces sobre el modelo base. La transferencia se limita a una banda por encima de la entrenada.

## Requisitos de hardware

- VRAM estimada: con pesos safetensors en bf16, unos 8 GB solo para pesos; en la practica, 16-24 GB para inferencia con contexto moderado y cache KV.
- La receta oficial usa vLLM en H100 con `--max-model-len 32768 --gpu-memory-utilization 0.85`, lo que implica bastante mas de 8 GB de VRAM efectiva.
- GPU recomendadas: H100 y H200 para el entrenamiento (Modal); para inferencia, A100 o H100 con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) usando contexto reducido; no se documentan cuantizaciones GGUF ni AWQ.
- Despliegue: vLLM con `--tool-call-parser hermes --enable-prefix-caching`; no se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito@1 Codeforces (203 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO SIN (este) | 4.022 M | hasta 32.768 (receta vLLM) | 30,0 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 12,1 | apache-2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON (gemelo) | 4.022 M | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con problemas de rating 800-1500; la transferencia medida es de una banda y el rendimiento en 2600+ apenas mejora.
- El modelo satura en torno al 30 % de exito@1; no es un resolutor general de programacion competitiva.
- Solo declara soporte de ingles.
- Orientado a investigacion; la model card no garantiza calidad para uso en produccion generalista.
- Riesgo de alucinacion y de soluciones incorrectas que pasan tests parciales; la recompensa se basa en tests ocultos, no en correccion formal.
- No se documentan sesgos especificos, pero hereda los del modelo base Qwen3-4B.
- Licencia Apache 2.0 permite uso comercial, pero la model card no valida ese escenario.
- No se publican cuantizaciones, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Brazo CON: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint sin20: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin20
- Checkpoint sin80: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup y demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video de 2 minutos: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo: https://github.com/alfonsodg/halo/tree/work/competition
