# casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw

## Resumen
Qwen4-35B-A3B-Pumita-2.25bpw es una cuantización del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, publicada por el usuario casanovalonso. El pack Pumita reduce los pesos enrutados a 2,25 bits por peso (bpw) mediante grupos de 64 pesos en 18 bytes (incluida su escala) y una tabla circular uniforme H64 que cubre los 10.240 expertos, ocupando 8,44 GiB en pesos de expertos. El repositorio completo ocupa 50,9 GB e incluye el modelo MTP oficial, tokenizador y pesos de destino.

La propuesta es relevante porque demuestra inferencia de un MoE de 35B parámetros en una GPU de consumo AMD RX 9070 XT de 16 GiB mediante el runtime propio Caldera (HIP 7.2.1) y decodificación especulativa MTP calibrada (DFlash2). Se reportan 292,11 tok/s en decodificación streaming y una reducción de la mediana de tiempo hasta el primer token de 1.881,21 ms a 281,50 ms con prefill exacto en gfx1201. No es compatible con cargadores GGUF ni Transformers estándar: requiere el ecosistema Pumita/Caldera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen/Qwen4-35B-A3B; runtime propietario Pumita/Caldera |
| Parámetros totales | 35B (según el identificador del modelo base) |
| Parámetros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de lanzamiento usa contexto 1.024) |
| Tipos de cuantización | 2,25 bpw enrutados; grupos de 64 pesos en 18 bytes con escala; tabla circular uniforme H64 sobre 10.240 expertos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (Pumita-2.25-official-MTP.basalt) y `cal.bin` (banco de expertos de borrador calibrados, 216 MiB) |
| Tamaño del repositorio | 50,9 GB |
| Verificación | SHA-256 del modelo: `496135d9dde2ac065ca28f6be433a767fc6721ef8f6fde02d54b2e993a9e7bbf`; SHA-256 de cal.bin: `e856dc9859e2451f9de97774ed0f602357e7feac27e2094c5094b992d2345e7e` |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. Esta publicación no es un entrenamiento nuevo, sino una cuantización post-entrenamiento (relación `quantized` respecto al modelo base). El pack Pumita aplica cuantización por grupos de 64 pesos enrutados a 18 bytes por grupo, incluida la escala, y distribuye los 10.240 expertos lógicos sobre una tabla circular uniforme H64. Los pesos de los expertos ocupan 8,44 GiB. El archivo MTP incluye tokenizador, pesos de destino y una capa de borrador reconstruida a partir de Qwen en BF16; el banco `cal.bin` aporta expertos H64 de borrador calibrados sobre el pack de 2,25 bpw y probados con ambos packs (2,25 y 2,75).

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable del pack es la combinación de cuantización extrema con decodificación especulativa MTP calibrada y prefill exacto en arquitecturas AMD gfx1201, con un lector que exige los 10.240 slots lógicos de expertos y detiene la carga estricta si el presupuesto o el mapa de slots están incompletos.

## Capacidades
- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y matemáticas: evaluado con subconjunto MMLU de 8 preguntas por materia (369/456 respuestas correctas, 80,92%).
- Generación de código: 139/164 completados Python greedy en HumanEval (pass@1 de 84,76%).
- Decodificación especulativa con MTP calibrada o DFlash2, con salida greedy idéntica al modo plano en las pruebas realizadas.
- Prefill exacto opcional (`--exact-prefill`) en gfx1201 para acelerar el primer token.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso
- Generación de código en local sobre GPU de consumo: el modelo obtiene 139/164 en HumanEval y puede ejecutarse en una RX 9070 XT de 16 GiB con el runtime Caldera, lo que permite completados Python sin enviar código a servicios externos.
- Asistente de chat interactivo en estación de trabajo AMD: con DFlash2 y contexto 1.024, el primer token llega en una mediana de 281,50 ms, adecuado para conversación con baja latencia percibida.
- Servicio de inferencia con requisitos estrictos de memoria: los 8,44 GiB de pesos de expertos permiten desplegar un MoE de 35B en 16 GiB de VRAM más 32 GiB de RAM del sistema, con carga estricta que verifica la colocación completa de expertos.
- Procesamiento por lotes de prompts cortos y medianos: en 164 prompts HumanEval de 102-466 tokens, el tiempo total de solicitud pasó de 368,47 s a 83,05 s con prefill emparejado, lo que sirve para tareas de evaluación o generación masiva.
- Evaluación comparativa de cuantizaciones: el pack incluye métricas de KL y perplejidad frente a BF16 (KL 0,16817, perplejidad 4,99997), útil para investigadores que estudien el compromiso calidad/memoria en MoE.
- Experimentación con decodificación especulativa: el modo calibrado MTP eleva la decodificación de 121,03 a 243,28 tok/s y DFlash2 a 292,11 tok/s, un escenario de banco de pruebas para técnicas de speculative decoding en HIP.

## Benchmarks y rendimiento

| Modelo | bpw enrutados | KL desde BF16 (↓) | Perplejidad (↓) | HumanEval pass@1 (↑) | Subconjunto MMLU (↑) |
|---|---:|---:|---:|---:|---:|
| BF16 de referencia | 16 | 0 | 4,88856 | — | — |
| Pumita H64 (este pack) | 2,25 | 0,16817 | 4,99997 | 139/164 (84,76%) | 369/456 (80,92%) |
| Pumita D275 | 2,75 | 0,10889 | 4,97541 | 141/164 (85,98%) | 372/456 (81,58%) |
| Caldera STQ | 3,038 | 0,07902 | 4,94361 | — | 373/456 (81,80%) |

