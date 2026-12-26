# benni23/Datum-4B-RL

## Resumen

Datum-4B-RL es el checkpoint final del agente robótico nativo "Datum-4B-SFT+RL", desarrollado por benni23 (con autores del paper asociado: Chubin Zhang, Zhibin Wang, He Zhu, Xingrui Yu, Yikai Zhao, Yuhan Chen, Bo An y Lingkai Kong). Se trata de un modelo de visión-lenguaje de 4.539.265.536 parámetros construido sobre Qwen3.5-4B, especializado en manipulación robótica: recibe la instrucción en lenguaje natural, el estado del robot y dos vistas de cámara, y genera tanto la explicación del siguiente movimiento como los comandos de brazo y pinza directamente en texto.

El problema que resuelve es el de los "robot-use agents" (RUA) nativos: no requiere herramientas de percepción externas ni bibliotecas de habilidades, ya que la supervisión de entrenamiento proviene de scripts de simulador (sin demostraciones humanas, destilación de profesor ni datos de robot real). Este checkpoint añade 40 actualizaciones de refuerzo online (RL) sobre el modelo SFT, elevando la tasa de éxito en LIBERO del 74,3% al 80,6%, con una mejora especialmente marcada en tareas multi-etapa de LIBERO-10 (del 42,4% al 55,4%).

Es relevante ahora porque demuestra que un fine-tuning sencillo sobre un modelo base de 4B, con un coste total de post-entrenamiento de 130,1 horas-GPU equivalentes a H100 (incluyendo SFT), alcanza resultados competitivos en benchmarks de manipulación y logra transferencia sim-to-real con pesos congelados a un brazo físico distinto del simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basado en Qwen3.5-4B; detalles internos de capas y atención no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF o similares) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con aviso NOTICE por ser fine-tuning de Qwen3.5-4B) |
| Formato de pesos | Safetensors (pesos fusionados, sin adaptadores; repo de 9,8 GB) |

## Arquitectura y entrenamiento

Datum-4B-RL parte de Qwen3.5-4B y se entrena en dos fases. La primera, SFT (Datum-4B-SFT), utiliza supervisión generada por scripts de simulador que producen tanto las explicaciones como las acciones; no se emplean demostraciones humanas, destilación de un modelo profesor ni datos de robot real. El entrenamiento incluye una fase de "general replay" con prompts del split de test de MMLU-Pro, lo que implica que MMLU-Pro no debe usarse como evaluación held-out de este modelo. La segunda fase aplica RL online: en cada grupo se muestrean ocho episodios desde un mismo estado inicial y cada actualización emplea 16 grupos con mezcla de éxitos y fracasos, durante 40 actualizaciones. El coste total de post-entrenamiento (SFT incluido) fue de 130,1 horas-GPU equivalentes a H100.

El modelo es un agente de uso robótico nativo: consume instrucciones, estado del robot y dos vistas de cámara, y emite en texto la explicación del movimiento y las órdenes de brazo y pinza, sin herramientas de percepción externas ni biblioteca de habilidades. Los pesos están fusionados y se cargan directamente con Transformers 5.10.4 mediante `AutoModelForImageTextToText` y `AutoProcessor`, sin descargar el modelo base ni adaptadores. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multimodal: integra instrucciones en lenguaje natural, estado del robot y dos imágenes de cámara para producir decisiones.
- Explicación del siguiente movimiento seguida de comandos de control robótico (brazo y pinza) escritos directamente en texto.
- Agente robótico multi-paso: las tareas de LIBERO-10 requieren secuencias de acciones encadenadas, y el modelo mejora notablemente en ellas tras RL.
- Manipulación robótica en simulación: pick-and-place y tareas de múltiples etapas en los suites LIBERO (Spatial, Object, Goal, LIBERO-10).
- Transferencia sim-to-real: pesos congelados transferidos a un brazo físico distinto del simulado (Franka) con vista de muñeca calibrada y mapeo de controlador.
- Recuperación de fallos: el repositorio incluye un ejemplo de dos vistas de cámara de un agarre fallido para predicción sin simulador ni robot.
- Idiomas: únicamente inglés.
- Soporte de tool calling y capacidades de visión general (más allá de la robótica) no están documentados en la información disponible.

## Casos de uso

- Evaluación de manipulación en simulación LIBERO: ejecutar episodios con `datum libero` en suites como `libero_object` para reproducir los resultados de 80,6% en 2.000 arranques; adecuado como referencia de baseline reproductible.
- Agente de manipulación pick-and-place en brazo real: el checkpoint transfiere pesos congelados a un brazo físico con interfaz de cámara y controlador validados, logrando 15/20 ensayos en siete objetos y 5/5 cuando el objeto o la cesta se nombran por color.
- Recuperación tras agarre fallido: usar las dos vistas de cámara de un fallo para pedir al modelo la siguiente acción correctiva; es el ejemplo sin simulador incluido en el repositorio.
- Investigación en RL online para agentes robóticos: sirve como caso de estudio de 40 actualizaciones de RL con 16 grupos por actualización y mezcla de éxitos y fracasos, para diseñar recetas similares con costes de 130 horas-GPU H100.
- Benchmarking de robustez ante perturbaciones: usar LIBERO-Plus (73,2% en 784 ensayos) y LIBERO-Pro (68,3% en 448 ensayos con cuatro perturbaciones) como evaluaciones de generalización a escenas y tareas familiares modificadas.
- Generación automática de datos de supervisión con scripts de simulador: el enfoque de entrenar sin demostraciones humanas ni destilación puede replicarse para nuevos entornos y brazos con su propia simulación.
- Integración en pipelines de evaluación offline de Modelos de visión-lenguaje: cargar con Transformers 5.10.4 y computar predicciones sobre datasets de dos vistas más estado del robot, sin dependencias de simulador.

