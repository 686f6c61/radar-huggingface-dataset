# alfonsodlg/qwen3-4b-codeforces-grpo-con100

## Resumen

Qwen3-4B Codeforces GRPO agent (CON arm, 100 steps) es un ajuste fino por refuerzo del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario alfonsodlg. El objetivo es convertir un modelo instructivo generalista de 4.000 millones de parametros en un agente de programacion competitiva multi-turno capaz de leer un enunciado de Codeforces, razonar, escribir codigo Python, invocar herramientas del entorno y depurar su propio codigo a lo largo de varios turnos.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre entornos, con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado en GPUs H100/H200. El conjunto de tareas son problemas de Codeforces con rating 800-1500 en Python, extraidos de un pool de 2.530 problemas de entrenamiento y 74 de test reservados.

Este checkpoint concreto es el punto final (paso 100) de la rama CON, que combina la recompensa del entorno (tests ocultos) con tres terminos de politica de "White Circle" (15 de seguridad, 4 de calidad y 1 de repeticion). El autor lo publica explicitamente como el dato honesto de sobreentrenamiento: la tasa de exito en evaluacion cae al 20,5% mientras la tasa de entrenamiento seguia subiendo, una firma clara de overfitting en los ultimos 20 pasos. Su interes es, por tanto, tanto practico como metodologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. Sobre esa base se aplica un post-entrenamiento con GRPO online sobre entornos (implementacion `grpo/environmental`, Halo 1.3.0), con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso, temperatura 1.0 y ejecucion en Modal sobre H100/H200. La tarea es resolver problemas de Codeforces con rating 800-1500 en Python, usando el pool `alfonsodlg/codeforces-rl-easy` (2.530 de entrenamiento, 74 de test reservados) y el dataset `open-r1/codeforces`.

La innovacion principal del experimento es la rama CON: la recompensa combina los tests ocultos del entorno con tres terminos de politica de White Circle (15 politicas de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0). El gemelo controlado sin esos terminos de politica es la rama SIN, publicada como `alfonsodlg/qwen3-4b-codeforces-grpo-sin`. El autor reporta cero violaciones de politica en todas las ejecuciones y checkpoints, verificado con la API de White Circle y con un analisis offline sobre 2.639 completaciones de entrenamiento y todas las evaluaciones.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva (rating 800-1500).
- Razonamiento multi-turno: lee el enunciado, planifica, escribe codigo y lo depura a lo largo de hasta 10 turnos.
- Uso de herramientas del entorno (tool calling / function calling), con parser compatible con Hermes en vLLM.
- Comportamiento agentico: ejecucion de codigo, lectura de resultados de tests y auto-correccion.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, razonamiento e instrucciones generales), aunque el ajuste esta orientado a la tarea de Codeforces.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agente de resolucion de problemas de programacion competitiva: el modelo recibe el enunciado, genera la solucion en Python, la ejecuta con las herramientas del entorno y la corrige segun los fallos de los tests, aprovechando su entrenamiento especifico en Codeforces 800-1500.
- Evaluacion de pipelines de RL para codigo: sirve como punto de referencia del sobreentrenamiento (paso 100 con exito del 20,5% frente al 30% del paso 80), util para estudiar curvas de aprendizaje y estrategias de early stopping.
- Generacion de codigo asistida con verificacion: integrado en un bucle de ejecucion de tests, el modelo puede proponer y validar soluciones antes de devolverlas al usuario.
- Estudio de seguridad en agentes de codigo: al incluir terminos de politica de seguridad y calidad en la recompensa, es un caso de analisis de como penalizaciones de politica afectan al comportamiento final del agente.
- Base para experimentos de ablacion: junto con la rama SIN, permite comparar el efecto de las recompensas de politica en el rendimiento y la seguridad del agente.
- Prototipado de agentes de codigo en local o en servidor: con 4.000 millones de parametros y despliegue via vLLM, es viable para entornos de desarrollo con una sola GPU de gama alta.
- Docencia e investigacion en post-entrenamiento: su model card documenta receta, comando de evaluacion y curva de aprendizaje completa, lo que facilita reproducir el experimento.

## Benchmarks y rendimiento

Resultados de evaluacion publicados por el autor (success@1 sobre 203 problemas reservados evaluables, temperatura 1.0):

| Modelo / checkpoint | Success@1 medio |
|---|---|
| Base Qwen3-4B | 12,1 |
| CON 40 pasos (5 semillas) | 29,0 |
| CON 80 pasos (3 semillas) | 30,0 |
| CON 100 pasos (este modelo, 3 semillas) | 20,5 |

El autor senala que la tasa de resolucion en entrenamiento seguia subiendo (de 0,36 a 0,74) mientras la de evaluacion caia, lo que interpreta como sobreentrenamiento en los ultimos 20 pasos. La meseta de rendimiento se situa en torno al 30% a partir del paso 40. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros, en FP16 requiere aproximadamente 8 GB solo para pesos, mas cache KV y overhead del servidor.
- El ejemplo oficial de despliegue usa vLLM con `--tool-call-parser hermes --enable-prefix-caching`; en H100 anade `--max-model-len 32768 --gpu-memory-utilization 0.85`.
- GPU recomendadas: H100/H200 para el entrenamiento (Modal); para inferencia con contexto de 32K se recomienda una GPU de 80 GB o superior. En consumer GPU cabe en FP16 en tarjetas con 16-24 GB (por ejemplo RTX 4090) si se reduce la longitud de contexto o se cuantiza.
- Opciones de despliegue: vLLM (soporte oficial en la model card); llama.cpp, Ollama y TGI no estan documentados por el autor y requeririan conversion de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO CON100 (este) | 4,02 B | no disponible (ejemplo con 32K) | 20,5 success@1 | apache-2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON80 | 4,02 B | no disponible | 30,0 success@1 | apache-2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON40 | 4,02 B | no disponible | 29,0 success@1 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 12,1 success@1 | apache-2.0 | Hugging Face |

La comparativa con modelos externos de la misma categoria (por ejemplo, otros agentes de codigo de 4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreentrenamiento documentado: la tasa de exito en evaluacion cae al 20,5% en el paso 100 frente al 30,0% del paso 80; el propio autor lo publica como dato negativo y recomienda no usar este checkpoint como referencia de rendimiento.
- Especializacion estrecha: entrenado solo con problemas de Codeforces rating 800-1500 en Python; su rendimiento fuera de ese dominio (otros lenguajes, otros tipos de tarea) no esta caracterizado.
- Idioma: la model card declara solo ingles; el comportamiento en castellano no esta evaluado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, aunque es inherente a los modelos generativos de codigo.
- Sesgos: no documentados por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Despliegue: el soporte de tool calling esta validado con vLLM y el parser Hermes; otras pilas de inferencia no estan documentadas.
- Madurez: modelo con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint CON 40 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint CON 80 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con80
- Rama SIN (control sin terminos de politica): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup del experimento: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo (2 min): https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo del experimento: https://github.com/alfonsodg/halo/tree/work/competition
