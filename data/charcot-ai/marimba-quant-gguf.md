# charcot-ai/marimba-quant-gguf

## Resumen

`charcot-ai/marimba-quant-gguf` es un conjunto de ficheros GGUF del codificador de audio que consume Marimba, el proyecto de evaluación de audio de charcot-ai. Los ficheros contienen únicamente el codificador de audio de `Qwen/Qwen3-ASR-0.6B` (los pesos del decodificador no están incluidos) y se distribuyen en cuantizaciones que van de F32 a Q4_0, junto con un runtime ggml mínimo que devuelve los estados ocultos de las capas 9, 12 y 18.

La relevancia práctica está en el tamaño y en la reproducibilidad: el fichero Q8_0 ocupa 201 MB frente a los 739 MB de la referencia F32, y las métricas de decisión binaria (AUROC) se mantienen casi idénticas a la referencia PyTorch en todas las cuantizaciones. Es, por tanto, un artefacto pensado para ejecutar el codificador en entornos con recursos limitados o para integrarlo en pipelines propios con ggml, no un modelo generativo de uso general.

La cuantización es solo de pesos y no emplea datos de calibración. El repositorio ocupa 2,4 GB en total y se publica bajo licencia Apache-2.0, heredada de los pesos originales de Qwen3-ASR-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de Qwen/Qwen3-ASR-0.6B (extracción de características; salida de estados ocultos de las capas 9, 12 y 18) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; el tamaño del repo es de 2,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la ventana de audio de entrada es de 8 segundos a 16 kHz mono (128.000 muestras), con 104 posiciones de salida y dimensión 896 |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_K, Q5_0, Q4_K, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml); runtime propio en C++ con backend CPU y CUDA |

## Arquitectura y entrenamiento

El modelo es exclusivamente un codificador de audio: los pesos proceden del codificador de `Qwen/Qwen3-ASR-0.6B` y producen estados ocultos en tres puntos de la red (capas 9, 12 y 18) con forma `(batch, 104, 896)` para ventanas de 8 segundos. El runtime permite detener el cálculo en la capa 12 (`last_layer=12`) para reducir latencia. No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de ajuste (RLHF/DPO).

La innovación técnica del artefacto está en la cuantización: es weight-only, sin datos de calibración, y mantiene los kernels de convolución en F16 mientras que sesgos, parámetros de LayerNorm y el banco de filtros mel permanecen en F32. Como los K-quants de ggml requieren filas de longitud múltiplo de 256, las matrices lineales con filas de 896 recurren a tipos no-K, igual que hace llama.cpp; por eso los ficheros Q6_K, Q5_K y Q4_K mezclan dos tipos (por ejemplo, Q8_0 al 64 % y Q6_K al 36 % en el caso de Q6_K). El backend CPU de ggml reproduce exactamente la referencia para F32 y F16.

## Capacidades

- Extracción de características de audio: devuelve los estados ocultos de las capas 9, 12 y 18 para ventanas de 8 segundos a 16 kHz mono.
- Soporte de parada temprana en la capa 12 mediante el parámetro `last_layer`.
- Ejecución en CPU y en GPU CUDA a través del runtime ggml incluido.
- Preguntas binarias de evaluación (fin de turno, mismo hablante, cambio de hablante) y recuento de hablantes, según las métricas reportadas en la model card.
- No incluye decodificador de lenguaje: las preguntas de idioma y de términos requieren el decodificador de Qwen3-ASR, que no está en el repositorio.
- No dispone de API de streaming; el grafo de cómputo se reconstruye en cada llamada.
- No hay soporte de tool calling, agentes ni capacidades multilingües documentadas.

## Casos de uso

