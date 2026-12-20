# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4 es una version cuantizada a 4 bits de los pesos del modelo Qwen/Qwen4-35B-A3B, publicada por EliovpAI. Se trata de una cuantizacion mixta disenada para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 (32 GB) mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios del autor. El repositorio ocupa 44,6 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

El modelo base es un MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del identificador). La cuantizacion aplica codigos de 4 bits con grupos de escala de 64 pesos a los expertos enrutados (4,125 bits por peso de experto) y punto flotante de 8 bits (e4m3) con una escala por fila a la atencion, al experto compartido y al resto de pesos densos. El objetivo es habilitar inferencia de un modelo de este tamano en hardware RDNA4 de consumo profesional con contexto de hasta 262.144 tokens por peticion.

La relevancia practica reside en que estas cuantizaciones no cargan en vLLM estandar: requieren la imagen de runtime Paiton, lo que convierte este repositorio en un artefacto ligado a un stack de despliegue concreto (ROCm, plugin Paiton, drafter especulativo propio) mas que en un checkpoint generico de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) |
| Parametros totales | 35B (segun nomenclatura del identificador; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | 262.144 tokens por peticion; KV cache total de 543.371 tokens (fp8 QSA pages), 677.888 con `--exact-prefill`, 562.176 con `--vision --exact-prefill`; hasta 1.046.528 con `--kv-host auto` (KV de 3 bits) |
| Tipos de cuantizacion | W4A8: expertos enrutados en 4 bits (grupos de escala de 64 pesos, 4,125 bpp); atencion, experto compartido y densos en FP8 e4m3 con una escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (44,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion de tipo QSA (mencionada en la model card al describir las paginas de KV cache). No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de expertos, datos de entrenamiento, numero de tokens procesados ni si se aplico RLHF o DPO: la model card publicada se centra exclusivamente en la cuantizacion y el despliegue, no en el entrenamiento del modelo base.

La innovacion tecnica destacable de este repositorio es la cuantizacion asimetrica por tipo de peso: los expertos enrutados (que dominan el volumen de parametros) se comprimen agresivamente a 4 bits, mientras que las capas densas y la atencion mantienen FP8 para preservar precision. La model card reporta una divergencia KL frente al modelo de 16 bits de 0,0349 (intervalo [0,0316, 0,0383]) en el camino exacto, y una coincidencia del 92,89 % en el token top-1 respecto al modelo de 16 bits. El despliegue incluye un drafter especulativo propio (Paiton-Q4-35B-Draft) activado por defecto, lo que explica parte del rendimiento en decodificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de 262.144 tokens por peticion.
- Modo de razonamiento opcional: el pensamiento esta desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}` (etiquetas think).
- Soporte multimodal de vision opcional mediante el flag `--vision` en el servidor (incluye ficheros de procesador de imagen en el repositorio; la KV cache se reduce a 562.176 tokens con `--exact-prefill`).
- Decodificacion especulativa integrada mediante el drafter Paiton-Q4-35B-Draft.
- Categorias evaluadas por el benchmark del autor: codigo (30 %), razonamiento (20 %), prosa (15 %), JSON (15 %), edicion de ficheros (10 %), resumen (10 %), ademas de chat y matematicas (evaluadas pero no ponderadas).
- Servidor compatible con la API de OpenAI en el puerto 8000 (nombre de modelo `qwen4`).
- Soporte de tool calling y agentes: no se detalla explicitamente en la model card, aunque el benchmark incluye tareas de JSON y edicion de ficheros tipicas de flujos agente.
- Idiomas: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una unica GPU de 32 GB: el caso principal del repositorio es servir el modelo en una AMD Radeon AI PRO R9700 con el stack Paiton, evitando la necesidad de multiples aceleradores o de descarga a host RAM.
- Atencion al cliente automatizada con contexto largo: con 262.144 tokens por peticion y una KV cache total de 543.371 tokens, el modelo puede mantener conversaciones extensas o ingerir documentacion de referencia sin truncar.
- Generacion de codigo y edicion de ficheros en pipelines de desarrollo: la cuantizacion preserva las capas de atencion en FP8 y el benchmark pondera codigo y edicion de ficheros al 40 %, lo que indica que el autor optimizo el checkpoint para estas tareas.
- Procesamiento de prompts masivos (analisis de repositorios, resumen de documentos largos): el prefill alcanza 14.172 tok/s a 23.560 tokens de profundidad y 13.851 tok/s a 47.027 tokens, lo que hace viable el analisis de entradas muy largas.
- Servicio de inferencia con concurrencia moderada: el rendimiento agregado escala de 292 tok/s con una peticion a 761 tok/s con ocho, adecuado para un servidor de desarrollo o un equipo pequeno.
- Asistentes con razonamiento activable: el modo thinking se puede activar por peticion, permitiendo usar el mismo despliegue para tareas rapidas (pensamiento desactivado) y tareas complejas (pensamiento activado).
- Flujos multimodales sobre documento: con `--vision` el modelo acepta imagenes, util para extraccion de informacion de capturas o diagramas, a costa de reducir la KV cache disponible.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son de rendimiento de inferencia con BetterBench 26.12.1.1 (temperatura 0,7, top-p 0,95, top-k 20, thinking off, drafter on, tarjeta a 300 W) sobre una R9700:

| Metrica | r2.4 4-bit | Engine A | Engine B |
|---|---|---|---|
| Decode ponderado, 1 peticion (tok/s) | 355 | 303 | 312 |
| Total, 2 / 4 / 8 peticiones (tok/s) | 403 / 536 / 761 | 275 / 275 / 272 | 393 / 535 / 536 |
| Lectura de prompt, 2K / 32K / 64K (tok/s) | 12.000 / 14.172 / 13.851 | 9.505 / 13.032 / 12.847 | 10.837 / 9.683 / 9.601 |
| Decode en prosa (tok/s) | 177 | 181 | 179 |
| Primer token, profundidad 512 (ms) | 65,3 | 91,2 | 60,1 |

Otros datos de la model card: prefill a 1.527 / 5.905 / 11.813 / 23.560 / 47.027 tokens de prompt rinde 12.000 / 14.087 / 14.068 / 14.172 / 13.851 tok/s. Con `--exact-prefill` un prompt de 5.905 tokens se lee a 10.850 tok/s. El autor reconoce que el time to first token esta por detras de Engine B (65,3 ms frente a 60,1 ms) y que el decode en prosa esta un 2,2 % por detras de Engine A.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 44,6 GB, por encima de los 32 GB de una R9700; la model card indica que el despliegue se hace con `--kv-host auto` o `--kv-host fp8`, lo que implica descarga de bloques de KV cache a RAM de host para encajar en la tarjeta. No se detalla el reparto exacto entre VRAM y RAM.
- GPU objetivo: AMD Radeon AI PRO R9700 (32 GB, RDNA4) con ROCm. No se documenta compatibilidad con GPUs NVIDIA ni con otras arquitecturas AMD.
- GPU de consumo: el checkpoint esta disenado para una R9700; no hay datos de ejecucion en GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: vLLM 0.29 con el plugin Paiton (imagen de runtime propia). No carga en vLLM estandar. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 355 tok/s de decode ponderado con una peticion, 761 tok/s agregados con ocho; primer token de 65,3 ms a profundidad 512; prefill de 12.000 a 14.172 tok/s segun profundidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 | 35B totales / 3B activos (no verificado) | 262.144 por peticion; hasta 1.046.528 con KV de 3 bits | 355 tok/s decode (1 req), 761 tok/s (8 req) en R9700 | Apache 2.0 | Hugging Face, requiere runtime Paiton |
| Qwen/Qwen4-35B-A3B (16 bits) | 35B totales / 3B activos | no disponible | KL de 0,0349 frente a esta cuantizacion | no disponible | Hugging Face |
| Engine A (no identificado) | no disponible | no disponible | 303 tok/s decode (1 req), 275 tok/s (2-8 req) | no disponible | no disponible |
| Engine B (no identificado) | no disponible | no disponible | 312 tok/s decode (1 req), 536 tok/s (8 req) | no disponible | no disponible |

La comparativa con Engine A y Engine B proviene de las mediciones del propio autor en la misma R9700; no se identifican los motores concretos en la informacion disponible. No hay datos de comparacion con otros modelos cuantizados de tamano similar (por ejemplo, variantes GGUF o AWQ de modelos MoE comparables).

## Limitaciones y advertencias

- Dependencia de runtime: los pesos no cargan en vLLM estandar; requieren la imagen Paiton y kernels HIP propios, lo que limita la portabilidad y ata el despliegue a una version concreta del plugin.
- Requisito de VRAM superior a la tarjeta: 44,6 GB de pesos para 32 GB de VRAM obliga a usar `--kv-host`, con descarga de KV cache a RAM de host y posible impacto en latencia.
- Cuantizacion con perdida: la divergencia KL de 0,0349 frente al modelo de 16 bits y el 92,89 % de coincidencia en el token top-1 implican que aproximadamente 7 de cada 100 tokens difieren del modelo original. La KV cache de 3 bits de `--kv-host auto` es adicionalmente lossy (KL de 0,0455 frente a 0,0347 del camino exacto).
- Time to first token mejorable: 65,3 ms frente a 60,1 ms de Engine B en profundidad 512, segun el propio autor.
- Concurrencia limitada en comparativa: Engine A sirve una peticion a la vez y Engine B hasta cuatro, por lo que las cifras agregadas no son directamente comparables en todos los puntos.
- Sesgos e idiomas: no disponible. La model card no documenta sesgos conocidos ni lista de idiomas soportados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el benchmark del autor mide velocidad y calidad de generacion en categorias concretas, no fidelidad factual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B no se detalla en la informacion proporcionada y conviene verificarla antes de produccion.
- Recuento de parametros no verificado: el identificador indica 35B totales y 3B activos, pero la ficha de Hugging Face advierte que el recuento no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (r2.4): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md
- Guia del modelo (r2.5, contexto de 1M): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261217-r2.5/models/Qwen4-35B-A3B/README.md
- Comparativa head-to-head en una R9700: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md#head-to-head-on-one-r9700
- Informe BetterBench, ejecucion 1: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-4bit-run1.html
- Informe BetterBench, ejecucion 2: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-4bit-run2.html
