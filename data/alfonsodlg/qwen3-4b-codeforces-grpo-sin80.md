# alfonsodlg/qwen3-4b-codeforces-grpo-sin80

## Resumen

Qwen3-4B Codeforces GRPO SIN80 es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario alfonsodlg. El modelo se ha post-entrenado mediante aprendizaje por refuerzo (GRPO, Group Relative Policy Optimization) sobre entornos de ejecución para convertirse en un agente de programación competitiva multi-turno: lee el enunciado de un problema de Codeforces, razona, escribe código Python, ejecuta las herramientas del entorno y depura su propio código a lo largo de varios turnos.

El checkpoint corresponde al brazo SIN (recompensa exclusivamente del entorno mediante tests ocultos, sin términos de política) en el paso 80 de entrenamiento, que es su último punto completo, ya que el entrenador SIN finaliza de forma determinista en el paso 96 por un límite del cargador de datos. El modelo base tiene 4.022.468.096 parámetros (aproximadamente 4 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que demuestra una mejora sustancial sobre el modelo base en tareas de programación competitiva: la tasa de éxito pasa del 12,1 % del Qwen3-4B base al 27,8 % en este checkpoint, medido sobre 203 problemas reservados y evaluables. Se trata de un experimento controlado que compara dos brazos de entrenamiento (SIN y CON) para estudiar el coste de la conformación de política sobre el rendimiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la receta de despliegue sugiere hasta 32768 tokens con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 mil millones de parámetros, y se post-entrena con GRPO sobre entornos (`grpo/environmental`, Halo 1.3.0). El entrenamiento se realizó en Modal con GPUs H100/H200, con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0. La tarea consiste en resolver problemas de Codeforces con calificación entre 800 y 1500 en Python, usando el conjunto de datos alfonsodlg/codeforces-rl-easy (2530 ejemplos de entrenamiento y 74 de test reservados) y open-r1/codeforces.

La innovación metodológica es el diseño de brazos controlados: el brazo SIN emplea únicamente la recompensa del entorno (tests ocultos), mientras que el brazo CON (gemelo controlado) añade 20 recompensas de política White Circle. Ambos brazos se comparan con tres semillas para medir si la conformación de política penaliza el rendimiento. El entrenamiento SIN termina de forma determinista en el paso 96 por un límite del cargador de datos, reproducido dos veces, por lo que este checkpoint del paso 80 es el último punto completo disponible. No se especifican en la información proporcionada detalles sobre la composición exacta del dataset ni sobre el uso de RLHF o DPO adicionales.

## Capacidades

- Generación de código Python para resolución de problemas algorítmicos de programación competitiva.
- Razonamiento multi-turno con hasta 10 turnos de herramientas por episodio.
- Uso de herramientas del entorno (tool calling / function calling) para ejecutar y probar código.
- Depuración autónoma del propio código a partir de los resultados de ejecución entre turnos.
- Razonamiento paso a paso orientado a la resolución de problemas con restricciones de tiempo y memoria.
- Capacidad de agente multi-paso: leer enunciado, planificar, implementar, ejecutar y corregir.
- Soporte multilingüe limitado: la model card declara únicamente inglés (`en`).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Resolución automatizada de problemas de programación competitiva: el modelo lee el enunciado, genera una solución Python, la ejecuta contra los tests y la corrige en turnos sucesivos, aprovechando su entrenamiento específico en Codeforces con calificaciones 800-1500.
- Asistente de práctica para estudiantes de algoritmia: se integra en un entorno de ejecución que valida las soluciones y el modelo explica y depura sus propios errores, sirviendo como tutor interactivo de nivel principiante-intermedio.
- Generación de código con verificación en pipelines de CI: al soportar tool calling y ejecución multi-turno, puede conectarse a un runner que compile y pruebe el código generado antes de aceptarlo.
- Agente de depuración automática: dado un fragmento de código que falla, el modelo puede ejecutarlo, interpretar el error y proponer correcciones iterativas dentro de un bucle de herramientas.
- Evaluación de técnicas de RL para código: sirve como checkpoint de referencia para investigadores que estudian curvas de aprendizaje con GRPO y comparan brazos de recompensa (SIN frente a CON).
- Prototipado de agentes de resolución de problemas con recompensa verificable: su diseño con recompensa de entorno (tests ocultos) es un ejemplo reproducible para construir agentes en dominios donde existe un verificador automático.
- Generación de soluciones en entornos con recursos limitados: con 4 mil millones de parámetros, puede desplegarse en GPUs de consumo para tareas de generación de código acotadas, aunque no se dispone de cifras de latencia o throughput.

## Benchmarks y rendimiento

| Modelo / brazo | Success@1 (203 problemas reservados, temp 1.0) |
|---|---|
| Qwen3-4B base | 12,1 |
| SIN 80 pasos (este modelo, 3 semillas) | 27,8 |
| CON 80 pasos (brazo de política, 3 semillas) | 30,0 |

El modelo se mantiene estadísticamente en la meseta del ~30 % alcanzada en el paso 20. En este punto extendido comparable, el brazo de política (CON) va por delante (30,0 frente a 27,8), lo que constituye la evidencia más clara de que la conformación de política White Circle no supone coste de rendimiento en este experimento. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.022 millones de parámetros, en precisión de 16 bits requiere aproximadamente 8 GB de pesos, y en cuantizaciones de 8 o 4 bits podría reducirse, aunque no se documentan los formatos de cuantización soportados.
- GPU recomendadas: el autor documenta entrenamiento en H100/H200 y despliegue con vLLM en H100 con `--max-model-len 32768 --gpu-memory-utilization 0.85`.
- GPU de consumo: no se confirma oficialmente; por tamaño (4B) es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados al respecto.
- Opciones de despliegue: el autor proporciona el comando `vllm serve alfonsodlg/qwen3-4b-codeforces-grpo-sin80 --port 8000 --tool-call-parser hermes --enable-prefix-caching`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Success@1 (Codeforces) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 12,1 | apache-2.0 | Hugging Face |
| SIN 80 (este modelo) | 4.022 M | no disponible | 27,8 | apache-2.0 | Hugging Face |
| CON 80 (brazo de política) | ~4B | no disponible | 30,0 | apache-2.0 | Hugging Face |

Los tres modelos comparten base y licencia; la diferencia principal es el método de post-entrenamiento (sin recompensa de política frente a con recompensa de política) y el rendimiento resultante en la tarea de programación competitiva. No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés (`en`); el rendimiento en otros idiomas no está garantizado.
- El dominio de especialización es acotado: problemas de Codeforces con calificación 800-1500 en Python; el rendimiento fuera de ese rango o en otros lenguajes no está documentado.
- Tasa de éxito moderada: 27,8 % en problemas reservados, lo que implica que la mayoría de los intentos fallan; no es adecuado como solución autónoma sin verificación.
- Riesgo de alucinación y de código incorrecto no cuantificado; el modelo depende de la ejecución y los tests para corregirse.
- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada.
- El entrenamiento SIN finaliza de forma determinista en el paso 96 por un límite del cargador de datos; este checkpoint del paso 80 es el último punto completo, lo que limita la comparación en puntos posteriores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe cumplir su propia licencia y condiciones.
- El autor declara cero violaciones de política en todas las ejecuciones (15 políticas de seguridad, 4 de calidad y 1 de repetición de White Circle, más una minería offline sobre 2639 finalizaciones), pero esta verificación es específica del experimento y no constituye una garantía general de seguridad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint SIN 20 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin20
- Checkpoint SIN 40 pasos: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Brazo CON (gemelo controlado): https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup del experimento: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Vídeo de demostración (2 min): https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Código del experimento: https://github.com/alfonsodg/halo/tree/work/competition
