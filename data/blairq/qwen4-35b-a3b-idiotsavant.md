# BlairQ/qwen4-35b-a3b-idiotsavant

## Resumen

qwen4-35b-a3b-idiotsavant es una edicion cuantizada y sin censura del modelo Qwen4-35B-A3B, publicada por el usuario BlairQ en Hugging Face. Parte de yanauto/Qwen4-35B-A3B-Heretic (una variante abliterated del modelo oficial de Qwen) y le fusiona el adaptador LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora, orientado a RL agentico, con peso 1.0 en las capas de atencion y atencion lineal. El resultado ocupa 32,6 GB en pesos int4 con una rotacion de Hadamard aplicada a la entrada de cada capa lineal cuantizada.

El modelo es un Mixture of Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del nombre. Se sirve en formato W4A8 (pesos int4, activaciones int8 por token, KV cache int8, cabeza de salida int8, hiperconexiones int8 y tabla de embeddings int4 por capa en RAM del host) y esta afinado para inferencia en 2x RTX 3090 (sm_86, Ampere) con un fork especifico de vLLM llamado vllm-idiotsavant. Su relevancia actual radica en que demuestra que un MoE de 35B puede servirse con 450.000 tokens de contexto y 6 peticiones concurrentes en hardware consumer de gama alta, usando aritmetica entera y decodificacion especulativa con un drafter DFlash2.

No es un checkpoint int4 convencional: requiere el fork de vLLM citado, ya que las capas cuantizadas esperan la rotacion de Hadamard declarada en config.json y la tabla de embeddings usa un formato int4 propio (ple_int4g32m.json). Sin ese stack, el modelo produce salida corrupta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer con atencion lineal; pesos int4 con rotacion de Hadamard en entradas |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 450.000 tokens por peticion; KV cache de 1.388.513 tokens en int8 sobre 2x RTX 3090 |
| Tipos de cuantizacion | W4A8 (int4 pesos, int8 activaciones), KV cache int8, cabeza de salida int8, embeddings int4 |
| Idiomas soportados | en, es, zh (segun metadatos; el creador anade ar en tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ/QuaRot con rotacion de Hadamard) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B de parametros totales y unos 3B activos por token, combinando capas de atencion estandar y atencion lineal. Sobre esa base se aplica primero una edicion abliterated (yanauto/Qwen4-35B-A3B-Heretic), que elimina los mecanismos de rechazo del modelo original mediante la tecnica de abliteration. Despues se fusiona el LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora, entrenado con RL orientado a tareas agenticas, en las capas de atencion y atencion lineal con peso 1.0. El resultado se cuantiza a int4 con rotacion de Hadamard en la entrada de cada capa lineal (block size y signos por familia declarados en config.json, campo residual_rotation) y se sirve en W4A8.

La innovacion tecnica principal es el stack de cuantizacion entera combinado con decodificacion especulativa: el drafter DFlash2 (carpeta dflash2/) se entrena contra este mismo checkpoint y alcanza 4,43 tokens por paso en peticiones de codigo agentico con muestreo de opencode y 5 tokens de draft. El modelo requiere el fork vllm-idiotsavant, que implementa las rotaciones, los kernels enteros, la tabla de embeddings int4 y la especulacion DFlash2. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con esfuerzo de razonamiento configurable (reasoning_effort, p. ej. xhigh).
- Capacidades multimodales de entrada: pipeline image-text-to-text (imagen y texto como entrada).
- Generacion de codigo y tareas de codigo agentico, con soporte declarado para integracion en flujos tipo opencode.
- Razonamiento multi-paso y uso en agentes: el autor reporta 10/10 sesiones anti-bucle sin bucles ni llamadas rotas en opencode.
- Capacidades multilingues limitadas a en, es y zh (segun metadatos; el creador anade ar en tags).
- Modo sin censura (abliterated) que reduce los rechazos del modelo base.
- Decodificacion especulativa con drafter DFlash2 entrenado especificamente para este checkpoint.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Codigo agentico en produccion: el modelo esta afinado con RL agentico y un LoRA especifico, y se ha validado en sesiones de opencode con 10/10 sesiones anti-bucle; puede integrarse en pipelines de agentes que ejecutan tareas de codigo de varios pasos con llamadas a herramientas.
- Atencion al cliente y asistentes conversacionales de contexto largo: con 450.000 tokens de contexto por peticion y KV cache int8 de 1,38M tokens, puede mantener conversaciones multi-turno muy extensas con historial completo sin truncar.
- Analisis de documentos extensos o repositorios completos: la ventana de 450k tokens permite ingerir codebases o informes largos en una sola peticion, util para revision de codigo o extraccion de informacion.
- Despliegue en hardware consumer: al caber en 2x RTX 3090 con 8 GiB de KV cache por tarjeta, es adecuado para laboratorios o desarrolladores individuales que quieran servir un MoE de 35B sin GPUs de datacenter.
- Evaluacion de razonamiento cientifico: el modelo obtiene 89,4 en GPQA Diamond, por encima del BF16 oficial (86,9), lo que lo hace util para tareas de QA cientifico de alta dificultad.
- Generacion de codigo asistida con thinking mode: con LiveCodeBench v6 de 63,4 en modo xhigh, puede usarse en asistentes de programacion que requieran razonamiento previo a la respuesta.
- Investigacion sobre cuantizacion entera y decodificacion especulativa: el stack W4A8 con rotacion de Hadamard y DFlash2 sirve como referencia reproducible para estudiar tecnicas de compresion y aceleracion en MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el modelo tal como se sirve (W4A8, KV int8, DFlash2, 2x RTX 3090, contexto de 450.000 tokens, 6 peticiones concurrentes), con reasoning_effort xhigh y modo thinking. Una ejecucion por celda.

