# 1bit-MONSTER/Qwen3.5-4B-GGUF-loom

## Resumen

Qwen3.5-4B-GGUF-loom es un paquete de despliegue (una "carta Loom": programas `.loom` y un fichero `model.json`) publicado por 1bit-MONSTER para ejecutar el modelo Qwen3.5-4B, en su cuantización GGUF Q6_K, sobre GPUs AMD mediante el runtime HRX/Loom. No contiene pesos propios: los pesos se descargan del repositorio upstream `unsloth/Qwen3.5-4B-GGUF` en una revisión fijada y con verificación sha256, junto con un borrador especulativo DFlash de `magnitudedev` para decodificación drafted.

El interés del paquete es que convierte a Qwen3.5-4B (modelo base de ~4.000 millones de parámetros, multimodal dado que el upstream publica proyector `mmproj-F16.gguf`) en un objetivo directamente arrancable con `hrx-loom 0.3.0` en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con métricas propias de velocidad y de fidelidad de cuantización frente a BF16.

Destaca por su metodológica explícita: el autor publica una "escalera medida" de cuantizaciones según KLD y coincidencia de top-1 frente al BF16 de referencia, y elige la cuantización más pequeña que supera un umbral del 95 % de mismo top-1. La Q6_K seleccionada logra 96,814 ± 0,275 %, por encima de Q4_K_XL (93,21 %). La licencia es Apache 2.0 y la disponibilidad queda restringida en la práctica al hardware indicado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (modelo base de la familia Qwen3.5; transformer causal con atención, multicapacidad multimodal vía `mmproj`) |
| Parametros totales | ~4.000 millones (indicado por la denominación 4B; cifra exacta no disponible) |
| Parametros activos | no aplica (no se indica que sea MoE; dato no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; la carta fija Q6_K (3,53 GB) como principal; se citan además BF16 (8,42 GB), Q8_0 (4,48 GB) y UD-Q4_K_XL (2,91 GB) en la escalera medida |
| Idiomas soportados | no disponibles en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no incluidos en el repositorio; descarga desde `unsloth/Qwen3.5-4B-GGUF` revisión `e87f1764`) |

## Arquitectura y entrenamiento

