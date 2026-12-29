# 1bit-MONSTER/minicpm-v-4.5-loom

## Resumen

MiniCPM-V-4_5 en formato Q8_0 empaquetado para el runtime AMD Loom, distribuido por el usuario 1bit-MONSTER. No es un modelo nuevo: es una reinterpretación del checkpoint GGUF oficial de OpenBMB/MiniCPM-V-4_5-gguf, empaquetado como programa `.loom` con una tarjeta `model.json` para ejecutarse en el motor Loom sobre hardware AMD (en concreto, un Ryzen AI Max+ 395 "Strix Halo", gfx1151). Incluye la copia sin modificar del GGUF Q8_0 junto con la configuración del preset de chat.

La relevancia del paquete es operativa: el autor justifica la elección de Q8_0 frente a cuantizaciones más pequeñas mediante una medición de divergencia KL frente al F16 de referencia, y documenta una comparativa de rendimiento entre Loom y llama.cpp ROCm sobre el mismo GGUF y la misma máquina. Es, por tanto, un artefacto de despliegue e ingeniería de inferencia, no un modelo entrenado por el autor.

El modelo base es un modelo multimodal de MiniCPM-V 4.5, del que la información disponible en esta ficha no detalla arquitectura, número de parámetros ni longitud de contexto; los datos se limitan al empaquetado y a las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base MiniCPM-V-4_5) |
| Parametros totales | No disponible (tamaño del fichero F16 de referencia: 16,38 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se reportan mediciones de prefill hasta 32k tokens, sin declarar el máximo) |
| Tipos de cuantizacion | Q8_0 en este paquete; el autor reporta además F16, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M local |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (embebido en paquete Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base en la documentación proporcionada. El paquete no modifica el checkpoint: contiene `MiniCPM-V-4_5-Q8_0.gguf` sin alterar, generado a partir de `OpenBMB/MiniCPM-V-4_5-gguf` (revisión `6c477db4`) con el flujo de trabajo loom-skills sobre un AMD Ryzen AI Max+ 395. No se aportan datos de entrenamiento, número de tokens ni fases de alineación (RLHF/DPO).

La innovación técnica documentada reside en la infraestructura de inferencia, no en el modelo. El autor aplica una regla de selección de cuantización: acepta la cuantización más pequeña que supere el 95 % de coincidencia en top-1 respecto a los logits del F16 de referencia, medido con `llama-perplexity --kl-divergence` (16 ventanas de 512 tokens de wikitext-2-raw, CPU, `-ngl 0 -t 4`). Resultados: F16 (referencia) con PPL 8,4371 ± 0,33234 y 100 % de coincidencia; Q8_0 con KLD 0,0015 y 97,67 ± 0,24 %; Q6_K con KLD 0,0126 y 93,55 ± 0,39 %; Q5_K_M con KLD 0,0172 y 92,45 ± 0,41 %; Q4_K_M con KLD 0,0334 y 90,07 ± 0,47 %; Q3_K_M local con KLD 0,1103 y 82,92 ± 0,59 %. El paquete incluye también un preset con `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Capacidades

- Generación de texto conversacional y multimodal, heredadas del modelo base MiniCPM-V 4.5; el paquete expone el preset `chat` mediante `loom-serve`.
- Modo de razonamiento opcional controlado por plantilla: la petición de ejemplo usa `chat_template_kwargs.enable_thinking: false`, lo que indica soporte de etiquetas think y la posibilidad de desactivarlas.
- Servicio compatible con la API de OpenAI: `POST /v1/chat/completions` en el puerto 8080.
- Concurrencia multiproceso: se reportan mediciones con 4 streams simultáneos.
- Ventanas de prompt largas en la práctica: el autor mide prefill con documentos de 1k, 2k, 8k, 16k y 32k tokens.
- No se documenta en la información disponible soporte de tool calling, agentes, audio, visión estructurada ni capacidades multilingües concretas.

## Casos de uso

- Despliegue local de un asistente conversacional multimodal en estaciones de trabajo con GPU integrada AMD: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se descarga con `loom-fetch` y se sirve con `loom-serve`, sin necesidad de CUDA.
- Evaluación de cuantizaciones en producción: la tabla de KLD y coincidencia top-1 frente al F16 permite decidir con datos si 8,71 GB de Q8_0 son asumibles en lugar de 5,03 GB de Q4_K_M, que pierde casi 8 puntos de coincidencia top-1.
- Procesado de documentos medianos con prefill rápido: con 1615–1690 tok/s de prefill a ~1,1k–2,2k tokens medidos en este paquete, y 802–1266 tok/s entre 32k y 8k en el paquete Q4_K_M previo, es adecuado para resúmenes y preguntas sobre documentos largos en local.
- Servicio con múltiples usuarios ligeros: los 168,2 tok/s agregados con 4 streams (Q4_K_M, Loom) soportan una carga baja-moderada de varios clientes simultáneos en un solo equipo.
- Comparación de motores de inferencia en CI o laboratorio: el paquete trae la configuración exacta (preset de chat, espera activa, pool fijo) y las metodologías de medida, útil para reproducir benchmarks frente a llama.cpp ROCm.
- Prototipado de asistentes con modo de razonamiento conmutable: permite activar o desactivar las etiquetas think por petición según si se prioriza latencia o precisión.
- Nota: el paquete no ocupa el sufijo `-mmproj` visible en la tarjeta; no se puede confirmar desde esta información que la ruta de visión esté operativa en el preset.

## Benchmarks y rendimiento

Rendimiento medido del propio paquete Q8_0 (2026-12-18, loom-benchmark `perf.py`, AMD Ryzen AI Max+ 395, gfx1151, hrx-loom 0.3.0, preset chat, decodificación greedy sin drafter):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 24,77 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 24,45 |
| Prefill tok/s (~1,1k) | 1615,6 |
| Prefill tok/s (~2,2k) | 1690,5 |

Comparativa Loom frente a llama.cpp ROCm del paquete anterior Q4_K_M (no remedido en Q8_0):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,8 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 885,9 | 1498,0 | +69 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 918,1 | 1578,1 | +72 % | 3024,6 | 52 % |
| Prefill tok/s, documento 8k | 764,1 | 1266,6 | +66 % | 2695,2 | 47 % |
| Prefill tok/s, documento 16k | 591,2 | 1075,3 | +82 % | 2353,6 | 46 % |
| Prefill tok/s, documento 32k | 473,9 | 802,2 | +69 % | 1877,5 | 43 % |
| 4 streams, decode agregado tok/s | 131,9 | 168,2 | +28 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Advertencias metodológicas del propio autor: comparación con 1 sesión (mediana de 1), llama.cpp sin build registrada, sin barrido de ajuste en ninguno de los dos motores, y decodificación especulativa desactivada porque el GGUF no trae cabeza MTP ni hay drafter para este modelo exacto.

Calidad de cuantización (KLD y coincidencia top-1 frente al F16, wikitext-2-raw):

| Fichero | Tamano | KLD media vs F16 | Top-1 coincidente |
|---|---|---|---|
| `MiniCPM-V-4_5-F16.gguf` (referencia) | 16,38 GB | 0,0000 | 100,00 % |
| `MiniCPM-V-4_5-Q8_0.gguf` (este paquete) | 8,71 GB | 0,0015 | 97,67 ± 0,24 % |
| `MiniCPM-V-4_5-Q6_K.gguf` | 6,72 GB | 0,0126 | 93,55 ± 0,39 % |
| `MiniCPM-V-4_5-Q5_K_M.gguf` | 5,85 GB | 0,0172 | 92,45 ± 0,41 % |
| `MiniCPM-V-4_5-Q4_K_M.gguf` | 5,03 GB | 0,0334 | 90,07 ± 0,47 % |
| `MiniCPM-V-4_5-local-Q3_K_M.gguf` | 4,12 GB | 0,1103 | 82,92 ± 0,59 % |

No hay benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 8,71 GB para Q8_0 (la referencia F16 ocupa 16,38 GB). Con `--pool_backing=fixed` el pool se reserva al arranque.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), GPU AMD integrada con memoria unificada; el dispositivo se selecciona con `--device=amdgpu://?completion_spin_ns=4294967295`.
- Cabida en GPU de consumo: el paquete está orientado a APU AMD con memoria unificada; no hay datos de ejecución en GPU NVIDIA consumer.
- Motores de despliegue documentados: Loom (`hrx-loom[hf]==0.3.0`, `loom-serve`) y llama.cpp ROCm como referencia comparativa. No se documenta vLLM, TGI, Ollama ni llama.cpp en CUDA.
- Latencia y throughput: 24,77 tok/s de decode y 1615–1690 tok/s de prefill en Q8_0 sobre el equipo citado; 45,0 tok/s de decode con prompt corto y 168,2 tok/s agregados con 4 streams en Q4_K_M bajo Loom.
- Nota de entorno: en un host con memlock de 8 MiB hay que lanzar `loom-serve` mediante `systemd-run --user` con `SystemCallFilter=~io_uring_setup` y `SystemCallErrorNumber=ENOSYS`, o ampliar `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/minicpm-v-4.5-loom` (Q8_0) | No disponible | Paquete Loom + GGUF Q8_0 | 97,67 % top-1 vs F16; 24,77 tok/s decode | Apache 2.0 | HF (245 descargas) |
| `1bit-MONSTER/minicpm-v-4.5-loom` (Q4_K_M, tarjeta anterior) | No disponible | Paquete Loom + GGUF Q4_K_M | 90,07 % top-1 vs F16; 45,0 tok/s decode | Apache 2.0 | HF (tarjeta anterior) |
| `OpenBMB/MiniCPM-V-4_5-gguf` (F16) | No disponible | GGUF | Referencia, 100 % top-1 (autocomedido) | Apache 2.0 | HF |
| llama.cpp ROCm con el mismo Q4_K_M | No disponible | GGUF Q4_K_M | 42,5 tok/s decode; 885,9 tok/s prefill 1k | Apache 2.0 | Software |

La comparativa se limita a variantes de cuantización y motores del mismo modelo base; no hay datos de modelos competidores de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El paquete no ha sido entrenado ni afinado; sus prestaciones dependen íntegramente del modelo base MiniCPM-V 4.5 y de la fidelidad de la cuantización Q8_0.
- La elección de Q8_0 se justifica por una única métrica de calidad (divergencia KL y coincidencia top-1 sobre wikitext-2-raw, 16 ventanas de 512 tokens, CPU); no hay evaluación de tareas aguas abajo, y wikitext no representa bien dominios como código, matemáticas o multimodalidad.
- Riesgo de alucinación: inherente a un modelo de lenguaje; no hay datos del autor sobre tasas.
- Sesgos e idiomas: la información no declara idiomas soportados ni evaluación de sesgos.
- Rendimiento comparado con llama.cpp medido sobre la tarjeta Q4_K_M antigua, con 1 sesión, sin sweep de ajuste y con llama.cpp sin build registrada: los márgenes (+6 % a +82 %) no son extrapolables sin remedir.
- El paquete Q8_0 (8,71 GB) es un 42 % más grande que Q4_K_M y aproximadamente un 73 % más lento en decode; quien priorice latencia o memoria deberá asumir la pérdida de calidad que el autor sitúa en 90,07 % de top-1 para Q4_K_M.
- No contratado en la documentación: la decodificación especulativa no está disponible para este modelo (sin cabeza MTP ni drafter), por lo que no hay margen de aceleración por esa vía.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de la propia creación de la tarjeta no menciona si el modelo base impone condiciones adicionales distintas de las de la licencia declarada.
- Se recomienda verificar la integridad de los ficheros: la tarjeta cita hashes sha256 parciales (por ejemplo `f03f46a6…` para Q8_0 y `c39be9a5e89a35ead36ae9ac1ccb3b0a5ba5f3c416251207c68429eec3d23edd` para el F16 de referencia) y no completo para los paquetes Loom.
- El modelo tiene 0 likes y 245 descargas, lo que indica una comunidad y un soporte muy reducidos.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4.5-loom
- Modelo base (GGUF oficial): https://huggingface.co/OpenBMB/MiniCPM-V-4_5-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Instrumento de benchmark citado: llama.cpp fork en commit `345dbad3c` (`llama-perplexity --kl-divergence`), sin URL directa en la tarjeta
- Benchmark de rendimiento: loom-benchmark `perf.py`, sin URL directa en la tarjeta