| Benchmark | n | Este modelo | Checkpoint anterior | Qwen4-35B-A3B BF16 (card oficial) | Qwen3.8-27B idiotSavant |
|---|---|---|---|---|---|
| IFBench | 300 | 45,0 | 46,3 | no publicado | 83,0 |
| GPQA Diamond | 198 | 89,4 | 88,9 | 86,9 | 91,9 |
| LiveCodeBench v6 (2025-02-01..2025-05-01) | 131 | 63,4 | 63,4 | no publicado | 90,8 |

LiveCodeBench v6 por dificultad (easy 31 / medium 39 / hard 61): 90,3 / 76,9 / 41,0 en este modelo, frente a 87,1 / 74,4 / 44,3 en el checkpoint anterior.

Tokens de salida por respuesta (incluyendo thinking) y tiempo de pared:

| Benchmark | Este modelo: mediana / p90 / media | Anterior: mediana / p90 / media | Minutos (este / anterior) |
|---|---|---|---|
| IFBench | 4.172 / 21.701 / 9.900 | 5.055 / 32.557 / 14.526 | 66,4 / 105,6 |
| GPQA Diamond | 1.576 / 27.878 / 12.650 | 1.962 / 36.422 / 19.426 | 55,3 / 89,3 |
| LiveCodeBench v6 | 5.783 / 115.567 / 45.352 | 5.700 / 146.744 / 47.739 | 137,3 / 138,0 |

El autor senala que las diferencias de uno o dos puntos estan dentro del ruido entre ejecuciones, y que el modelo queda muy por debajo del hermano de 27B en IFBench y LiveCodeBench.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 32,6 GB en pesos int4; el autor lo sirve en 2x RTX 3090 (24 GB cada una) con 8,0 GiB de KV cache por tarjeta, lo que deja espacio para 1.388.513 tokens de KV cache en int8.
- GPU recomendadas: 2x RTX 3090 (sm_86, Ampere) con tensor parallelism TP=2, configuracion para la que esta afinado y medida. No se publican datos para A100, H100 u otras GPUs.
- Cabe en GPU consumer: si, en 2x RTX 3090. No se indica si cabe en una sola GPU consumer.
- Opciones de despliegue: exclusivamente vllm-idiotsavant (fork de vLLM), con imagen Docker publica ghcr.io/blairq/vllm-idiotsavant y archivo compose docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml. Stock vLLM y transformers no ejecutan el modelo correctamente.
- Latencia y throughput: generacion de 253 tok/s con 1 peticion y 651 tok/s totales con 6 peticiones concurrentes; prefill de 8.191 tok/s a 28k y 7.781 tok/s a 57k, sobre 2x RTX 3090 (TP=2). El drafter DFlash2 alcanza 4,43 tokens por paso en codigo agentico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA / LCB v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-idiotsavant (este) | 35B totales, ~3B activos | 450.000 tokens | 89,4 / 63,4 | Apache 2.0 | Hugging Face, requiere vllm-idiotsavant |
| Qwen4-35B-A3B (BF16 oficial) | 35B totales, ~3B activos | no disponible | 86,9 / no publicado | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B idiotSavant (hermano) | 27B denso | no disponible | 91,9 / 90,8 | no disponible en la informacion | Hugging Face, misma imagen Docker |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales, ~3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |

El modelo iguala o supera al BF16 oficial en GPQA Diamond (89,4 frente a 86,9) y queda por debajo del hermano de 27B en IFBench y LiveCodeBench.

## Limitaciones y advertencias

- No es un checkpoint int4 convencional: requiere vllm-idiotsavant y la rotacion de Hadamard declarada en config.json; sin el fork, la salida es corrupta.
- La cuantizacion W4A8 y la fusion del LoRA pueden degradar capacidades respecto al modelo base; el autor reporta que el LoRA empata en puntuacion y reduce el numero de tokens de thinking, pero las diferencias de 1-2 puntos estan dentro del ruido entre ejecuciones.
- Al ser un modelo abliterated y uncensored, puede generar contenido que el modelo oficial rechazaria; no es adecuado para aplicaciones que exijan filtros de seguridad estrictos sin una capa adicional.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son de una sola ejecucion por celda.
- Idiomas soportados limitados a en, es y zh segun metadatos (el creador anade ar en tags); no hay evaluacion multilingue publicada.
- El rendimiento se ha medido en 2x RTX 3090 con TP=2; no hay datos para otras configuraciones de hardware.
- El modelo base Qwen4-35B-A3B no tiene ficha de benchmarks completa en la informacion proporcionada (IFBench y LiveCodeBench no publicados en la card oficial), lo que limita la comparacion.
- Licencia Apache 2.0 declarada, pero el modelo deriva de un checkpoint abliterated de terceros (yanauto) y de un LoRA de terceros (rdsm); conviene revisar las condiciones de las fuentes originales antes de uso comercial.
- El recuento de parametros no esta verificado por Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion abliterated de partida: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- LoRA fusionado: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Fork de vLLM: https://github.com/blairq/vllm-idiotsavant
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Compose de referencia: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Hermano de 27B: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Papers citados en tags: arxiv:2404.00456, arxiv:2405.16406, arxiv:2501.13484
