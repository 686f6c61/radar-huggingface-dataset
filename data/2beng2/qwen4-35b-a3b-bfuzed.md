# 2beng2/Qwen4-35B-A3B-BFuzed

## Resumen

Qwen4-35B-A3B-BFuzed es un empaquetado de cuantización del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) para el motor de inferencia BFuzed, publicado por el usuario 2beng2. El repositorio ofrece cuatro niveles de compresión: uno sin pérdida (BFuzed16, 52,7 GB) que reproduce bit a bit los pesos BF16 oficiales, y tres niveles con pérdida (8.88, 7.89 y 6.59 bits por experto) que reducen el tamaño hasta 29,9 GB con divergencias KL medias de 0,0114 a 0,0225 frente al modelo original.

La relevancia de este empaquetado reside en que permite ejecutar un modelo MoE de 35B en una única GPU de consumo (se reportan velocidades en RTX 5090) usando RAM del sistema y SSD como niveles adicionales para los expertos, e incorpora decodificación especulativa (MTP y DFlash2) que acelera la generación sin alterar la salida. Sin embargo, los archivos solo funcionan con el motor BFuzed, cuya versión pública aún no está enlazada, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFuzed lossless (16 bits comprimidos, bit-exacto), BFuzed8.88, BFuzed7.89 y BFuzed6.59 (bits medios por experto, trellis EXL3 de ExLlamaV3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .bfuzed (formato propietario del motor BFuzed); safetensors en tags del repo; tabla de embeddings PLE en directorio `ple/` (41,0 GB); tokenizador y plantilla de chat incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El empaquetado BFuzed no modifica la arquitectura: reorganiza los pesos en un formato optimizado para su motor, con una tabla de embeddings por capa (PLE) de 41,0 GB que es obligatoria para todos los niveles. Los niveles con pérdida cuantizan los pesos de los expertos con el formato trellis EXL3 de ExLlamaV3 (licencia MIT), mientras que el nivel 16 es sin pérdida y reproduce bit a bit cada logit del checkpoint BF16 oficial. El repositorio incluye un modelo borrador DFlash2 (Qwen4-35B-A3B-Dflash2 de RadixArk, Apache 2.0) para decodificación especulativa; según el autor, tanto MTP como DFlash2 producen salidas bit-idénticas a la decodificación plana.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B; no se detallan capacidades específicas en la información disponible.
- Decodificación especulativa con MTP y con el modelo borrador DFlash2, con salida bit-idéntica a la decodificación estándar.
- Ejecución en una única GPU de consumo con niveles de memoria adicionales en RAM del sistema y SSD para los expertos.
- Verificación de integridad opcional mediante ficheros de checksum (`f16sum/`) y `SHA256SUMS.txt`.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una GPU de consumo: el nivel BFuzed6.59 (29,9 GB) permite cargar el modelo en una RTX 5090 apoyándose en RAM del sistema para los expertos no residentes en VRAM, con 254 tokens/s en decodificación plana y 392 tokens/s con DFlash2 según el autor.
- Evaluación de cuantizaciones con garantías de fidelidad: el nivel BFuzed16 permite reproducir bit a bit los logits del BF16 oficial, útil para validar pipelines de evaluación o como referencia en estudios de cuantización comparando los niveles con pérdida (KLD de 0,0114 a 0,0225).
- Generación de código asistida por decodificación especulativa: con DFlash2 se alcanzan 272-392 tokens/s en prompts cortos de código (320 tokens, greedy) en RTX 5090, adecuado para autocompletado interactivo en local.
- Servicio de chat con plantilla incluida: el repositorio incluye tokenizador y plantilla de chat en `tokenizer/`, lo que permite desplegar conversaciones multi-turno siempre que el motor BFuzed esté disponible.
- Experimentación con decodificación especulativa: el borrador DFlash2 redistribuido permite comparar MTP frente a DFlash2 manteniendo la salida bit-idéntica, útil para medir ganancias de throughput sin cambiar resultados.
- Archivado y distribución de pesos en un único formato: el layout del repositorio replica la carpeta `Models` del motor BFuzed, lo que simplifica el despliegue en entornos Windows/Linux con GPU NVIDIA sin opciones de ruta adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta velocidad de decodificación en RTX 5090 (prompt corto de código, 320 tokens, greedy):

| Nivel | Plano (tok/s) | MTP (tok/s) | DFlash2 (tok/s) | Tamano | KLD vs BFuzed16 |
|---|---|---|---|---|---|
| BFuzed16 | 198 | 244 | 272 | 52,7 GB | 0 (bit-exacto) |
| BFuzed8.88 | 226 | 283 | 325 | 40,3 GB | 0,0114 |
| BFuzed7.89 | 238 | 304 | 342 | 35,8 GB | 0,0155 |
| BFuzed6.59 | 254 | 370 | 392 | 29,9 GB | 0,0225 |

KLD: divergencia KL media por token en ventanas de WikiText frente a BFuzed16.

## Requisitos de hardware

- VRAM estimada: entre 29,9 GB (nivel 6.59) y 52,7 GB (nivel 16) para los pesos del modelo, más 41,0 GB de la tabla PLE que el autor indica como necesaria para todos los niveles; el motor puede usar RAM del sistema y SSD como niveles adicionales para los expertos.
- GPU recomendadas: el autor reporta pruebas en RTX 5090 (32 GB de VRAM); no se especifican otras GPU.
- GPU de consumo: sí, según el autor todos los niveles corren en una única GPU de consumo, con apoyo de RAM del sistema y SSD.
- Opciones de despliegue: exclusivamente el motor BFuzed (Windows/Linux, GPU NVIDIA), cuya versión pública aún no está enlazada en la model card. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 198-254 tokens/s en decodificación plana y hasta 392 tokens/s con DFlash2 en RTX 5090 (prompt corto de código, 320 tokens, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BFuzed | 35B totales / 3B activos | no disponible | 198-392 tok/s en RTX 5090 (según nivel y decodificación especulativa) | Apache 2.0 | Repo HF (0 descargas); requiere motor BFuzed no publicado |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | HF oficial |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | borrador de decodificación especulativa | no disponible | no disponible | Apache 2.0 | HF; redistribuido en `dflash2/` |

## Limitaciones y advertencias

- Dependencia total del motor BFuzed: los archivos `.bfuzed` no son cargables por vLLM, llama.cpp, Ollama ni TGI, y la release del motor no estaba enlazada en la información disponible.
- El repositorio ocupa 200,5 GB en total y la tabla PLE (41,0 GB) es obligatoria para todos los niveles, lo que eleva los requisitos de almacenamiento y memoria.
- Los niveles 8.88, 7.89 y 6.59 introducen pérdida de calidad medible (KLD de 0,0114 a 0,0225 frente al BF16); solo el nivel 16 es bit-exacto.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el formato y el motor BFuzed son de terceros y su disponibilidad futura no está garantizada.
- Repositorio sin descargas ni likes en el momento de la consulta; el autor no detalla el proceso de entrenamiento ni las capacidades del modelo base.
- No se especifican requisitos de VRAM mínimos ni compatibilidad con GPU distintas de la RTX 5090 reportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2beng2/Qwen4-35B-A3B-BFuzed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- ExLlamaV3 (formato trellis EXL3): https://github.com/turboderp-org/exllamav3
