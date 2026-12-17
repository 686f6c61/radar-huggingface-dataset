# AXERA-TECH/Qwen3-VL-30B-A3B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3-VL-30B-A3B-AX8860-llama.cpp es un paquete de despliegue en formato GGUF que permite ejecutar el modelo multimodal Qwen3-VL-30B-A3B-Instruct sobre la NPU de cuatro nucleos del SoC Axera AX8860 mediante una bifurcacion de llama.cpp. No se trata de un modelo entrenado desde cero, sino de una cuantizacion y adaptacion de inferencia del modelo base de Alibaba Qwen, con pesos del lenguaje en NVFP4 (17,4 GB) y el codificador visual en BF16 (1,1 GB), acompanados de kernels axmodel precompilados y binarios estaticos de llama.cpp.

El modelo base es un transformer multimodal de tipo mixture-of-experts con 30.532.141.249 parametros totales segun los metadatos del Hub y aproximadamente 3B activos por token, con soporte de entrada de texto e imagen y una ventana de contexto declarada de 262.144 tokens. El paquete resuelve un problema concreto de despliegue en el borde: llevar un modelo de vision-lenguaje de 30B a un acelerador NPU de bajo consumo con latencias medidas (68,4 tokens/s en decode con prompt corto, 52,9 tokens/s con 4k de contexto, prefill de 953 tokens en 0,46 s) y un consumo de memoria CMM que escala con la ventana de contexto (19,2 GB a 16k, 44,1 GB a 262k).

Es relevante ahora porque documenta, con cifras reproducibles y scripts incluidos, una ruta practica para inferencia multimodal de gran contexto fuera de GPU, algo poco habitual en el ecosistema open source. El paquete incluye servidor compatible con la API de OpenAI, plantilla de chat, banco de pruebas y verificacion de perplejidad y de recuperacion en contexto largo (needle a 32k, 120k y 240k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM tipo mixture-of-experts + codificador visual ViT), ejecutado con llama.cpp sobre NPU AX8860 |
| Parametros totales | 30.532.141.249 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | 262.144 tokens (maximo declarado) |
| Tipos de cuantizacion | NVFP4 para el modelo de lenguaje; BF16 para el codificador visual |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen3-VL es multilingue; la model card incluye ejemplos en chino e ingles) |
| Licencia | No disponible en los metadatos del Hub ni en la model card |
| Formato de pesos | GGUF (`Qwen3-VL-30B-A3B-NVFP4.gguf`, `mmproj-Qwen3-VL-30B-A3B-BF16.gguf`) mas kernels `axmodel` propietarios |
| Modelo base | Qwen/Qwen3-VL-30B-A3B-Instruct |
| Libreria | llama.cpp (bifurcacion ZHEQIUSHUI/llama.cpp) |
| Tamano del repositorio | 19,0 GB |
| Plataforma objetivo | Axera AX8860, NPU de 4 nucleos, SDK V0.9.0 |
| Entrada multimodal | Texto e imagen (hasta 768 tokens de imagen por imagen) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-30B-A3B-Instruct, un modelo de vision-lenguaje con backbone de lenguaje de tipo mixture-of-experts (30,5B parametros totales, ~3B activos segun la nomenclatura A3B) y un codificador visual ViT que proyecta parches de imagen al espacio de tokens del LLM. La model card de este repositorio no documenta detalles de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO); esa informacion corresponde a la model card del modelo base de Qwen y aqui figura como no disponible.