KL y perplejidad se calculan sobre 8.128 posiciones con teacher forcing; el subconjunto MMLU es zero-shot con 8 preguntas por materia; HumanEval usa completados Python greedy con los archivos reconstruidos y MTP calibrada, evaluados bajo CPython en WASI. La diferencia de 2 passes en HumanEval y 3 respuestas en MMLU entre packs Pumita se declara no concluyente. Radiance 2.6.0 reporta KL medio de 0,1566 para IQ6R, 0,1648 para IQ5R y 0,1689 para IQ8R sobre 651.762 posiciones y 223 ítems.

Rendimiento en RX 9070 XT (16 GiB), 5 tareas, media de dos procesos, excluyendo prefill, primer token y stop IDs:

| Modo | Tokens/s streaming |
|---|---:|
| Plano | 121,03 |
| MTP calibrada | 243,28 |
| DFlash2 | 292,11 |

Tiempo hasta el primer token (164 prompts HumanEval, 102-466 tokens, DFlash2, experimento de prefill emparejado): mediana de 1.881,21 ms a 281,50 ms; p95 de 3.161,84 ms a 478,94 ms; tiempo total de 368,47 s a 83,05 s. Una ejecución completa separada de la implementación publicada tardó 84,95 s con mediana de 285,35 ms y reprodujo 139/164 passes. Son tiempos en caliente que excluyen carga del modelo, tokenización y HTTP.

## Requisitos de hardware
- VRAM de inferencia: 8,44 GiB para pesos de expertos; configuración probada con RX 9070 XT de 16 GiB, 32 GiB de RAM de sistema, SSD y HIP 7.2.1.
- GPU recomendadas: no hay lista oficial; la única configuración validada es una AMD Radeon RX 9070 XT (gfx1201). La aceptación de hardware del release candidate de Windows está pendiente.
- GPU de consumo: sí cabe en la RX 9070 XT de 16 GiB con el runtime Caldera; no hay compatibilidad declarada con GGUF ni Transformers estándar, por lo que no aplican vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: compilación de Caldera con la tabla H64 fijada; launch manual con flags estrictos de colocación de expertos; DFlash2 con contexto 1.024, `--prefill 256` y `--ple-io direct`; interfaz local en `http://127.0.0.1:8080/`. El lanzador `serve_d275.py` es específico del pack 2,75 y no sirve para este.
- Latencia y throughput: ver tabla de benchmarks; decodificación DFlash2 de 292,11 tok/s y TTFT mediano de 281,50 ms en las condiciones descritas.
- Almacenamiento temporal: el camino compacto ahorra 180 MiB de almacenamiento temporal; Windows puede paginar memoria.

## Comparativa con modelos similares

| Modelo | Formato / bpw | Tamaño de pesos | Prefill y decodificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pumita 2.25 (este pack) | `.basalt`, 2,25 bpw | 8,44 GiB en expertos; repo de 50,9 GB | DFlash2 292,11 tok/s; TTFT mediano 281,50 ms | Apache 2.0 | HF + repos Pumita/Caldera |
| Pumita 2.75 | Pumita D275, 2,75 bpw | No disponible | No disponible en la información | Apache 2.0 | HF (enlazado desde la card) |
| Caldera STQ | STQ, 3,038 bpw | No disponible | No disponible | No disponible | Repos Caldera |
| Cuantizaciones Radiance IQ6R/IQ5R/IQ8R | Radiance 2.6.0 | No disponible | No disponible | No disponible | GitHub (ErikBAndersen/radiance) |

La calidad KL de Pumita 2.25 (0,16817) queda ligeramente por encima de IQ5R (0,1648) e IQ6R (0,1566) y por debajo de IQ8R (0,1689) según las cifras publicadas por Radiance 2.6.0, pero las evaluaciones no son directamente equivalentes (distinto número de posiciones y de ítems).

## Limitaciones y advertencias
- No es compatible con cargadores GGUF ni Transformers estándar; requiere el ecosistema Pumita/Caldera y compilación específica con la tabla H64 fijada.
- El release candidate de Windows (`pumita-2026.12-rc1`) tiene la aceptación de hardware pendiente; los resultados publicados provienen de builds anteriores.
- El lector estricto detiene la carga si el presupuesto o el mapa de slots no están completos; Windows puede paginar memoria, con impacto en latencia.
- La licencia Apache 2.0 cubre la publicación, pero no se detallan restricciones adicionales del modelo base en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; la evaluación MMLU es un subconjunto reutilizado de 8 preguntas por materia, insuficiente para concluir robustez general.
- La caída de perplejidad frente a BF16 (4,88856 frente a 4,99997) y el KL de 0,16817 indican degradación medible por la cuantización a 2,25 bpw.
- Las diferencias de rendimiento entre packs Pumita (2 passes HumanEval, 3 respuestas MMLU) se declaran no concluyentes; el prefill exacto aporta poco en prompts muy cortos.
- No hay información sobre idiomas soportados, longitud de contexto máxima, tool calling ni capacidades multimodales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Pack Pumita 2.75 bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Resultados de calidad y rendimiento: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-results.md
- Código del lector (Caldera): https://github.com/casanovaalonso/caldera/tree/8bfb544a6e839de7e000ea7e7fa8b2d4e48ed3a9
- Release candidate de Windows: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-release.md
- Guía de compilación en Windows: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-amd-windows.md
- Guía de MTP: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/docs/qwen4-mtp.md
- Manifiesto de prefill: https://github.com/casanovaalonso/pumita/blob/31bd12c8c38eb4ad2185c3ef4c61fd4152d5b28c/results/qwen4-caldera/prefill.json
- Radiance 2.6.0 (QWEN4-35B): https://github.com/ErikBAndersen/radiance/blob/acd90986892f8c6da16342989a24fc4850191d2a/docs/QWEN4-35B.md
