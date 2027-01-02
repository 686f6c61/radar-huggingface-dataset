# 1337Hero/muse-glimmer-1.5-30b-iq8r-radiance

## Resumen
Muse Glimmer 1.5 30B es un modelo multimodal de visión (image-text-to-text) desarrollado por Meta Superintelligence Labs, con 29,6B de parámetros densos en el tronco de lenguaje y aproximadamente 1,8B adicionales en la torre de visión. Esta ficha corresponde a la variante cuantizada publicada por 1337Hero bajo el formato `.rad` del motor de inferencia **radiance**, diseñado específicamente para GPUs AMD RDNA4 (gfx1201) con ROCm, e integra además un drafter de decodificación especulativa (DFlash2) del propio autor del modelo base.

La relevancia de esta publicación es doble: por un lado, demuestra un flujo práctico de cuantización en dos niveles (IQ8R rotado en int8 e IQ4R-V4 con trellis computado de 4 bits y GPTQ) para hardware AMD consumer y profesional; por otro, el contenedor IQ4R-V4 consigue hasta un 45% más de velocidad de decodificación que el IQ8R con una penalización de calidad acotada (2,3× el KL frente a BF16). El contexto declarado es de 1.048.576 tokens, lo que lo convierte en un candidato para tareas de contexto largo sobre dos tarjetas de 32 GiB.

Se distribuye bajo licencia Apache 2.0 y se sirve con `tp: 2`, caché KV de i8 y torre de visión en RAM del host, un despliegue pensado para 2× AMD Radeon AI PRO R9700.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `museglimmer`: transformer denso de 52 capas (39 con sliding window de 2048 y 13 de atención completa NoPE), GQA con 32 cabezas Q y 2 cabezas KV, head_dim 128, SwiGLU 19.968, vocabulario 202.048; torre de visión ViT-G/14 con ventana (50 capas, ancho 1536, patch 14, merge 2); drafter DFlash2DraftModel de 5 capas |
| Parámetros totales | 29,6B densos en el tronco + aproximadamente 1,8B de visión |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | IQ8R (int8 rotado con Hadamard `fwht128`, round-to-nearest con búsqueda de escala), IQ4R-V4 (trellis computado de 4 bits con `tcq=16`, GPTQ con Hessianos de calibración, rotación `fwht128`), `attn_output` en u5, `output.weight` en int8, drafter con atención/fc u4, FFN u3 y cabeza u2; embeddings, torre de visión, proyector, tablas del selector, convoluciones y normas en bf16; caché KV en i8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (motor radiance 2.14.0): `muse-glimmer-1.5-30b-iq8r-df2.rad` (34,04 GiB) y `muse-glimmer-1.5-30b-iq4r-df2.rad` (21,00 GiB); 1.261 tensores en total por contenedor (397 cuantizados, 864 en bf16) |

## Arquitectura y entrenamiento
El tronco es un transformer denso de 29,6B parámetros con una mezcla de atención deslizante (39 capas con ventana de 2048 tokens) y atención completa sin posicionales explícitos NoPE (13 capas), lo que permite extender la ventana a 1.048.576 tokens sin reentrenamiento de RoPE. Usa GQA con 32 cabezas de consulta y 2 de clave/valor, `head_dim` de 128, FFN SwiGLU con dimensión intermedia de 19.968 y un vocabulario de 202.048 tokens. La torre visual es un ViT-G/14 con atención por ventanas, 50 capas, ancho 1536, patch de 14 y fusión 2×2, con proyector hacia el espacio del tronco y entrada de vídeo.

Sobre el tronco se acopla un drafter DFlash2 (`Muse-Glimmer-1.5-30B-assistant`) de difusión en bloque, con 5 capas, dimensión oculta de 6656, que lee activaciones de las capas 1, 13, 25, 37 y 49 del modelo objetivo y propone 15 tokens por pasada de bloque. El drafter se mantiene en int8 rotado en ambos contenedores, con la cabeza de borrador en u2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La cuantización sí está documentada con detalle: en IQ8R se aplica rotación Hadamard `fwht128` a todas las capas lineales del tronco y del drafter con error relativo Frobenius peor caso de ±7e-3 por tensor; en IQ4R-V4 se usa un trellis computado de 16 bits por peso, ajustado con GPTQ en orden de columna contra Hessianos registrados sobre este mismo modelo, con error medio de 7,9e-2 y un enfriamiento explícito en `attn_output` (una capa de bits más ancha, u5). En ambos casos se dejan 864 tensores sin cuantizar para evitar pérdidas en embeddings, visión y normas.