- Segmentación de turnos en diarización: el codificador permite clasificar si una ventana de 8 segundos termina un turno (AUROC 0,9293 en Q8_0) y si el siguiente fragmento pertenece al mismo hablante (0,9931), lo que sirve para construir pipelines de transcripción con separación de interlocutores.
- Detección de cambio de hablante en grabaciones de reuniones: con AUROC de 0,9557 en Q8_0 y un coste de 201 MB de pesos, se puede desplegar en servidores sin GPU dedicada para preprocesar audio antes de un sistema ASR completo.
- Recuento de hablantes en audio corto: la exactitud de 0,7897 en Q8_0 permite estimar el número de participantes en ventanas de 8 segundos como paso previo a la asignación de etiquetas.
- Detección de actividad de voz: el AUROC de 0,9968-0,9969 en todas las cuantizaciones lo hace adecuado como VAD de alta precisión en un pipeline de troceado de audio.
- Evaluación reproducible de cuantizaciones: el conjunto de ficheros y el protocolo de evaluación permiten comparar el impacto de F32 a Q4_0 sobre las mismas tareas, útil para decidir el compromiso tamaño/precisión en un despliegue propio.
- Integración en aplicaciones C++/ggml: el runtime `mqenc` expone una API mínima (`Encoder` con `device`, `threads` y `last_layer`) que se puede enlazar en herramientas nativas sin dependencia de PyTorch, siempre que se compile contra el commit concreto de ggml indicado.
- Prototipado en CPU: con 522 ms por ventana hasta la capa 12 en un AMD EPYC 9254 con 4 hilos (Q8_0), es viable procesar lotes pequeños en entornos sin GPU para pruebas y validación.

## Benchmarks y rendimiento

Métricas de la model card (AUROC para preguntas binarias, exactitud para recuento de hablantes), medidas con el backend CUDA de ggml en una NVIDIA A40:

| Fichero | Pesos lineales | MB | Turn end | Same speaker | Speaker change | Speaker count | Decisiones cambiadas |
|---|---|---:|---:|---:|---:|---:|---:|
| fp32 referencia (PyTorch) | - | - | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 |
| `marimba-encoder-F32.gguf` | F32 (100 %) | 739 | 0,9314 | 0,9926 | 0,9558 | 0,7862 | 2 |
| `marimba-encoder-F16.gguf` | F16 (100 %) | 370 | 0,9312 | 0,9927 | 0,9557 | 0,7862 | 5 |
| `marimba-encoder-BF16.gguf` | BF16 (100 %) | 370 | 0,9312 | 0,9926 | 0,9557 | 0,7862 | 4 |
| `marimba-encoder-Q8_0.gguf` | Q8_0 (100 %) | 201 | 0,9293 | 0,9931 | 0,9557 | 0,7897 | 19 |
| `marimba-encoder-Q6_K.gguf` | Q8_0 (64 %), Q6_K (36 %) | 185 | 0,9283 | 0,9926 | 0,9559 | 0,7908 | 25 |
| `marimba-encoder-Q5_K.gguf` | Q5_1 (64 %), Q5_K (36 %) | 140 | 0,9345 | 0,9937 | 0,9560 | 0,7839 | 137 |
| `marimba-encoder-Q5_0.gguf` | Q5_0 (100 %) | 133 | 0,9276 | 0,9912 | 0,9554 | 0,7655 | 132 |
| `marimba-encoder-Q4_K.gguf` | Q5_0 (64 %), Q4_K (36 %) | 125 | 0,9188 | 0,9922 | 0,9552 | 0,7724 | 167 |
| `marimba-encoder-Q4_0.gguf` | Q4_0 (100 %) | 111 | 0,9241 | 0,9943 | 0,9568 | 0,7644 | 283 |

El AUROC de actividad de voz es de 0,9968 o 0,9969 en todas las filas.

Latencia y rendimiento (una NVIDIA L4 con 4 hilos de CPU):

| Runtime | Capas 1-12, batch 1 (ms) | Capas 1-12, batch 16 (ventanas/s) | Capas 1-18, batch 16 (ventanas/s) |
|---|---:|---:|---:|
| PyTorch bf16 | 7,4 | 467 | 400 |
| ggml CUDA, `F16` | 7,7 | 156 | 137 |
| ggml CUDA, `Q8_0` | 8,1 | 153 | 137 |
| ggml CUDA, `Q5_K` | 8,1 | 152 | 134 |

