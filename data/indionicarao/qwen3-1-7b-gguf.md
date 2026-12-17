# iNdioNicarao/Qwen3-1.7B-GGUF

## Resumen

`iNdioNicarao/Qwen3-1.7B-GGUF` es una cuantizacion GGUF en formato `Q4_K_M` del modelo `Qwen/Qwen3-1.7B` de Alibaba Qwen, publicada por el usuario iNdioNicarao. El modelo base es un transformer decoder-only de 1.7B parametros (2.031.739.904 pesos segun metadatos del Hub) con modo de razonamiento hibrido (thinking / non-thinking) y soporte para 10 idiomas. La cuantizacion se ha convertido directamente desde los safetensors BF16 oficiales mediante `llama.cpp`, sin doble cuantizacion.

El objetivo declarado del repositorio es cubrir un hueco de la publicacion oficial: el repositorio oficial `Qwen/Qwen3-1.7B-GGUF` solo distribuye un fichero `Q8_0` de 1,75 GB, por lo que este `Q4_K_M` de 1223,0 MB (1,19 GiB) reduce el peso en disco un 30 % y acelera la inferencia en CPU. Segun las mediciones del autor, alcanza 144,8-148,6 tok/s en prefill y 20,2-24,1 tok/s en decode sobre 6 nucleos fisicos en Windows 11 x64, frente a 73,6-76,1 y 13,7-16,1 tok/s del `Q8_0` oficial.

Su relevancia practica esta en escenarios locales con recursos limitados: portatiles de 8-16 GB, CPU x64 y ARM64 (Snapdragon), y aplicaciones donde el modelo convive con otros componentes (por ejemplo, sintesis de voz) y necesita un uso de RAM contenido. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (aprox. 1,7B segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de `llama-server` usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo) |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-1.7B-Q4_K_M.gguf`, 1223,0 MB / 1,19 GiB) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3-1.7B` es un transformer decoder-only de la familia Qwen3, con razonamiento hibrido: puede operar en modo thinking (generando un bloque de razonamiento antes de la respuesta) o en modo non-thinking, que se activa prefijando la etiqueta think vacia al inicio del turno del asistente o mediante `--reasoning-budget 0` en `llama-server`/`llama-cli`. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

La innovacion tecnica de este repositorio concreto es el proceso de cuantizacion: conversion directa desde los safetensors BF16 oficiales con `ggml-org/llama.cpp` (build `b13417`) en dos pasos auditables con hashes SHA-256, evitando la re-cuantizacion desde `Q8_0` que degradaria la calidad. El autor reporta 5,14x de aceleracion y 4,0x menos RAM pico (2,51 GiB frente a 10,03 GiB) respecto a PyTorch FP32 en CPU.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Razonamiento hibrido: modo thinking y modo non-thinking seleccionable.
- Generacion de JSON estructurado con decodificacion restringida por gramatica GBNF (`json_schema`) en `llama-server`, con garantia de validez del esquema.
- Soporte multilingue en 10 idiomas: ingles, chino, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Traduccion de dialogo y narrativa (el autor incluye un caso de traduccion a espanol y ruso con salida JSON).
- Etiquetado y extraccion estructurada (el autor documenta etiquetado de emociones en 15 clases canonicas sobre cadenas de dialogo).
- Integracion con `llama.cpp` en CLI, servidor compatible con la API de OpenAI y modo offline.
- No se documenta soporte de vision, audio, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Audiolibros locales con auto-reparto de personajes: el modelo analiza capitulos de unas 900 palabras (820 tokens de prompt) y devuelve perfiles de personaje en JSON, prompts de diseno de voz y atribucion de lineas de dialogo. La ventana de contexto y la salida JSON garantizada lo hacen adecuado para pipelines offline en portatiles.
- Etiquetado automatico de emociones en guiones: procesa cadenas de 15 replicas de dialogo (736 tokens) y clasifica cada una en una taxonomia canonica de 15 emociones con salida JSON validada por gramatica, sin coste de razonamiento adicional en modo non-thinking.
- Traduccion de guiones y narrativa literaria: traduce dialogo y narracion a espanol o ruso con salida estructurada, aprovechando el soporte multilingue de 10 idiomas y el modo non-thinking para latencia baja.
- Generacion de codigo y scripting en local: aunque no se documenta tool calling, el modelo puede usarse para generar fragmentos de codigo y scripts en entornos sin conexion donde no se quiere enviar codigo a la nube.
- Asistente conversacional embebido en aplicaciones de escritorio: con 2,50 GiB de RAM pico y carga en frio de 1,66 s en CPU, cabe junto a otros componentes (TTS, OCR) en equipos de 8-16 GB.
- Procesamiento por lotes en ARM64 (Snapdragon): el autor declara soporte para Windows x64 y Snapdragon ARM64, lo que permite ejecutar extraccion y clasificacion de texto en dispositivos portatiles sin GPU dedicada.
- Prototipado rapido de pipelines de extraccion de informacion: la combinacion de modo non-thinking y `json_schema` de `llama-server` permite obtener salidas canonicas sin post-procesado.

## Benchmarks y rendimiento

El autor publica una comparativa de motores en CPU (6 nucleos fisicos, Windows 11 x64, decodificacion greedy `temperature=0.0`, plantilla de chat non-thinking) sobre tres cargas de trabajo: auto-reparto de personajes en JSON (820 tokens de prompt), etiquetado de emociones (736 tokens) y traduccion literaria (154 tokens).