## Capacidades
- Generación de texto, razonamiento y matemáticas en modo de pensamiento configurable (`low`, `medium`, `high`, `xhigh`); la plantilla mapea "off" al nivel más bajo, por lo que el razonamiento está siempre activo.
- Entrada multimodal de imagen y vídeo además de texto, con codificación visual en ViT-G/14 y proyector propio.
- Tool calling / function calling soportado por el modelo objetivo.
- Razonamiento multi-paso y soporte de agentes, con decodificación especulativa de 15 tokens por bloque que acelera la generación autoregresiva.
- Conversaciones multi-turno con ventana de 1.048.576 tokens para contexto extremadamente largo.
- Cumplimiento ligero: las plantillas y configuraciones se distribuyen dentro del repositorio (`radiance.yaml`, `radiance-iq4r.yaml`), listas para el motor radiance.
- Capacidad de seguir instrucciones en las categorías evaluadas por el autor (json, math, code, summarization, chat, reasoning, prose, file_edit).

## Casos de uso
- Atención al cliente automatizada sobre documentos extensos: con una ventana de 1.048.576 tokens, el modelo puede cargar manuales completos o historiales de conversación de varias sesiones y responder manteniendo el contexto íntegro, sin recortes ni resúmenes intermedios.
- Agente de edición de código en pipelines de CI/CD: el soporte de tool calling y la naturaleza multimodal permiten pasarle bloques de código, capturas de errores y logs a la vez, y el modelo devuelve parches concretos; el drafter DFlash2 reduce la latencia en esta tarea en que las respuestas suelen ser largas.
- Asistente multimodal de mesa de ayuda: con entrada de imagen y vídeo, e integrado en un frontend que envía capturas de pantalla o grabaciones de un fallo, el modelo puede describir el problema y sugerir soluciones con referencias visuales.
- Generación de documentación técnica a partir de capturas de diagrama: la torre ViT-G/14 y el proyector permiten transcribir diagramas de arquitectura o esquemáticos a texto estructurado, con el modelo en modo `reasoning_effort: high` para tareas que requieren encadenar deducciones.
- Análisis de vídeo para resúmenes y etiquetado: la entrada de vídeo documentada junto al contexto largo permite procesar secuencias completas y emitir descripciones o anotaciones estructuradas en una sola pasada.
- Servidor de inferencia local o privado en AMD RDNA4: el contenedor IQ4R-V4 cabe en 2× tarjetas de 32 GiB con `tp: 2` y ofrece 300 tok/s ponderados en decodificación de un solo stream, lo que lo hace viable para prototipos con hardware AMD sin recurrir a GPUs NVIDIA.
- Evaluación de cuantizaciones en investigación: la diferencia documentada entre IQ8R e IQ4R-V4 (velocidad, KL frente a BF16) permite reproducir experimentos de cuantización rotada y trellis en un modelo multimodal grande con métricas de calidad controladas.

## Benchmarks y rendimiento
El autor publica resultados de velocidad medidos con BetterBench `--quick` sobre 2× AMD Radeon AI PRO R9700 (gfx1201, 32 GiB), `tp: 2`, caché KV en i8, torre en RAM del host y `reasoning_effort: low`. La tabla recoge `tok/s` en decodificación de un solo stream, mediana por categoría:

| Categoría | IQ8R (tok/s) | IQ4R-V4 (tok/s) | Variación |
|---|---:|---:|---:|
| json | 316 | 452 | +43% |
| math | 270 | 396 | +47% |
| file_edit | 251 | 385 | +53% |
| code | 242 | 345 | +43% |
| summarization | 244 | 333 | +36% |
| chat | 136 | 219 | +61% |
| reasoning | 126 | 193 | +54% |
| prose | 83 | 120 | +45% |
| **Ponderado** | **207** | **300** | **+45%** |

