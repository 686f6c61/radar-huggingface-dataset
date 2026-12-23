# loom-draft/ggml-org-Qwen3.8-27B-loom

## Resumen

`loom-draft/ggml-org-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Qwen3.8-27B-GGUF`, en su variante `Qwen3.8-27B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientado al runtime Loom de ROCm (`ROCm/hrx-system`) sobre GPUs AMD Strix Halo.

El modelo subyacente es Qwen3.8-27B, un modelo multimodal de la familia Qwen3.8 con 27.000 millones de parametros y capacidad de entrada de imagen y texto (pipeline `image-text-to-text`). El paquete Loom no modifica los pesos: reempaqueta el GGUF Q4_K_M para que pueda servirse con `loom-serve` o con Lemonade, exponiendo una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es acotada y experimental: se trata de un borrador de runtime (compilado contra una revision concreta de `hrx-system`) que no puede servirse con `hrx-loom 0.3.0` publicado ni con Lemonade sin recompilar `loom-serve`. Los datos de rendimiento publicados corresponden a un unico dispositivo AMD Strix Halo a 85 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles de capas y atencion no disponibles |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | `ggml-org/Qwen3.8-27B-GGUF` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 61 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (numero de capas, tipo de atencion, cabezas, dimensiones ocultas) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. El checkpoint es un GGUF Q4_K_M de un modelo de 27B de la familia Qwen3.8, con soporte multimodal de imagen y texto segun el pipeline declarado (`image-text-to-text`).

La innovacion tecnica del paquete no esta en los pesos, sino en el runtime: `loom-port` genera programas `.loom` a partir del GGUF sin pasar por un LLM, y `loom-serve` los ejecuta sobre ROCm con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se usa decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen: el modelo base la soporta, pero Loom no la implementa (`image input: not supported by Loom`).
- Tool calling / function calling: estado no determinado en la tarjeta (`?`).
- Razonamiento / modo thinking y esfuerzo de razonamiento: estado no determinado (`?`).
- Muestreo: estado no determinado (`?`).
- Ventana de contexto de 40.960 tokens por peticion en el preset Loom.
- Concurrencia limitada a 1 peticion simultanea.
- Decodificacion especulativa: no aplicable.
- Audio: no aplicable.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar un modelo de 27B cuantizado en Q4_K_M con `loom-serve` o Lemonade y exponer un endpoint OpenAI en `127.0.0.1:8080` para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos: el preset admite 40.960 tokens de contexto, lo que permite resumir o analizar documentos de decenas de miles de tokens en una sola peticion, con prefill medido de 296,4 tok/s a 32k y 481,5 tok/s a 1k.
- Prototipado de pipelines de inferencia en ROCm: util como banco de pruebas para comparar el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones (el paquete incluye metodologia y resultados de esa comparativa).
- Evaluacion de runtimes alternativos en hardware AMD: permite a investigadores medir latencia, throughput de prefill y decode de un 27B Q4_K_M en Strix Halo a 85 W sin modificar los pesos.
- Generacion de texto offline en un unico equipo: con 1 peticion concurrente y 4.096 tokens de salida maxima, es adecuado para tareas de redaccion, resumen o Q&A por lotes secuenciales, no para servicios de alta concurrencia.
- Integracion en flujos de desarrollo con Lemonade: `lemonade pull loom-draft/ggml-org-Qwen3.8-27B-loom` permite incorporar el modelo a un entorno gestionado por Lemonade, siempre que la version del runtime incluya la revision necesaria.

## Benchmarks y rendimiento

Datos publicados en la tarjeta del modelo para AMD Strix Halo (DevLab Dispatch, limite de potencia 85 W), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` usando el mismo GGUF y las mismas peticiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 11,5 | +0 % |
| Decode, contexto 2k | 11,4 | +1 % |
| Decode, contexto 32k | 9,7 | -4 % |
| Prefill, documento 1k | 481,5 | +37 % |
| Prefill, documento 2k | 502,5 | +39 % |
| Prefill, documento 8k | 492,5 | +35 % |
| Prefill, documento 16k | 417,9 | +19 % |
| Prefill, documento 32k | 296,4 | -9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: medianas de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen de +-3 % considerado empate; medicion del 19-12-2026 en un runner `X2-LA03-S02-D01` con `hrx-loom` de `loom-port 85a695125d`; roofline no calculado. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 27B en Q4_K_M ocupa del orden de 16-17 GB de pesos, a lo que hay que sumar el pool de memoria del runtime y la cache KV para 40.960 tokens.
- GPU objetivo del paquete: AMD Strix Halo (APU con memoria unificada), medido a 85 W en runners DevLab Dispatch.
- No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en este paquete; el runtime es ROCm.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que la version publicada 0.3.0 no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull`).
- Latencia y throughput: 11,5 tok/s de decode en prompt corto, 9,7 tok/s a 32k de contexto, 481,5-502,5 tok/s de prefill en documentos de 1k-2k y 296,4 tok/s a 32k.
- Concurrencia: 1 peticion concurrente; no hay datos de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3.8-27B-loom` | 27B | 40.960 tokens (preset Loom) | 11,5 tok/s decode, 481,5 tok/s prefill 1k en Strix Halo | MIT | Paquete Loom en HF; requiere runtime borrador |
| `ggml-org/Qwen3.8-27B-GGUF` (base) | 27B | no disponible | Referencia de la comparativa (llama.cpp ROCm) | MIT (segun este paquete) | GGUF estandar en HF |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | Base de comparacion: hasta -39 % en prefill 1k-8k frente a Loom | MIT | Runtime generico para GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port 85a695125d` contra `ROCm/hrx-system cffb8e5e85`; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay verificacion publicada frente a la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo base si la tiene.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo: estado no determinado; no deben asumirse en produccion.
- Concurrencia de 1 peticion y salida maxima de 4.096 tokens: limita el uso como servicio multiusuario.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Rendimiento medido en un unico tipo de dispositivo (Strix Halo a 85 W) y con runners que varian entre sesiones; no hay datos para otras GPUs.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base `ggml-org/Qwen3.8-27B-GGUF` antes de uso comercial.
- Tamano de repo reportado como 0,0 GB, incoherente con un checkpoint de 27B en Q4_K_M; puede indicar que los pesos se descargan por separado o que los metadatos estan incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.8-27B-loom
- Modelo base: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50516777360