La carta no describe la arquitectura del modelo base ni su proceso de entrenamiento; se limita a empaquetar un GGUF ya existente. Lo que sí documenta con detalle es el procedimiento de validación de la cuantización: frente a la referencia `Qwen3.5-4B-BF16.gguf` (PPL 10,9758 ± 0,48056), se midió divergencia KL por token y coincidencia de top-1 con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw`.

La innovación relevante del paquete es la decodificación especulativa: el runtime puede cargar como drafter `Qwen3.5-4B-DFlash-Q8_0.gguf` de `magnitudedev/Qwen3.5-4B-DFlash-GGUF` (revisión `0094e74a`) con profundidad 3, lo que eleva el throughput de decodificación de 51,47 a 80,26 tok/s medidos en Q6_K. También existe una puerta de validación ("gate") de precisión que compara la ruta Loom con la ruta llama.cpp de referencia, incluyendo el texto de razonamiento.

## Capacidades

- Generación de texto y modo pensamiento ("thinking"), con contenido de razonamiento emitido en `reasoning_content`; la carta menciona expresamente pruebas con thinking activado y desactivado.
- Capacidades multimodales: el upstream de la misma revisión publica `mmproj-F16.gguf`, que la carta declara compatible, aunque no forma parte del paquete.
- Decodificación especulativa mediante drafter DFlash (profundidad 3) para acelerar la generación en el runtime Loom.
- Servicio de inferencia con prefijo de chat (`--preset=chat`) mediante `loom-serve`, con bloques de "usage" para contar tokens.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agentes y razonamiento multi-paso: no disponibles (no se documenta).
- Idiomas: no disponibles.

## Casos de uso

- Despliegue local en un equipo con AMD Ryzen AI Max+ 395 (Strix Halo): `loom-fetch` descarga y verifica los pesos y `loom-serve` arranca el servicio con backend amdgpu (`--device=amdgpu:// --pool_backing=fixed`), sin necesidad de configurar llama.cpp a mano.
- Servicio de chat interactivo a baja latencia: en Q6_K con drafter, el modelo entrega ~80 tok/s de decodificación (77,96 tok/s tras un prompt de ~2k tokens) y ~2.800 tok/s de prefill, suficiente para conversaciones asistidas por IA en local.
- Inferencia de lotes con prompts largos: el prefill de 2.800-2.864 tok/s (~2k tokens) hace viable resumir o analizar documentos de varios miles de tokens en un único equipo de escritorio con GPU integrada.
- Validación de cuantizaciones para ingeniería de modelos: la escalera KLD/top-1 publicada sirve como referencia para elegir entre Q6_K, Q8_0 y UD-Q4_K_XL según el presupuesto de 2,91 a 4,48 GB de disco y el umbral de fidelidad exigido.
- Integración en pipelines de benchmark reproducibles: el pin de revisión y los sha256 permiten reproducir comparativas de rendimiento (perf.py) y de precisión (gate engine#3158) en entornos controlados.
- Asistente de código o texto en local con presupuesto de memoria contenido: con 3,53 GB en Q6_K el modelo cabe en memoria unificada de un mini-PC y libera VRAM/disco frente a Q8_0 (4,48 GB) con una pérdida de coincidencia top-1 de 1,6 puntos porcentuales.
- Base para despliegue multimodal experimental: cargando el `mmproj-F16.gguf` del upstream se habilita el procesamiento de imagen junto al texto, aunque el autor no certifica este camino en la carta.

## Benchmarks y rendimiento

Escalera de cuantización medida frente a BF16 (wikitext-2-raw, 16 × 512 tokens):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| `Qwen3.5-4B-BF16.gguf` (referencia) | 8,42 GB | 0,0000 | 100,00 % |
| `Qwen3.5-4B-Q6_K.gguf` (esta carta) | 3,53 GB | 0,004362 | 96,814 ± 0,275 % |
| `Qwen3.5-4B-Q8_0.gguf` | 4,48 GB | 0,0011 | 98,43 ± 0,20 % |
| `Qwen3.5-4B-UD-Q4_K_XL.gguf` | 2,91 GB | 0,0168 | 93,21 ± 0,39 % (bajo el umbral del 95 %) |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151):

| Paquete | Modo | Decode tok/s (300 tok) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q6_K (esta carta) | drafted (DFlash, profundidad 3) | 80,26 | 77,96 | 2.800,3 | 2.812,6 |
| Q6_K (esta carta) | sin drafter (profundidad 0) | 51,47 | 48,88 | 2.810,4 | 2.864,1 |
| Q8_0 | drafted (DFlash, profundidad 3) | 75,50 | 69,48 | 2.828,9 | 3.009,0 |
| Q8_0 | sin drafter (profundidad 0) | 46,37 | 45,31 | 3.063,1 | 3.128,9 |

Precisión en la puerta engine#3158 (greedy, thinking activado, 512 tokens × 8 prompts, comparando también el razonamiento): la carta registra 0,0 % frente al 25,0 % de la ruta de referencia; ignorando un salto de línea final que `loom-serve` conserva en `reasoning_content` y llama.cpp elimina (engine#3433), la tasa es del 37,5 % frente al 25,0 %, con los otros cinco desgloses casi empatados (0,065-0,397 nats). La referencia es el mismo tipo de fichero en Q4_K_XL (sha256 `b252c561…`) por la ruta llama.cpp. KLD en la ruta Loom no se mide porque Loom no devuelve logprobs.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para Qwen3.5-4B.

## Requisitos de hardware

