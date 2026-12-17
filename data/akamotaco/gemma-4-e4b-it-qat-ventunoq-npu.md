# akamotaco/gemma-4-E4B-it-qat-ventunoq-npu

## Resumen

`akamotaco/gemma-4-E4B-it-qat-ventunoq-npu` es un paquete de binarios precompilados para el NPU Hexagon HTP v75 de Qualcomm (SoC QCS8275, arquitectura DSP v75, 4 MB de VTCM) que permite ejecutar Gemma-4-E4B-it con cuantización QAT (quantization-aware training) sobre la placa Arduino Ventuno Q, con 14 GiB de LPDDR5-6400. El autor, akamotaco, empaqueta tanto los grafos de inferencia del modelo objetivo como el asistente oficial de Google para decodificación especulativa por Multi-Token Prediction (MTP), además de encoders multimodales (visión, vídeo y audio) ejecutados íntegramente en el NPU.

La relevancia del paquete radica en que demuestra inferencia de un modelo de 4B con contexto de 4K y 8K en hardware edge, con throughput medido en placa real: hasta 56,5 tok/s en modo MTP con contexto de 4K y 48,6 tok/s con 8K, frente a unos 11 tok/s en decodificación token a token. Incluye gestión de memoria con DMA-BUF sin copias y un cargador balanceado en tres protection domains para sortear el límite de 2 GB de VA por PD del FastRPC de QCS8275.

