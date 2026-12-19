# 1bit-MONSTER/q35-upstream-loom

## Resumen

`1bit-MONSTER/q35-upstream-loom` es un paquete de despliegue para el motor AMD Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF cuantizado `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`, que a su vez deriva de `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`. El autor, 1bit-MONSTER, no entrena un modelo nuevo: empaqueta y valida un checkpoint de Qwen3.5-35B-A3B (arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, según la nomenclatura A3B) para ejecutarlo con `loom-serve` en hardware AMD Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S.

Su relevancia es de infraestructura más que de modelado: el paquete incluye una escalera de cuantizaciones medida con divergencia KL frente al BF16 de referencia, selecciona la cuantización más pequeña que supera el 95 % de coincidencia en el top-1 token (UD-Q4_K_XL, 22,85 GB, 96,28 ± 0,30 %), y publica comparativas de rendimiento frente a llama.cpp ROCm con mejoras de hasta +112 % en prefill y +44 % en decodificación. Además, el pipeline declarado es `image-text-to-text`, por lo que el checkpoint soporta entrada de imagen, y el paquete habilita decodificación especulativa (DFlash, profundidad 3) y modo thinking opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen3.5-35B-A3B con MTP (multi-token prediction) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explícita; las mediciones cubren prompts de hasta 32k tokens |
| Tipos de cuantizacion | GGUF: BF16 (referencia, 71,07 GB en 2 shards), Q8_0 (37,80 GB), UD-Q4_K_XL (22,85 GB, incluida en el paquete), Q3_K_M (17,15 GB, vecino inferior) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint) + paquete Loom (`.loom` y `model.json`) |
| Pipeline | image-text-to-text (visión) |
| Modelo base | unsloth/Qwen3.5-35B-A3B-MTP-GGUF (revisión 63af8373) |
| Motor de ejecución | loom-serve (hrx-loom 0.3.0), con fallback a llama.cpp ROCm |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-35B-A3B, un transformer Mixture-of-Experts con 35B parámetros totales y 3B activos por token, en la variante MTP (multi-token prediction) publicada por Unsloth en formato GGUF. Esta ficha no aporta detalles sobre el corpus de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo base, no a este paquete.

La innovación técnica de este repositorio es el empaquetado y la validación: el autor mide la divergencia KL media frente al BF16 de referencia con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, y elige la cuantización más pequeña que supera el 95 % de coincidencia top-1 con al menos un error estándar de margen. El paquete resultante (UD-Q4_K_XL) alcanza 96,28 ± 0,30 % de coincidencia top-1 y KLD media de 0,0103. Además, el paquete configura decodificación especulativa DFlash con profundidad 3 para el motor Loom, y el checkpoint base incluye soporte de visión y de etiquetas think para modo de razonamiento opcional.

## Capacidades

- Generación de texto y razonamiento en modo thinking opcional (desactivable mediante `chat_template_kwargs.enable_thinking`).
- Procesamiento de imagen y texto (`image-text-to-text`), con capacidad de visión heredada del checkpoint base.
- Decodificación especulativa mediante DFlash (profundidad 3 en las mediciones publicadas), con impacto directo en latencia de decodificación.
- Multi-token prediction (MTP) en el checkpoint base.
- Servicio HTTP compatible con la API de chat completions (`/v1/chat/completions`), lo que facilita la integración en aplicaciones existentes.
- Ejecución en GPU AMD vía `amdgpu://` con espera activa de completions (`completion_spin_ns=4294967295`) y pool de memoria fijo.
- Soporte de múltiples streams concurrentes (medido con 4 streams en paralelo).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos Strix Halo: el paquete está optimizado para AMD Ryzen AI Max+ 395 con Radeon 8060S, de modo que un desarrollador puede servir un MoE de 35B parámetros en un equipo de escritorio con memoria unificada, usando `loom-fetch` y `loom-serve` sin GPU dedicada.
- Asistentes de chat con historial largo: con prompts de hasta 32k tokens medidos a 43,2 tok/s de decodificación, el modelo es adecuado para conversaciones multi-turno extensas o análisis de documentos largos donde la ventana de contexto importa.
- Procesamiento de documentos con visión: al ser un pipeline `image-text-to-text`, puede usarse para extraer información de capturas, diagramas o páginas escaneadas combinadas con texto en un mismo prompt.
- Servicio de inferencia con requisitos de latencia: la decodificación especulativa DFlash y la espera activa de completions permiten alcanzar 86 tok/s en prompts cortos, útil en aplicaciones interactivas donde la latencia percibida es crítica.
- Procesamiento por lotes de prompts largos (prefill intensivo): con 2089-2680 tok/s de prefill en documentos de 8k-32k tokens, el modelo es adecuado para tareas de resumen o clasificación sobre documentos extensos en pipelines offline.
- Despliegue multi-cliente con 4 streams concurrentes: el paquete soporta 164,8 tok/s agregados con cuatro peticiones en paralelo, suficiente para un pequeño equipo interno o una demo con varios usuarios simultáneos.
- Evaluación y benchmarking de motores: el repositorio incluye métricas reproducibles (KLD, coincidencia top-1, tok/s) que sirven como referencia para comparar cuantizaciones y motores en hardware AMD.

## Benchmarks y rendimiento