- VRAM/memoria: los pesos Q6_K ocupan 3,53 GB en disco; la carta no publica consumo pico de memoria, pero el modelo cabe holgadamente en la memoria unificada de un Ryzen AI Max+ 395.
- GPU soportada: el autor indica expresamente que el paquete está restringido a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el dispositivo `amdgpu://`. No se documenta soporte para otras GPUs.
- GPU consumer NVIDIA/AMD discreta: no soportada en esta carta; no obstante, los pesos GGUF subyacentes pueden ejecutarse con llama.cpp en cualquier hardware compatible con ese formato, aunque eso queda fuera del alcance del paquete Loom.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (`--preset=chat --device=amdgpu:// --pool_backing=fixed`). Fallback documentado: la ruta GGUF estándar (llama.cpp).
- Latencia y throughput: ~80,26 tok/s de decodificación con drafter y ~51,47 tok/s sin él (Q6_K, 300 tokens); prefill de ~2.800-2.864 tok/s. La carta indica además un gate de velocidad mediante "1bit serve" (4 rondas intercaladas, con streaming) cuyo detalle queda truncado en la información disponible.

## Comparativa con modelos similares

No hay modelos alternativos con datos comparables en la información disponible; la comparación más cercana es interna al propio paquete:

| Variante | Tamano | KLD vs BF16 | Mismo top-1 | Decode drafted (tok/s) | Licencia |
|---|---|---|---|---|---|
| Q6_K (esta carta) | 3,53 GB | 0,004362 | 96,814 ± 0,275 % | 80,26 | Apache 2.0 |
| Q8_0 | 4,48 GB | 0,0011 | 98,43 ± 0,20 % | 75,50 | Apache 2.0 |
| UD-Q4_K_XL | 2,91 GB | 0,0168 | 93,21 ± 0,39 % | no disponible | Apache 2.0 |
| BF16 (referencia) | 8,42 GB | 0,0000 | 100,00 % | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Alcance de hardware muy restringido: el autor limita explícitamente el paquete a AMD Ryzen AI Max+ 395 (gfx1151); en otras plataformas no hay garantía de funcionamiento con `loom-serve`.
- No contiene pesos: el repositorio solo incluye programas `.loom` y `model.json`; la inferencia exige descargar (y verificar) los GGUF desde el upstream y, opcionalmente, el drafter y el proyector multimodal.
- Fidelidad de cuantización: Q6_K mantiene un 96,814 % de mismo top-1, pero pierde ~3,2 puntos porcentuales frente a BF16; Q4_K_XL cae al 93,21 % y queda fuera del umbral del 95 % del autor.
- Contenido de razonamiento: `loom-serve` conserva un salto de línea final en `reasoning_content` que llama.cpp elimina, lo que afecta a comparaciones automáticas de precisión (engine#3433); conviene normalizar espacios antes de evaluar.
- Sin métricas de logprobs en la ruta Loom: no es posible medir KLD directamente con el runtime Loom, solo con llama.cpp en CPU.
- Alucinación, sesgos y calidad lingüística: no se documenta ningún análisis en la model card; son riesgos no evaluados por el autor del paquete.
- Soporte multilingüe, tool calling y agentes: no documentados, por lo que no deben asumirse en producción.
- Restricciones de licencia: Apache 2.0 tanto en los pesos como en el paquete del drafter; los programas `.loom` tienen licencia propia (`LICENSE-programs.md`), que conviene revisar antes de redistribuir.
- El modelo base es Qwen3.5-4B empaquetado por un tercero no oficial (1bit-MONSTER); para uso en producción conviene auditar el forge de descarga y los sha256 fijados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.5-4B-GGUF-loom
- Modelo base / upstream GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Runtime HRX/Loom (ROCm): https://github.com/ROCm/hrx-system
- Cartas y herramientas del autor original: https://huggingface.co/loom-fun
- Colección de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Issue del gate de precisión engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7115828650
