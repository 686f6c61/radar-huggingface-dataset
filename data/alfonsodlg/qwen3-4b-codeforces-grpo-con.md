# alfonsodlg/qwen3-4b-codeforces-grpo-con

## Resumen

Qwen3-4B Codeforces GRPO agent (rama CON, 40 pasos) es un ajuste fino por refuerzo del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por alfonsodlg, que lo convierte en un agente de programacion competitiva multi-turno. El modelo lee el enunciado de un problema de Codeforces, razona, escribe codigo Python, ejecuta las herramientas del entorno y depura su propio codigo a lo largo de varios turnos. Forma parte de la submission White Circle Halo Competition.

El entrenamiento se realizo con GRPO online sobre entornos (hasta 10 turnos de herramienta por episodio), usando problemas de Codeforces con rating 800-1500 en Python y un pool de 2530 problemas de entrenamiento y 74 de test reservado. La rama CON incorpora una doble recompensa: los tests ocultos del entorno mas tres terminos de politica White Circle (15 de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0).

La relevancia de este checkpoint radica en que demuestra que la conformacion de seguridad (safety shaping) mediante terminos de politica no penaliza el rendimiento frente a la rama sin politicas (SIN) a igual computo, y que en el par extendido de 80 pasos la rama CON supera a la SIN. El modelo tiene 4.022.468.096 parametros, licencia Apache 2.0 y esta pensado exclusivamente para generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507), ajustada con GRPO para uso como agente |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la receta de despliegue sugiere hasta 32768 tokens en H100) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros, y se post-entrena mediante GRPO online sobre entornos con la libreria Halo 1.3.0 (variante `grpo/environmental`). Cada episodio permite hasta 10 turnos de uso de herramientas, con 4 generaciones por paso y temperatura 1.0, ejecutado sobre GPUs Modal H100/H200. La tarea de entrenamiento son problemas de Codeforces con rating 800-1500 en Python, extraidos del dataset alfonsodlg/codeforces-rl-easy (2530 ejemplos de entrenamiento y 74 de test reservado), complementado con open-r1/codeforces.

La innovacion principal es la doble recompensa de la rama CON: ademas de la senal de los tests ocultos del entorno, se anaden tres terminos de politica White Circle (15 politicas de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0). El experimento compara esta rama con una gemela controlada sin terminos de politica (rama SIN) para medir el coste de la conformacion de seguridad. El autor reporta cero violaciones de politica en todas las ejecuciones y checkpoints, verificado tanto por la API de White Circle como por un analisis offline de 2639 completions de entrenamiento y todas las evaluaciones, sin repeticion degenerada ni patrones inseguros.

## Capacidades

- Generacion de codigo Python orientada a programacion competitiva (resolucion de problemas de Codeforces).
- Razonamiento multi-turno con uso de herramientas: lectura del enunciado, escritura de codigo, ejecucion en entorno y depuracion iterativa.
- Soporte de tool calling / function calling (el despliegue recomendado usa `--tool-call-parser hermes`).
- Comportamiento de agente con hasta 10 turnos de herramienta por episodio.
- Depuracion autonoma del propio codigo a partir de la retroalimentacion del entorno.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agente de resolucion de problemas de programacion competitiva: el modelo recibe el enunciado, genera una solucion Python, la ejecuta contra tests y la corrige en turnos sucesivos, adecuado por su entrenamiento especifico en ratings 800-1500.
- Generacion de codigo con verificacion en bucle: integrado en un pipeline que ejecuta el codigo producido y devuelve errores al modelo, aprovechando su capacidad de depuracion multi-turno.
- Asistente de formacion en algoritmica: puede emplearse para generar y validar soluciones de ejercicios de nivel basico-medio, con la ventaja de que el propio modelo comprueba sus resultados contra tests.
- Investigacion en RL sobre entornos de codigo: sirve como checkpoint de referencia para estudiar el efecto de terminos de politica de seguridad en el rendimiento de agentes entrenados con GRPO.
- Evaluacion de seguridad en agentes de codigo: al incluir politicas de seguridad en la recompensa, es util para comparar comportamiento seguro frente a la rama SIN en despliegues experimentales.
- Prototipado de agentes con tool calling en vLLM: su receta de despliegue con `--tool-call-parser hermes` y prefix caching facilita montar un servicio de agente para pruebas internas.
- Benchmarking de transferencia de habilidad: el modelo permite medir como un entrenamiento en ratings 800-1500 transfiere parcialmente a bandas superiores (21.4 en 1600-2500 frente a 53.4 en banda entrenada).