Divergencia KL frente al BF16 de referencia (wikitext-2-raw, 16 ventanas × 512 tokens, CPU only):

| Fichero | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 71,07 GB (2 shards) | 0,0000 | 100,00 % |
| Q8_0 | 37,80 GB | 0,0043 | 97,38 ± 0,25 % |
| UD-Q4_K_XL (paquete) | 22,85 GB | 0,0103 | 96,28 ± 0,30 % |
| Q3_K_M (vecino inferior) | 17,15 GB | 0,0774 | 87,70 ± 0,51 % |

Rendimiento de Loom frente a llama.cpp ROCm (misma máquina, mismo GGUF, mismas peticiones, AMD Ryzen AI Max+ 395 / Radeon 8060S):

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 62,5 | 86,0 | +38 % | 81,2 | 106 % |
| Decode tok/s, contexto 2k | 52,8 | 75,8 | +44 % | 80,0 | 95 % |
| Decode tok/s, contexto 32k | 41,1 | 43,2 | +5 % | 65,8 | 66 % |
| Prefill tok/s, documento 1k | 1321,1 | 2268,0 | +72 % | 8611,7 | 26 % |
| Prefill tok/s, documento 2k | 1281,2 | 2443,8 | +91 % | 8475,2 | 29 % |
| Prefill tok/s, documento 8k | 1298,3 | 2680,0 | +106 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1159,3 | 2462,5 | +112 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 988,3 | 2089,2 | +111 % | 5743,8 | 36 % |
| 4 streams, decode agregado tok/s | 136,8 | 164,8 | +20 % | 322,5 | 51 % |
| Decodificación especulativa, tokens aceptados | — | — | — | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas publicadas son de fidelidad de cuantización y de rendimiento del motor.

## Requisitos de hardware

- VRAM/memoria unificada: 22,85 GB para el paquete UD-Q4_K_XL; 37,80 GB para Q8_0; 71,07 GB para BF16. En Strix Halo la memoria es unificada y compartida con la CPU.
- GPU recomendada: AMD Radeon 8060S (integrada en Ryzen AI Max+ 395), hardware para el que se publicaron las mediciones.
- GPU NVIDIA: no disponible en la información proporcionada; el paquete está orientado al motor Loom sobre AMD (`amdgpu://`).
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de al menos 24-32 GB; en GPUs dedicadas de consumo no hay datos.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), con fallback a llama.cpp ROCm; en hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Latencia y throughput: 86 tok/s de decodificación en prompt corto, 75,8 tok/s a 2k de contexto, 43,2 tok/s a 32k; prefill de 2089-2680 tok/s en documentos de 8k-32k; 164,8 tok/s agregados con 4 streams.
- Nota de medición: la carga del equipo era de 3,84 al inicio y 5,26 al final de la sesión, con 32 núcleos y otras tareas activas, por lo que las cifras pueden variar en un equipo dedicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (BF16, referencia) | 35B totales / 3B activos | No disponible | 100 % top-1 (referencia) | Apache 2.0 | Hugging Face (unsloth) |
| Qwen3.5-35B-A3B Q8_0 | 35B / 3B activos | No disponible | 97,38 % top-1, KLD 0,0043 | Apache 2.0 | Hugging Face (unsloth) |
| Qwen3.5-35B-A3B UD-Q4_K_XL (este paquete) | 35B / 3B activos | No disponible | 96,28 % top-1, KLD 0,0103 | Apache 2.0 | Hugging Face (1bit-MONSTER) |
| Qwen3.5-35B-A3B Q3_K_M | 35B / 3B activos | No disponible | 87,70 % top-1, KLD 0,0774 | Apache 2.0 | Generado localmente |

La comparativa relevante es entre cuantizaciones del mismo checkpoint, ya que el paquete no introduce pesos nuevos. Frente a Q8_0 pierde 1,1 puntos de coincidencia top-1 a cambio de un 40 % menos de tamaño (22,85 GB frente a 37,80 GB); frente a Q3_K_M gana 8,6 puntos de coincidencia top-1 con un 33 % más de tamaño. No se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo entrenado desde cero: cualquier limitación del checkpoint Qwen3.5-35B-A3B (sesgos, alucinaciones, idiomas) se hereda sin cambios.
- La cuantización UD-Q4_K_XL introduce una divergencia medible (KLD 0,0103, 96,28 % de coincidencia top-1); para tareas sensibles a la fidelidad numérica conviene usar Q8_0 o BF16.
- El rendimiento publicado se midió con el equipo bajo carga (load average 3,84-5,26 en 32 núcleos) y con una sola sesión; los valores pueden variar.
- Las mediciones de decodificación con drafting usan DFlash en Loom y sin drafting en llama.cpp, por lo que la comparativa no es simétrica en esa dimensión.
- El margen de +5 % en decodificación a 32k de contexto está dentro del ruido de medición declarado (±3 %) y debe considerarse un empate.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que dificulta reproducir exactamente la comparativa.
- En hosts con memlock de 8 MiB es necesario usar `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`; de lo contrario `loom-serve` falla.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el checkpoint base de Unsloth y Qwen mantiene la misma licencia en la revisión 63af8373.
- No hay datos sobre idiomas soportados ni sobre tool calling o uso en agentes; no deben asumirse.
- El repositorio tiene 90 descargas y 0 likes, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/q35-upstream-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
