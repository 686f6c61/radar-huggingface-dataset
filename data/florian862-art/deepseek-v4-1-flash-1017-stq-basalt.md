# florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-STQ-Basalt es un empaquetado no oficial, creado por la comunidad (usuario florian862-art), de los pesos cuantizados del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek. Se distribuye en dos variantes de empaquetado (`.basalt`) optimizadas para el motor de inferencia Basalt: una orientada a velocidad y consumo de memoria contenido (STQ-1.75bpw-Q8Trunk) y otra orientada a calidad y razonamiento recursivo (STQ-FullLoopCoda). El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) multimodal, con 40 capas, 384 expertos enrutados por capa y una ventana de contexto nativa de 1M de tokens, con capacidades de vision y un mecanismo de borrador especulativo denominado DSpark.

La relevancia de este empaquetado radica en que permite ejecutar un modelo de gran tamano en configuraciones de hardware relativamente modestas (del orden de 121-146 GiB de memoria activa) manteniendo una fidelidad cercana al modelo de referencia en BF16. El empaquetado combina expertos enrutados cuantizados con trellis (STQ PAIR1) con un backbone de alta precision (Q8_0 en atencion, expertos compartidos y embeddings; Q6_K en la cabeza de salida; F32 en normas, routers y sinks) y un empaquetado autocontenido que incluye el borrador especulativo DSpark y el proyector de vision.

Es importante senalar que este no es un modelo original de DeepSeek, sino una redistribucion cuantizada de terceros, y que requiere una version especifica de Basalt con soporte para el formato STQ PAIR1 (una pull request pendiente en el repositorio del motor). Las cifras de calidad y velocidad que se citan en la model card fueron medidas en un sistema concreto y deben interpretarse como orientativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 384 expertos enrutados por capa) con vision y borrador especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 384 expertos enrutados por capa) |
| Longitud de contexto | 1M tokens (contexto nativo) |
| Tipos de cuantizacion | STQ PAIR1 (trellis) en expertos enrutados; Q8_0 en atencion/expertos compartidos/embeddings; Q6_K en cabeza de salida; F32 en normas/routers/sinks; Q5_K en tabla Engram; Q8_0 en borrador DSpark; BF16 en proyector de vision |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (empaquetado propietario de Basalt); tambien existen variantes GGUF del modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa, disenado para razonamiento multimodal (texto e imagen) y con una ventana de contexto nativa de 1M de tokens. Incluye un mecanismo de vision (con proyector BF16 en este empaquetado) y un borrador especulativo DSpark (Q8_0) para decodificacion especulativa. La arquitectura incorpora un nucleo recurrente de razonamiento en bucle (Loop Core, capas L24-L35) que se ejecuta varias veces por token antes de pasar a una seccion de lectura (Coda/Readout, capas L36-L39), lo que hace que los errores de cuantizacion en las capas superiores se acumulen a lo largo de las pasadas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El empaquetado en si no reentrena el modelo: toma los expertos enrutados cuantizados con trellis (STQ PAIR1) creados por beamivalice/beamster en el proyecto sushi y los reempaqueta sin recuantizar ningun tensor, en orden canonico de router BF16 (0..383). La model card reporta una verificacion de que el orden se preserva (router_min_cos = 0.9999995, router_max_bias_abs = 0.0). El empaquetado `.basalt` v2 es autocontenido e incluye el borrador DSpark, el proyector de vision y el tokenizer.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento recursivo en bucle (looped reasoning) con el nucleo Loop Core, ejecutable a T=2 y T=3 segun la variante.
- Decodificacion especulativa mediante el borrador DSpark, orientada a mejorar el throughput.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Soporte de contexto largo (hasta 1M tokens nativos).
- Capacidades de codigo y matematicas: la model card cita resultados en LiveCodeBench (LCB30) para la variante FullLoopCoda, lo que indica evaluacion en tareas de codigo.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Razonamiento sobre documentos extensos: con 1M de tokens de contexto nativo, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion, lo que resulta adecuado para analisis y resumen de corpus largos.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, puede emplearse para describir graficos, extraer informacion de capturas o responder preguntas sobre diagramas tecnicos en flujos de documentacion.
- Asistencia a la programacion en produccion: la evaluacion en LiveCodeBench sugiere utilidad en generacion y revision de codigo; puede integrarse en pipelines de revision automatizada o generacion de tests, aunque sin soporte documentado de tool calling.
- Investigacion sobre cuantizacion y motores de inferencia: el empaquetado sirve como banco de pruebas para comparar perfiles de cuantizacion (1.75 bpw frente a 2.7 bpw) y su impacto en la fidelidad (KLD, PPL) y en la velocidad, con metricas reproducibles.
- Despliegue en estaciones de trabajo con 128-192 GiB de memoria: la variante Q8Trunk (121 GiB activos, sin spill) permite ejecutar un modelo MoE de gran tamano en hardware de gama alta de escritorio, evitando el desbordamiento a disco.
- Razonamiento recursivo controlado: la variante FullLoopCoda esta pensada para tareas que se benefician de multiples pasadas de razonamiento (T=2, T=3) con menor degradacion por acumulacion de errores de cuantizacion, como problemas de codigo o matematicas de varios pasos.
- Evaluacion comparativa de calidad de cuantizaciones: investigadores pueden usar las metricas KLD-100, PPL y Same Top-1 para estudiar el compromiso entre tamano, velocidad y fidelidad en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card proporciona resultados medidos en un sistema concreto (2x RTX 5070 Ti 16 GiB, Intel Core Ultra 7 270K Plus, 192 GiB DDR5), con KLD-100 medido sobre 100 fragmentos de WikiText-2 y referencia BF16 con PPL 2.7314.

