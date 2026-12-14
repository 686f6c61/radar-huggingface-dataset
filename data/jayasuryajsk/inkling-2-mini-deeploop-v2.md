# jayasuryajsk/inkling-2-mini-deeploop-v2

## Resumen

Inkling-2-Mini-DeepLoop v2 es un ajuste fino de parametros completos del modelo `thinkingmachines/Inkling-2-Mini`, desarrollado por jayasuryajsk en el contexto de la competicion White Circle Halo (pista `ft-inkling`). El modelo base es un transformer con mezcla de expertos (MoE) de 26.386.415.616 parametros y 128 expertos, que emplea pasadas recurrentes latentes (`loop_num_passes`) por token. El problema que aborda DeepLoop v2 es la degradacion del modelo base cuando se le exigen pasadas recurrentes mas profundas (p=4 a p=6) y su bajo rendimiento en modo zero-CoT (`reasoning_effort="none"`).

La solucion propuesta consiste en convertir los rollouts verbales de cadena de pensamiento (CoT) del propio modelo base en pasadas recurrentes latentes mas profundas (k=3 a 6), mediante autodestilacion de logits (Top-16 + cola suave) sin profesores externos ni etiquetas de solucion externas. El entrenamiento se realizo sobre los 26,39B parametros en 36,7 minutos en una unica NVIDIA H200 usando el motor de streaming FuSE de Halo. Ademas se incluye una compuerta de parada temprana lineal de 4 KB (`halting_gate_v2.pt`) que promedia 2,56 pasadas con un 90,9% de precision de validacion.

