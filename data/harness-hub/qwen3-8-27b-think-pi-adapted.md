# harness-hub/Qwen3.8-27B-think-pi-adapted

## Resumen

Qwen3.8-27B-think-pi-adapted es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por harness-hub y entrenado con aprendizaje por refuerzo (GRPO asíncrono) con el modo de razonamiento activado. Su propósito es actuar como el modelo subyacente del agente de programación pi (earendil-works/pi) en tareas de ingeniería de software y terminal. Es la contraparte "con thinking" del adaptador Qwen3.8-27B-pi-adapted, que se entrenó con el razonamiento desactivado.

El adaptador busca un equilibrio entre precisión y eficiencia: según la model card, mantiene la precisión del modelo base y del adaptador previo con thinking activado, pero con entre un 35% y un 42% menos de tokens de salida. Sobre el modelo base Qwen3.8-27B (27B parámetros, pipeline image-text-to-text), el adaptador se distribuye como pesos PEFT en safetensors con un tamaño de repositorio de 0,7 GB, lo que refleja que solo contiene los pesos LoRA y no el modelo completo.

Es relevante porque demuestra que el ajuste fino con RL orientado a agentes puede reducir el coste de inferencia (tokens y llamadas a herramientas) sin sacrificar precisión en benchmarks de ingeniería de software, un aspecto crítico para desplegar agentes de código en producción. La licencia es Apache 2.0 y el modelo está pensado para su uso dentro del harness pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; adaptador de agente entrenado con GRPO asíncrono |
| Parametros totales | No disponible para el adaptador (modelo base: 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3.8-27B define la ventana; la evaluación usa hasta 32k tokens de salida por llamada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.8-27B, un transformer multimodal (pipeline image-text-to-text) de 27B parámetros. El adaptador en sí es un LoRA entrenado con TRL y GRPO asíncrono (async-grpo), orientado a tareas de agente: interacción con terminal, edición de código y uso de herramientas dentro del harness pi. El entrenamiento se realizó con el modo thinking activado, a diferencia del adaptador hermano sin razonamiento.

Los datasets empleados incluyen harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. La innovación principal no es arquitectónica sino de comportamiento: el RL moldea al modelo para producir bloques de razonamiento más cortos y resolver las tareas en menos turnos y con menos llamadas a herramientas, manteniendo la precisión. En la evaluación se usa el modo thinking del chat template con esfuerzo por defecto (xhigh), hasta 32k tokens de salida por llamada y muestreo con temperatura 0,8 y top-p 1,0.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado (bloques de razonamiento más breves que el adaptador previo).
- Ingeniería de software agéntica: resolución de tareas tipo SWE-bench mediante edición de código y ejecución de comandos.
- Uso de terminal y herramientas: ejecución de comandos, lectura de salida y planificación multi-paso dentro del harness pi.
- Tool calling / function calling implícito en el bucle del agente (llamadas a herramientas medidas en la evaluación).
- Razonamiento multi-paso y agentes autónomos con presupuesto de pasos (100 pasos en la evaluación).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la torre de visión no se sirve en la evaluación reportada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de resolución de incidencias en repositorios: integrado en el harness pi, el adaptador puede recibir un issue, explorar el código, editar ficheros y ejecutar tests, resolviendo tareas de SWE-bench Pro con un 76,5% de acierto en el subconjunto hard 51.
- Automatización de tareas de terminal: ejecución de comandos encadenados con verificación de resultados, adecuado por su entrenamiento específico en Terminal-Bench 2.1 y su menor número de llamadas a herramientas (−15% frente al adaptador previo).
- Reducción de coste en pipelines de agentes de código: al necesitar un 35–42% menos de tokens de salida en las tareas que resuelve, rebaja el coste por tarea en despliegues con facturación por token.
- CI/CD asistido: el modelo puede integrarse en flujos que abren pull requests o aplican parches automáticos, con razonamiento más compacto que reduce la latencia por tarea (47 turnos medianos frente a 60 del adaptador previo).
- Asistente de depuración interactivo: dado su entrenamiento en entornos de terminal, puede diagnosticar fallos ejecutando comandos y leyendo trazas dentro de un bucle agéntico.
- Evaluación comparativa de agentes: sirve como referencia para medir eficiencia (tokens y llamadas) frente a modelos base con thinking en tareas de ingeniería de software.

## Benchmarks y rendimiento

Resultados reportados en la model card, bajo el harness pi, un intento por tarea, presupuesto de 100 pasos, thinking en esfuerzo xhigh y hasta 32k tokens de salida por llamada:

| Benchmark | Qwen3.8-27B | Qwen3.8-27B, thinking | Qwen3.8-27B-pi-adapted | Qwen3.8-27B-pi-adapted, thinking | Qwen3.8-27B-think-pi-adapted |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 39,2% | 74,5% | 64,7% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | – | 60,9% | – | 59,8% | 57,5% |

Resultados pareados frente al adaptador pi con thinking:

| Benchmark | Diferencia (puntos) | IC 95% | Nuevas resueltas / perdidas | Llamadas a herramientas | Tokens de salida |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | +2,0 | −9,5 a +13,5 | 5 / 4 (p = 1,0) | −7% | −31% |
| Terminal-Bench 2.1 (87 tareas) | −2,3 | −10,7 a +6,1 | 6 / 8 (p = 0,79) | −15%* | −35%* |

\*Medianas sobre las 41 tareas de Terminal-Bench que los tres modelos resolvieron.

Eficiencia en tareas resueltas por los tres modelos: en SWE-bench Pro (28 tareas), 26,7k tokens de salida medios por tarea frente a 46,0k del adaptador pi con thinking (−42%). En Terminal-Bench 2.1 (41 tareas), medianas de 6,9k frente a 10,7k (−35%). Comportamiento: 47 turnos medianos por tarea frente a 60 y 70 de las referencias; 33k tokens de salida medianos frente a 54k.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (0,7 GB de pesos LoRA); requiere cargar el modelo base Qwen3.8-27B, cuyo requisito de VRAM no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. La evaluación se realizó en NVIDIA B200 y B300.
- ¿Cabe en GPU consumer? No disponible.
- Opciones de despliegue: no disponibles en la información proporcionada; el adaptador es compatible con PEFT y requiere el harness pi para su uso previsto.
- Latencia y throughput: no disponibles como métricas absolutas; la model card reporta reducciones relativas de tokens (−35 a −42%) y llamadas a herramientas (−7 a −15%) frente al adaptador previo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted | 27B (base) + LoRA | No disponible | 76,5% | 57,5% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.8-27B-pi-adapted (thinking) | 27B (base) + LoRA | No disponible | 74,5% | 59,8% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (thinking) | 27B | No disponible | 74,5% | 60,9% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las cifras de benchmarks corresponden al harness pi con un presupuesto concreto (100 pasos, 32k tokens de salida por llamada) y no son comparables con las publicadas en la model card de Qwen3.8-27B.
- En Terminal-Bench 2.1 el adaptador queda ligeramente por debajo de las referencias (−2,3 puntos frente al adaptador pi con thinking, −3,4 frente al base), dentro del ruido estadístico según la prueba de signos.
- La primera medición de Terminal-Bench se realizó en hardware distinto (B200 frente a B300) y con días de diferencia; la model card advierte que esa comparación no era válida y ofrece la remedida emparejada.
- La torre de visión no se sirve en la evaluación reportada, por lo que el rendimiento multimodal no está validado.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- El adaptador está diseñado para el harness pi; su uso fuera de ese entorno puede degradar el rendimiento.
- Requiere cargar el modelo base Qwen3.8-27B además de los pesos LoRA; el repositorio de 0,7 GB no es autosuficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador hermano sin thinking: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Harness pi: https://github.com/earendil-works/pi
- Dataset harness-hub/scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset harness-hub/harness-adapters: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