## Benchmarks y rendimiento

| Evaluacion | Spatial | Object | Goal | LIBERO-10 | Overall |
|---|---:|---:|---:|---:|---:|
| SFT (2.000 arranques) | 420 | 485 | 368 | 212 | 1.485 / 2.000 (74,3%) |
| SFT+RL, actualizacion 40 | 445 | 497 | 393 | 277 | 1.612 / 2.000 (80,6%) |

| Otra evaluacion | Resultado | Detalle |
|---|---:|---|
| LIBERO-Plus | 73,2% | 784 ensayos |
| LIBERO-Pro | 68,3% | 448 ensayos, cuatro perturbaciones, excluyendo ensayos sin modificar |
| Coste de inferencia medio | 84 GPU-segundos/episodio | Subconjunto compartido de LIBERO estándar, incluyendo intentos fallidos |
| Transferencia a robot real | 15/20 | Pick-and-place con siete objetos, un brazo físico |
| Pick-and-place con nombre por color | 5/5 y 5/5 | Bloque nombrado y cesta nombrada respectivamente |
| Pick-and-place sin pista de color | 4/10 | Único par coincidente encontrado y colocado |

Notas: cada suite LIBERO contiene 500 arranques y el RL se entrenó con los mismos 2.000 arranques que la evaluación estándar; las cifras miden rendimiento en ese benchmark con una única ejecución de entrenamiento por checkpoint. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible; además, MMLU-Pro no debe usarse como evaluación held-out porque sus prompts de test se incluyeron en el replay del SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,539 mil millones de parámetros en safetensors, el repo ocupa 9,8 GB; caben cargas en fp16/bf16 con aproximadamente 9-10 GB de VRAM, y menos si se cuantiza.
- GPU recomendadas: el paper cita H100 y GPU-segundos por episodio (84 s de media); el hardware de inferencia concreto del ejemplo no se detalla.
- Cabe en GPU de consumo: presumiblemente sí en tarjetas con 12-16 GB de VRAM en fp16 (no documentado por el autor; la información disponible no confirma modelos concretos como RTX 4090).
- Opciones de despliegue: Transformers 5.10.4 con `AutoModelForImageTextToText` y `AutoProcessor`; los scripts del repositorio ofrecen modos `predict` y `libero` con MuJoCo/EGL en Linux. Soporte para vLLM, llama.cpp, Ollama o TGI no disponible en la información.
- Latencia y throughput: coste medio de inferencia de 84 GPU-segundos por episodio en un subconjunto compartido de LIBERO, incluyendo intentos fallidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Datum-4B-RL (este) | 4,54 B | No disponible | 80,6% (2.000 arranques) | Apache 2.0 | Hugging Face, repo GitHub |
| Datum-4B-SFT (modelo base) | No disponible (misma familia 4B) | No disponible | 74,3% (2.000 arranques) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4 B (según nombre) | No disponible | No disponible | No disponible en la información | Hugging Face |

No se han encontrado datos de benchmarks de otros agentes robóticos o modelos de 4B comparables en la información disponible para completar la tabla con alternativas externas.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo genera explicaciones y comandos en texto libre; el autor advierte explícitamente de mantener el texto generado fuera de los canales de comando de hardware sin validación intermedia.
- Restricción en evaluación: el replay de SFT incluyó prompts del split de test de MMLU-Pro, por lo que no debe emplearse MMLU-Pro como benchmark held-out de este modelo.
- Limitación idiomática: únicamente inglés.
- Cobertura sim-to-real: los resultados físicos corresponden a un solo brazo; 15/20 en pick-and-place y 4/10 sin pista de color muestran fragilidad cuando falta contexto semántico.
- Overfitting al benchmark: el RL se entrenó con los mismos 2.000 arranques que la evaluación estándar de LIBERO y hay una sola ejecución por checkpoint; las cifras de 80,6% provienen de ese conjunto.
- Requisito de interfaz en robot real: se necesita una cámara y un controlador calibrados y validados; el ejemplo por defecto está pensado para simulación LIBERO.
- Licencia: Apache 2.0 sobre un fine-tuning de Qwen3.5-4B; deben revisarse el aviso NOTICE y las condiciones del modelo base.
- Longitud de contexto y cuantizaciones no están documentadas, lo que limita planificar despliegues con secuencias largas o hardware restringido.

## Enlaces

- Hugging Face: https://huggingface.co/benni23/Datum-4B-RL
- Modelo base: https://huggingface.co/benni23/Datum-4B-SFT
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper (arXiv:2612.35146): https://arxiv.org/abs/2612.35146
- Pagina del proyecto: https://bennidict23.github.io/Datum-4B/
- Codigo y evaluacion: https://github.com/bennidict23/Datum-4B
- Ejemplo con robot real: https://github.com/bennidict23/Datum-4B/tree/main/examples/real_robot
- Evaluacion LIBERO (instrucciones): https://github.com/bennidict23/Datum-4B#run-a-libero-episode
- Receta de RL: https://github.com/bennidict23/Datum-4B#continue-from-sft-with-rl
- Dataset MMLU-Pro (incluido en el replay de SFT): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
