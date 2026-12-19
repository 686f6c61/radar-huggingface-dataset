# 1bit-MONSTER/lfm3-vl-2b-loom

## Resumen

LFM3-VL-2B es un modelo multimodal de 2.000 millones de parámetros desarrollado por LiquidAI, distribuido en formato GGUF y empaquetado aquí por el usuario 1bit-MONSTER como paquete Loom (`.loom` + `model.json`) para su ejecución en GPUs AMD mediante el runtime Loom. El paquete no modifica los pesos: se construye sobre el checkpoint `LFM3-VL-2B-Q8_0.gguf` de LiquidAI y añade artefactos de despliegue y un preset de chat optimizado para AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El interés de esta ficha no reside en un modelo nuevo, sino en la cuantización y el empaquetado: el autor mide una escalera de cuantizaciones frente al BF16 de referencia y selecciona Q8_0 como el punto más pequeño que supera su umbral del 95 % de coincidencia de top-1 (96,91 %), descartando Q5_K_M (87,35 %) y Q4_K_M (77,57 %). Además publica comparativas de rendimiento frente a llama.cpp ROCm en la misma máquina, con mejoras de entre el 17 % y el 64 % según la métrica.

Es relevante ahora porque documenta con metodología reproducible (KLD, perplejidad, ventanas de wikitext-2) el coste real de cuantizar un modelo de visión-lenguaje pequeño, y porque ofrece una alternativa de inferencia para hardware AMD integrado donde el soporte de llama.cpp es más limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM3-VL-2B, multimodal visión-lenguaje) |
| Parámetros totales | 2B (según el nombre del checkpoint base; no se detalla desglose) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se miden rendimientos con contextos de hasta 32k tokens) |
| Tipos de cuantización | Q8_0 (paquete principal), BF16 (referencia), Q5_K_M, QAD-Q4_0, Q4_K_M (medidos en la escalera) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, codificador visual) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El paquete se limita a redistribuir el GGUF de LiquidAI sin modificarlo.

La innovación técnica documentada está en el plano de la inferencia: el autor genera un paquete Loom con el workflow `loom-skills`, que incluye programas `.loom` y un `model.json`. El preset de chat se sirve con `loom-serve` usando `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). La selección de cuantización se basa en divergencia KL frente a los logits del BF16 de referencia, medida con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades de visión-lenguaje heredadas del modelo base LFM3-VL-2B (procesamiento de imágenes junto a texto), aunque el paquete no documenta detalles de resolución, número de imágenes por petición ni formato de entrada.
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking`, desactivado por defecto en los ejemplos del autor.
- Servicio HTTP local con `loom-serve` en el puerto 8080.
- Ejecución en GPU AMD vía backend `amdgpu://` (gfx1151 en las mediciones).
- Soporte de múltiples flujos concurrentes: se miden 4 streams en paralelo con decodificación agregada.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de audio.

## Casos de uso

- Asistente conversacional local en un mini-PC con AMD Strix Halo: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se descarga con `loom-fetch` y se sirve con `loom-serve`, ofreciendo decodificación de ~110 tok/s en Q8_0 sin necesidad de GPU dedicada.
- Procesamiento de documentos largos en本地: con prefill medido de ~7.200 tok/s en prompts de ~2k tokens y rendimiento sostenido hasta 32k de contexto, es adecuado para resumir o extraer información de documentos extensos en una sola pasada.
- Atención al cliente con múltiples usuarios simultáneos: los 4 streams agregados a 588 tok/s (frente a 358,9 tok/s de llama.cpp en la medición anterior) permiten atender varias conversaciones concurrentes en un único equipo.
- Prototipado de aplicaciones multimodal en hardware AMD: al ser un GGUF Q8_0 con divergencia KL de 0,0035 frente a BF16 y 96,91 % de coincidencia top-1, sirve como sustituto casi equivalente del modelo de referencia para pruebas de calidad.
- Evaluación comparativa de motores de inferencia: el paquete incluye instrumentación (`loom-benchmark perf.py`) y metodología reproducible, útil para equipos que comparan Loom frente a llama.cpp ROCm o Vulkan en el mismo hardware.
- Despliegue en entornos con restricciones de memoria: el Q8_0 ocupa 1,85 GB en disco, frente a 3,47 GB del BF16, lo que permite ejecutarlo en equipos con memoria unificada limitada manteniendo una fidelidad alta respecto al original.
- Integración en pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un servicio en la nube por inferencia local sin cambiar el código cliente, controlando el modo de razonamiento con `chat_template_kwargs`.

## Benchmarks y rendimiento

Calidad de cuantización frente al BF16 de referencia (LiquidAI/LFM3-VL-2B-GGUF @ `1add221a`, PPL 105,8187 ± 6,42289):

| Fichero | Tamaño | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| LFM3-VL-2B-BF16.gguf (referencia) | 3,47 GB | 0,0000 | 100,00 % |
| LFM3-VL-2B-Q8_0.gguf (este paquete) | 1,85 GB | 0,0035 | 96,91 ± 0,27 % |
| LFM3-VL-2B-Q5_K_M.gguf | 1,26 GB | 0,0474 | 87,35 ± 0,52 % |
| LFM3-VL-2B-QAD-Q4_0.gguf | 1,05 GB | 0,1450 | 79,24 ± 0,64 % |
| LFM3-VL-2B-Q4_K_M.gguf | 1,10 GB | 0,1520 | 77,57 ± 0,65 % |