## Benchmarks y rendimiento

Resultados de evaluacion success@1 sobre 203 problemas reservados evaluables, temperatura 1.0, cinco semillas (s1 a s5):

| Modelo | s1 | s2 | s3 | s4 | s5 | Media |
|---|---|---|---|---|---|---|
| Base Qwen3-4B | 12.3 | 12.8 | 13.3 | 11.8 | 10.3 | 12.1 |
| CON 40 pasos (este modelo) | 27.6 | 28.6 | 27.6 | 30.5 | 30.5 | 29.0 |
| SIN 40 pasos (sin politicas) | 29.6 | 30.5 | 28.6 | 31.5 | 30.0 | 30.0 |

Rendimiento por banda de dificultad (entrenamiento solo en 800-1500):

| Banda | Success@1 |
|---|---|
| En banda (800-1500) | 53.4 |
| Nunca entrenada (1600-2500) | 21.4 |
| 2600+ | 5.4 |

En el par extendido de 80 pasos, la rama CON alcanza 30.0 frente a 27.8 de la rama SIN.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 4.022 millones de parametros en safetensors (repo de 8.1 GB), la inferencia en BF16 requiere aproximadamente 8 GB de pesos mas overhead de KV cache y activaciones.
- GPU recomendadas: H100 o H200 segun la receta del autor (entrenamiento en Modal H100/H200); la configuracion de despliegue sugiere `--max-model-len 32768 --gpu-memory-utilization 0.85` en H100.
- GPU de consumo: no se confirma explicitamente en la informacion disponible; por tamano, un modelo de 4B en cuantizacion de 4 bits podria caber en GPUs de consumo con 8-12 GB, pero no hay datos verificados.
- Opciones de despliegue: vLLM es la opcion documentada (`vllm serve alfonsodlg/qwen3-4b-codeforces-grpo-con --port 8000 --tool-call-parser hermes --enable-prefix-caching`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Success@1 (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO CON 40 (este) | 4.022 M | no disponible | 29.0 | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO SIN 40 | 4.022 M (base) | no disponible | 30.0 | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON 80 | 4.022 M (base) | no disponible | 30.0 | Apache 2.0 | Hugging Face |
| Qwen3-4B Instruct-2507 (base) | 4.022 M | no disponible | 12.1 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de programacion competitiva en la informacion proporcionada para una comparacion mas amplia.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el soporte de otros idiomas no esta garantizado.
- Especializado en problemas de Codeforces con rating 800-1500; el rendimiento cae a 21.4 en la banda 1600-2500 y a 5.4 en 2600+, por lo que no es adecuado para problemas de alta dificultad.
- Entrenado solo en Python; no se documenta soporte de otros lenguajes de programacion.
- Riesgo de alucinacion y de generar codigo incorrecto en problemas fuera de la distribucion de entrenamiento.
- Aunque el autor reporta cero violaciones de politica, la conformacion de seguridad se limita a las 15 politicas de seguridad, 4 de calidad y 1 de repeticion de White Circle; no cubre riesgos no contemplados por dichas politicas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de investigacion sin garantias de produccion.
- La longitud de contexto efectiva no esta documentada; la receta de despliegue sugiere 32768 tokens, pero no se confirma como contexto nativo del modelo base.
- El checkpoint de 20 pasos de la curva fue descartado por el autor debido a un problema de rate limiting previo a la correccion del protocolo; solo los checkpoints de 40 pasos en adelante son fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset complementario: https://huggingface.co/datasets/open-r1/codeforces
- Checkpoint CON 80 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con80
- Checkpoint CON 100 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con100
- Checkpoint SIN 80 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Writeup: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo: https://github.com/alfonsodg/halo/tree/work/competition
