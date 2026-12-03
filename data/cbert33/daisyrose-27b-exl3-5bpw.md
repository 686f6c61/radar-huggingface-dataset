# cbert33/DaisyRose-27B-EXL3-5bpw

## Resumen

DaisyRose-27B-EXL3-5bpw es una cuantizacion EXL3 (trellis de ExLlamaV3) a 5.0 bits por peso del modelo multimodal RadixArk/DaisyRose-27B, publicada por el usuario cbert33. DaisyRose-27B es el primer modelo de RadixArk: un modelo de razonamiento multimodal construido sobre Qwen3.8-27B mediante aprendizaje por refuerzo exclusivamente, sin fine-tuning supervisado ni destilacion. El objetivo del modelo original es mejorar el comportamiento agente de largo horizonte (sesiones de hasta 1M de tokens) manteniendo la arquitectura, el tokenizador y la plantilla de chat del modelo base.

La relevancia de esta ficha concreta es practica: ofrece los pesos del modelo en un formato optimizado para ExLlamaV3 que reduce el espacio en disco a 19,9 GB (frente a los aproximadamente 54 GB del BF16 de 27B), manteniendo el tower de vision en BF16 sin cuantizar y el `lm_head` a 6 bits. Esto permite desplegar un modelo multimodal de 27B con contexto de 256K en hardware de gama alta de consumo, algo inviable con los pesos originales.

El checkpoint conserva la configuracion de vision (`vision_config` con hidden size 1152) y los ficheros de procesador de imagen y video, de modo que ExLlamaV3 construye tanto el componente de texto (67 modulos) como el de vision (30 modulos) a partir de este unico repositorio. El modelo base declara licencia Apache-2.0 y esta pensado como reemplazo directo de Qwen3.8-27B en stacks de inferencia y post-entrenamiento existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.8-27B); cuantizacion EXL3 trellis de ExLlamaV3 |
| Parametros totales | 9.950.688.496 (segun safetensors del repo cuantizado); el modelo base se anuncia como 27B |
| Parametros activos | no disponible (no es MoE; el modelo base figura como 27B densos) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | EXL3 5.0 bpw para el LM, 6 bits para `lm_head`, tower de vision en BF16 (16 bits); codebook `mul1`; 3 shards |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, compatible con ExLlamaV3); existen variantes BF16, FP8, NVFP4 y GGUF del modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que conserva integramente la arquitectura de Qwen3.8-27B: mismo tokenizador, misma plantilla de chat y misma torre de vision (hidden size 1152), con capacidad de comprension de imagen y contexto de 256K tokens. La innovacion de RadixArk no esta en la arquitectura sino en el post-entrenamiento: DaisyRose-27B se entreno exclusivamente con aprendizaje por refuerzo, sin SFT ni destilacion, sobre aproximadamente 1.200 tareas de agente de largo horizonte seleccionadas, con sesiones de hasta 1M de tokens, durante 18 dias en 144 GPU H200.