La relevancia actual del modelo radica en su enfoque de razonamiento latente con profundidad de bucle escalable en inferencia y una reduccion drastica de tokens de salida (9,44 veces menos en las pruebas reportadas), lo que lo hace interesante para despliegues con restricciones de latencia y coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y pasadas recurrentes latentes (looped-transformer) |
| Parametros totales | 26.386.415.616 (26,39B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 52,8 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con 128 expertos que utiliza `loop_num_passes=3` pasadas recurrentes latentes por token. DeepLoop v2 conserva la arquitectura y realiza un ajuste fino de parametros completos (todos los 128 expertos) para estabilizar y mejorar el comportamiento con profundidades de bucle mayores (k=3 a 6) en regimen zero-CoT. La innovacion principal es el procedimiento de autodestilacion: se generan rollouts verbales de CoT con el propio modelo y se destilan sus distribuciones de logits (Top-16 mas cola suave) hacia las pasadas latentes profundas, sin usar profesores externos ni etiquetas de solucion. El conjunto de entrenamiento consta de 1.183 filas autodestiladas.

El entrenamiento se ejecuto de extremo a extremo en 36,7 minutos sobre una unica NVIDIA H200 con el motor FuSE de Halo (`halo/trainers/fuse/`). Se incluye ademas una compuerta de parada temprana lineal de 4 KB (`halting_gate_v2.pt`) que decide dinamicamente el numero de pasadas, con 90,9% de precision en validacion y una media de 2,56 pasadas, igualando el 94,3% de los tokens obtenidos con p=6. La profundidad del bucle es configurable en inferencia mediante `model.config.text_config.loop_num_passes`.

## Capacidades

- Generacion de texto y razonamiento en modo zero-CoT (sin cadena de pensamiento verbal explicita).
- Razonamiento latente con profundidad de bucle ajustable en inferencia (k=3 a 6), escalable segun la dificultad de la tarea.
- Razonamiento matematico (evaluado en MATH-500 en regimen zero-CoT).
- Razonamiento procedimental y de bucles fuera de distribucion (OOD procedural loop scaling).
- Tool calling / function calling, con mejora sustancial en el parseo de esquemas en pasadas profundas.
- Generacion de codigo (evaluado en BigCodeBench).
- Procesamiento de entrada multimodal texto-imagen, segun la clase `AutoModelForImageTextToText` empleada en el ejemplo de uso.
- Parada temprana adaptativa mediante compuerta de halting, que reduce el coste medio de inferencia.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico de bajo coste: el modelo puede resolver problemas tipo MATH-500 en modo zero-CoT con una media de 14,53 tokens de salida, lo que lo hace adecuado para pipelines donde el coste por token y la latencia son criticos y no se puede permitir una cadena de pensamiento larga.
- Agentes con tool calling: la mejora en el parseo de esquemas (97,50% en p=6 frente a 41,67% del base) lo hace util para orquestacion de funciones en agentes multi-paso donde la salida debe ser JSON estructurado y valida.
- Generacion de codigo en produccion: los resultados en BigCodeBench (60,0% a p=3 y p=5) permiten integrarlo en asistentes de codigo o pipelines de CI/CD para sugerencias y parcheo acotado.
- Razonamiento latente adaptativo: gracias a la compuerta de halting, se puede desplegar un modo de coste variable que gaste mas pasadas (k=5 o 6) solo en consultas dificiles y menos en las triviales, reduciendo el gasto medio de computo.
- Investigacion en destilacion y razonamiento latente: el modelo y su dataset de 1.183 filas autodestiladas sirven como referencia reproducible para estudiar la conversion de CoT verbal a pasadas latentes.
- Evaluacion de robustez en profundidad de bucle: util para experimentos que comparan el comportamiento de un MoE recurrente con distintas profundidades de inferencia sin reentrenar.
- Prototipado de asistentes multimodales texto-imagen: la clase de carga `AutoModelForImageTextToText` permite experimentar con entradas de imagen y texto en un unico modelo.

## Benchmarks y rendimiento

Evaluacion verificada con 3 semillas (42, 43, 44), `reasoning_effort="none"`, en 1x NVIDIA A100-SXM4-80GB, sobre benchmarks sin contaminacion (0 solapamiento exacto ni casi duplicado con las 1.183 filas de entrenamiento):

| Metrica (media de 3 semillas, effort=none) | Inkling-2-Mini base | DeepLoop v2 | Delta |
|---|---:|---:|---:|
| Puntuacion compuesta principal (media de 3 suites) | 12,41% | 30,83% | +18,42 pts (2,48x) |
| Escalado de bucles procedimental OOD (p=3..6, n=360) | 8,05% | 26,11% | +18,06 pts (3,24x) |
| ↳ p=3 | 12,50% | 25,28% | +12,78 pts |
| ↳ p=4 | 6,39% | 26,11% | +19,72 pts |
| ↳ p=5 | 3,89% | 27,22% | +23,33 pts (7,00x) |
| ↳ p=6 | 9,45% | 25,84% | +16,39 pts |
| Razonamiento real no visto (MATH-500 + LiveBench, p=3, n=60) | 16,67% | 28,89% | +12,22 pts (1,73x) |
| ↳ MATH-500 (n=36, zero-CoT) | 23,15% | 37,96% | +14,81 pts |
| ↳ LiveBench/reasoning (n=24, zero-CoT) | 6,94% | 15,28% | +8,34 pts (2,20x) |
| ↳ Tokens de salida medios (MATH-500 + LiveBench) | 137,2 toks | 14,53 toks | 9,44x menos |
| Tool calling exact match retenido (p=3, n=40) | 25,00% | 32,50% | +7,50 pts |
| Tool calling exact match retenido (p=6, n=40) | 12,50% | 37,50% | +25,00 pts (3,00x) |
| ↳ Esquema de tool calling parseado (p=6) | 41,67% | 97,50% | +55,83 pts |

Comprobacion adicional de no regresion en 1x H200: BigCodeBench (n=40, effort=none) pasa de 57,5% a 60,0% en p=3 y de 55,0% a 60,0% en p=5.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,39B parametros, en bfloat16 se requieren aproximadamente 52,8 GB de pesos, mas memoria para KV cache y activaciones; el repo ocupa 52,8 GB. No se detallan cuantizaciones oficiales, pero una cuantizacion a 8 bits rondaria los 26-27 GB y a 4 bits unos 13-14 GB.
- GPU recomendadas: el autor valida en NVIDIA H200 (entrenamiento) y A100-SXM4-80GB (evaluacion). Para inferencia en bfloat16 se necesita al menos una GPU de 80 GB o reparto multi-GPU.
- Cabe en consumer GPU: no en bfloat16; en cuantizacion agresiva (4 bits) podria caber en GPUs de 24 GB como la RTX 4090, aunque el autor no lo documenta.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForImageTextToText`, `trust_remote_code=True` y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles de forma directa; el dato de 14,53 tokens de salida medios frente a 137,2 del base sugiere una reduccion de coste de decodificacion de 9,44x en las tareas evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DeepLoop v2 | 26,39B (MoE, 128 expertos) | no disponible | MoE con bucles latentes y autodestilacion | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B (MoE, 128 expertos) | no disponible | MoE con `loop_num_passes=3` | no disponible | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion directa disponible es contra el modelo base.

## Limitaciones y advertencias

- El modelo hereda los sesgos del modelo base `thinkingmachines/Inkling-2-Mini`; no se documentan evaluaciones de sesgo especificas.
- Riesgo de alucinacion: el modo zero-CoT elimina la cadena de pensamiento verbal, lo que puede reducir la trazabilidad del razonamiento y dificultar la deteccion de errores logicos.
- El dataset de entrenamiento es pequeno (1.183 filas autodestiladas), lo que limita la cobertura de dominios y puede producir sobreajuste a las tareas evaluadas.
- La ganancia principal se concentra en regimen zero-CoT y en profundidades de bucle altas; en otros regimenes el comportamiento puede diferir del reportado.
- La compuerta de halting tiene 90,9% de precision de validacion y no iguala exactamente el rendimiento de p=6 (94,3% de tokens equivalentes), por lo que introduce una pequena perdida.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento multilingue.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.
- Licencia apache-2.0 permite uso comercial, pero el modelo base debe verificarse por separado (su licencia figura como no disponible en la informacion proporcionada).
- El modelo se publica en el contexto de una competicion; su mantenimiento y soporte a largo plazo no estan garantizados.
- No se documentan cuantizaciones oficiales ni integracion con motores de inferencia de produccion como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayasuryajsk/inkling-2-mini-deeploop-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/jayasuryajsk/inkling-2-mini-deeploop-v2-data
- Writeup Space: https://huggingface.co/spaces/jayasuryajsk/halo-ft-inkling-deeploop
- Codigo (rama ft-inkling): https://github.com/jayasuryajsk/halo/tree/ft-inkling
- Repositorio Halo: https://github.com/whitecircle/halo
