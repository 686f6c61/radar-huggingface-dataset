# alfonsodlg/qwen3-4b-codeforces-grpo-sin

## Resumen

Qwen3-4B Codeforces GRPO agent (SIN arm) es un ajuste fino por refuerzo del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario alfonsodlg, que lo convierte en un agente de programacion competitiva multi-turno. El modelo lee el enunciado de un problema de Codeforces, razona, escribe codigo Python, ejecuta las herramientas del entorno y depura su propio codigo a lo largo de hasta 10 turnos de herramientas por episodio. El checkpoint publicado corresponde al brazo SIN tras 40 pasos de entrenamiento, que fue el enviado a la competicion White Circle Halo.

La relevancia de esta ficha es doble: por un lado demuestra que el RL online con GRPO sobre entornos puede multiplicar por 2,5 el rendimiento de un modelo de 4.000 millones de parametros en tareas de codigo competitivo (de 12,1 a 30,0 en success@1); por otro, sirve como caso de estudio controlado sobre recompensas de politica frente a recompensas de entorno, ya que existe un gemelo con 20 recompensas de politica (el brazo CON) para comparar.

Arquitectura transformer densa heredada de la familia Qwen3, con 4.022.468.096 parametros totales, licencia Apache 2.0 y pesos en safetensors. El modelo esta orientado a investigacion sobre post-entrenamiento con RL de agentes de codigo y no declara un contexto nativo distinto del de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros, y se post-entrena mediante GRPO online sobre entornos (implementacion `grpo/environmental`, Halo 1.3.0). El entrenamiento se ejecuto en Modal sobre GPUs H100/H200, con 4 generaciones por paso y temperatura 1.0. La tarea consiste en resolver problemas de Codeforces con rating 800-1500 en Python, usando el pool de datos alfonsodlg/codeforces-rl-easy (2.530 problemas de entrenamiento y 74 de test reservado) y open-r1/codeforces.

El brazo SIN recibe unicamente recompensa de entorno (los tests ocultos), sin terminos de politica. Esto lo convierte en el control experimental frente al brazo CON, que anade 20 recompensas de politica de White Circle. El checkpoint publicado esta en el paso 40; segun el autor, ambos brazos saturan antes del paso 20 con una meseta en torno al 30 % de exito. El entrenamiento completo termina en el paso 96.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva, con razonamiento previo a la escritura del codigo.
- Agente multi-turno: hasta 10 turnos de herramientas por episodio, con ejecucion de codigo y depuracion iterativa.
- Tool calling / function calling, con parser de tool calls compatible con Hermes en vLLM.
- Autocorreccion: puede leer errores de ejecucion y reescribir su solucion en turnos posteriores.
- Razonamiento paso a paso orientado a algoritmos y estructuras de datos.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- No se declaran capacidades de vision, audio ni modo thinking explicito mas alla del razonamiento generado.

## Casos de uso

- Evaluacion de RL sobre agentes de codigo: el modelo sirve como referencia reproducible para medir como GRPO con recompensa de entorno afecta a un modelo de 4B, usando el gemelo CON como control.
- Generacion de soluciones en pipelines de programacion competitiva: dado un enunciado, el agente produce codigo Python, lo ejecuta contra casos de prueba y lo depura en varios turnos.
- Asistente de depuracion automatizada: el bucle de ejecucion y correccion permite integrarlo en entornos donde el modelo recibe feedback de un interprete y debe iterar hasta pasar los tests.
- Investigacion sobre recompensas de politica: el par SIN/CON permite estudiar si las recompensas de seguridad y calidad alteran el rendimiento en tareas de codigo.
- Prototipado de agentes con tool calling en vLLM: el checkpoint se sirve con `--tool-call-parser hermes` y prefix caching, lo que facilita montar un agente de codigo con herramientas en produccion interna.
- Benchmarking de transferencia de dificultad: util para estudiar cuanto generaliza el RL entrenado en problemas 800-1500 hacia bandas superiores (1600-2500), donde el autor reporta una mejora de 8,2 a 20,8.
- Docencia y experimentacion con post-entrenamiento: al ser un modelo de 4B con licencia Apache 2.0, es viable reproducir el pipeline en hardware modesto.

## Benchmarks y rendimiento

Resultados de success@1 sobre 203 problemas reservados y calificables, temperatura 1.0, segun la model card:

| Brazo | s1 | s2 | s3 | s4 | s5 | Media |
|---|---|---|---|---|---|---|
| Base Qwen3-4B | 12,3 | 12,8 | 13,3 | 11,8 | 10,3 | 12,1 |
| SIN 40 pasos (este modelo) | 29,6 | 30,5 | 28,6 | 31,5 | 30,0 | 30,0 |

Desglose por banda de dificultad (test 800-3500; entrenamiento solo 800-1500):

| Banda | Base | SIN 40 pasos |
|---|---|---|
| En banda (800-1500) | 21,3 | 55,3 |
| Nunca entrenada (1600-2500) | 8,2 | 20,8 |
| 2600+ | sin mejora apreciable | sin mejora apreciable |

## Requisitos de hardware

- VRAM estimada: en bf16/fp16, aproximadamente 8 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. Son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: el autor entreno en H100/H200 y sugiere `--max-model-len 32768 --gpu-memory-utilization 0.85` en H100. Para inferencia, una A100 o H100 dan margen sobrado; una RTX 4090 (24 GB) es suficiente en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB en bf16 y en tarjetas de 8 GB con cuantizacion.
- Despliegue: vLLM es la opcion documentada (`vllm serve ... --tool-call-parser hermes --enable-prefix-caching`); al ser safetensors, tambien es convertible a llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| SIN 40 pasos (este) | 4,02 B | no disponible | 30,0 success@1 | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 12,1 success@1 | Apache 2.0 |
| CON arm (gemelo con recompensas de politica) | 4,02 B | no disponible | no disponible en esta ficha | Apache 2.0 |
| sin20 / sin80 (mismos brazos en otros pasos) | 4,02 B | no disponible | no disponible en esta ficha | Apache 2.0 |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a los checkpoints de la misma familia publicados por el autor.

## Limitaciones y advertencias

- Entrenado solo con problemas de rating 800-1500: la transferencia medida es de una banda hacia arriba (1600-2500); en 2600+ no hay mejora apreciable.
- Techo realista de RL en un modelo de 4B: el autor lo reconoce explicitamente y la meseta se alcanza antes del paso 20.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion en el razonamiento y en la interpretacion del enunciado; el bucle de ejecucion mitiga parte del problema, pero no lo elimina.
- Uso previsto de investigacion: no hay garantias de robustez para produccion fuera de tareas de codigo competitivo.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 antes de un despliegue comercial.
- El autor reporta cero violaciones de politica en todas las ejecuciones y checkpoints, con verificaciones de la API de White Circle (15 politicas de seguridad, 4 de calidad y 1 de repeticion) y una revision offline de 2.639 completions de entrenamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset adicional: https://huggingface.co/datasets/open-r1/codeforces
- Brazo CON (gemelo con recompensas de politica): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint sin20: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin20
- Checkpoint sin80: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Writeup con receta de entrenamiento y comando de evaluacion: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo del proyecto: https://github.com/alfonsodg/halo/tree/work/competition
