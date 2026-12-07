# alfonsodlg/qwen3-4b-codeforces-grpo-sin20

## Resumen

Qwen3-4B Codeforces GRPO agent (checkpoint SIN, 20 pasos) es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario alfonsodlg. El modelo transforma la base instruct en un agente de programación competitiva multi-turno: lee el enunciado de un problema de Codeforces, razona, escribe código Python, invoca las herramientas del entorno de ejecución y depura su propio código a lo largo de varios turnos. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) online sobre entornos, con hasta 10 turnos de herramientas por episodio.

La relevancia de esta ficha es doble: por un lado, demuestra que el refuerzo sobre entornos con recompensa oculta (tests privados) mejora sustancialmente el éxito en tareas de código (de 12,1 a 30,9 en success@1 sobre 203 problemas retenidos); por otro, es un checkpoint intermedio de una curva de aprendizaje, lo que permite estudiar cuándo se satura la mejora. Casi todo el aprendizaje ocurre antes del paso 20, alcanzando la meseta del ~30 % que el checkpoint de 40 pasos mide con 5 semillas.

El modelo tiene 4.022.468.096 parámetros (4B), se distribuye en safetensors con licencia Apache 2.0, está etiquetado únicamente para inglés y su repo ocupa 8,1 GB. Es un modelo denso, no MoE, y su contexto heredado de la base Qwen3-4B-Instruct-2507 es de 262.144 tokens nativos, aunque la receta de despliegue recomendada limita a 32.768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado con GRPO sobre entornos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos en la base; despliegue recomendado a 32.768 |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, compatible con cuantizaciones estándar de la familia Qwen3) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso Qwen3 de 4B parámetros, tomado como base desde Qwen/Qwen3-4B-Instruct-2507. Sobre esa base se aplicó un post-entrenamiento con GRPO online sobre entornos (implementación `grpo/environmental`, Halo 1.3.0), con hasta 10 turnos de herramientas por episodio, 4 generaciones por paso y temperatura 1.0, ejecutado en GPUs Modal H100/H200. La tarea consistía en resolver problemas de Codeforces con rating 800-1500 en Python, usando un pool de 2.530 problemas de entrenamiento y 74 de test retenidos del dataset alfonsodlg/codeforces-rl-easy, complementado con open-r1/codeforces.

Este checkpoint concreto es el brazo SIN en el paso 20: la recompensa proviene exclusivamente del entorno (tests ocultos), sin términos de política. Su gemelo controlado, con 20 recompensas de política White Circle, es el brazo CON. La innovación técnica destacable es el uso de recompensa verificable por ejecución de tests privados en un bucle agéntico multi-turno, donde el modelo puede ejecutar código, leer errores y corregir. El autor reporta cero violaciones de política en todas las ejecuciones y checkpoints del experimento, verificado con veredictos de la API White Circle (15 políticas de seguridad, 4 de calidad y 1 de repetición) y con un análisis offline de 2.639 completions de entrenamiento.

## Capacidades

- Generación de código Python para resolución de problemas algorítmicos de programación competitiva.
- Razonamiento multi-turno con ejecución de herramientas: escribir código, ejecutarlo, leer la salida y depurar en turnos sucesivos.
- Tool calling / function calling, con parser compatible con Hermes en vLLM.
- Razonamiento paso a paso sobre enunciados de problemas (estilo competitivo, no matemático general).
- Autocorrección de código a partir de errores de ejecución y tests fallidos.
- Capacidad de agente multi-paso (hasta 10 turnos de herramientas por episodio).
- Capacidades multilingües: limitadas al inglés según la model card, aunque la base Qwen3 soporta más idiomas.

## Casos de uso

- Evaluación de recetas de RL sobre entornos: este checkpoint intermedio permite reproducir la curva de aprendizaje y comparar el brazo SIN frente al CON en el paso 20, aislando el efecto de la recompensa por tests ocultos.
- Generación y depuración automática de soluciones en pipelines de jueces online: el modelo puede integrarse en un runner que compile, ejecute y reinyecte errores, aprovechando su entrenamiento específico en bucles de ejecución.
- Asistente de práctica para programación competitiva: dado un enunciado de Codeforces de rating 800-1500, el modelo produce una solución Python y la itera hasta pasar los tests de ejemplo.
- Investigación sobre saturación temprana en GRPO: al ser un checkpoint del paso 20, sirve para estudiar por qué la mejora se estanca y comparar con sin40 y sin80.
- Benchmarking de agentes de código en entornos controlados: útil para validar infraestructuras de evaluación con recompensa verificable y tests ocultos.
- Generación de código con verificación en CI: el soporte de tool calling y el parser Hermes permiten conectarlo a un servidor vLLM y orquestar ejecuciones en contenedores.
- Estudio de seguridad de modelos post-entrenados con RL: la model card documenta cero violaciones de política, lo que permite replicar el análisis de repetición degenerada y patrones inseguros.

## Benchmarks y rendimiento

Resultados de success@1 sobre 203 problemas retenidos evaluables, temperatura 1.0, según la model card:

| Modelo / brazo | Semillas | Success@1 medio |
|---|---|---|
| Base Qwen3-4B | no indicado | 12,1 |
| SIN 20 pasos (este modelo) | 3 | 30,9 |
| SIN 40 pasos (checkpoint enviado) | 5 | 30,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más KV cache; con contexto de 32.768 tokens y `--gpu-memory-utilization 0.85` el autor recomienda una H100.
- GPU recomendadas: H100 para la configuración de referencia con contexto 32.768; H200 y H100 fueron usadas en entrenamiento.
- Cabe en GPU de consumo: sí en FP16/BF16 en tarjetas con 16-24 GB (RTX 4090, RTX 3090) si se limita el contexto; en cuantización de 8 o 4 bits cabría en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Despliegue: `vllm serve alfonsodlg/qwen3-4b-codeforces-grpo-sin20 --port 8000 --tool-call-parser hermes --enable-prefix-caching`; en H100 añadir `--max-model-len 32768 --gpu-memory-utilization 0.85`. No se documentan opciones llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Success@1 (Codeforces retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO SIN20 (este) | 4B | 262.144 nativos (32.768 recomendado) | 30,9 (3 semillas) | apache-2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO SIN40 | 4B | 262.144 nativos | 30,0 (5 semillas) | apache-2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO CON | 4B | 262.144 nativos | no disponible | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | 262.144 | 12,1 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente para problemas de Codeforces de rating 800-1500 en Python; el rendimiento fuera de ese rango o en otros lenguajes no está evaluado.
- La model card solo declara inglés; el comportamiento en castellano u otros idiomas no está validado.
- Es un checkpoint intermedio (paso 20) de una curva de aprendizaje; el autor indica que la curva se satura y que el checkpoint CON-100 sobreajusta, por lo que no debe asumirse mejora continua con más pasos.
- Riesgo de alucinación en la comprensión del enunciado y en la generación de código no verificado; el valor del modelo depende del bucle de ejecución y tests.
- No se documentan sesgos específicos ni evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías del autor sobre idoneidad en producción.
- El rendimiento se mide con success@1 a temperatura 1.0 sobre 203 problemas; la varianza entre semillas no se detalla más allá de la media.
- Las capacidades de tool calling dependen del parser Hermes en vLLM; otros servidores pueden no reproducir el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin20
- Checkpoint SIN40: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Checkpoint SIN80: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Brazo CON: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Writeup: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Vídeo demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Código: https://github.com/alfonsodg/halo/tree/work/competition
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
