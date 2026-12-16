# hUh63/MiniCPM5-1B-XiaoDev-DPO-v3-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v3-GGUF-imatrix-mix es un conjunto de cuantizaciones GGUF publicadas por el usuario hUh63 a partir de DPO v3, un ajuste de optimizacion directa de preferencias (DPO) mediante LoRA sobre el modelo destilado XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, que a su vez deriva de openbmb/MiniCPM5-1B (licencia Apache-2.0). El modelo base es un modelo de 1B parametros de razonamiento en chino e ingles con arquitectura transformer de 24 capas, orientado a inferencia en dispositivo (on-device) y edge-ai.

El aporte principal de esta publicacion es doble: por un lado, la receta DPO v3, que amplia el conjunto de preferencias respecto a la version v2 con una mezcla estratificada de siete categorias (chino e ingles, un turno y multi-turno, rechazo seguro y llamada a funciones); por otro, una escalera completa de cuantizaciones GGUF generadas desde una unica matriz de importancia (imatrix) y una mezcla dinamica por tensor (`-imatrix-mix`) que promueve los tensores sensibles al error (embedding, proyecciones de atencion, `ffn_down` y `output`). El resultado es un abanico de pesos desde 538 MiB (Q2_K) hasta 2,02 GiB (F16), pensado para ejecutarse con llama.cpp en equipos con poca memoria.