Esta version concreta no reentrena nada: es una conversion de pesos con el conversor de exllamav3. La calibracion uso los valores por defecto del conversor (250 filas x 2048 columnas), 5.0 bits por peso para el modelo de lenguaje, 6 bits para la cabeza de salida y el tower de vision almacenado sin cuantizar en BF16. El autor verifico 2.426 tensores en el indice de salida, la presencia de los 333 tensores de vision del origen en BF16 y que el checkpoint sirve correctamente en ExLlamaV3.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con ajustes recomendados de temperatura 1.0, top_p 0.95, top_k 20, min_p 0 y esfuerzo de razonamiento `xhigh`.
- Comprension de imagenes (pipeline image-text-to-text) y procesamiento de video segun los ficheros de procesador incluidos.
- Razonamiento agente de largo horizonte: uso de terminal, edicion de codigo y tareas multi-paso, entrenado especificamente para ello.
- Generacion y modificacion de codigo en escenarios tipo SWE (resolucion de issues, parches sobre repositorios).
- Seguimiento de instrucciones complejas (evaluado en IFBench).
- Razonamiento cientifico y de nivel graduate (GPQA Diamond, HLE).
- Soporte de tool calling / function calling: no se documenta explicitamente en la informacion disponible, aunque el entrenamiento con tareas de agente y el harness mini-swe-agent sugieren uso de herramientas; tratarlo como no confirmado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de terminal automatizado: el modelo esta entrenado sobre tareas de terminal y evaluado con mini-swe-agent; puede ejecutar secuencias de comandos, interpretar salidas y corregir errores en sesiones largas gracias al contexto de 256K tokens.
- Resolucion de issues en repositorios: con 94,7 en SWE Bench Pro v2, es adecuado para pipelines que reciben un issue y un checkout del repositorio y generan un parche verificable.
- Asistente de codigo con vision: al conservar la torre de vision, puede recibir capturas de pantalla de errores, diagramas de arquitectura o mockups de UI y generar codigo o diagnosticos a partir de ellos.
- Revision de documentacion tecnica con imagenes: extraccion de datos de graficos, tablas escaneadas o figuras dentro de documentos largos, aprovechando el contexto extendido para procesar manuales completos.
- Despliegue en estacion de trabajo con GPU de consumo: la cuantizacion a 5 bpw (19,9 GB en disco) permite servir el modelo en una unica GPU de 24 GB con ExLlamaV3, algo imposible con el BF16 de 27B.
- Automatizacion de tareas de investigacion multi-paso: busqueda, lectura de fuentes y sintesis con razonamiento extendido, adecuado por su rendimiento en HLE y GPQA Diamond.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de EXL3 5 bpw frente a BF16/FP8 en tareas de agente, dado que el autor documenta el proceso de conversion.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base DaisyRose-27B (BF16/FP8), no a esta cuantizacion EXL3. No se han publicado resultados de benchmarks especificos de la version 5 bpw en la informacion disponible.

| Benchmark | DaisyRose-27B | Qwen3.8-27B | Muse Glimmer-30B | Qwen3.6-35B-A3B | MiMo V2.6 Flash | Inkling 2 Small | Beam 1.0 | Muse Spark Open | GPT-6 Luna |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Parametros activos | 27B | 27B | 30B | 3B | 15B | 17B | 23B | 42B | no disponible |
| Parametros totales | 27B | 27B | 30B | 35B | 309B | 594B | 501B | 816B | no disponible |
| Terminal Bench 4.1 | 12.0 | 5.6 | 0.5 | 0.0 | 16.1 | 13.0 | 6.4 | 6.6 | 15.2 |
| Terminal Bench 2.1 | 75.5 | 73.0 | 51.7 | 44.9 | 87.6 | 81.3 | 80.1 | 76.4 | 73.0 |
| DeepSWE v1.1 | 46.2 | 42.2 | 4.4 | 0.0 | 67.9 | 72.1 | 43.3 | 60.0 | 66.6 |
| SWE Bench Pro v2 | 94.7 | 91.3 | 80.4 | 73.3 | no disponible | 97.7 | no disponible | 95.0 | no disponible |
| HLE (text only) | 34.3 | 33.9 | 22.0 | 22.2 | 35.1 | 44.1 | 34.7 | 43.9 | 38.5 |
| IFBench | 82.4 | 79.5 | 77.0 | 64.4 | no disponible | no disponible | 79.6 | no disponible | no disponible |
| GPQA Diamond | 90.7 | 89.2 | 83.5 | 86.0 | 88.7 | 93.0 | 90.6 | 89.0 | 90.5 |