La aportacion tecnica de este paquete es de inferencia, no de entrenamiento. AXERA-TECH compila el grafo de llama.cpp a cinco kernels `axmodel` de cuatro nucleos: dos variantes de prefill (4096 y 1024 filas), una de decode y dos de ViT (3072 y 1536 parches), con la cabeza de salida fusionada en prefill y decode. La variante de prefill de 1024 filas se selecciona automaticamente para prompts de hasta 1024 tokens y reduce el prefill de un prompt de 5 tokens de 1,03 s a 0,36 s. Las imagenes de hasta 1536 parches (por ejemplo 640x480) usan automaticamente el ViT pequeno. La variable `GGML_AXERA_SYNC=1` fuerza una sola llamada sincrona a la NPU por token.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat (`chat_template.jinja`) y modo de chat en terminal.
- Comprension de imagenes: descripcion, respuesta a preguntas sobre la imagen y entrada conjunta de texto e imagen (verificado con una descripcion correcta de un autobus electrico de la EMT de Madrid).
- Contexto largo de hasta 262.144 tokens, con recuperacion de informacion verificada en pruebas needle a 32k, 120k y 240k.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`), con soporte de texto e imagen.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3-VL-30B-A3B-Instruct; no se documentan en esta model card.
- Soporte de tool calling y de agentes: no documentado en esta model card (depende del modelo base).
- Capacidades multilingues: no documentadas explicitamente; los ejemplos de la model card estan en chino e ingles.
- Modo de pensamiento (etiquetas think): no documentado en esta model card.

## Casos de uso

- Asistente multimodal en el borde: el paquete permite desplegar un modelo de vision-lenguaje de 30B en una placa AX8860 sin GPU, con 68,4 tokens/s de decode y 0,24 s de codificacion de una imagen de 640x480, adecuado para kioscos, robotica o inspeccion industrial donde no hay servidor central.
- Analisis de documentos e imagenes con contexto largo: con 262.144 tokens de ventana y recuperacion needle verificada hasta 240k, el modelo puede resumir o responder preguntas sobre expedientes extensos, manuales tecnicos o transcripciones combinadas con capturas.
- Atencion al cliente con imagenes adjuntas: el servidor compatible con OpenAI acepta mensajes con contenido de texto e imagen, de modo que un frontend existente puede enviar capturas de producto o errores y recibir respuestas en una conversacion multi-turno.
- Integracion en pipelines de automatizacion con API OpenAI: `sh run.sh -s 8080` expone `/v1/chat/completions`, lo que permite sustituir un endpoint en la nube por inferencia local en la placa con `temperature: 0` para tareas deterministas.
- Descripcion y etiquetado de imagenes a escala en dispositivos: el ViT procesa hasta 768 tokens de imagen por imagen y las imagenes pequenas usan el kernel ViT de 1536 parches, util para clasificar o describir lotes de imagenes en campo.
- Evaluacion de calidad de modelos cuantizados: el paquete incluye `llama-perplexity` y `ppl_zh.txt`; la perplejidad medida en placa (5,182 con `-c 512 -b 512`) frente a CPU (5,185) sirve para validar que la cuantizacion NVFP4 y los kernels NPU no degradan la distribucion del modelo.
- Prototipado de agentes con razonamiento sobre imagenes: la combinacion de contexto largo y entrada visual permite encadenar varias consultas sobre una misma imagen o documento sin perder el historial, aunque el soporte de tool calling no esta documentado en esta model card.

## Benchmarks y rendimiento

Rendimiento medido por el autor con `sh bench.sh` en una AX8860 con SDK V0.9.0 y decodificacion voraz:

| Metrica | Valor |
|---|---|
| Decode, prompt corto | 68,4 tokens/s |
| Decode, contexto de 4k | 52,9 tokens/s |
| Prefill de 953 tokens | 2055 tokens/s (0,46 s) |
| Prefill de 3907 tokens | 3238 tokens/s (1,21 s) |
| Prefill de 5 tokens | 0,36 s |
| Codificacion de imagen ViT, `bus.jpg` original | 0,54 s |
| Codificacion de imagen ViT, 640x480 | 0,24 s |
| Carga del modelo | 21 s |
| Perplejidad (`ppl_zh.txt`, `-c 512 -b 512`) | 5,182 en placa / 5,185 en CPU |

Memoria de la NPU (CMM) segun la ventana de contexto:

| `-c` | 16384 | 131072 | 262144 |
|---|---:|---:|---:|
| CMM | 19,2 GB | 30,8 GB | 44,1 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: placa Axera AX8860 con NPU de cuatro nucleos y runtime del SDK V0.9.0 en `/opt/lib`. Los binarios de `bin/` son estaticos y estan ligados a los kernels `axmodel` incluidos.
- Memoria NPU (CMM): 19,2 GB con `-c 16384`, 30,8 GB con `-c 131072` y 44,1 GB con `-c 262144`. El paquete ocupa 19,0 GB en disco.
- No cabe en GPU de consumo: no hay rutas de despliegue en CUDA, ROCm o Metal documentadas en este repositorio. La unica comparacion con CPU es la perplejidad (5,185 con el mismo GGUF en CPU), sin cifras de velocidad.
- El paquete incluye `llama-server`, `llama-completion`, `llama-mtmd-cli`, `llama-perplexity` y `llama-bench`, todos compilados estaticamente.
- El servidor ocupa los cuatro nucleos de la NPU y se ejecuta con `-np 1`.
- Latencia y throughput: ver la tabla de benchmarks (68,4 tokens/s de decode en prompt corto, 2055-3238 tokens/s de prefill).
- Advertencia de memoria: `run.sh` fija `-ctxcp 0` porque un checkpoint de contexto de llama.cpp copia todo el KV (unos 24 GiB con 262.144 tokens), lo que no cabe en la memoria de la placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3-VL-30B-A3B-AX8860-llama.cpp | 30,5B totales, ~3B activos (A3B) | 262.144 | NPU AX8860 via llama.cpp | No disponible | Hugging Face, 736 descargas |
| Qwen/Qwen3-VL-30B-A3B-Instruct | 30,5B totales, ~3B activos | No disponible en esta ficha | GPU/CPU con frameworks estandar | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de vision-lenguaje de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La diferencia clave frente al modelo base es el formato de despliegue: este repositorio entrega pesos NVFP4/BF16 en GGUF y kernels precompilados para NPU AX8860, mientras que el modelo base se distribuye para ejecucion en GPU o CPU con el stack habitual de Qwen.

## Limitaciones y advertencias

- Licencia no disponible: ni los metadatos del Hub ni la model card indican la licencia del paquete ni la del modelo base, por lo que no se puede confirmar el uso comercial sin consultar el repositorio de Qwen.
- Dependencia de hardware propietario: requiere una placa AX8860 y el runtime del SDK V0.9.0; los GGUF incluidos solo cargan con los binarios de este paquete, no con llama.cpp generico.
- Determinismo: en ejecuciones repetidas con decodificacion voraz, las salidas pueden divergir tras generar muchos tokens porque el orden de acumulacion en la NPU no es fijo.
- Memoria: con ventanas de contexto grandes el consumo de CMM llega a 44,1 GB y los checkpoints de contexto de llama.cpp no caben; el servidor esta limitado a `-np 1`.
- Limite de imagen: maximo 768 tokens de imagen por imagen (`IMAGE_MAX_TOKENS`); las imagenes de mas de 1536 parches no usan el ViT pequeno.
- `llama-perplexity` solo admite una secuencia (`-c 512 -b 512`).
- Riesgo de alucinacion y sesgos: no documentados en esta model card; son los heredados del modelo base Qwen3-VL-30B-A3B-Instruct.
- Idiomas: no se documenta la lista de idiomas soportados; los ejemplos de la model card estan en chino e ingles.
- Tool calling, modo de pensamiento y capacidades de agente no estan documentados en este repositorio, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-VL-30B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Codigo de llama.cpp utilizado: https://github.com/ZHEQIUSHUI/llama.cpp
