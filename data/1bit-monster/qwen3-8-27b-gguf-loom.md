# 1bit-MONSTER/Qwen3.8-27B-GGUF-loom

## Resumen

Qwen3.8-27B-GGUF-loom es un paquete de despliegue (formato Loom: programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER para el checkpoint GGUF no modificado `unsloth/Qwen3.8-27B-GGUF`, en su variante `Qwen3.8-27B-UD-Q4_K_XL.gguf`. El paquete se construyó con el flujo de trabajo loom-skills sobre una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y está pensado para servirse mediante `loom-serve`, el runtime de inferencia del ecosistema Loom (ROCm/hrx-system).

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros de la familia Qwen3.8, distribuido en cuantización UD-Q4_K_XL (dynamic quantization de Unsloth). La relevancia de este repositorio no está en el modelo en sí, sino en el artefacto de despliegue: incluye decodificación especulativa con MTP (multi-token prediction) a profundidad 3 y mediciones comparativas frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina.

Los datos publicados muestran mejoras de entre el 12 % y el 23 % en decodificación y del 75 % al 84 % en prefill (procesamiento de prompt) respecto a llama.cpp ROCm en Strix Halo, con un rendimiento de prefill del 59-63 % del techo roofline estimado. El paquete tiene 121 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8); no se detalla en la informacion disponible |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; se miden rendimientos con contextos de hasta 32k tokens |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (dynamic quantization de Unsloth) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.8-27B más allá de su naturaleza de transformer denso de 27B parámetros. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el mecanismo de inferencia del paquete Loom: decodificación especulativa mediante MTP (multi-token prediction) con profundidad 3, activada en las mediciones de un solo stream y desactivada en las de 4 streams paralelos.

El paquete incluye además un preset de memoria con `--pool_backing=fixed` (reserva fija del pool de memoria) y la opción `completion_spin_ns=4294967295`, que activa espera activa (busy-wait) de las finalizaciones de GPU. Las mediciones de rendimiento del autor se realizaron con esa configuración. El modelo base es el GGUF sin modificar de Unsloth, por lo que el entrenamiento y el ajuste corresponden íntegramente a la familia Qwen3.8.

## Capacidades