Nota: la model card indica que las puntuaciones de DaisyRose-27B son la mejor ejecucion entre BF16 y FP8, con diferencias inferiores a un punto entre ambas. Las cifras de los demas modelos provienen de sus desarrolladores o de leaderboards publicos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 19,9 GB en disco; en inferencia conviene reservar entre 22 y 24 GB de VRAM para pesos, cache KV y overhead de ExLlamaV3 con contexto moderado. Con contexto cercano a 256K la cache KV crece de forma significativa y exige GPU de 48-80 GB.
- GPU recomendadas: RTX 4090 o RTX 5090 (24-32 GB) para contexto corto o medio; A100 40/80 GB, H100 80 GB o L40S para contexto largo y serving concurrente.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con cuantizacion EXL3 5 bpw y ventanas de contexto moderadas.
- Opciones de despliegue: ExLlamaV3 (formato nativo de este checkpoint); el modelo base ofrece variantes GGUF (llama.cpp, Ollama), FP8 y NVFP4 para vLLM/TGI, pero esta cuantizacion EXL3 concreta solo es compatible con ExLlamaV3.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal Bench 4.1 | SWE Bench Pro v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DaisyRose-27B (EXL3 5 bpw, esta ficha) | 27B (9,95B en safetensors del repo) | 256K | 12.0 (base BF16/FP8) | 94.7 (base) | Apache-2.0 | Hugging Face, ExLlamaV3 |
| Qwen3.8-27B (modelo base) | 27B | 256K | 5.6 | 91.3 | Apache-2.0 (segun model card) | Hugging Face, BF16/FP8/GGUF |
| Muse Glimmer-30B | 30B | no disponible | 0.5 | 80.4 | no disponible | no disponible |
| MiMo V2.6 Flash | 309B totales / 15B activos | no disponible | 16.1 | no disponible | no disponible | no disponible |

DaisyRose-27B mejora a su base en todas las tareas de agente y razonamiento reportadas, pero queda por debajo de modelos mucho mayores en parametros totales (Inkling 2 Small, MiMo V2.6 Flash) en Terminal Bench 4.1 y DeepSWE. Su ventaja es la relacion calidad/tamano y el hecho de ser un reemplazo directo de Qwen3.8-27B.

## Limitaciones y advertencias

- La cuantizacion a 5 bpw introduce perdida de precision respecto a BF16/FP8; no hay evaluacion publicada del impacto en tareas de agente para esta version concreta.
- El tower de vision se mantiene en BF16, por lo que el ahorro de VRAM se concentra en el LM; el consumo con imagenes de alta resolucion puede ser mayor del esperado.
- El modelo base se entreno solo con RL sobre unas 1.200 tareas; puede mostrar sesgos hacia esos dominios y un rendimiento inferior en tareas fuera de distribucion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en HLE (34,3) y en contextos largos donde la recuperacion de informacion es mas fragil.
- Idiomas soportados no documentados; no asumir calidad multilingue sin evaluacion propia.
- El modo thinking recomendado (`xhigh`) genera cadenas de razonamiento largas, lo que incrementa latencia y consumo de tokens; en produccion conviene ajustar el esfuerzo de razonamiento.
- Compatibilidad limitada: este checkpoint EXL3 solo funciona con ExLlamaV3; para vLLM, TGI o llama.cpp hay que usar las variantes del modelo base.
- Aunque la licencia declarada es Apache-2.0, conviene verificar los terminos del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- Repositorio con muy poca traccion (34 descargas, 1 like) y creado recientemente: no hay validacion independiente de la calidad de la cuantizacion.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/cbert33/DaisyRose-27B-EXL3-5bpw
- Modelo base BF16: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante FP8: https://huggingface.co/RadixArk/DaisyRose-27B-FP8
- Variante NVFP4: https://huggingface.co/RadixArk/DaisyRose-27B-NVFP4
- Variante GGUF: https://huggingface.co/RadixArk/DaisyRose-27B-GGUF
- Modelo draft DSpark: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de RadixArk: https://www.radixark.com/blog/daisyrose-27b
- Leaderboard Terminal Bench: https://www.tbench.ai/leaderboard
- Paper SWE Bench Pro v2: https://arxiv.org/html/2611.16289#S4.T3
