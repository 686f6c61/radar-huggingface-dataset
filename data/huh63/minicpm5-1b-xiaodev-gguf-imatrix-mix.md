# hUh63/MiniCPM5-1B-XiaoDev-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-GGUF-imatrix-mix es un conjunto de cuantizaciones GGUF del modelo XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, un modelo de 1.080.632.832 parametros (~1,08 B) derivado de openbmb/MiniCPM5-1B mediante destilacion de razonamiento en chino e ingles. Lo publica el usuario hUh63 en Hugging Face bajo licencia Apache 2.0, con formato GGUF y plantilla ChatML, pensado para inferencia en llama.cpp y despliegue en dispositivo (edge AI, on-device).

El aporte de esta ficha no es un modelo nuevo, sino un escalon de cuantizaciones producido con una matriz de importancia (imatrix) y una mezcla dinamica por tensor: la cuantizacion base K-quant decide el grueso y los tensores sensibles que tocan el flujo residual y los logits se promueven uno o dos niveles. Se ofrecen ocho niveles desde Q2_K (538 MiB) hasta F16 (2,07 GiB), lo que permite elegir el compromiso tamano/calidad segun el presupuesto de memoria del dispositivo.

Es relevante ahora porque los modelos de ~1 B con destilacion de razonamiento y soporte de tool calling son candidatos para asistentes locales, agentes ligeros y aplicaciones de roleplay en hardware modesto, y este repositorio documenta de forma verificable la perdida de perplejidad por nivel de cuantizacion, algo poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-1B; transformer decoder-only segun la nomenclatura de tensores attn_q/attn_k/attn_v/ffn_up/ffn_gate/ffn_down, no confirmado en la informacion) |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (todos con imatrix y mezcla por tensor, salvo F16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 2,2 GB con 8 ficheros de pesos, imatrix.gguf, plantilla chat_template_nothink.jinja y SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo base es un checkpoint de 1,08 B destilado sobre openbmb/MiniCPM5-1B, con destilacion de razonamiento en chino e ingles y plantilla ChatML. La informacion disponible no detalla el numero de capas, dimensiones ocultas, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO; la model card del cuantizador indica explicitamente que los datos de entrenamiento, la receta de destilacion y el techo del modelo se heredan del checkpoint original.

La innovacion tecnica documentada esta en la cuantizacion. Primero se ejecuta un corpus de calibracion de 15 MB (Wikipedia china 6,5 MB, WikiText-2 en ingles 3,0 MB, 48 k pares alpaca-zh en ChatML 2,6 MB, transcripciones de tool calling 2,0 MB y codigo/documentacion 0,9 MB) a traves del modelo F16 para registrar la media cuadratica de activacion por canal de entrada de cada tensor, con `--process-output` y `--parse-special` para contar los tokens especiales de ChatML y tool calling. Despues, sobre la cuantizacion base, se promueven los tensores sensibles: `token_embd` y `output` (unos 400 M de los 1,08 B, cerca del 40 % del modelo) reciben el tipo mas alto en cada nivel; `attn_q`/`attn_k`/`attn_v` y `ffn_down` se promueven uno o dos pasos; `ffn_up`/`ffn_gate` quedan en el tipo base; las normas permanecen en F32. Cada fichero tiene 219 tensores.

## Capacidades

- Generacion de texto conversacional en chino e ingles con plantilla ChatML.
- Razonamiento destilado (el modelo base incorpora destilacion de razonamiento; la model card menciona etiquetas think y ofrece una plantilla `chat_template_nothink.jinja` para forzar `enable_thinking=false`).
- Soporte de tool calling y function calling: la calibracion incluye transcripciones con `<tools>`, `<tool_call>`, `<tool_response>` y `<arguments>`, y los tokens especiales asociados se tratan como tokens reales en la cuantizacion.
- Uso en agentes y razonamiento multi-paso, segun los tags del repositorio.
- Orientado a roleplay y conversacion (tag `roleplay`, `conversational`).
- Inferencia en dispositivo (tags `on-device`, `edge-ai`).

## Casos de uso

- Asistente local en movil o Raspberry Pi: con Q4_K_M (713 MiB) o Q3_K_M (592 MiB) el modelo cabe en menos de 1 GB de RAM y puede ejecutarse con llama.cpp en CPU, adecuado para un asistente conversacional sin conexion.
- Agente ligero con tool calling: los tokens de `<tool_call>` y `<tool_response>` estan cubiertos en la matriz de importancia, por lo que el modelo puede emitir llamadas a funciones en un bucle de agente de pocos pasos sobre APIs locales.
- Roleplay y chat de personajes: el tag `roleplay` y la plantilla ChatML permiten dialogos multi-turno en chino e ingles; la plantilla `chat_template_nothink.jinja` desactiva el modo razonamiento para respuestas mas rapidas y baratas.
- Clasificacion y extraccion de informacion en chino: con Q6_K (0,98 GiB) o Q5_K_M (798 MiB) se obtiene calidad cercana a F16 para tareas de etiquetado, resumen o extraccion de campos estructurados en entornos con memoria limitada.
- Prototipado de pipelines de razonamiento en CPU: el nivel F16 (2,07 GiB) sirve como referencia para medir el impacto de la cuantizacion antes de elegir un nivel de produccion.
- Generacion de codigo y documentacion asistida en local: el corpus de calibracion incluye codigo C++/Python y markdown, y el modelo puede integrarse en editores o scripts de linea de comandos mediante llama.cpp.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica PPL en chino e ingles por nivel, la matriz de importancia y los checksums, lo que lo convierte en un banco de pruebas reproducible para estudiar imatrix y mezcla por tensor.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica perplejidad (PPL) sobre texto retenido no incluido en la calibracion (8 KB de cola de Wikipedia china + 8 KB de cola de WikiText-2, `-c 512`, menor es mejor):

| Fichero | Base | Tamano | BPW | PPL zh | PPL en |
|---|---|---:|---:|---:|---:|
| F16 | F16 | 2,07 GiB | 16,0000 | 33,88 | 31,63 |
| Q8_0-imatrix-mix | Q8_0 | 1,25 GiB | 9,8935 | 33,93 | 31,65 |
| Q6_K-imatrix-mix | Q6_K | 0,98 GiB | 7,7571 | 33,92 | 31,80 |
| Q5_K_M-imatrix-mix | Q5_K_M | 798 MiB | 6,1560 | 34,46 | 32,26 |
| Q4_K_M-imatrix-mix | Q4_K_M | 713 MiB | 5,4911 | 35,36 | 33,55 |
| IQ4_XS-imatrix-mix | IQ4_XS | 700 MiB | 5,3950 | 35,70 | 33,94 |
| Q3_K_M-imatrix-mix | Q3_K_M | 592 MiB | 4,5506 | 40,84 | 35,61 |
| Q2_K-imatrix-mix | Q2_K | 538 MiB | 4,1374 | 78,35 | 57,12 |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 538 MiB (Q2_K) y 2,07 GiB (F16) solo de pesos; hay que anadir la cache KV y el overhead de llama.cpp, no cuantificados en la informacion disponible.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer con >=2 GB de VRAM puede cargar los niveles Q4_K_M o inferiores.
- Cabe en GPU consumer: si, en tarjetas con 2-4 GB de VRAM (por ejemplo GTX 1050 Ti, RTX 3050) para Q3_K_M a Q6_K; F16 requiere ~2,1 GiB solo de pesos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de imatrix), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, aunque no se detalla.
- Latencia y throughput estimados: no disponible. El autor recomienda Q2_K para <=1 GB de RAM, Q3_K_M para presupuesto de 1 GB, Q4_K_M como opcion por defecto, Q6_K como casi sin perdida y F16 como referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria. La comparativa se limita a caracteristicas verificables del propio repositorio:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev (este repo, GGUF) | 1,08 B | no disponible | Apache 2.0 | GGUF (8 niveles) | Destilado de razonamiento zh/en, tool calling |
| openbmb/MiniCPM5-1B (base) | ~1 B (no confirmado) | no disponible | no disponible en la informacion | no disponible | Checkpoint original del que deriva |
| XiaoDev/MiniCPM5-1B-...-Distilled | no disponible | no disponible | no disponible en la informacion | no disponible | Checkpoint destilado de origen, pesos completos |

No se han identificado en la informacion proporcionada otros modelos comparables con datos suficientes.

## Limitaciones y advertencias

- La cuantizacion no mejora el modelo: el techo de calidad, los datos de entrenamiento y la receta de destilacion se heredan del checkpoint original.
- Q2_K presenta un salto de perplejidad de 35 a 78 en chino; el autor lo califica de "solo emergencia" y advierte de que por debajo de Q3_K_M el modelo colapsa.
- Solo soporta chino e ingles; no hay datos de otros idiomas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de ~1 B, la fiabilidad en tareas factuales y de razonamiento largo es limitada.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificarla en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del checkpoint base y del destilado no se detallan en la informacion; conviene revisar la licencia del modelo original antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.
- Descargar un solo fichero, no la carpeta completa; verificar con `SHA256SUMS.txt`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-GGUF-imatrix-mix
- Modelo base destilado: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