| Motor y precision (Qwen3-1.7B) | Tamano en disco | Carga en frio | RAM pico | Prefill (tok/s) | Decode (tok/s) | Tiempo total (W1+W2+W3) | Aceleracion vs. PyTorch FP32 |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 CPU (`transformers`) | 3.890 MB | 6,35 s | 10,03 GiB | 90,6-98,6 | 3,2-4,0 | 331,3 s | 1,00x |
| ONNX Runtime `MatMulNBits` Q8 CPU | 2.302 MB | 4,66 s | 2,76 GiB | 52,0-52,8 | 7,6-12,0 | 160,6 s | 2,06x |
| ONNX Runtime `MatMulNBits` Q4 CPU | 1.482 MB | 3,89 s | 1,95 GiB | 79,1-82,7 | 9,6-17,5 | 112,5 s | 2,94x |
| `llama.cpp` GGUF Q8_0 CPU (oficial Qwen) | 1.749 MB | 1,82 s | 2,53 GiB | 73,6-76,1 | 13,7-16,1 | 93,3 s | 3,55x |
| `llama.cpp` GGUF Q4_K_M CPU (este repo) | 1223 MB | 1,66 s | 2,50 GiB | 144,8-148,6 | 20,2-24,1 | 64,5 s | 5,14x |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el fichero Q4_K_M ocupa 1223 MB, por lo que cabe holgadamente en GPU con 2 GB o mas de VRAM.
- RAM pico medida en CPU: 2,50 GiB con `llama.cpp` Q4_K_M (frente a 2,53 GiB del Q8_0 y 10,03 GiB de PyTorch FP32).
- GPU recomendadas: no se documentan pruebas en GPU. Por tamano, cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) puede alojar el modelo completo; el autor no aporta cifras de VRAM ni de rendimiento en GPU.
- Cabe en GPU consumer: si, por tamano de pesos; sin datos de rendimiento en GPU.
- CPU objetivo: x64 (Windows 11) y ARM64 (Snapdragon), segun el autor.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`) con `-ngl 0` para CPU, API compatible con OpenAI en el puerto 8080, decodificacion restringida por gramatica GBNF (`json_schema`). No se documentan otras opciones (vLLM, TGI, Ollama).
- Latencia y throughput estimados: 144,8-148,6 tok/s de prefill y 20,2-24,1 tok/s de decode en CPU de 6 nucleos fisicos; carga en frio de 1,66 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `iNdioNicarao/Qwen3-1.7B-GGUF` (Q4_K_M) | 1,7B (2.031.739.904 pesos) | no disponible | Q4_K_M (1223 MB) | 144,8-148,6 tok/s prefill, 20,2-24,1 tok/s decode | Apache-2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3-1.7B-GGUF` (oficial, Q8_0) | 1,7B | no disponible | Q8_0 (1749 MB) | 73,6-76,1 tok/s prefill, 13,7-16,1 tok/s decode | Apache-2.0 | Hugging Face, oficial |
| `Qwen/Qwen3-1.7B` (safetensors BF16) | 1,7B | no disponible | BF16 (3890 MB) | 90,6-98,6 tok/s prefill, 3,2-4,0 tok/s decode (FP32) | Apache-2.0 | Hugging Face, oficial |
| `Qwen/Qwen3-4B-GGUF` (oficial) | 4B | no disponible | Q4_K_M, Q5_0, Q5_K_M, Q6_K, Q8_0 | no disponible | Apache-2.0 | Hugging Face, oficial |

La ventaja de este repositorio frente al Q8_0 oficial es el menor tamano (30 % menos) y el mayor throughput en CPU; frente al safetensors BF16, la reduccion de RAM pico (2,50 GiB frente a 10,03 GiB en FP32) y la aceleracion de 5,14x. La contrapartida es que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Limitaciones y advertencias

- Repositorio de terceros: no es una publicacion oficial de Qwen; la procedencia se documenta con hashes SHA-256, pero no hay validacion independiente de la comunidad (0 descargas, 0 likes).
- Calidad de cuantizacion: Q4_K_M introduce perdida de precision respecto a BF16/Q8_0; el autor no publica evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen la degradacion.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; no hay datos publicados sobre tasas de alucinacion.
- Modo thinking: si no se desactiva explicitamente (etiqueta think vacia o `--reasoning-budget 0`), el modelo puede consumir cientos de tokens en razonamiento antes de responder, lo que penaliza la latencia en tareas de extraccion.
- Contexto: la longitud de contexto del modelo base no se especifica en la informacion proporcionada; el ejemplo de despliegue usa `-c 4096`.
- Idiomas: el soporte declarado cubre 10 idiomas; no hay evaluaciones por idioma que confirmen calidad homogenea, especialmente en espanol o portugues.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Rendimiento en GPU: no hay datos; las cifras de throughput son exclusivamente para CPU x64 de 6 nucleos.
- Casos de uso declarados por el autor (audiolibros, doblaje, diseno de voz) estan vinculados a una aplicacion comercial concreta (QWEN TTS Studio), lo que introduce un sesgo de promocion en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio oficial GGUF de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Repositorio oficial GGUF de Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Aplicacion del autor (QWEN TTS Studio, Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
