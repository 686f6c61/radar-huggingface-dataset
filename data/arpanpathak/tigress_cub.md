# arpanpathak/tigress_cub

## Resumen

Tigress Cub es un fine-tune de `google/gemma-4-26B-A4B-it`, un modelo Mixture-of-Experts de 26.000 millones de parametros totales y 4.000 millones activos, desarrollado por el usuario de Hugging Face arpanpathak. El checkpoint se entrena sobre un corpus propio de 511 ejemplos (1,16 millones de tokens) centrado en programacion de sistemas, computacion cientifica y razonamiento agentico, y se distribuye cuantizado en NVFP4 para inferencia local con vLLM sobre NVIDIA Blackwell y Jetson AGX Thor.

El objetivo declarado del autor es corregir cuatro modos de fallo habituales en agentes de ingenieria que ejecutan modelos MoE locales: falta de humildad intelectual (fabricar APIs en lugar de reconocer desconocimiento), cadenas de pensamiento excesivamente largas, tool calling fragil basado en JSON anidado y explicaciones superficiales de conceptos de sistemas. La propuesta es un prompt de sistema con bloques `<calls>...</calls>` parsables en LL(1) y un estilo de razonamiento mas conciso y accionable.

Es relevante ahora porque demuestra un flujo completo de adaptacion y cuantizacion de un MoE de 26B en hardware de borde (una unica Jetson AGX Thor con 128 GiB de memoria unificada y unos 40 W de consumo medio durante el entrenamiento), lo que reduce la barrera para desplegar agentes de codigo en entornos locales con presupuesto energetico limitado. El checkpoint tiene 41 descargas y 0 likes en el momento de la consulta, y se publico el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4), con torre de vision multimodal |
| Parametros totales | 26B (segun model card); el contador de Hugging Face muestra ~14B por el empaquetado NVFP4 en uint8 |
| Parametros activos | 4B |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de vLLM con `--max-model-len 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados: pesos FP4 con escalas por bloque); atencion, MLP denso, router, torre de vision, embeddings multimodales y `lm_head` en BF16; KV cache en FP8 en el ejemplo de despliegue |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (dos shards: `model-00001`, `model-00002`), 17,50 GiB en disco |

Datos adicionales de entrenamiento y despliegue:

| Parametro | Valor |
|---|---|
| Modelo base | `google/gemma-4-26B-A4B-it` |
| Dataset | `arpanpathak/scientific-computing-and-autonomous-systems-programming` (Apache 2.0) |
| Tamano del corpus | 511 ejemplos unicos, 1,16M tokens, 216 diagramas SVG inline |
| Filas tras balanceo | 619 (36 trayectorias agenticas multi-turno sobremuestreadas 4x + 475 secciones de ingenieria de sistemas) |
| Adaptador | LoRA BF16, `r = 32`, `lora_alpha = 32`, `lora_dropout = 0.0` |
| Parametros entrenables | 37.171.200 |
| Optimizador | AdamW con decaimiento coseno, LR pico `1e-4` |
| Epocas / pasos | 2 epocas, 156 pasos de optimizador |
| Tiempo de entrenamiento | 1 h 54 min 21 s |
| Hardware de entrenamiento | 1x NVIDIA Jetson AGX Thor (128 GiB memoria unificada, ~40 W medios de GPU) |
| Perdida media epoca 1 / epoca 2 | 1,0462 / 0,8160 |
| Perdida final / norma de gradiente | 0,8394 / 0,357 |
| Memoria residente en vLLM | 18,68 GiB (con borrador MTP), backend NVFP4 MoE `VLLM_CUTLASS` |
| Tamano del repo | 18,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-26B-A4B-it`: un transformer Mixture-of-Experts con 26.000 millones de parametros totales y 4.000 millones activos por token, con 128 expertos enrutados por capa y una torre de vision que habilita la modalidad image-text-to-text. El fine-tune se realiza con LoRA en BF16 sobre los pesos completos del modelo base, con rango 32 y sin dropout, durante 2 epocas y 156 pasos de optimizador con AdamW y decaimiento coseno a un LR pico de 1e-4. El adaptador se fusiona en los pesos base en BF16 (49 GB) antes de cuantizar.