La relevancia practica reside en que ofrece un modelo de 1B ajustado con DPO y soporte de tool calling en un formato listo para produccion ligera, con curvas de perplejidad medidas en texto retenido (no perteneciente al corpus de calibracion) y una recomendacion clara de nivel por presupuesto de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas segun la receta LoRA, que actua sobre las capas 18-23); base MiniCPM5-1B |
| Parametros totales | 1B (modelo base MiniCPM5-1B); el adaptador LoRA entrenado suma 2,80 M (aproximadamente 0,26 % del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, todas con imatrix y mezcla por tensor (`-imatrix-mix`) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 1B parametros derivado de openbmb/MiniCPM5-1B, y el checkpoint utilizado como base es un destilado de razonamiento en chino e ingles. Sobre esos pesos congelados en bf16 se aplico un adaptador LoRA con r=16, alpha=32 y escala 2.0 en fp32 sobre las proyecciones q/k/v/o/gate/up/down de las capas 18 a 23 (las seis ultimas de las 24 que tiene el modelo). El adaptador entrenable suma 2,80 M de parametros, aproximadamente el 0,26 % del total.

El entrenamiento DPO v3 mantiene la receta estabilizada de v2: objetivo DPO con beta=0.1, perdida sigmoidea, modelo de referencia congelado (log-probs precalculadas con el mismo tokenizador y plantilla) y un ancla de NLL por token de 0.05 sobre las respuestas elegidas. El optimizador es AdamW con learning rate 1e-4 (10 % de warm-up y decaimiento coseno hasta 1e-5), weight decay 0.01, grad-clip 1.0 y batch efectivo de 3 pares (acumulacion x3). La innovacion respecto a v2 esta en los datos: 204 pares de entrenamiento y 25 de validacion repartidos en siete categorias (50/5 zh_single, 40/5 en_single, 12/3 en_multi, 22/3 hh_helpful, 26/3 hh_harmless, 18/2 zh_multi sintetico y 36/4 tool_use sintetico). Los pares de tool use cubren 10 esquemas de funcion (meteorologia, vuelos, calendario, correo, traduccion, SQL, lectura de ficheros, despliegue, busqueda web y divisas), con llamadas correctas como elegidas y cinco tipos de error realistas como rechazadas. El filtrado comun exige ChatML con `enable_thinking=false`, prompt de hasta 150 tokens (260 en multi-turno, 340 en tool prompts con esquemas), elegida de hasta 120 tokens (110 en tool use) y rechazada de hasta 150 tokens. Las cuantizaciones se generaron desde el fichero F16 con una unica matriz de importancia y una mezcla por tensor que promueve embedding, proyecciones de atencion, `ffn_down` y `output`.

## Capacidades

- Generacion de texto en chino e ingles con comportamiento de chat (plantilla ChatML) y etiquetas think para razonamiento, desactivables con `enable_thinking=false` o con la plantilla `chat_template_nothink.jinja` incluida en el repositorio.
- Razonamiento destilado y respuesta a instrucciones de un turno y multi-turno (categorias zh_single, en_single, en_multi, zh_multi).
- Llamada a funciones y tool calling: seleccion de funcion, correccion de argumentos y uso de etiquetas `<param>` mediante el bloque `tools` de la plantilla de chat.
- Comportamiento de rechazo seguro y redireccion ante peticiones daninas (categoria hh_harmless).
- Capacidad de agentes y razonamiento multi-paso: no documentada de forma explicita en la informacion disponible; el soporte de tool calling habilita flujos de varios pasos, pero el autor no publica evaluaciones al respecto.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo cabe en menos de 1 GiB en Q4_K_M (712 MiB) y en 538 MiB en Q2_K, por lo que puede ejecutarse en moviles, Raspberry Pi o portatiles sin GPU dedicada con llama.cpp, gestionando dialogos multi-turno en chino o ingles.
- Agentes de tool calling ligeros: gracias al ajuste especifico en 36 pares de tool use con 10 esquemas de funcion, puede seleccionar funciones y generar argumentos en etiquetas `<param>` para integraciones de calendario, correo, busqueda web o SQL en entornos con recursos limitados.
- Clasificacion y enrutado de peticiones en pipelines de edge: con prompts cortos (hasta 150 tokens) y respuestas breves, es adecuado como primera capa de un sistema que decide si una consulta requiere rechazo seguro, aclaracion o derivacion a un modelo mayor.
- Generacion de respuestas seguras en aplicaciones de moderacion: la categoria hh_harmless entrena rechazos y redirecciones, por lo que puede actuar como filtro de seguridad en chats de usuario final.
- Prototipado rapido y evaluacion de recetas DPO: el repositorio incluye la escalera completa de cuantizaciones, la matriz de importancia y las sumas SHA256, lo que permite reproducir el proceso de cuantizacion o re-derivar desde F16.
- Despliegue en entornos con memoria muy restringida: para dispositivos con 1 GB de RAM o menos, el autor recomienda Q3_K_M (591 MiB) como ultimo nivel usable, evitando Q2_K salvo como recurso de emergencia.
- Traduccion y asistencia bilingue chino-ingles: el ajuste cubre pares de preferencia en ambos idiomas, por lo que puede usarse para reformulacion, resumen o respuesta en conversaciones mixtas zh/en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta perplejidad (PPL) sobre texto retenido (8 KB del final de Wikipedia en chino y 8 KB del final de WikiText-2, con `-c 512`, menor es mejor):

| Fichero | Base | Tamano | BPW | PPL zh | PPL en | Uso recomendado |
|---|---|---:|---:|---:|---:|---|
| F16 | F16 | 2,02 GiB | 15,916 | 33,88 | 31,71 | Referencia, re-cuantizar desde aqui |
| Q8_0-imatrix-mix | Q8_0 | 1,25 GiB | 9,855 | 33,97 | 31,74 | Indistinguible de F16 |
| Q6_K-imatrix-mix | Q6_K | 1004 MiB | 7,735 | 33,92 | 31,93 | Mejor punto calidad/tamano por encima de Q4 |
| Q5_K_M-imatrix-mix | Q5_K_M | 798 MiB | 6,146 | 34,52 | 32,36 | Alta calidad, huella pequena |
| Q4_K_M-imatrix-mix | Q4_K_M | 712 MiB | 5,487 | 35,34 | 32,63 | Opcion por defecto |
| IQ4_XS-imatrix-mix | IQ4_XS | 700 MiB | 5,391 | 35,65 | 33,57 | Alternativa i-quant a Q4 |
| Q3_K_M-imatrix-mix | Q3_K_M | 591 MiB | 4,553 | 40,62 | 35,24 | Ultimo nivel usable |
| Q2_K-imatrix-mix | Q2_K | 538 MiB | 4,143 | 75,90 | 56,21 | Solo emergencia, degradacion visible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 538 MiB (Q2_K) y 2,02 GiB (F16) solo para los pesos; hay que anadir la memoria del contexto KV y el overhead de llama.cpp. El autor indica que con 1 GB de RAM o menos conviene usar Q3_K_M (591 MiB) en lugar de Q2_K.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es apto para cualquier GPU consumer con al menos 2 GB de VRAM en cuantizaciones Q4 o superiores; en F16 seria necesario algo mas de 2 GiB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) y tambien en CPU, dado que el mayor fichero ocupa 2,02 GiB.
- Opciones de despliegue: llama.cpp es el runtime de referencia (formato GGUF, tags `llama.cpp`, `gguf`); el repositorio incluye `imatrix.gguf` y `chat_template_nothink.jinja` para reproducir la cuantizacion y forzar `enable_thinking=false`. No se documentan otros runtimes (vLLM, Ollama, TGI) en la informacion disponible, aunque al ser GGUF estandar son compatibles con herramientas que lo consuman.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-DPO-v3-GGUF-imatrix-mix (este) | 1B | No disponible | PPL zh 33,88 / en 31,71 en F16; 35,34 / 32,63 en Q4_K_M | Apache-2.0 | GGUF en Hugging Face (8,1 GB de repo con toda la escalera) |
| openbmb/MiniCPM5-1B | 1B | No disponible | No disponible en esta informacion | Apache-2.0 | Modelo base original |
| XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled | 1B | No disponible | No disponible en esta informacion | Apache-2.0 (heredada) | Checkpoint destilado base del DPO |
| DPO v2 (mencionado en la model card) | 1B | No disponible | No disponible; solo 162 pares en chino de un turno | Apache-2.0 | No se enlaza repositorio |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el ajuste DPO se nutre de Anthropic/hh-rlhf y llamafactory/DPO-En-Zh-20k, cuyos sesgos subyacentes se heredan.
- Riesgo de alucinacion: presente como en cualquier modelo de 1B; en tool use el autor entrena explicitamente contra parametros alucinados, pero no publica tasas de error en produccion.
- Limitaciones de contexto e idioma: solo chino e ingles; la longitud de contexto no esta publicada. El filtrado de entrenamiento limita los prompts a 150 tokens (260 en multi-turno, 340 en tool prompts), por lo que el comportamiento mas alla de esas longitudes no esta validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base encadenados (openbmb/MiniCPM5-1B y el destilado de XiaoDev), que el autor declara Apache-2.0.
- Caveats para produccion: Q2_K presenta una degradacion visible (PPL zh 75,90 frente a 33,88 en F16); el autor lo desaconseja salvo como emergencia. Las categorias en_multi, hh_harmless y tool_use son deliberadamente pequenas (12, 26 y 36 pares de entrenamiento) y deben leerse como cobertura, no como entrenamiento exhaustivo. La model card no reporta evaluaciones de seguridad ni de robustez fuera de los datos de preferencia.
- El repositorio pesa 8,1 GB porque contiene toda la escalera de cuantizaciones; el autor recomienda descargar un solo fichero, no la carpeta completa, y verificar con `SHA256SUMS.txt`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v3-GGUF-imatrix-mix
- Modelo base destilado: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de preferencias citado: https://huggingface.co/datasets/llamafactory/DPO-En-Zh-20k
- Dataset de preferencias citado: https://huggingface.co/datasets/Anthropic/hh-rlhf
