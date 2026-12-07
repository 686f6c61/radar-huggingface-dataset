# alfonsodlg/qwen3-4b-codeforces-grpo-con80

## Resumen

Qwen3-4B Codeforces GRPO agent (CON arm, 80 pasos) es un ajuste fino mediante aprendizaje por refuerzo del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario alfonsodlg. El objetivo es convertir un modelo de lenguaje generalista de 4.000 millones de parametros en un agente multi-turno especializado en programacion competitiva: el modelo lee el enunciado de un problema de Codeforces, razona, escribe codigo Python, ejecuta las herramientas del entorno y depura su propio codigo a lo largo de varios turnos.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre entornos, con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado sobre GPUs H100 y H200 en Modal. El checkpoint corresponde al brazo CON (con terminos de politica de recompensa) en el paso 80, que segun el autor es el mejor modelo dentro de la banda del experimento y supera al punto equivalente sin politicas (SIN arm).

La relevancia de esta ficha es doble: por un lado documenta una tecnica de post-entrenamiento con RL sobre entornos reales de ejecucion de codigo; por otro, publica una comparacion controlada entre un brazo con recompensas de politica (seguridad, calidad, repeticion) y otro sin ellas, mostrando que la conformacion de politicas no degrada el rendimiento e incluso lo mejora en este punto del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con GRPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. Sobre esa base se aplica un post-entrenamiento con GRPO (Group Relative Policy Optimization) en modalidad "environmental", usando el framework Halo 1.3.0. Cada episodio de entrenamiento permite hasta 10 turnos de herramientas: el modelo recibe el enunciado, genera razonamiento y codigo, ejecuta el codigo en el entorno, observa el resultado de los tests y puede iterar. Se generan 4 muestras por paso con temperatura 1.0, y el entrenamiento se ejecuto en GPUs H100 y H200 sobre Modal.

La innovacion principal es el diseno experimental de dos brazos. El brazo CON (este checkpoint) combina la recompensa del entorno (tests ocultos de Codeforces) con tres terminos de politica del sistema "White Circle": 15 politicas de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0. El brazo SIN, sin esos terminos, sirve como gemelo controlado. El conjunto de datos de entrenamiento es alfonsodlg/codeforces-rl-easy (2530 problemas de entrenamiento y 74 de test reservados), complementado con open-r1/codeforces, restringido a problemas con rating 800-1500 en Python.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva con razonamiento previo.
- Razonamiento multi-turno con uso de herramientas: ejecutar codigo, leer la salida y depurar en iteraciones sucesivas.
- Soporte de tool calling en formato Hermes (el ejemplo de despliegue usa --tool-call-parser hermes).
- Comportamiento de agente: planificacion, escritura de codigo, ejecucion, diagnostico de errores y correccion.
- Capacidad de generalizacion a bandas de dificultad no entrenadas: segun el autor, obtiene 21.6 en la banda 1600-2500 frente a 8.2 del modelo base.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito mas alla del razonamiento textual.

## Casos de uso

- Agente de resolucion de problemas de programacion competitiva: el modelo recibe un enunciado, genera una solucion Python, la ejecuta contra los tests del entorno y corrige errores en turnos sucesivos, aprovechando el entrenamiento especifico en Codeforces con ratings 800-1500.
- Asistente de depuracion iterativa en pipelines de evaluacion: integrado con un ejecutor de codigo, puede leer trazas de error y proponer parches sucesivos, gracias a su entrenamiento con hasta 10 turnos de herramientas por episodio.
- Generacion de tests y soluciones de referencia en plataformas de ensenanza: el modelo puede producir soluciones y explicaciones para problemas de nivel introductorio-medio (rating 800-1500), un rango bien cubierto por su dataset de entrenamiento.
- Evaluacion de tecnicas de RL sobre entornos: sirve como checkpoint de referencia para reproducir el experimento CON frente al brazo SIN y medir el efecto de las recompensas de politica en el rendimiento.
- Investigacion sobre seguridad en agentes de codigo: al haberse validado con 15 politicas de seguridad y una mina offline sobre 2639 completions de entrenamiento, es util como caso de estudio de conformacion de politicas sin perdida de rendimiento.
- Prototipado de agentes de codigo en local o en servidores modestos: con 4.000 millones de parametros y licencia Apache 2.0, puede desplegarse con vLLM en una unica GPU para experimentar con bucles de ejecucion y depuracion.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (success@1, 203 problemas reservados evaluables, temperatura 1.0):

| Brazo | Media success@1 |
|---|---|
| Base Qwen3-4B | 12.1 |
| CON 80 pasos (este modelo, 3 semillas) | 30.0 |
| SIN 80 pasos (sin politicas, 3 semillas) | 27.8 |

Desglose por banda de dificultad citado por el autor:

| Banda | Este modelo | Base Qwen3-4B |
|---|---|---|
| r800-1500 | 57.0 | 21.3 |
| r1600-2500 (nunca entrenada) | 21.6 | 8.2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros en safetensors (aproximadamente 8 GB en fp16/bf16), se requiere al menos una GPU con 16-24 GB para pesos sin cuantizar mas cache KV.
- El ejemplo de despliegue de la model card usa vLLM con --max-model-len 32768 y --gpu-memory-utilization 0.85 en H100; el autor menciona H100 y H200 para el entrenamiento.
- Cabe en GPU de consumo con cuantizacion (por ejemplo, RTX 4090 de 24 GB en bf16 o formatos GGUF de 4-8 bits), aunque no se publican cuantizaciones en el repo.
- Opciones de despliegue: vLLM con --tool-call-parser hermes y --enable-prefix-caching; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CON 80) | 4.022 M | no disponible (ejemplo a 32k) | 30.0 success@1 en Codeforces 800-1500 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 12.1 success@1 en el mismo conjunto | apache-2.0 | Hugging Face |
| SIN 80 (gemelo sin politicas) | 4.022 M | no disponible | 27.8 success@1 en el mismo conjunto | apache-2.0 | Hugging Face |

No se dispone de comparaciones con otros modelos de programacion competitiva (por ejemplo, variantes especializadas de mayor tamano) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Especializado en problemas de Codeforces con rating 800-1500 en Python; su rendimiento fuera de ese dominio (otros lenguajes, otro tipo de tareas) no esta evaluado.
- Riesgo de alucinacion y de soluciones incorrectas: success@1 del 30.0 sobre el conjunto reservado implica que aproximadamente el 70% de los intentos fallan en el primer intento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos del Qwen3-4B-Instruct-2507 subyacente, no documentados en esta ficha.
- Depende de un entorno de ejecucion de codigo y de un parser de tool calling (Hermes) para funcionar como agente; sin esas piezas se comporta como un modelo de texto convencional.
- El checkpoint corresponde al paso 80 de un experimento; no se documenta estabilidad mas alla de las 3 semillas evaluadas ni el comportamiento en el paso 100.
- No se publican cuantizaciones GGUF ni otros formatos, lo que limita el despliegue en entornos sin vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con80
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Brazo SIN (gemelo sin politicas): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Checkpoint con40: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint con100: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con100
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset complementario: https://huggingface.co/datasets/open-r1/codeforces
- Writeup del experimento: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo del experimento: https://github.com/alfonsodg/halo/tree/work/competition
- Script de analisis offline: competition/analysis/mine_full.py en el repositorio anterior
