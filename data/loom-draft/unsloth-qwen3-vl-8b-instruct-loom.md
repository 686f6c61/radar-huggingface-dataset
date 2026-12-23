# loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `Qwen3-VL-8B-Instruct-UD-Q4_K_XL.gguf` de Unsloth, derivado del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato (ficheros `.loom` y una tarjeta `model.json`) generada con la herramienta `loom-port` a partir del GGUF sin modificar, orientada a GPUs AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

El interés del paquete es de infraestructura más que de modelado: permite servir un modelo visión-lenguaje de 8 000 millones de parámetros en cuantización Q4_K_XL sobre hardware AMD de gama consumer mediante `loom-serve` y Lemonade, con mediciones publicadas frente a llama.cpp ROCm. La ficha siguiente describe el modelo subyacente (Qwen3-VL-8B-Instruct) y las particularidades del empaquetado Loom, indicando explícitamente qué datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL-8B-Instruct, familia Qwen3-VL multimodal) |
| Parametros totales | 8B (segun el nombre del checkpoint Qwen3-VL-8B-Instruct) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens nativos; en el preset de 16 GB para gfx1201 el paquete sirve hasta 59 392 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth); no se listan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` para el runtime Loom |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo de la familia Qwen3-VL con pipeline `image-text-to-text`, es decir, acepta imagen y texto como entrada y genera texto. La informacion disponible no detalla la arquitectura interna (número de capas, atención, configuración de visión), los datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La innovación relevante de este repositorio no está en el entrenamiento sino en el empaquetado: `loom-port` (commit `85a695125d`) genera programas Loom a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`cffb8e5e85`). El paquete es un "draft runtime": la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde ese mismo commit de loom-port. El preset de Strix Halo usa `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed`; el preset de 16 GB añade un presupuesto de memoria de 15 000 000 000 bytes y slabs de estado y pesos de 4 MiB y 64 MiB respectivamente.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen + texto), segun el pipeline `image-text-to-text` declarado.
- Conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: contexto nativo de 262 144 tokens, con hasta 59 392 tokens por peticion en el preset de 16 GB.
- Servido concurrente: el benchmark incluye una fila de 4 streams en paralelo (agregado de decode), aunque los valores no se registraron en la tabla publicada.
- Capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking o soporte de audio: no disponibles en la informacion proporcionada para este paquete.

## Casos de uso

- Descripcion y analisis de imagenes en local: el pipeline `image-text-to-text` permite enviar una imagen y un prompt de texto a un endpoint compatible con OpenAI y obtener una descripcion o respuesta; es adecuado porque todo el procesamiento ocurre en la GPU AMD del usuario, sin depender de servicios en la nube.
- Asistente conversacional de contexto largo en estacion de trabajo: con 262 144 tokens nativos (59 392 en el preset de 16 GB) se pueden mantener conversaciones o resumir documentos extensos en una sola peticion, algo util en equipos con Ryzen AI Max+ 395.
- Procesamiento por lotes de documentos e imagenes en un servidor pequeño: `loom-serve` expone una API HTTP local que se puede integrar en scripts de extraccion de informacion de capturas, diagramas o PDFs renderizados.
- Evaluacion y prototipado de modelos VLM sobre hardware AMD: el paquete permite comparar el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismos prompts, lo que sirve para decidir el motor de inferencia antes de pasar a produccion.
- Integracion en flujos de trabajo con Lemonade: el comando `lemonade pull loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom` facilita la instalacion del paquete en entornos que ya usan el gestor de Lemonade, una vez que la version de hrx-loom incluya el commit requerido.
- Inferencia en GPU consumer de 16 GB: el preset `chat-16gb` con `--memory_bytes=15000000000` esta pensado para RX 9070 XT y RX 9070, de modo que un modelo de 8B en Q4_K_XL cabe en tarjetas de gama media sin necesidad de GPUs de centro de datos.
- Benchmarking de motores de inferencia: las mediciones publicadas (decode y prefill a distintos tamaños de contexto) permiten reproducir la comparativa Loom frente a llama.cpp ROCm en runners Strix Halo a 85 W.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles corresponden al motor Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` en Strix Halo (gfx1151), con el mismo GGUF, mismo runner y mismos prompts. Valores en tokens por segundo (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 42,7 | +2 % |
| Decode, contexto 2k | 40,0 | +2 % |
| Decode, contexto 32k | 21,1 | -5 % |
| Prefill, documento 1k | 1056,7 | -10 % |
| Prefill, documento 2k | 870,8 | -27 % |
| Prefill, documento 8k | 389,7 | -63 % |
| Prefill, documento 16k | 217,1 | -77 % |
| Prefill, documento 32k | 108,0 | -85 % |
| 4 streams, decode agregado | no registrado | no registrado |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La comparativa se midio el 2026-12-20 en runners AMD DevLab Dispatch Strix Halo a 85 W; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1` y sin barrido de ajuste en ninguno de los dos motores.

## Requisitos de hardware

- VRAM estimada: el preset para gfx1201 fija `--memory_bytes=15000000000` (15 GB) para servir el modelo con hasta 59 392 tokens por peticion; el preset de Strix Halo usa memoria unificada del Ryzen AI Max+ 395.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- No hay soporte declarado para GPUs NVIDIA ni para GPUs AMD con menos de 16 GB en este paquete.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port commit `85a695125d`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`), con la salvedad de que hrx-loom 0.3.0 publicado todavia no sirve estos programas.
- Latencia y throughput: segun la tabla anterior, 42,7 tok/s de decode en prompt corto y 108 tok/s de prefill a 32k tokens en Strix Halo; el prefill cae de forma marcada al crecer el contexto (hasta -85 % frente a llama.cpp a 32k).
- No se dispone de datos de latencia ni throughput para gfx1201 16 GB en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (UD-Q4_K_XL) via Loom (este paquete) | 8B | 262 144 nativos; 59 392 en preset 16 GB | `.loom` + `model.json`, `loom-serve` | MIT | Solo AMD Strix Halo y gfx1201 16 GB; runtime draft |
| Qwen3-VL-8B-Instruct (UD-Q4_K_XL) via llama.cpp ROCm | 8B | Configurable con `-c` (65536 en el benchmark) | GGUF, llama.cpp ROCm b1413 | MIT | Referencia de la comparativa; mejor prefill a contextos largos |
| unsloth/Qwen3-VL-8B-Instruct-GGUF | 8B | 262 144 (modelo base) | GGUF | MIT | Checkpoint de origen, sin empaquetado Loom |

No se dispone de datos de benchmarks del modelo base frente a otras familias VLM de 8B en la informacion proporcionada, por lo que no se incluyen comparaciones de calidad.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` y no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade sin compilar `loom-serve` desde ese commit; en produccion esto implica fijar una revision concreta del motor.
- Compatibilidad de hardware muy restringida: solo se documentan Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte declarado para otras GPUs.
- Contexto efectivo reducido en el preset de 16 GB: aunque el modelo nativo admite 262 144 tokens, el paquete sirve como maximo 59 392 tokens por peticion con `--memory_bytes=15000000000`.
- Rendimiento de prefill inferior a llama.cpp en contextos largos (hasta -85 % a 32k tokens), lo que penaliza cargas con documentos extensos.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que no se puede acelerar el decode con drafting.
- La licencia MIT del paquete aplica al empaquetado; deben verificarse las condiciones del modelo base Qwen3-VL-8B-Instruct antes de uso comercial.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas del modelo base: no disponibles en la informacion proporcionada; deben consultarse en la model card de Qwen3-VL-8B-Instruct.
- El repo tiene 0,0 GB de tamano declarado y 209 descargas, lo que sugiere un paquete pequeno de metadatos y programas, no los pesos completos; hay que verificar el contenido real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50674323181