| Metrica | UD-IQ2_XXS (ref.) | UD-Q2_K_XL (ref.) | STQ-1.75bpw-Q8Trunk | STQ-FullLoopCoda |
|---|---|---|---|---|
| Memoria activa (RAM+VRAM) | 161.4 GiB (0% spill) | ~193.0 GiB (18.3 GiB spill) | 121.0 GiB (0% spill) | 145.6 GiB (0% spill) |
| Tamano en disco | 292 GiB | no disponible | 254.09 GiB | 278.73 GiB |
| bpw medio de expertos | ~2.65 | no disponible | 1.750 | 2.139 |
| KLD-100 media (menor mejor) | 0.2408 | 0.1496 | 0.21532 | 0.15183 |
| KLD-100 p99 (menor mejor) | 2.53 | no disponible | 2.5906 | 1.7908 |
| PPL (referencia BF16 2.7314) | no disponible | 2.7380 ± 0.0341 | 2.8691 ± 0.0364 | 2.7332 ± 0.0343 |
| Same Top-1 | 85.50% | 88.58% | 86.23% | 88.56% |
| pp16384 (t/s) | 1,875 | 1,712 | 1,979 | 1,563-1,588 |
| tg struct / conv / prose (t/s) | 93 / 56.5 / 54.6 | 83.2 / 44.5 / 46.2 | 134.9 / 59.8-62.1 / 59.7-60.2 | 111.2 / 56.7 / 51.4-52.5 |
| Looped T=2 (t/s) | 43.2 | no disponible | 48.6 | 42.8 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este empaquetado; los datos anteriores son metricas de fidelidad y velocidad de inferencia, no de capacidad en tareas.

## Requisitos de hardware

- VRAM/RAM activa estimada: 121.0 GiB (variante Q8Trunk) y 145.6 GiB (variante FullLoopCoda), combinando RAM y VRAM segun la configuracion de reparto del motor.
- Configuracion de referencia probada: 2x RTX 5070 Ti 16 GiB con 192 GiB de DDR5, modo split y KV en fp8.
- La variante Q8Trunk esta pensada para sistemas con 128-192 GiB de RAM; la FullLoopCoda requiere 192 GiB de RAM o 128 GiB de RAM mas 2x 32 GiB de VRAM.
- No cabe en una unica GPU de consumo: el modelo es demasiado grande para GPUs de 16-24 GiB en solitario; requiere reparto entre varias GPU y RAM del sistema.
- Despliegue: requiere el motor Basalt con soporte STQ PAIR1 (build especifico, no las versiones estandar). Existen variantes GGUF del modelo base (unsloth) para otros motores, pero no aplican directamente a estos empaquetados `.basalt`.
- Throughput medido en la configuracion de referencia: hasta 1,979 t/s en prefill (pp16384) y hasta 134.9 t/s en generacion (tg struct) para la variante Q8Trunk; 1,563-1,588 t/s y 111.2 t/s respectivamente para FullLoopCoda.
- Tiempo de carga reportado: aproximadamente 32 s para la variante Q8Trunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-STQ-Basalt (Q8Trunk) | MoE, 40 capas, 384 expertos/capa | 1M | `.basalt` | MIT | 121 GiB activos, KLD-100 0.21532, 134.9 t/s tg |
| DeepSeek-V4.1-Flash-1017-STQ-Basalt (FullLoopCoda) | MoE, 40 capas, 384 expertos/capa | 1M | `.basalt` | MIT | 145.6 GiB activos, KLD-100 0.15183, 111.2 t/s tg |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | MoE, mismo modelo base | 1M | Sushi (macOS/Apple Silicon) | MIT | Orientado a Apple Silicon, no compatible directamente con Basalt |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF (UD-IQ2_XXS / UD-Q2_K_XL) | MoE, mismo modelo base | 1M | GGUF | MIT | Referencia de comparacion; mayor memoria activa y spill en algunos casos |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Empaquetado no oficial de la comunidad: no esta respaldado por DeepSeek ni por el equipo de Basalt; la calidad y el mantenimiento dependen de terceros.
- Requiere una version especifica del motor Basalt con soporte STQ PAIR1 (pull request pendiente); las builds estandar no pueden cargar estos pesos.
- Las metricas de calidad y velocidad se midieron en un sistema concreto y no son necesariamente extrapolables a otro hardware.
- El razonamiento recursivo en bucle (T=2, T=3) acumula errores de cuantizacion en las capas superiores; la variante Q8Trunk puede degradarse mas en estas condiciones que FullLoopCoda.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT permite uso comercial, pero el modelo subyacente y los pesos cuantizados de terceros pueden tener condiciones adicionales que conviene verificar antes de produccion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.
- El tamano en disco (254-279 GiB) y la memoria activa (121-146 GiB) exigen infraestructura considerable.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack Sushi-STQ-1.75bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Pack Sushi-STQ-2.7bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Variante GGUF (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Variante Basalt de referencia: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Proyecto sushi (cuantizacion STQ): https://github.com/beamivalice/sushi