Rendimiento del paquete Q8_0 en Loom (AMD Ryzen AI Max+ 395, gfx1151, 2026-12-18):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| greedy, sin drafter | 110,80 | 108,01 | 7.092,9 | 7.209,1 |

Comparativa Loom frente a llama.cpp (medida sobre el paquete anterior Q4_K_M, no re-medida en Q8_0):

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 143,6 | 168,5 | +17 % | 208,9 | 81 % |
| Decode tok/s, contexto 2k | 121,4 | 166,1 | +37 % | 203,8 | 82 % |
| Decode tok/s, contexto 32k | 101,0 | 129,1 | +28 % | 153,3 | 84 % |
| Prefill tok/s, documento 1k | 4.930,5 | 6.501,4 | +32 % | 14.757,5 | 44 % |
| Prefill tok/s, documento 2k | 5.102,4 | 6.550,0 | +28 % | 14.636,3 | 45 % |
| Prefill tok/s, documento 8k | 4.635,2 | 5.943,4 | +28 % | 13.949,0 | 43 % |
| Prefill tok/s, documento 16k | 3.950,3 | 5.476,3 | +39 % | 13.127,1 | 42 % |
| Prefill tok/s, documento 32k | 3.521,0 | 4.781,7 | +36 % | 11.743,2 | 41 % |
| 4 streams, decode agregado | 358,9 | 588,0 | +64 % | 820,1 | 72 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son de calidad de cuantización y rendimiento de inferencia, no de capacidad del modelo.

## Requisitos de hardware

- VRAM/memoria: el Q8_0 ocupa 1,85 GB en disco; el BF16 de referencia, 3,47 GB. En memoria unificada de un Ryzen AI Max+ 395 el pool se reserva de forma fija con `--pool_backing=fixed`, sin que el autor publique el tamaño exacto del pool.
- GPU validadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), en Puppy 26.04. El backend es `amdgpu://`; no se documenta soporte para GPUs NVIDIA ni para ROCm en GPUs discretas.
- GPU de consumo: no hay datos sobre RTX 4090, A100, H100 ni otras; el paquete está orientado a GPU integrada AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` (instalación con pipx), `loom-fetch` para descarga desde Hugging Face, `loom-serve` para servir. La comparativa usa llama.cpp ROCm y Vulkan como referencia; no se menciona vLLM, TGI ni Ollama.
- Latencia y throughput: 110,80 tok/s de decode en prompt corto y 7.092,9 tok/s de prefill en Q8_0 sobre Strix Halo; en la medición anterior con Q4_K_M, Loom alcanzó 168,5 tok/s de decode y 6.501,4 tok/s de prefill en 1k, con 588,0 tok/s agregados en 4 streams.
- Nota de reproducibilidad: los valores de decode de Q8_0 (110,80 tok/s) no son directamente comparables con los de la tabla frente a llama.cpp (168,5 tok/s), que se midieron sobre Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B (paquete Loom, este) | 2B | no disponible (medido hasta 32k) | GGUF Q8_0 + `.loom` | lfm1.0 | Optimizado para AMD Strix Halo con runtime Loom |
| LiquidAI/LFM3-VL-2B-GGUF (base) | 2B | no disponible | GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) | lfm1.0 | Checkpoint original sin empaquetado; referencia de calidad |
| llama.cpp ROCm sobre el mismo GGUF | 2B | no disponible | GGUF | lfm1.0 | Motor alternativo; entre 17 % y 64 % más lento según métrica en las mediciones del autor |
| Otros modelos VL de ~2B | no disponible | no disponible | no disponible | no disponible | No se aportan comparativas con modelos de otros fabricantes |

## Limitaciones y advertencias

- La licencia `lfm1.0` (etiquetada como `other` en Hugging Face) no se detalla en la información disponible; antes de uso comercial hay que revisar los términos del modelo base de LiquidAI.
- El paquete solo está validado en AMD Ryzen AI Max+ 395 (gfx1151) con el runtime Loom 0.3.0; no hay evidencia de funcionamiento en otras GPUs ni en CPU.
- La comparativa de rendimiento frente a llama.cpp se hizo sobre el paquete Q4_K_M anterior, no sobre el Q8_0 actual; los márgenes (+17 % a +64 %) no deben extrapolarse sin re-medición.
- Los argumentos del servidor llama.cpp ROCm no se registraron, y las mediciones son la mediana de una sola sesión, lo que limita la reproducibilidad estadística.
- La selección de Q8_0 se basa en un umbral propio del autor (95 % de coincidencia top-1) medido en wikitext-2; no es una evaluación de capacidades de visión, razonamiento ni código.
- No se documentan sesgos, idiomas soportados ni comportamiento en dominios sensibles.
- El modelo base es de 2B parámetros: cabe esperar mayor tasa de alucinación y menor precisión en tareas complejas que modelos de mayor tamaño, aunque no hay datos publicados que lo cuantifiquen.
- El modo de razonamiento (`enable_thinking`) está desactivado en los ejemplos; su impacto en calidad y latencia no se mide.
- La decodificación especulativa no está disponible (no hay cabeza MTP en el GGUF ni drafter para este modelo).
- El uso de `completion_spin_ns=4294967295` consume CPU durante la espera activa de la GPU, lo que puede afectar a despliegues con CPU compartida.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-vl-2b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
