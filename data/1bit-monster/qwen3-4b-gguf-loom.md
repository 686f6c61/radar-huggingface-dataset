# 1bit-MONSTER/Qwen3-4B-GGUF-loom

## Resumen

Qwen3-4B-GGUF-loom es una tarjeta de despliegue (formato Loom: programas `.loom` y un `model.json`) publicada por 1bit-MONSTER para ejecutar el modelo Qwen3-4B en cuantización Q8_0 sobre GPUs AMD mediante la ruta HRX/Loom. No contiene pesos propios: los programas derivan de loom-fun/ggml-org-Qwen3-4B-loom y apuntan al repositorio upstream `unsloth/Qwen3-4B-GGUF` en una revisión fijada, de modo que `loom-fetch` descarga y verifica por sha256 los GGUF originales.

El interés de la tarjeta está en su metodología de selección de cuantización: frente a la referencia BF16 (8,05 GB), el paquete Q8_0 (4,28 GB) obtiene una KLD media de 0,001430 y un 98,162 % de coincidencia en el top-1 token, superando el umbral interno del 95 %, mientras que Q4_K_M (2,50 GB) se queda en 90,809 % con KLD 0,045711. Por eso Q8_0 es la cuantización recomendada en esta tarjeta.

La tarjeta está restringida a AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con hrx-loom 0.3.0, e incluye medidas de rendimiento con y sin decodificación especulativa mediante un drafter DFlash Q8_0 (licencia MIT) del repositorio AtomicChat/Qwen3-4B-DFlash-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, modelo base de Qwen; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 4B (según el nombre del modelo base Qwen3-4B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 (recomendada, 4,28 GB) y Q4_K_M (paquete anterior, 2,50 GB); referencia BF16 (8,05 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (pesos base); programas bajo LICENSE-programs.md; drafter DFlash bajo MIT |
| Formato de pesos | GGUF (pesos alojados en el repo upstream, no en esta tarjeta); tarjeta en formato Loom (`.loom` + `model.json` + `model.json.lock`) |

## Arquitectura y entrenamiento

La tarjeta no describe el entrenamiento del modelo base: se limita a empaquetar el GGUF Q8_0 de `unsloth/Qwen3-4B-GGUF` (revisión `22c9fc8a8c7700b76a1789366280a6a5a1ad1120`, sha256 `eed555233267a33c7e8ee31682762cc7751b3f6d224039086e0e846f05fffa5d`) para la ruta Loom sobre HRX. Los programas `.loom` derivan de `loom-fun/ggml-org-Qwen3-4B-loom@b0944ed9` con el checkpoint re-apuntado a unsloth.

La innovación técnica destacable es la decodificación especulativa con un drafter DFlash Q8_0 (`Qwen3-4B-DFlash.Q8_0.gguf`, origen `drafter`, revisión `700be51d025f928249abf1c72aef735961051e23`) a profundidad 3, que eleva la decodificación de 47,81 a 74,13 tok/s en Q8_0 con prompt corto. La validación de precisión usa `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (`-ngl 0 -t 4`), y una puerta de exactitud (engine#3158) con decodificación greedy, modo thinking activado, 512 tokens y 8 prompts comparados contra un árbitro en CPU: 0,0 % de divergencias no explicadas, con todas las diferencias dentro del bloque de razonamiento clasificadas como casi-empates (márgenes top-2 en CPU de 0,022 a 0,351 nats). Loom no devuelve logprobs, por lo que la KLD en la ruta Loom no se mide.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la puerta de exactitud compara también los tokens de razonamiento; las etiquetas think se manejan en la ruta Loom con un prefijo de ids propio).
- Decodificación especulativa opcional con drafter DFlash (profundidad 3 configurable; `draft_depth` 0 la desactiva).
- Inferencia servida mediante API compatible con `/v1/chat` (cliente con streaming; el instrumento de medida usa el bloque de usage).
- Ejecución en GPU AMD vía HRX/Loom (`--device=amdgpu://`, `--pool_backing=fixed`).
- Capacidades multilingües, tool calling, visión, audio o agentes: no disponibles en la información proporcionada para esta tarjeta.

## Casos de uso

- Servidor de chat local en Strix Halo: `loom-serve --model=Qwen3-4B --preset=chat --device=amdgpu:// --pool_backing=fixed` expone el modelo por API con TTFT de 31,86 ms y 98,58 tok/s de generación en prompt corto, adecuado para asistentes interactivos en una máquina única.
- Pipelines de generación con prompts largos: con prefill de 2.272 tok/s (pp512) y 3.104 tok/s a ~2k tokens, el modelo procesa documentos extensos antes de responder, útil para resumen y extracción sobre entradas de miles de tokens.
- Evaluación de cuantizaciones en producción: la metodología KLD frente a BF16 (0,001430 en Q8_0) permite decidir entre Q8_0 y Q4_K_M según el umbral de fidelidad exigido, sin depender de benchmarks genéricos.
- Despliegue con decodificación especulativa: activar el drafter DFlash eleva la decodificación de 42,97 a 72,78 tok/s tras un prompt de ~2k, útil en cargas de generación larga donde la latencia por token importa.
- Verificación de integridad de pesos en entornos reproducibles: `loom-fetch` descarga desde la revisión fijada y comprueba sha256, lo que encaja en flujos de CI que requieren artefactos verificables.
- Comparación de rutas de ejecución: la tarjeta incluye la comparativa frente a la ruta llama.cpp-HRX (TTFT 62,72 ms, tg128 72,69 tok/s, tg@4k 56,29 tok/s), útil para elegir motor según el caso de uso.

## Benchmarks y rendimiento

Precisión frente a BF16 (16 × 512 ventanas de wikitext-2, CPU):

| Fichero | Tamano | KLD media vs BF16 | Same top-1 token |
|---|---|---|---|
| Qwen3-4B-BF16.gguf (referencia) | 8,05 GB | 0,0000 | 100,000 % |
| Qwen3-4B-Q8_0.gguf (esta tarjeta) | 4,28 GB | 0,001430 | 98,162 ± 0,210 % |
| Qwen3-4B-Q4_K_M.gguf (paquete anterior) | 2,50 GB | 0,045711 | 90,809 ± 0,452 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), hrx-loom 0.3.0, loom-benchmark `perf.py`:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q8_0 (esta tarjeta) | drafted (DFlash, profundidad 3) | 74,13 | 72,78 | 2985,3 | 3104,0 |
| Q8_0 (esta tarjeta) | undrafted | 47,81 | 42,97 | 3069,2 | 3146,7 |
| Q4_K_M (paquete anterior) | drafted | 98,52 | 87,83 | 2923,6 | 3023,7 |
| Q4_K_M (paquete anterior) | undrafted | 72,27 | 53,79 | 2074,8 | 2032,4 |

Puerta de rendimiento comparada con la ruta llama.cpp-HRX (hrx-loom 0.2.0 para esta tabla):

| Arm | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 31,86 (29,4-59,6) | 2272,3 (1659,2-2362,3) | 98,58 (87,8-110,0) | 56,82 (56,5-59,8) |
| Ruta llama.cpp-HRX (referencia) | 62,72 (49,8-424,1) | 2432,03 (916,8-2901,1) | 72,69 (65,0-73,3) | 56,29 (54,1-57,2) |

Exactitud de la puerta engine#3158: 0,0 % de divergencias no explicadas en ambas rutas; coincidencia exacta de 0 % sobre 512 tokens de razonamiento incluso entre la ruta de referencia y el árbitro en CPU (dos dispositivos no permanecen idénticos tanto tiempo). El instrumento de velocidad a través de 1bit serve (4 rondas intercaladas, decodificación en streaming) reporta prefill 541 → 1.295 tok/s (prompt corto) y 2.503 → 3.039 tok/s (2K), y decode 76,2 → 100,6 y 65,5 → 105,6 tok/s.

## Requisitos de hardware

- GPU: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) exclusivamente; la tarjeta está restringida a esa plataforma.
- Memoria: Q8_0 ocupa 4,28 GB en disco; el pool de memoria se reserva con `--pool_backing=fixed`. La referencia BF16 son 8,05 GB y Q4_K_M 2,50 GB.
- No hay datos de ejecución en GPUs NVIDIA ni en GPUs de consumo convencionales; la ruta está limitada a AMD HRX/Loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar los pesos y `loom-serve --preset=chat`. La ruta alternativa es llama.cpp-HRX (referencia de comparación).
- Latencia y throughput: ver tablas de benchmarks (TTFT 31,86 ms, decode hasta 74,13 tok/s con drafter en Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF-loom (esta tarjeta) | 4B (Qwen3-4B) | No disponible | KLD 0,001430 vs BF16 en Q8_0; 74,13 tok/s decode con drafter en Strix Halo | Apache 2.0 (programas bajo LICENSE-programs.md) | Hugging Face, restringido a gfx1151 |
| unsloth/Qwen3-4B-GGUF (upstream) | 4B | No disponible | Referencia BF16 del mismo modelo | Apache 2.0 | Hugging Face, pesos GGUF |
| AtomicChat/Qwen3-4B-DFlash-GGUF | Drafter para Qwen3-4B | No disponible | Acelera la decodificación (72,78 tok/s tras ~2k en Q8_0) | MIT | Hugging Face |
| Ruta llama.cpp-HRX (referencia de la tarjeta) | 4B | No disponible | TTFT 62,72 ms; tg128 72,69 tok/s; tg@4k 56,29 tok/s | No disponible | Repositorio de 1bit-MONSTER |

## Limitaciones y advertencias

- Restricción de plataforma: solo AMD Ryzen AI Max+ 395 (gfx1151); no es portable a otras GPUs sin otra tarjeta Loom.
- Los pesos no están en el repositorio: dependen de la disponibilidad y de la revisión fijada del repo upstream `unsloth/Qwen3-4B-GGUF`.
- Loom no devuelve logprobs, por lo que la KLD en la ruta Loom no se mide; la validación de exactitud se apoya en comparación de tokens y márgenes top-2 en CPU.
- La coincidencia exacta de 0 % sobre 512 tokens de razonamiento entre dispositivos implica que no se puede esperar reproducibilidad bit a bit en cadenas largas de thinking.
- La tabla de puerta de rendimiento se midió con hrx-loom 0.2.0 y una opción (`--parameter_mode=preload`) que ya no existe en 0.3.0; la fila de puerta actual es la de 0.3.0.
- La referencia de exactitud se ejecutó sobre el paquete Q4_K_M anterior, no re-medida sobre Q8_0.
- La selección de Q8_0 se basa en un umbral interno del 95 % de coincidencia top-1; Q4_K_M (90,809 %) queda por debajo y puede degradar tareas sensibles.
- Idiomas, sesgos y riesgos de alucinación no están documentados en la información proporcionada.
- Licencias: los pesos base son Apache 2.0, los programas tienen su propia licencia (LICENSE-programs.md) y el drafter DFlash es MIT; revisar cada una antes de uso comercial.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF-loom
- Modelo base (upstream): https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Drafter DFlash: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Repositorio hrx-system (Loom): https://github.com/ROCm/hrx-system
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Créditos de programas: https://huggingface.co/loom-fun
- Issue de la puerta de exactitud: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7109544282
