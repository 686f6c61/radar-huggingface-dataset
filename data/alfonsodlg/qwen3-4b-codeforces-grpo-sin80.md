# alfonsodlg/qwen3-4b-codeforces-grpo-sin80

## Resumen

Qwen3-4B Codeforces GRPO agent (SIN, 80 pasos) es un ajuste fino por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario alfonsodlg y publicado en Hugging Face. El modelo transforma una base instruct generalista en un agente de programación competitiva multi-turno: lee el enunciado de un problema de Codeforces, razona, escribe código Python, invoca las herramientas del entorno y depura su propio código a lo largo de varios turnos.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) en modalidad online sobre entornos, con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado en GPUs H100 y H200 en Modal. Los problemas proceden de Codeforces con dificultad entre 800 y 1500, en Python, con un conjunto de 2530 ejemplos de entrenamiento y 74 de test reservados.

Este checkpoint concreto es el brazo SIN (recompensa únicamente del entorno, sin términos de política) en el paso 80, el último punto completo del entrenamiento determinista que finaliza en el paso 96. Forma parte de la submission White Circle Halo Competition y sirve como referencia de la curva de aprendizaje frente al brazo CON, que incorpora 20 recompensas de política. Es relevante porque documenta de forma reproducible el efecto del post-entrenamiento con RL sobre un modelo de 4 mil millones de parámetros en una tarea de razonamiento y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), post-entrenado con GRPO |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` en H100 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4,02 mil millones de parámetros. Sobre esa base se aplica un post-entrenamiento con GRPO online sobre entornos (implementación `grpo/environmental`, Halo 1.3.0), con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso, temperatura 1.0 y ejecución en H100 y H200 sobre Modal. La recompensa del brazo SIN proviene exclusivamente de los tests ocultos del entorno de ejecución, sin términos de política; el brazo gemelo CON añade 20 recompensas de política White Circle para comparar.

El conjunto de datos de entrenamiento es `alfonsodlg/codeforces-rl-easy`, con 2530 problemas de entrenamiento y 74 de test reservados, complementado con `open-r1/codeforces`, todos con dificultad 800-1500 y solución en Python. El entrenamiento del brazo SIN termina de forma determinista en el paso 96 por un límite del dataloader, reproducido dos veces; este checkpoint del paso 80 es el último punto completo disponible. No se detallan en la información proporcionada el número total de tokens vistos, la composición exacta del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de código Python para resolución de problemas de programación competitiva.
- Razonamiento multi-turno con hasta 10 turnos de herramientas por episodio durante el entrenamiento.
- Uso de herramientas del entorno (tool calling / function calling) mediante el parser Hermes en vLLM.
- Depuración autónoma: el modelo puede ejecutar su código, leer la salida y corregir errores en turnos posteriores.
- Razonamiento paso a paso orientado a problemas algorítmicos de dificultad baja y media (rating 800-1500).
- Capacidades de instrucción general heredadas de Qwen3-4B-Instruct-2507 (texto conversacional), aunque el ajuste está orientado a código.
- Soporte multilingüe limitado: la model card declara únicamente inglés.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agente de resolución de problemas algorítmicos: integrado en un pipeline que recibe un enunciado, genera código Python, lo ejecuta contra tests y corrige en turnos sucesivos; el modelo fue entrenado exactamente para este bucle.
- Evaluación automática de soluciones en plataformas de formación: puede actuar como solver de referencia para problemas de nivel 800-1500 y comparar su solución con la del estudiante.
- Generación de código con verificación en CI: el soporte de tool calling y el bucle de depuración permiten conectarlo a un runner que ejecute tests unitarios y devuelva el error al modelo para iterar.
- Asistente de programación competitiva en entornos de práctica: dado su entrenamiento sobre Codeforces, es adecuado para sesiones de entrenamiento con feedback de ejecución.
- Prototipado de agentes con RL: sirve como punto de partida o referencia para experimentos de GRPO sobre entornos con recompensa verificable, gracias a su receta y curvas publicadas.
- Despliegue ligero en una sola GPU: con 4,02 mil millones de parámetros cabe en GPUs de consumo y de datacenter, lo que permite servir el agente en vLLM para pruebas internas.
- Investigación reproducible: el checkpoint del paso 80 permite replicar la curva de aprendizaje del brazo SIN frente al CON sin reentrenar.

## Benchmarks y rendimiento

La model card reporta `success@1` sobre 203 problemas reservados evaluables, con temperatura 1.0:

| Modelo / brazo | success@1 medio |
|---|---|
| Qwen3-4B base | 12,1 |
| SIN 80 pasos (este modelo, 3 semillas) | 27,8 |
| CON 80 pasos (brazo de política, 3 semillas) | 30,0 |

El autor indica que el rendimiento se estabiliza en una meseta de aproximadamente el 30 % desde el paso 20. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,02 mil millones de parámetros en safetensors, la inferencia en fp16 requiere aproximadamente 8 GB de pesos más memoria para KV cache y overhead.
- GPU recomendadas: H100 o H200 para el entrenamiento (según la model card); para inferencia, cualquier GPU con al menos 16-24 GB de VRAM permite servir el modelo con contexto amplio.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16; en cuantización de 8 o 4 bits cabría en GPUs de 8-12 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: vLLM con `--tool-call-parser hermes --enable-prefix-caching`; en H100 el autor recomienda añadir `--max-model-len 32768 --gpu-memory-utilization 0.85`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO SIN 80 (este) | 4,02 B | no disponible (ejemplo a 32k) | 27,8 success@1 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 12,1 success@1 | apache-2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON 80 | 4,02 B | no disponible (ejemplo a 32k) | 30,0 success@1 | apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de código de tamaño similar (por ejemplo, variantes de Qwen2.5-Coder o DeepSeek-Coder) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en problemas de Codeforces de dificultad 800-1500; su rendimiento fuera de ese rango o en otros dominios de código no está evaluado.
- La model card declara únicamente inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación y de soluciones incorrectas que superen los tests visibles pero fallen en casos límite; la métrica reportada es success@1 sobre tests ocultos, no corrección formal.
- El checkpoint del paso 80 es un punto intermedio de la curva de aprendizaje, no el modelo final del experimento; el brazo CON obtiene mejor resultado (30,0 frente a 27,8).
- El entrenamiento se detuvo de forma determinista en el paso 96 por un límite del dataloader, lo que limita la comparación con entrenamientos más largos.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No se publican pesos cuantizados ni recetas de despliegue para llama.cpp u Ollama, lo que limita el despliegue en hardware muy restringido.
- El modelo se distribuye con 80 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Brazo CON (gemelo con recompensas de política): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Checkpoint SIN 20 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin20
- Checkpoint SIN 40 pasos (submitted): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset complementario: https://huggingface.co/datasets/open-r1/codeforces
- Writeup y curva de aprendizaje: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Vídeo de demostración: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Código del experimento: https://github.com/alfonsodg/halo/tree/work/competition
