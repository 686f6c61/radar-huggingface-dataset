# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit es una conversion a formato MLX en 4 bits del modelo NVIDIA Nemotron Labs Dory 2.0 4B en BF16, publicada por la comunidad nativ-community. Se distribuye como un repositorio de safetensors cuantizados con cuantizacion afin de 4 bits (tamano de grupo 64) y un total de 2.906 GB en ficheros de pesos, pensada para ejecutar generacion de texto en ingles sobre silicio de Apple mediante la libreria MLX y MLX-VLM.

El modelo original emplea una arquitectura hibrida poco convencional: Gated DeltaProduct (un mecanismo de estado recurrente), atencion grouped-query y activaciones squared ReLU, con 24 capas compartidas que pueden recorrerse entre una y cuatro veces por token. Esa recurrencia configurable permite cambiar el coste computacional por token sin cambiar los pesos: menos bucles reducen el calculo y el valor por defecto es cuatro. NVIDIA especifica una longitud de contexto de hasta 262.144 tokens.

La relevancia practica de esta publicacion es doble: por un lado, ofrece una via para ejecutar un modelo de 4.12 mil millones de parametros en Macs con Apple silicon sin GPU dedicada; por otro, documenta un port experimental a MLX-VLM con soporte nativo de Dory 2.0, incluyendo advertencias explicitas sobre que comprobaciones se han hecho y cuales no (no se ha evaluado la precision en contexto largo ni el rendimiento en benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct, atencion grouped-query y squared ReLU; 24 capas compartidas con 1 a 4 bucles recurrentes por token |
| Parametros totales | 4,12 mil millones |
| Parametros activos | No aplica (sin arquitectura MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; las comprobaciones locales del autor usaron prompts cortos |
| Tipos de cuantizacion | 4 bits afin, tamano de grupo 64 (weight-only) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo original); implementacion MLX bajo licencia MIT |
| Formato de pesos | Safetensors (MLX); repositorio de 2,9 GB |

Detalles adicionales de cuantizacion: las embeddings de tokens, la cabeza de lenguaje, las proyecciones de atencion y las matrices feed-forward usan cuantizacion weight-only. Se mantienen en BF16 original el controlador de bucles y adaptadores, la actualizacion de estado, el decaimiento GDPR y las proyecciones de compuerta (`a_proj`, `b_proj`, `z_proj`), las convoluciones, los sesgos y los pesos de normalizacion.

## Arquitectura y entrenamiento

La arquitectura combina un mecanismo de estado recurrente (Gated DeltaProduct) con atencion grouped-query y activaciones squared ReLU. Un rasgo distintivo es que un mismo bloque de 24 capas puede ejecutarse de una a cuatro veces por token; el controlador de bucles decide cuantas pasadas aplicar, de modo que el coste de inferencia es ajustable en tiempo de ejecucion sin recargar pesos. En la implementacion MLX cada bucle mantiene estados de atencion y recurrentes separados.

No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre etapas de alineacion como RLHF o DPO. Tampoco se documenta si se aplico decodificacion especulativa en el modelo original; la implementacion MLX indica explicitamente que no soporta el "last-loop KV sharing" ni la decodificacion autoespeculativa. El tokenizer y el modelo base fueron desarrollados por NVIDIA; la conversion MLX la firma nativ-community a partir del checkpoint BF16 de NVIDIA en la revision `d6a003a`.

## Capacidades

- Generacion de texto en ingles, razonamiento y respuesta a preguntas.
- Generacion y asistencia de codigo.
- Modo de razonamiento opcional controlado por el parametro `enable_thinking` de la plantilla de chat (se recomienda subir el limite de tokens cuando se activa).
- Aritmetica basica y tareas de conocimiento geografico; el autor indica haber probado prompts cortos de geografia y aritmetica en modo greedy con uno y cuatro bucles.
- Control del compute por token mediante `model.config.n_recurrent_loops` (1 a 4), con la advertencia de vaciar la cache al cambiar el numero de bucles.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de vision, audio ni capacidad multimodal, pese a la dependencia de MLX-VLM.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Inferencia local en Mac: ejecutar generacion de texto en ingles con un modelo de 4,12 mil millones de parametros en Apple silicon usando MLX y MLX-VLM, con 4 bits de peso y 2,9 GB de ficheros, sin necesidad de GPU dedicada.
- Razonamiento con presupuesto de computo ajustable: activar cuatro bucles y `enable_thinking=True` para tareas de razonamiento, o reducir a un bucle para respuestas rapidas de baja exigencia.
- Asistencia de programacion offline: completado y explicacion de codigo dentro de editores locales en Mac, aprovechando que la libreria MLX no requiere telemetria ni servidor externo.
- Evaluacion comparativa de cuantizacion: usar esta conversion como punto de referencia frente al checkpoint BF16 de NVIDIA para medir la perdida de precision introducida por la cuantizacion weight-only de 4 bits con grupo 64.
- Incubacion de prototipos de agentes en entorno de desarrollo: al soportar chat multi-turno con plantilla de chat y un flag de thinking, sirve para prototipar pipelines conversacionales antes de llevar la carga a produccion en otro formato.
- Pruebas de contexto largo (con reservas): permite experimentar con ventanas de contexto de cientos de miles de tokens en Mac, aunque el autor advierte que la precision en contexto largo no ha sido evaluada y solo se validaron prompts cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento en benchmarks y la precision en contexto largo no fueron evaluados durante la conversion; solo consta la superacion de comprobaciones funcionales de carga estricta, inferencia con prompt completo y con cache, en uno a cuatro bucles, y prompts cortos de geografia y aritmetica en modo greedy.

| Benchmark | Dory 2.0 4B 4-bit (MLX) |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| Resto de pruebas | No disponible |

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio ocupa 2,9 GB en pesos safetensors de 4 bits; a eso se anaden las claves BF16 no cuantizadas, la cache KV y los estados recurrentes, que crecen con el numero de bucles activos y con la longitud de la secuencia.
- GPU recomendadas: Apple silicon con memoria unificada, que es el unico objetivo que documenta la model card. No se indican requisitos para GPU de NVIDIA (A100, H100, RTX 4090) porque la conversion es especifica de MLX.
- Cabe en consumer: si, en Macs con memoria unificada, con margen previsible segun la longitud del prompt y el numero de bucles; no se han publicado mediciones concretas de consumo.
- Opciones de despliegue: MLX-VLM (build especifico con soporte nativo de Dory 2.0, enlace en la model card), junto con `mlx==0.33.0` y `transformers==5.27.1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica. El autor indica que reducir `n_recurrent_loops` a 1 hace la pasada mas rapida, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B (BF16) | 4,12 mil millones | Hasta 262.144 tokens | Gated DeltaProduct, GQA, squared ReLU | OpenMDW 1.1 | Hugging Face (nvidia) |
| Este modelo (MLX, 4 bits) | 4,12 mil millones | Igual que el base; solo validado en prompts cortos | Misma arquitectura, cuantizada | OpenMDW 1.1 + MIT para el port MLX | Hugging Face (nativ-community) |
| Otros modelos de 4B en MLX de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con los que contrastar rendimiento; la unica comparacion directa documentada es frente al checkpoint BF16 del que deriva.

## Limitaciones y advertencias

- Solo ingles: la model card declara el idioma `en`; no hay cobertura multilingue documentada.
- No se ha evaluado la precision en contexto largo, pese a que la ventana nominal alcanza los 262.144 tokens; asumir ese tamanio en produccion sin evaluacion previa es arriesgado.
- No se ha evaluado el rendimiento en benchmarks, por lo que no hay garantia de calidad numerica frente al modelo BF16.
- La cuantizacion es weight-only en 4 bits con grupo 64, las proyecciones de estado y normalizacion permanecen en BF16: hay un riesgo plausible de degradacion y de mayor consumo de memoria del que sugiere el tamanio del repositorio, aunque no cuantificado.
- Limitaciones funcionales del port MLX: no soporta "last-loop KV sharing" ni decodificacion autoespeculativa; el estado se mantiene por separado para cada bucle.
- Requiere una build concreta de MLX-VLM con soporte nativo de Dory 2.0 (PR de Neywa-Labs) y versiones fijadas de `mlx` y `transformers`; sin ellas la carga falla.
- Es un artefacto de comunidad (nativ-community, 175 descargas, 0 likes, creado en diciembre de 2026) sobre un modelo de laboratorio de NVIDIA; la superficie de soporte y mantenimiento es reducida.
- La licencia no es estandar: el modelo se distribuye bajo OpenMDW 1.1 y la implementacion MLX bajo MIT. Antes de uso comercial hay que revisar ambos terminos y no asumir permisos mas amplios.
- El modo de razonamiento (`enable_thinking`) exige aumentar el limite de tokens; con el limite por defecto el modelo puede truncarse en tareas complejas.
- La model card no describe sesgos conocidos ni riesgo de alucinacion, datos que no estan disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision del checkpoint base usado para la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- PR de MLX-VLM con soporte nativo de Dory 2.0: https://github.com/Neywa-Labs/mlx-vlm/pull/3042
- Sitio del proyecto Nativ: https://runnativ.ai/
- Licencia del modelo original (OpenMDW 1.1): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit/blob/main/LICENSE
- Licencia MIT de la implementacion MLX: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit/blob/main/LICENSE-MLX
