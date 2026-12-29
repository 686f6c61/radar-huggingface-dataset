# 1bit-MONSTER/minicpm-o-2.6-vision-loom

## Resumen

MiniCPM-o-2_6 es un modelo multimodal de 7.6B parmetros desarrollado por OpenBMB, base de este paquete. La ficha que nos ocupa es `1bit-MONSTER/minicpm-o-2.6-vision-loom`, un empaquetado Loom (programas `.loom` y `model.json`) generado por 1bit-MONSTER sobre el checkpoint GGUF sin modificar `OpenBMB/MiniCPM-o-2_6-gguf`, en concreto sobre la cuantizacin `Model-7.6B-Q8_0.gguf`.

El paquete resuelve la ejecucin de MiniCPM-o-2_6 en GPUs integradas AMD mediante el runtime Loom (`hrx-loom`) en lugar de llama.cpp ROCm. Se gener en un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con el flujo `loom-skills` y expone un servidor compatible con `/v1/chat/completions`.

La relevancia principal es la metodologa de seleccin de cuantizacin: el autor aplica el criterio de la cuantizacin ms pequea que supera el umbral del 95 % de coincidencia de token top-1 frente a F16, lo que le lleva a elegir Q8_0 (98.19 0.21 %) y descartar Q6_K, Q5_K_M, Q4_K_M y Q3_K_M. Adems reporta comparativas de rendimiento frente a llama.cpp ROCm en el mismo equipo, con mejoras de hasta +110 % en prefill de 16k tokens.

## Especificaciones tcnicas

| Parmetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parmetros totales | 7.6B (segun nombre de fichero `Model-7.6B-*.gguf`) |
| Parmetros activos | no disponible |
| Longitud de contexto | 32k (referenciado en las pruebas de rendimiento; no se especifica lmite mximo) |
| Tipos de cuantizacion | Q8_0 (paquete principal, 8.10 GB), F16 (referencia, 15.23 GB), Q6_K (6.25 GB), Q5_K_M (5.44 GB), Q4_K_M (4.68 GB), Q3_K_M (3.80 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se proporciona informacin sobre la arquitectura interna del modelo base en la documentacin disponible. La model card solo describe el artefacto de empaquetado: un directorio Loom con programas `.loom`, un `model.json` y los ficheros GGUF sin modificar del checkpoint `OpenBMB/MiniCPM-o-2_6-gguf` (`Model-7.6B-Q8_0.gguf`, sha256 `b13bd996...`).

El punto tcnico destacable es el proceso de seleccin de cuantizacin medido el 16-12-2026 con `llama-perplexity --kl-divergence` de un fork de llama.cpp en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. La referencia es `Model-7.6B-F16.gguf` (PPL 9.4906 0.39289). El modelo no incluye cabeza MTP ni drafter, por lo que no hay decodificacin especulativa en ninguna de las mediciones. El runtime Loom se ejecuta con espera activa de finalizaciones (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacin de texto conversacional va API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades de visin: la model card describe el paquete como "MiniCPM-o-2_6 (Q8_0)" y el repositorio se denomina `vision-loom`, pero no se detalla la interfaz de visin en el servidor Loom.
- inferencia multimodal derivada del modelo base MiniCPM-o-2_6 (audio y visin en el modelo original), sin documentacin especfica del empaquetado.
- No hay evidencia en la documentacin de soporte de tool calling, agentes, thinking mode ni razonamiento multi-paso.
- Multilingismo: no disponible.

## Casos de uso

- Servicio de chat self-hosted en hardware AMD Strix Halo: el paquete arranca con `loom-serve` y expone un endpoint compatible con OpenAI, sirviendo un mdelo de 7.6B en una GPU integrada con 28-46 tokens/s de decodificacin, adecuado para uso personal o peque os equipos.
- Procesado de documentos de hasta 32k tokens: las pruebas de prefill muestran 1.133 tokens/s a 32k en Loom, lo que permite ingerir documentos largos en unos segundos por peticin.
- Despliegue con alta concurrencia moderada: 4 streams simultneos con 176.8 tokens/s agregados, til para atender a varios usuarios en local.
- Evaluacin de cuantizaciones: el paquete incluye la escalera completa de KLD y coincidencia top-1, util para decidir qu cuantizacin usar en despliegues con restricciones de memoria.
- Integracin como backend en aplicaciones existentes basadas en API OpenAI: la compatibilidad con `/v1/chat/completions` permite reapuntar clientes sin cambio de cdigo.
- Inferencia batch offline de prompts de hasta 2k tokens: con 1953 tokens/s de prefill y 27-28 tokens/s de decodificacin, sirve para procesar lotes peque os en local.
- Referencia para desarrolladores de runtimes AMD: el paquete se usa como caso de prueba de Loom frente a llama.cpp ROCm, con cifras medibles reproducibles.

## Benchmarks y rendimiento

### Rendimiento del paquete Q8_0 (medido el 18-12-2026, loom-benchmark `perf.py`, AMD Ryzen AI Max+ 395 / Radeon 8060S)

| Mtrica | Valor |
|---|---|
| Decodificacin tok/s (300 tokens, greedy, sin drafter) | 28.31 |
| Decodificacin tok/s tras prompt de ~2k (256 tokens) | 27.34 |
| Prefill tok/s (~1k) | 1953.2 |
| Prefill tok/s (~2k) | 1954.8 |

### Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete Q4_K_M anterior, no re-medida en Q8_0)

| Mtrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decodificacin tok/s, prompt corto | 46.3 | 46.9 | +1 % | 52.2 | 90 % |
| Decodificacin tok/s, contexto 2k | 36.8 | 44.1 | +20 % | 50.8 | 87 % |
| Decodificacin tok/s, contexto 32k | 20.8 | 33.2 | +60 % | 36.7 | 90 % |
| Prefill tok/s, documento 1k | 1176.0 | 1925.9 | +64 % | 3305.3 | 58 % |
| Prefill tok/s, documento 2k | 1078.2 | 1923.4 | +78 % | 3256.0 | 59 % |
| Prefill tok/s, documento 8k | 963.0 | 1801.1 | +87 % | 2988.5 | 60 % |
| Prefill tok/s, documento 16k | 765.4 | 1607.1 | +110 % | 2693.4 | 60 % |
| Prefill tok/s, documento 32k | 558.0 | 1133.0 | +103 % | 2249.3 | 50 % |
| 4 streams, decodificacin agregada tok/s | 141.0 | 176.8 | +25 % | 206.2 | 86 % |
| Decodificacin especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

### Fidelidad de cuantizacin frente a F16

| Fichero | Tama o | KLD medio vs F16 | Top-1 coincidente |
|---|---|---|---|
| `Model-7.6B-F16.gguf` (referencia) | 15.23 GB | 0.0000 | 100.00 % |
| `Model-7.6B-Q8_0.gguf` (paquete) | 8.10 GB | 0.0011 | 98.19 0.21 % |
| `Model-7.6B-Q6_K.gguf` | 6.25 GB | 0.0080 | 94.78 0.35 % |
| `Model-7.6B-Q5_K_M.gguf` | 5.44 GB | 0.0115 | 93.92 0.37 % |
| `Model-7.6B-Q4_K_M.gguf` (paquete anterior) | 4.68 GB | 0.0266 | 91.69 0.43 % |
| `Model-7.6B-F16-local-Q3_K_M.gguf` | 3.80 GB | 0.0757 | 85.86 0.55 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacin disponible.

## Requisitos de hardware

- VRAM estimada: 8.10 GB para el paquete Q8_0; 4.68 GB para Q4_K_M; hasta 15.23 GB para F16.
- Equipo de referencia validado: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), con memoria unificada; no hay requisitos mnimos documentados.
- GPU compatibles declaradas: AMD Strix Halo (etiqueta `strix-halo`); no se documenta soporte de NVIDIA ni Apple Silicon para este paquete, aunque el GGUF subyacente es portable.
- Compatibilidad con GPU de consumo: no disponible. El empaquetado est dirigido a AMD gfx1151; el formato GGUF de origen permitira usarlo con llama.cpp en otras plataformas, pero no hay mediciones.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`. El GGUF original tambin se puede servir con llama.cpp ROCm, que es la base de la comparativa.
- Latencia y throughput: 28.31 tokens/s de decodificacin (prompt corto, Q8_0), 1953 tokens/s de prefill a ~1k, 176.8 tokens/s agregados con 4 streams (esta ltima cifra sobre Q4_K_M). En la comparativa Q4_K_M, el 90 % del roofline en decodificacin a corto y 32k contexto, y 50-60 % en prefill.

## Comparativa con modelos similares

| Modelo | Parmetros | Contexto | Rendimiento tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/minicpm-o-2.6-vision-loom` (este) | 7.6B | 32k (referenciado) | Sin benchmarks de tareas; 28.3 tok/s Q8_0 | Apache 2.0 | Loom (GGUF empaquetado) |
| `OpenBMB/MiniCPM-o-2_6-gguf` | 7.6B | no disponible en esta ficha | Sin datos en esta ficha | Apache 2.0 | GGUF para llama.cpp/varios |
| `Model-7.6B-Q4_K_M.gguf` (paquete anterior del mismo autor) | 7.6B | no disponible | 91.69 % top-1 vs F16; 46.9 tok/s decode | Apache 2.0 | Loom |

No se dispone de datos de modelos comparables externos al lote de cuantizaciones del mismo modelo base en la informacin proporcionada.

## Limitaciones y advertencias

- El paquete es solo un empaquetado Loom: no incluida informacin sobre sesgos del modelo base, alineamiento, composicin del dataset ni lmites lingsticos; esa informacin debe consultarse en la model card de OpenBMB.
- Sin resultados de benchmarks de tareas: no es posible evaluar calidad en MMLU, razonamiento, cdigo o visin a partir de esta ficha.
- Riesgo de alucinacin no evaluado en la documentacin proporcionada.
- La tabla comparativa principal con llama.cpp se midi sobre el paquete Q4_K_M anterior y no se ha re-medido en Q8_0; no deben extrapolarse esos mrgenes al paquete actual.
- Las mediciones de rendimiento corresponden a una sola sesin (mediana de 1) y a un nico equipo (Strix Halo, gfx1151); la reproducibilidad en otro hardware no est verificada.
- El servidor Loom usa espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras la GPU trabaja; no es adecuado en equipos con CPU saturada o en entornos con restricciones de consumo.
- Sin soporte de decodificacin especulativa para este modelo (no hay cabeza MTP ni drafter), lo que lmite el throughput de decodificacin.
- La licencia Apache 2.0 permite uso comercial, pero dicha licencia corresponde al repositorio del paquete; el modelo base `OpenBMB/MiniCPM-o-2_6` debe revisarse por separado.
- El repo tiene muy poca traccin (347 descargas, 1 like) y fue actualizado en diciembre de 2026; conviene validar la cadena de suministro y los hashes SHA256 antes de usarlo en produccin.
- Contexto mximo real no documentado explcitamente; las pruebas llegan a 32k.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-2.6-vision-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-o-2_6-gguf
- Loom / hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web de Loom: https://loom-fun.github.io/loom-dev/
