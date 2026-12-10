# alfonsodlg/qwen3-4b-codeforces-grpo-con80

## Resumen

Qwen3-4B Codeforces GRPO agent (CON arm, step 80) es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario alfonsodlg, orientado a convertir un modelo de lenguaje generalista de 4.000 millones de parametros en un agente de programacion competitiva multi-turno. El modelo lee el enunciado de un problema de Codeforces, razona, escribe codigo Python, ejecuta las herramientas del entorno y depura su propio codigo a lo largo de varios turnos. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre entornos, con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado en GPUs H100/H200 de Modal. Este checkpoint corresponde al brazo CON del experimento (con terminos de politica de seguridad y calidad) en el paso 80, descrito por el autor como el mejor modelo del experimento dentro de su banda de dificultad.

Su relevancia reside en que demuestra que el ajuste con refuerzo sobre entornos reales (ejecucion de codigo y tests ocultos) mejora de forma medible y transferible la capacidad de resolucion de problemas de programacion en un modelo pequeno de 4B, con un incremento de exito@1 del 12,1% al 30,0% respecto a la base, y con transferencia a una banda de dificultad no entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parametros, y se post-entrena mediante GRPO (Group Relative Policy Optimization) sobre entornos (`grpo/environmental`, Halo 1.3.0). Cada episodio permite hasta 10 turnos de herramientas, con 4 generaciones por paso y temperatura 1.0; el entrenamiento se ejecuto en GPUs H100 y H200 de Modal. Las tareas son problemas de Codeforces con rating 800-1500 en Python, extraidos del dataset `alfonsodlg/codeforces-rl-easy` (2.530 ejemplos de entrenamiento y 74 de test reservados).

La recompensa del brazo CON combina los tests ocultos del entorno con tres terminos de politica de White Circle: 15 politicas de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0. El gemelo controlado sin terminos de politica es el brazo SIN. El autor reporta cero violaciones de politica en todas las ejecuciones y checkpoints del experimento, verificado mediante veredictos de la API de White Circle y un analisis offline sobre 2.639 completaciones de entrenamiento y todas las evaluaciones.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva con razonamiento previo.
- Razonamiento multi-turno con uso de herramientas: ejecutar codigo, leer salidas y depurar errores entre turnos (hasta 10 turnos por episodio).
- Soporte de tool calling / function calling (parser `hermes` en vLLM).
- Comportamiento de agente: planificacion, escritura de codigo, ejecucion y correccion iterativa.
- Razonamiento matematico y algoritmico orientado a problemas de competicion.
- Capacidad multilingue limitada: el modelo esta etiquetado solo para ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agente de resolucion de problemas de programacion competitiva: el modelo recibe un enunciado, genera una solucion Python, la ejecuta contra tests y la corrige en turnos sucesivos, aprovechando su entrenamiento especifico en Codeforces 800-1500.
- Generacion de codigo con verificacion automatica: integrado en un pipeline que ejecuta el codigo generado y devuelve los errores al modelo, mejora la tasa de soluciones correctas frente a la generacion en un solo paso.
- Asistente de depuracion interactivo: dado un fragmento de codigo y un fallo, el modelo puede proponer correcciones y validarlas ejecutando el codigo en un sandbox.
- Evaluacion de modelos de razonamiento: sirve como referencia de ajuste GRPO sobre entornos para comparar tecnicas de post-entrenamiento en modelos de 4B.
- Prototipado de agentes con tool calling en vLLM: su soporte de parser `hermes` y prefix caching facilita desplegar agentes de codigo en produccion ligera.
- Generacion de tests y casos de prueba: el modelo puede razonar sobre los casos limite de un problema y proponer entradas de prueba, util en entornos educativos de algoritmica.
- Investigacion en RL aplicado a LLM: el checkpoint y sus variantes (con40, con100, SIN) permiten estudiar curvas de aprendizaje y el efecto de terminos de politica en la recompensa.

## Benchmarks y rendimiento

Resultados de exito@1 sobre 203 problemas reservados y calificables, temperatura 1.0, segun la model card:

| Modelo / brazo | Media exito@1 |
|---|---|
| Qwen3-4B base | 12,1 |
| CON 80 pasos (este modelo, 3 semillas) | 30,0 |
| SIN 80 pasos (sin politicas, 3 semillas) | 27,8 |

Desglose adicional reportado por el autor:

| Banda de rating | CON 80 pasos | Base |
|---|---|---|
| r800-1500 (entrenada) | 57,0% | 21,3% |
| r1600-2500 (no entrenada) | 21,6% | 8,2% |

## Requisitos de hardware

- VRAM estimada: en BF16, los 4.022 millones de parametros ocupan aproximadamente 8 GB de pesos, mas cache KV; con contexto de 32.768 tokens se recomienda al menos 24 GB.
- GPU recomendadas: H100 o H200 para el entrenamiento (segun la model card); para inferencia, A100 40/80 GB o RTX 4090 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion, no publicada en el repo.
- Despliegue: vLLM con `--tool-call-parser hermes --enable-prefix-caching`; en H100 el autor sugiere `--max-model-len 32768 --gpu-memory-utilization 0.85`. No se documentan opciones GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito@1 (Codeforces 800-1500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO CON80 (este) | 4,02 B | 32.768 | 57,0% (banda entrenada) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | 32.768 (heredado) | 21,3% | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO SIN80 | 4,02 B | 32.768 | 27,8 (media global) | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON100 | 4,02 B | 32.768 | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera inferior.
- Especializado en problemas de Codeforces de rating 800-1500; el rendimiento decae fuera de esa banda (21,6% en 1600-2500), aunque sigue por encima de la base.
- Riesgo de alucinacion en la comprension de enunciados y en la generacion de codigo; el bucle de ejecucion y depuracion mitiga pero no elimina los fallos.
- El modelo esta disenado como agente con acceso a herramientas de ejecucion; desplegarlo sin sandbox seguro expone riesgos de ejecucion de codigo no confiable.
- Los terminos de politica de seguridad se validaron con la API de White Circle y un analisis offline; no sustituyen a una evaluacion de seguridad independiente en produccion.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el comportamiento del modelo.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- El numero de descargas (80) y de likes (0) es bajo; se trata de un checkpoint de investigacion, no de un modelo con validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con80
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Brazo SIN (control): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Checkpoint con40: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint con100: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con100
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup del experimento: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo del experimento: https://github.com/alfonsodg/halo/tree/work/competition