TTFT p50 de 108 ms en ambos contenedores. El IQ4R-V4 es entre un 36% y un 61% más rápido por categoría en decodificación, con una penalización de prefill del 3-5% y un KL frente a BF16 de 2,3× el de IQ8R. No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM: IQ8R ocupa 14,23 GiB por tarjeta; IQ4R-V4 ocupa 7,78 GiB por tarjeta. En ambos casos con `tp: 2` sobre 2× tarjetas de 32 GiB.
- Memoria del host: la torre de visión se puede colocar en RAM con `vision-tower-placement: ram`, lo que libera 3,58 GiB por rango de VRAM para la caché KV.
- GPUs probadas: 2× AMD Radeon AI PRO R9700 (gfx1201, 32 GiB). El motor radiance está orientado a AMD RDNA4 con ROCm; no hay soporte declarado para NVIDIA ni para GPUs consumer de gama media en esta publicación.
- Ajuste en GPU consumer: el formato `.rad` y el requisito de ROCm/RDNA4 limitan la ejecución a ese ecosistema; no se documenta ejecución en tarjetas de menos de 32 GiB sin fragmentar el contexto o reducir `max-num-seqs`.
- Opciones de despliegue: motor radiance 2.14.0 con Docker (`stilldeadcode/radiance:2.14.0`), configuración propia en `radiance.yaml` (IQ8R) y `radiance-iq4r.yaml` (IQ4R-V4). No se documentan vLLM, llama.cpp, Ollama ni TGI en la tarjeta del modelo.
- Configuración recomendada: `max-num-seqs: 4` y `max-model-len: 1048576`, que consumen 13,41 GiB de caché KV i8 por tarjeta (4.214.144 tokens). `max-num-batched-tokens: 2048` y `num-speculative-tokens: 15`; este último es el único valor que sirve el drafter.
- Latencia y throughput: TTFT p50 de 108 ms; throughput de decodificación ponderado de 207 tok/s (IQ8R) y 300 tok/s (IQ4R-V4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad documentada | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B IQ8R (esta ficha) | 29,6B densos + ~1,8B visión | 1.048.576 | 207 tok/s ponderado (R9700×2) | Apache 2.0 | Disponible |
| Muse-Glimmer 1.5 30B IQ4R-V4 (esta ficha) | Idem | 1.048.576 | 300 tok/s ponderado (R9700×2) | Apache 2.0 | Disponible |
| Muse-Glimmer 1.5 30B (BF16 original) | 29,6B densos + ~1,8B visión | 1.048.576 | No disponible | Apache 2.0 (modelo base) | No disponible como cuantización en esta ficha |
| Muse-Glimmer 1.5 30B-assistant (drafter) | 5 capas / 6656 ocultos | No aplica (especulativo) | 15 tokens por pasada de bloque | Apache 2.0 | Disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (visión + lenguaje, 30B, contexto de 1M) con los que contrastar. La referencia de rendimiento frente a BF16 se limita al KL publicado (2,3× el de IQ8R en IQ4R-V4).

## Limitaciones y advertencias
- El soporte de hardware está restringido a AMD RDNA4 (gfx1201) con ROCm y motor radiance 2.14.0. No se documentan rutas de inferencia alternativas ni conversión a GGUF/safetensors.
- La cuantización IQ4R-V4 introduce un error relativo Frobenius medio de 7,9e-2 en el tronco y eleva el KL frente a BF16 a 2,3× el de IQ8R; para tareas sensibles a precisión (matemáticas, generación de código crítica) conviene validar la variante IQ8R.
- El drafter DFlash2 solo sirve con `num-speculative-tokens: 15`; cualquier otro valor queda fuera de su soporte.
- El razonamiento está siempre activo por diseño de la plantilla: no existe modo "off", solo `low`/`medium`/`high`/`xhigh`. En el modo por defecto sin `reasoning_effort`, la documentación advierte de que el modelo razona en cada prompt y la mayoría de las respuestas no salen del canal de razonamiento.
- `max-num-seqs: 4` a contexto de 1M es un techo derivado del tamaño de la caché KV i8; aumentar la concurrencia exige reducir `max-model-len`.
- La torre de visión en RAM del host incrementa la latencia de la primera inferencia con imagen; su colocación en VRAM obliga a renunciar a una parte de la caché KV.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni composición del dataset de entrenamiento; la evaluación de rendimiento publicada no cubre benchmarks de calidad estándar.
- Licencia Apache 2.0 permisiva para uso comercial, sujeto a las obligaciones de atribución y avisos del modelo base `meta-models/Muse-Glimmer-1.5-30B`.

## Enlaces
- Hugging Face: https://huggingface.co/1337Hero/muse-glimmer-1.5-30b-iq8r-radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio del motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `stilldeadcode/radiance:2.14.0`