El repositorio (11,6 GB) se distribuye bajo Apache-2.0 y no redistribuye binarios ni cabeceras del SDK de Qualcomm: el script `runtime/build.sh` compila contra el QAIRT SDK local instalado en la placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma-4-E4B-it) con decodificación especulativa MTP; grafos QNN HTP v75 precompilados |
| Parametros totales | No disponible (modelo base Gemma-4-E4B-it; el sufijo E4B indica la variante, sin cifra exacta en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (`cl4096`) y 8.192 tokens (`cl8192`) |
| Tipos de cuantizacion | W4A16 en pesos (con `mlp_down_proj` y `lm_head` en INT8), KV cache INT8, encoders multimodales W8A16 |
| Idiomas soportados | Inglés, coreano y multilingüe (según tags del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN HTP v75 (context binaries) para NPU; pesos base en safetensors en el repo de Google |

## Arquitectura y entrenamiento

El paquete se construye sobre el par oficial de Google `gemma-4-E4B-it-qat-q4_0-unquantized` (modelo objetivo) y `gemma-4-E4B-it-qat-q4_0-unquantized-assistant` (asistente MTP). La cuantización es QAT, es decir, entrenada con conciencia de cuantización, lo que reduce la pérdida de calidad respecto a cuantización post-entrenamiento. Los pesos se almacenan en W4A16, con `mlp_down_proj` y `lm_head` mantenidos en INT8, y la KV cache en INT8 con la operación KV Concat fijada a INT8 para evitar spill en la VTCM.

Cada contexto (4K y 8K) se compila como un bundle de tres grafos que comparten pesos: `AR-128` para prefill, `AR-8` para verificación MTP y `AR-1` como respaldo de decodificación token a token. El asistente MTP se ejecuta en los cuatro núcleos Cortex-A78C (ARM64 NEON `SDOT` con OpenMP, `libmtp_assistant.so`), con un coste de 7,2–8,0 ms por borrador de 7 tokens, mientras el NPU verifica 8 tokens en 88,8 ms (4K) o 113,6 ms (8K). La decodificación especulativa se verificó como matemáticamente sin pérdida: coincidencia exacta 4/4 entre `AR-8 k=0` y `AR-8 MTP k=7` en QA en inglés, QA en coreano, código Python y matemáticas, tanto en 4K como en 8K.

Los encoders multimodales se compilan también para HTP v75 en W8A16: visión (`gemma4_e4b_vision_w8a16.bin`, 250,2 MB) y audio (`gemma4_e4b_audio_w8a16.bin`, 356,6 MB). El preprocesado se hace con NumPy puro, Pillow y la librería estándar `wave`, sin PyTorch en dispositivo, y la codificación se aísla en un subproceso previo al LLM para evitar contención en los tres PD de FastRPC.

## Capacidades

- Generación de texto en inglés, coreano y multilingüe.
- Razonamiento paso a paso y matemáticas (verificado en pruebas de decodificación especulativa).
- Generación de código Python.
- Generación de JSON estructurado.
- Comprensión de imágenes (encoder de visión en NPU, `vis280` en 550 ms, coseno 0,9992 frente a FP32).
- Comprensión de vídeo multifotograma (`vis70` a 178 ms por fotograma).
- Comprensión de audio y voz (`aud10s`/`aud30s`, 7,34 s de habla en 69,0 ms, 106× tiempo real, coseno 0,9945 frente a FP32).
- Decodificación especulativa con asistente MTP oficial de Google, con coincidencia exacta verificada.
- Contexto largo verificado en hardware: prueba needle-in-a-haystack con 4.491 tokens en 8K superada.
- Ejecución íntegra en NPU Hexagon HTP v75 con gestión de memoria DMA-BUF sin copias.

## Casos de uso

- Asistente de voz en dispositivo edge: el encoder de audio procesa 7,34 s de habla en 69 ms (106× tiempo real) y el LLM responde con contexto de 4K u 8K, lo que permite conversaciones multi-turno locales sin nube en la Arduino Ventuno Q.
- Análisis de vídeo en el borde: el encoder de vídeo procesa fotogramas a 178 ms cada uno y el modelo genera descripciones o respuestas sobre secuencias, útil en inspección industrial o vigilancia con privacidad local.
- Generación de código asistida en placa: con 50,45 tok/s en 4K y coincidencia exacta verificada en Python, es viable como copiloto local en entornos sin conectividad.
- Razonamiento matemático paso a paso: 56,47 tok/s en 4K con MTP y coincidencia exacta, adecuado para tutoría o resolución de problemas en dispositivos educativos.
- Generación de JSON para integración con servicios: 33,07 tok/s en 4K y 29,12 tok/s en 8K, con salida estructurada para pipelines de automatización.
- Procesamiento de documentos largos: el contexto de 8K verificado con needle-in-a-haystack (4.491 tokens) permite resumir o responder preguntas sobre contratos, informes o registros extensos en local.
- QA multilingüe inglés-coreano: 24,59 tok/s en inglés y 23,57 tok/s en coreano en 4K, para atención al cliente bilingüe en el borde.

## Benchmarks y rendimiento

Medidos en Arduino Ventuno Q (QCS8275, HTP v75 en modo BURST, 14 GiB LPDDR5-6400, QAIRT 2.49.0.260730, `OMP_NUM_THREADS=4`, núcleos Cortex-A78C 0-3):

| Tarea | 4K single-token | 4K MTP wall | 4K MTP NPU puro | 4K τ | 8K MTP wall | 8K MTP NPU puro | 8K τ | Coincidencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| QA EN | 10,89 tok/s | 24,59 tok/s | 27,70 tok/s | 2,73 | 18,79 tok/s | 20,31 tok/s | 2,56 | 100% exacta |
| QA KO | 10,99 tok/s | 23,57 tok/s | 26,60 tok/s | 2,42 | 19,10 tok/s | 20,64 tok/s | 2,42 | 100% exacta |
| Explicación técnica | — | 24,64 tok/s | 27,56 tok/s | 2,63 | 20,68 tok/s | 22,36 tok/s | 2,73 | — |
| Generación JSON | — | 33,07 tok/s | 36,84 tok/s | 3,32 | 29,12 tok/s | 31,48 tok/s | 3,62 | — |
| Código Python | 11,08 tok/s | 50,45 tok/s | 56,52 tok/s | 5,00 | 36,69 tok/s | 39,63 tok/s | 4,57 | 100% exacta |
| Matemáticas paso a paso | 11,14 tok/s | 56,47 tok/s | 62,74 tok/s | 5,59 | 48,61 tok/s | 52,47 tok/s | 5,94 | 100% exacta |
| Media 6 dominios | 11,03 tok/s | 35,47 tok/s | 39,66 tok/s | 3,61 | 28,83 tok/s | 31,15 tok/s | 3,64 | 4/4 PASS |

Otros datos de rendimiento:

| Métrica | 4K | 8K |
|---|---:|---:|
| Binarios de contexto (12 partes, 3 grafos) | 3,339 GB | 3,342 GB |
| Carga en frío / en caliente | 8,1 s / 2,0–5,9 s | 7,3 s / 5,8 s |
| Prefill NPU puro (SWA >512, 643 tokens) | 1.145,6 tok/s | — |
| Prefill NPU puro (needle 8K, 4.491 tokens) | — | 1.216,4 tok/s |
| Asignación DMA-BUF compartida | 346 bufs (167,4 MB) | 346 bufs |

## Requisitos de hardware

- Hardware objetivo: Arduino Ventuno Q con SoC Qualcomm QCS8275, Hexagon HTP v75, 14 GiB LPDDR5-6400 y Linux 6.8.0-1090-qcom.
- VRAM/RAM: el repositorio ocupa 11,6 GB; cada bundle de contexto pesa 3,339 GB (4K) o 3,342 GB (8K). La memoria se gestiona en tres protection domains (PD0 1,09 GB, PD1 1,07 GB, PD2 1,38 GB) para respetar el límite de 2 GB de VA por PD de FastRPC.
- No es ejecutable en GPU convencional (A100, H100, RTX 4090): los binarios son específicos de QNN HTP v75 (`soc_model=82`, `dsp_arch=v75`, `vtcm_mb=4`).
- CPUs: 4× Cortex-A78C para el asistente MTP (`OMP_NUM_THREADS=4`, `OMP_WAIT_POLICY=ACTIVE`, afinidad a CPU 0-3).
- Despliegue: runtime C++/Python propio del repositorio con carga sin copias vía DMA-BUF; requiere el QAIRT SDK 2.49.0.260730 instalado localmente en la placa para compilar con `runtime/build.sh`.
- Latencia: 88,8 ms por paso de verificación de 8 tokens en 4K y 113,6 ms en 8K; 7,2–8,0 ms por borrador de 7 tokens del asistente.
- Throughput: 35,47 tok/s de media en 4K y 28,83 tok/s en 8K con MTP; 11,03 tok/s en modo single-token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-qat-ventunoq-npu (este) | No disponible (variante E4B) | 4K / 8K | 35,47 tok/s (4K MTP), 28,83 tok/s (8K MTP) en Ventuno Q | Apache-2.0 | Hugging Face, binarios QNN HTP v75 |
| akamotaco/gemma-4-E2B-it-qat-ventunoq-npu | No disponible (variante E2B) | 4K / 8K | 48,2 tok/s (4K), 37,3 tok/s (8K) en Ventuno Q | Apache-2.0 | Hugging Face, binarios QNN HTP v75 |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | No disponible (variante E4B) | No disponible | No disponible (modelo base sin compilación NPU) | Apache-2.0 | Hugging Face, safetensors |

## Limitaciones y advertencias

- Dependencia estricta de hardware: los binarios solo funcionan en QCS8275 con HTP v75 y VTCM de 4 MB; no son portables a otros NPU ni a GPU.
- El repositorio no redistribuye binarios ni cabeceras de Qualcomm; es obligatorio disponer del QAIRT SDK local en la placa para compilar el runtime.
- La cuantización W4A16 con KV cache INT8 introduce una pérdida de precisión no cuantificada frente al modelo en punto flotante; solo se reporta la coincidencia exacta de la decodificación especulativa, no métricas de calidad (MMLU, HumanEval, GSM8K) frente al modelo original.
- El contexto máximo es de 8.192 tokens; tareas que requieran ventanas mayores no son viables en esta configuración.
- Idiomas verificados en benchmarks: inglés y coreano; el resto de idiomas multilingües no tiene mediciones publicadas.
- No se han publicado métricas de sesgo, alucinación ni evaluación de seguridad en la información disponible.
- El modelo base es de tipo instruct; el uso en producción debe considerar las limitaciones habituales de modelos de 4B en tareas de razonamiento complejo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu
- README en coreano: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu/blob/main/README_ko.md
- Modelo hermano E2B: https://huggingface.co/akamotaco/gemma-4-E2B-it-qat-ventunoq-npu
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Asistente MTP: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Suite de evaluación: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu/blob/main/runtime/qa_suite.py