En CPU (AMD EPYC 9254, 4 hilos), una ventana hasta la capa 12 tarda 305 ms en PyTorch fp32 y 522 ms en ggml `Q8_0`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; el peso del fichero va de 111 MB (Q4_0) a 739 MB (F32), a lo que hay que sumar activaciones y el grafo de cómputo, que se reconstruye en cada llamada.
- GPU recomendadas: la model card reporta mediciones en NVIDIA A40 (evaluación de calidad) y NVIDIA L4 (latencia); el backend CUDA de ggml es el soportado.
- Cabe en GPU de consumo: no hay datos publicados para RTX 4090 u otras GPU de consumo, pero el tamaño de los ficheros (111-201 MB en Q4_0/Q8_0) es compatible con cualquier GPU con soporte CUDA de ggml.
- Despliegue: runtime ggml propio (`runtime/mqenc.cpp`, compilado con CMake y `-DGGML_CUDA=ON` para CUDA) y `runtime/torch_loader.py`, que expande el fichero al codificador PyTorch de `marimba-audio` (requiere descargar el checkpoint completo de Qwen3-ASR-0.6B). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de la sección de benchmarks (7,7-8,1 ms por ventana en batch 1 con CUDA; 134-156 ventanas/s en batch 16 con CUDA; 522 ms por ventana en CPU con Q8_0 hasta la capa 12).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa es interna, entre las propias cuantizaciones del repositorio:

| Variante | Tamano (MB) | Turn end (AUROC) | Speaker count (acc.) | Decisiones cambiadas |
|---|---:|---:|---:|---:|
| F32 | 739 | 0,9314 | 0,7862 | 2 |
| Q8_0 | 201 | 0,9293 | 0,7897 | 19 |
| Q4_0 | 111 | 0,9241 | 0,7644 | 283 |

Frente a la referencia PyTorch fp32 (0,9310 / 0,7862), Q8_0 reduce el tamaño un 73 % con una caída de 0,0017 en AUROC de fin de turno y sin pérdida en recuento de hablantes; Q4_0 reduce el tamaño un 85 % con una caída de 0,0069 en AUROC y de 0,0218 en exactitud de recuento de hablantes.

## Limitaciones y advertencias

- Solo codificador: las preguntas de idioma y de términos necesitan el decodificador de Qwen3-ASR, que no está incluido en el repositorio.
- El runtime acepta únicamente ventanas completas de 8 segundos y no reproduce la máscara de validez de `marimba-audio`, por lo que audio de duración distinta requiere troceado previo.
- El runtime es un artefacto de investigación: no hay API de streaming y el grafo de cómputo se reconstruye en cada llamada, lo que penaliza el throughput frente a PyTorch (156 frente a 467 ventanas/s en batch 16 con L4).
- Las mediciones de latencia corresponden al hardware indicado (A40, L4, EPYC 9254) y no se han publicado datos para otras configuraciones.
- La compilación depende de un commit concreto de ggml (`ef4555b7aede4467a5de803b103615e0a5f30dd8`) que no está en ninguna rama y debe descargarse por hash.
- Las cuantizaciones de 4 bits (Q4_K, Q4_0) cambian entre 167 y 283 decisiones respecto a la referencia, con impacto apreciable en el recuento de hablantes (0,7644 en Q4_0 frente a 0,7862 en F32).
- No se han documentado sesgos, cobertura de idiomas ni riesgos de alucinación del codificador en la información disponible.
- Licencia Apache-2.0 para los pesos (heredada de Qwen3-ASR-0.6B); el runtime usa ggml (MIT) y `mqenc.cpp` está adaptado de `qwenasr.cpp` (MIT, licencia en `runtime/LICENSE.qwenasr.cpp`). Verificar el cumplimiento de las atribuciones al redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/charcot-ai/marimba-quant-gguf
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Protocolo de evaluación de codificadores cuantizados: https://huggingface.co/charcot-ai/marimba#quantized-encoders
- Codificador original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- ggml (fork con el commit requerido): https://github.com/ServeurpersoCom/ggml
- qwenasr.cpp: https://github.com/ServeurpersoCom/qwenasr.cpp
- ggml upstream: https://github.com/ggml-org/ggml
