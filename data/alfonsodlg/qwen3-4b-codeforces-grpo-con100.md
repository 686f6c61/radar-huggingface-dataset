# alfonsodlg/qwen3-4b-codeforces-grpo-con100

## Resumen

Qwen3-4B Codeforces GRPO agent (CON arm, 100 steps) es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario alfonsodlg. Se trata de un agente de programacion competitiva multi-turno entrenado con GRPO (Group Relative Policy Optimization) sobre entornos, capaz de leer un enunciado de problema, razonar, escribir codigo Python, ejecutar las herramientas del entorno y depurar su propio codigo a lo largo de varios turnos. El modelo base Qwen3-4B-Instruct-2507 aporta la arquitectura transformer densa de 4.022 millones de parametros y una ventana de contexto de 32.768 tokens.

Este checkpoint concreto corresponde al brazo CON en el paso 100 de la curva de aprendizaje, y se publica explicitamente como el punto de sobreentrenamiento honesto del experimento. Los resultados de evaluacion muestran que la tasa de exito cae al 20,5 % mientras la tasa de resolucion durante el entrenamiento seguia subiendo (de 0,36 a 0,74), una firma clara de sobreajuste en los ultimos 20 pasos. El plateau se situa en torno al 30 % en el paso 40, y seguir empujando el RL sobre este conjunto de datos empeoro la evaluacion.

El modelo es relevante ahora porque documenta de forma transparente un fenomeno habitual en el post-entrenamiento con RL: mas pasos no equivalen a mejor rendimiento fuera de distribucion. Forma parte de la submission White Circle Halo Competition y se distribuye con licencia Apache 2.0, lo que facilita su inspeccion y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun comando de despliegue recomendado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros. Sobre esa base se aplico un post-entrenamiento con GRPO online sobre entornos (implementacion `grpo/environmental`, Halo 1.3.0), con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado sobre GPUs Modal H100/H200.

La tarea de entrenamiento consiste en resolver problemas de Codeforces con rating 800-1500 en Python, usando el pool `alfonsodlg/codeforces-rl-easy` (2.530 ejemplos de entrenamiento y 74 de test reservados). El brazo CON anade una doble recompensa: los tests ocultos del entorno mas tres terminos de politica de White Circle (15 politicas de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0). El gemelo controlado sin esos terminos de politica es el brazo SIN. Este checkpoint corresponde al paso 100, el ultimo de la curva, y se conserva como evidencia del sobreajuste observado.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a la resolucion de problemas.
- Generacion de codigo Python para programacion competitiva.
- Ejecucion de herramientas del entorno (tool calling) con el parser `hermes`.
- Razonamiento multi-turno: hasta 10 turnos de herramientas por episodio.
- Depuracion autonoma del propio codigo a partir de la salida de las herramientas.
- Comportamiento de agente: lectura de enunciado, planificacion, escritura, ejecucion y correccion.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Evaluacion de agentes de codigo en entornos controlados: sirve como punto de referencia para estudiar el sobreajuste en RL, comparando su rendimiento con los checkpoints con40 y con80 del mismo experimento.
- Investigacion sobre recompensas compuestas: el brazo CON permite analizar el efecto de anadir terminos de politica (seguridad, calidad, repeticion) frente al brazo SIN sin ellos.
- Generacion asistida de soluciones en Python para problemas de nivel introductorio y medio (rating 800-1500), con ejecucion y verificacion contra tests.
- Reproduccion de experimentos de GRPO: la receta, el codigo y los datasets estan publicados, lo que permite replicar la curva de aprendizaje en infraestructura propia.
- Docencia y formacion en programacion competitiva: el modelo puede explicar y depurar soluciones paso a paso dentro de un bucle de herramientas.
- Auditoria de seguridad de modelos: el autor documenta cero violaciones de politica en 2.639 completions de entrenamiento y todas las evaluaciones, con un script de minado reproducible.

## Benchmarks y rendimiento

Evaluacion success@1 sobre 203 problemas reservados, temperatura 1.0:

| Brazo | Media success@1 |
|---|---|
| Base Qwen3-4B | 12,1 |
| CON 40 pasos (5 semillas) | 29,0 |
| CON 80 pasos (3 semillas) | 30,0 |
| CON 100 pasos (este modelo, 3 semillas) | 20,5 |

La tasa de resolucion durante el entrenamiento subio de 0,36 a 0,74, mientras la evaluacion cayo a 20,5 % en el paso 100, lo que confirma el sobreajuste. El plateau se alcanza en torno al 30 % hacia el paso 40.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros en precision completa (bf16) se requieren aproximadamente 8 GB solo para los pesos, mas cache KV y overhead.
- GPU recomendadas: el autor menciona H100/H200 para el entrenamiento; para inferencia con vLLM en H100 recomienda `--max-model-len 32768 --gpu-memory-utilization 0.85`.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 16 GB o mas (RTX 4090, RTX 4080) en cuantizacion, aunque no se aportan cifras concretas.
- Opciones de despliegue: vLLM con `--tool-call-parser hermes --enable-prefix-caching`; otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Success@1 (Codeforces, held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CON 100) | 4.022 M | 32.768 | 20,5 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | 32.768 | 12,1 | Apache 2.0 | Hugging Face |
| CON 80 pasos (mismo experimento) | 4.022 M | 32.768 | 30,0 | Apache 2.0 | Hugging Face |
| CON 40 pasos (mismo experimento) | 4.022 M | 32.768 | 29,0 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a otros modelos de programacion competitiva ajenos a este experimento.

## Limitaciones y advertencias

- Sobreajuste documentado: el rendimiento en evaluacion cae al 20,5 % en el paso 100 pese a mejorar en entrenamiento; para uso practico conviene preferir los checkpoints con40 o con80.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo de codigo, puede generar soluciones plausibles pero incorrectas, por lo que requiere verificacion contra tests.
- Limitacion de idioma: solo ingles segun la model card.
- Limitacion de dominio: entrenado exclusivamente con problemas de Codeforces de rating 800-1500 en Python; el rendimiento fuera de ese rango o en otros lenguajes no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Caveat de produccion: el checkpoint se publica como datapoint de sobreentrenamiento, no como modelo recomendado para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint con40: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint con80: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con80
- Brazo SIN: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup y curva de aprendizaje: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo del experimento: https://github.com/alfonsodg/halo/tree/work/competition