La cuantizacion se realiza con `nvidia-modelopt 0.49.0` siguiendo la misma politica de cuantizacion selectiva que `nvidia/Gemma-4-26B-A4B-NVFP4`: solo los expertos MoE enrutados se cuantizan a NVFP4 (pesos FP4 con escalas por bloque), mientras que la atencion, el MLP denso, el router, la torre de vision, los embeddings multimodales y `lm_head` se mantienen en BF16 por estabilidad numerica. El resultado son dos shards safetensors que suman 17,50 GiB en disco y 18,68 GiB residentes en vLLM con decodificacion especulativa MTP.

No se documenta en la model card el numero total de tokens de preentrenamiento del modelo base ni la composicion de su dataset original; esos datos corresponden a Google y no se reproducen aqui. Tampoco se indica si el fine-tune incluyo RLHF o DPO: el procedimiento descrito es exclusivamente SFT con LoRA sobre el corpus propio.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y soporte de `transformers`.
- Razonamiento agentico multi-paso con bloques `<calls>...</calls>` parsables en LL(1) y herramientas tipadas: `web_search`, `fetch_url`, `list_files`, `read_file`, `write_file`, `edit_file`, `run_command`, `ask_user` y `finish`.
- Tool calling determinista con parser `gemma4` en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser gemma4`).
- Modo de razonamiento interno con etiquetas think (canal `<|channel>thought`) y parser `gemma4` de razonamiento en vLLM.
- Humildad intelectual: el modelo declara desconocimiento de APIs, crates o versiones y propone verificar mediante busqueda o documentacion antes de generar codigo.
- Profundidad en ingenieria de sistemas: concurrencia, ordenacion de memoria, sistemas operativos, consenso distribuido, internos de almacenamiento y programacion de kernels de GPU.
- Computacion cientifica y programacion de sistemas autonomas, segun el dataset de entrenamiento.
- Capacidades multimodales heredadas del modelo base (image-text-to-text, torre de vision en BF16), aunque el fine-tune se centra en texto.
- Decodificacion especulativa con Multi-Token Prediction (MTP) usando `google/gemma-4-26B-A4B-it-assistant` con 5 tokens especulativos.

## Casos de uso

- Agentes de codigo locales en estaciones de trabajo: el modelo emite bloques `<calls>` tipados y parsables en LL(1), lo que permite integrarlo en un bucle de agente que ejecuta `read_file`, `edit_file` y `run_command` sin depender de JSON anidado fragil. Su ventana de 262.144 tokens permite mantener el historial completo de un repositorio mediano en contexto.
- Asistente de programacion de sistemas en produccion: cubre concurrencia, ordenacion de memoria, internos de almacenamiento y consenso distribuido, y puede integrarse en pipelines de revision de codigo para explicar o corregir codigo de bajo nivel con explicaciones tecnicas concretas.
- Programacion de kernels de GPU: el ejemplo de la model card muestra al modelo reconociendo que no dispone de `cuda-oxide` ni `nvcc` en el entorno y emitiendo una llamada `web_search` antes de escribir codigo, lo que reduce el riesgo de generar APIs inventadas en un dominio donde las versiones cambian con frecuencia.
- Despliegue en borde con Jetson AGX Thor: el checkpoint NVFP4 ocupa 18,68 GiB residentes en vLLM con backend `VLLM_CUTLASS`, lo que permite servir un MoE de 26B en un dispositivo de 128 GiB de memoria unificada y ~40 W, adecuado para robots, vehiculos o laboratorios con restricciones termicas.
- Atencion tecnica especializada con verificacion: gracias a la humildad intelectual entrenada, el modelo puede gestionar consultas sobre librerias o versiones que no conoce declarando la incertidumbre y consultando documentacion mediante `web_search` o `fetch_url`, en lugar de alucinar una respuesta.
- Analisis de documentacion tecnica multimodal: la torre de vision heredada del modelo base permite procesar diagramas e imagenes junto con texto, util en revisiones de arquitectura, diagramas de memoria o esquemas de sistemas distribuidos.
- Generacion de material didactico de computacion cientifica: el corpus de entrenamiento incluye 216 diagramas SVG inline, lo que sugiere capacidad para producir explicaciones acompanadas de diagramas en dominios cientificos y de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida media de 1,0462 en la epoca 1 y 0,8160 en la epoca 2, perdida final de 0,8394 y norma de gradiente de 0,357) y metricas de despliegue (18,68 GiB residentes en vLLM con MTP). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,68 GiB residentes en vLLM con el checkpoint NVFP4 y borrador MTP; el checkpoint en disco ocupa 17,50 GiB en dos shards safetensors.
- GPU recomendadas: NVIDIA Blackwell (familia B100/B200/RTX 50) y Jetson AGX Thor, unicos entornos verificados por el autor con el backend NVFP4 MoE `VLLM_CUTLASS`. No se documenta soporte verificado en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay confirmacion para RTX 4090 ni otras consumer; el requisito de NVFP4 y el backend `VLLM_CUTLASS` apuntan a arquitecturas Blackwell. El modelo base en BF16 ocupa 49 GB, lo que tampoco cabe en una consumer de 24 GB.
- Opciones de despliegue: vLLM 0.28.1rc1 con `TRITON_ATTN`, KV cache FP8, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--gpu-memory-utilization 0.50`, parser `gemma4` de tool calling y de razonamiento, y decodificacion especulativa MTP con `google/gemma-4-26B-A4B-it-assistant` y 5 tokens especulativos. No se documentan despliegues con llama.cpp, Ollama ni TGI; el formato NVFP4 no es compatible con llama.cpp en su estado habitual.
- Latencia y throughput estimados: no disponibles. La model card no publica numeros de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Tigress Cub (`arpanpathak/tigress_cub`) | 26B totales / 4B activos (MoE) | 262.144 tokens | Gemma | Hugging Face, safetensors NVFP4 | Solo perdidas de entrenamiento; sin benchmarks |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos (MoE) | no disponible en la informacion | Gemma | Hugging Face | no disponible en la informacion |
| `nvidia/Gemma-4-26B-A4B-NVFP4` | 26B totales / 4B activos (MoE) | no disponible en la informacion | Gemma | Hugging Face | no disponible en la informacion |
| `google/gemma-4-26B-A4B-it-assistant` | no disponible | no disponible | Gemma | Hugging Face (borrador MTP) | no disponible en la informacion |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 511 ejemplos unicos y 1,16 millones de tokens. Fuera del prompt de sistema con bloques `<calls>`, el modelo conserva gran parte de la personalidad de chat del Gemma 4 base, segun reconoce el propio autor.
- Riesgo de alucinacion en APIs y versiones: el modelo esta entrenado para declarar desconocimiento y buscar documentacion, pero esa conducta depende del prompt de sistema; sin el, puede fabricar APIs o fragmentos de codigo.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad. El modelo base Gemma 4 y el corpus de entrenamiento en ingles pueden introducir sesgos de dominio y de idioma.
- Limitacion de idioma: solo ingles (`en`). No hay soporte declarado de castellano ni de otros idiomas, aunque el modelo base podria tener capacidades multilingues residuales no evaluadas.
- Restricciones de licencia: licencia Gemma de Google, con terminos de uso, politica de uso prohibido y obligaciones de atribucion. Es necesario revisar los terminos antes de uso comercial.
- Dependencia de hardware: el checkpoint NVFP4 esta verificado solo en NVIDIA Blackwell y Jetson AGX Thor con vLLM 0.28.1rc1 y backend `VLLM_CUTLASS`. No hay garantia de funcionamiento en otras GPU ni en otros motores de inferencia.
- Contador de parametros enganoso en Hugging Face: el panel lateral muestra ~14B porque NVFP4 empaqueta dos pesos de 4 bits por byte `uint8`; la arquitectura real es de 26B totales / 4B activos.
- Checkpoint inicial: el autor lo describe como un primer checkpoint y anuncia ampliaciones futuras del corpus, por lo que la calidad puede variar entre versiones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en tareas estandar, solo metricas de perdida de entrenamiento.
- Capacidad multimodal no evaluada: aunque la torre de vision se conserva en BF16, el fine-tune se centra en texto y no se documenta su rendimiento en tareas de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpanpathak/tigress_cub
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/arpanpathak/scientific-computing-and-autonomous-systems-programming
- Visor interactivo del dataset: https://huggingface.co/spaces/arpanpathak/scientific-computing-and-autonomous-systems-programming-viewer
- Referencia de cuantizacion NVFP4: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Borrador MTP para decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
