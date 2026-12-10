# alfonsodlg/qwen3-4b-codeforces-grpo-sin20

## Resumen

Qwen3-4B Codeforces GRPO SIN20 es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario alfonsodlg, orientado a convertir un modelo de lenguaje generalista de 4.022 millones de parametros en un agente de programacion competitiva multiturno. El modelo lee el enunciado de un problema de Codeforces, razona, escribe codigo Python, ejecuta las herramientas del entorno y depura su propio codigo a lo largo de varios turnos de interaccion.

El entrenamiento se realizo mediante GRPO (Group Relative Policy Optimization) online sobre entornos, con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado en GPUs H100 y H200 de Modal. Este checkpoint concreto corresponde al brazo SIN (recompensa unicamente del entorno, basada en tests ocultos, sin terminos de politica) en el paso 20 de la curva de aprendizaje, dentro de la competicion White Circle Halo.

Su relevancia radica en que demuestra que practicamente todo el aprendizaje util se produce antes del paso 20: este checkpoint alcanza ya la meseta de rendimiento (~30% de exito) que el checkpoint enviado a la competicion (40 pasos) mide con 5 semillas. Resulta util como referencia de eficiencia de entrenamiento y como modelo ligero de agente de codigo desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste con GRPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens (configuracion recomendada en vLLM: `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un post-entrenamiento con GRPO online sobre entornos mediante la libreria `grpo/environmental` (Halo 1.3.0). Cada episodio permite hasta 10 turnos de herramientas, con 4 generaciones por paso de optimizacion y temperatura 1.0, ejecutado en GPUs H100 y H200 de Modal.

La tarea de entrenamiento son problemas de Codeforces con rating 800-1500 en Python, extraidos del dataset `alfonsodlg/codeforces-rl-easy` (2.530 ejemplos de entrenamiento y 74 de test reservado) y de `open-r1/codeforces`. Este checkpoint pertenece al brazo SIN, que utiliza exclusivamente la recompensa del entorno (resultado de los tests ocultos) sin terminos de politica adicionales. El brazo gemelo controlado, con 20 recompensas de politica White Circle, es el modelo CON. La innovacion destacable es el entrenamiento de agente multiturno con ejecucion real de codigo y depuracion iterativa, no solo generacion de texto.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva (rating 800-1500).
- Razonamiento multiturno con hasta 10 turnos de herramientas por episodio.
- Ejecucion de herramientas del entorno y depuracion autonoma del propio codigo.
- Soporte de tool calling (el autor recomienda el parser `hermes` en vLLM).
- Comportamiento de agente de multiples pasos orientado a resolver tareas con feedback del entorno.
- Generacion de texto conversacional (pipeline text-generation).
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agente de resolucion de problemas de programacion: el modelo lee un enunciado, escribe Python, ejecuta los tests y corrige errores en turnos sucesivos, aprovechando su entrenamiento especifico en Codeforces 800-1500.
- Asistente de depuracion automatica en pipelines de CI: integrado via vLLM con tool calling, puede recibir fallos de tests y proponer parches iterativos dentro de un bucle acotado de turnos.
- Evaluacion de tecnicas de RL para agentes: sirve como checkpoint de referencia en la curva de aprendizaje para comparar brazos SIN y CON y estudiar la saturacion temprana del entrenamiento.
- Generacion de soluciones en entornos educativos de programacion: adecuado para problemas de dificultad baja-media en Python, con contexto de hasta 32.768 tokens para enunciados largos.
- Prototipado de agentes de codigo en hardware de consumo: sus 4.000 millones de parametros permiten despliegue local con cuantizacion y bucles de herramientas sencillos.
- Base para experimentos de post-entrenamiento: al estar bajo licencia Apache 2.0 y con receta publica, se puede reutilizar como punto de partida para RL sobre otros dominios de codigo.

## Benchmarks y rendimiento

Evaluacion del autor: exito@1 sobre 203 problemas reservados evaluables, temperatura 1.0.

| Modelo / brazo | Exito@1 medio |
|---|---|
| Base Qwen3-4B | 12,1 |
| SIN 20 pasos (este modelo, 3 semillas) | 30,9 |
| SIN 40 pasos (enviado, 5 semillas) | 30,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): en torno a 8-9 GB de pesos, mas cache KV; el repositorio ocupa 8,1 GB en safetensors.
- Con contexto de 32.768 tokens y `--gpu-memory-utilization 0.85`, el autor indica configuracion para H100.
- GPU recomendadas: H100 o H200 para el entrenamiento original; para inferencia, A100 o H100 con contexto largo. En GPUs de consumo (RTX 4090 de 24 GB) cabe en BF16 con contexto moderado, y en GPUs de 12-16 GB requeriria cuantizacion.
- Despliegue: vLLM con `--tool-call-parser hermes --enable-prefix-caching` (comando del autor). Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito@1 Codeforces (800-1500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO SIN20 (este) | 4.022 M | 32.768 | 30,9 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible | 12,1 | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO SIN (40 pasos) | ~4.000 M | 32.768 | 30,0 | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON (brazo con politica) | ~4.000 M | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Dominio acotado a problemas de Codeforces de rating 800-1500 en Python; no se garantiza generalizacion a otros lenguajes o tareas de codigo.
- Riesgo de alucinacion y de soluciones incorrectas que pasen tests parciales; la evaluacion mide exito@1, no correccion formal.
- Contexto de 32.768 tokens recomendado, pero el rendimiento mas alla de ese limite no esta documentado.
- Es un checkpoint intermedio de una curva de aprendizaje (paso 20), no el modelo final enviado a la competicion.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no documenta garantias de calidad en produccion ni evaluaciones fuera del conjunto reservado.
- El modelo depende de herramientas del entorno para su comportamiento de agente; sin ellas su rendimiento puede degradarse al del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin20
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint SIN 40 pasos (enviado): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Checkpoint SIN 80 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Brazo CON: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demostrativo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo: https://github.com/alfonsodg/halo/tree/work/competition