- Generación de texto y razonamiento conversacional en formato chat (endpoint `/v1/chat/completions` compatible con OpenAI).
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking` (etiquetas think), desactivable por petición.
- Decodificación especulativa con MTP a profundidad 3 para acelerar la generación en un solo stream.
- Servicio concurrente: el autor mide 4 streams paralelos con decodificación agregada.
- Capacidades de código, matemáticas, tool calling, agentes o multilingüismo: no documentadas en la información disponible para este paquete.
- Compatibilidad de API: servidor HTTP local en el puerto 8080 con esquema OpenAI para chat completions.

## Casos de uso

- Inferencia local en equipos con APU Strix Halo (Ryzen AI Max+ 395): el paquete está optimizado específicamente para gfx1151 y ofrece un 12-23 % más de velocidad de decodificación que llama.cpp ROCm en el mismo hardware, lo que lo hace adecuado para asistentes locales en portátiles o mini-PC con memoria unificada.
- Procesamiento de documentos largos: el prefill alcanza 459-542 tok/s con prompts de 1k a 32k tokens (75-84 % más rápido que llama.cpp ROCm), lo que permite resumir o analizar documentos extensos con latencia de prefill reducida.
- Servicio multi-usuario ligero: con 4 streams paralelos y 46,4 tok/s agregados, puede atender a un pequeño grupo de usuarios concurrentes en un único equipo sin GPU dedicada.
- Evaluación y benchmarking de runtimes: el repositorio incluye metodología reproducible (mismo GGUF, misma máquina, mismas prompts) útil para comparar Loom frente a llama.cpp en hardware AMD.
- Prototipado de aplicaciones de chat con API OpenAI-compatible: el servidor `loom-serve` expone `/v1/chat/completions`, lo que permite integrar el modelo en aplicaciones existentes sin adaptadores específicos.
- Investigación sobre decodificación especulativa: el paquete permite estudiar el efecto de MTP a profundidad 3 en un modelo de 27B cuantizado a Q4_K_XL sobre memoria unificada.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 21,7 | 26,2 | +21 % | 13,5 | 194 % ‡ |
| Decode tok/s, contexto 2k | 21,3 | 26,1 | +23 % | 13,4 | 195 % ‡ |
| Decode tok/s, contexto 32k | 20,1 | 22,5 | +12 % | 12,0 | 188 % ‡ |
| Prefill tok/s, documento 1k | 286,7 | 519,2 | +81 % | 880,4 | 59 % |
| Prefill tok/s, documento 2k | 294,6 | 516,5 | +75 % | 876,9 | 59 % |
| Prefill tok/s, documento 8k | 294,2 | 542,2 | +84 % | 856,7 | 63 % |
| Prefill tok/s, documento 16k | 275,6 | 506,4 | +84 % | 831,1 | 61 % |
| Prefill tok/s, documento 32k | 251,6 | 459,6 | +83 % | 784,3 | 59 % |
| 4 streams, decode agregado tok/s | 39,5 | 46,4 | +17 % | 53,7 | 86 % |

Notas metodológicas del autor: en las filas de un stream, Loom usó MTP a profundidad 3 y llama.cpp ROCm sin drafting (no es la misma configuración en ambos motores); en 4 streams ambos motores corrieron sin drafting. Los valores son medianas de una sesión. El roofline se estimó con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W; el símbolo ‡ indica valores medidos por encima del techo modelado. Los argumentos del servidor llama.cpp ROCm no se registraron.

Calidad de cuantización: el autor midió KLD frente al BF16 de Qwen/Qwen3.8-27B con `llama-perplexity --kl-divergence` sobre 40 ventanas de 512 tokens de wikitext-2-raw (PPL de referencia 6,0548 ± 0,1454). La tabla de KLD por fichero aparece truncada en la información proporcionada, por lo que no se incluyen los valores numéricos.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_XL de 27B ocupa aproximadamente 15-17 GB, aunque el tamaño exacto del fichero no se detalla en la información disponible. En Strix Halo se sirve desde memoria unificada.
- GPU recomendadas: el paquete está construido y medido para AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). No hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en equipos con 16-24 GB de memoria unificada o VRAM; no se documentan pruebas en RTX 4090 u otras GPU de consumo.
- Despliegue: `loom-serve` (runtime Loom sobre IREE/ROCm) mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete concreto (el GGUF base sí es compatible con llama.cpp, según la comparativa del autor).
- En hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`.
- Throughput medido: 26,2 tok/s en decodificación de un stream, 46,4 tok/s agregados con 4 streams, 459-542 tok/s de prefill según longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF-loom (este) | 27B denso | Hasta 32k medidos | 26,2 tok/s decode; 519 tok/s prefill (Loom + MTP) | Apache-2.0 | Hugging Face, 121 descargas |
| Qwen3.8-27B-GGUF (unsloth) | 27B denso | No disponible | 21,7 tok/s decode; 287 tok/s prefill (llama.cpp ROCm) | Apache-2.0 | Hugging Face (checkpoint base) |
| Qwen3.8-27B (BF16, Qwen) | 27B denso | No disponible | No medido en esta informacion | Apache-2.0 | Hugging Face (referencia de logits) |

La comparativa se limita al mismo modelo en distintos formatos y motores de inferencia; no se proporcionan datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- El paquete está optimizado exclusivamente para AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPU o en CPU.
- Las mediciones comparativas no usan la misma configuración de drafting en ambos motores (Loom con MTP profundidad 3, llama.cpp sin drafting), por lo que la mejora atribuible al runtime y la atribuible a la decodificación especulativa no se separan.
- Los valores de decodificación superan el techo roofline estimado (‡), lo que indica que la estimación de ancho de banda de 228 GB/s es conservadora o que la medición incluye efectos no modelados.
- Los resultados son medianas de una única sesión, con carga de sistema no nula (load average 1,84-3,73 en 32 núcleos) y argumentos del servidor llama.cpp ROCm no registrados; la reproducibilidad es limitada.
- La tabla de calidad de cuantización (KLD frente a BF16) está truncada en la información disponible.
- Riesgo de alucinación, sesgos e idiomas soportados no documentados para este paquete.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3.8-27B y del GGUF de Unsloth.
- El servidor requiere configuración adicional en hosts con memlock bajo (8 MiB) para evitar fallos de io_uring.
- La API de Loom (`hrx-loom==0.3.0`) es una versión temprana y el ecosistema tiene poca adopción (121 descargas, 0 likes).

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Checkpoint GGUF base (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Modelo base BF16 (Qwen): https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
