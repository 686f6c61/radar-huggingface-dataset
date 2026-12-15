# Jugan1996/Qwen4-35B-A3B-WarpBit-1Bit

## Resumen

Qwen4-35B-A3B-WarpBit-1Bit es una compresion cuantizada a 1 bit del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Jugan1996 y construida con la herramienta WarpBit v0.6 (repositorio de Lishu-Technologies). El modelo base es un Mixture-of-Experts de 56,8B parametros totales con unos 3B activos por token, y esta variante lo comprime hasta ocupar 6,92 GiB de VRAM residente (7,39 GiB en pico), frente a los aproximadamente 113,6 GiB que requiere en BF16. El objetivo declarado es hacer viable la inferencia de un MoE de gran tamano en una unica GPU de consumo, como una RTX 3060 de 12 GB.

La compresion es weight-only y 100% data-free: no se usa dataset de calibracion ni destilacion KL posterior, y se preservan el tokenizador, la plantilla de chat y la topologia de enrutamiento del modelo base. Segun la model card, el modelo mantiene la ventana de contexto nativa de 1.048.576 tokens y añade un modo de contexto extendido denominado WarpInf-F2, que combina 920.384 tokens residentes en GPU con paginacion sobre NVMe. La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos de Hugging Face; los datos de rendimiento son los declarados por el autor y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida: 40 capas (10 bloques de 3 x Gated DeltaNet linear-attn + 1 x Qwen Sparse Attention), 256 expertos enrutados Top-8 + 1 experto compartido por capa |
| Parametros totales | 56,8B (33,0B MoE 256E + 2,75B densos + 20,5B PLE + 0,57B normas/routers/MTP) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos; WarpInf-F2 permite 920.384 tokens residentes en GPU mas 1M-10M+ tokens con paginacion NVMe |
| Tipos de cuantizacion | 1,00 bit en MoE 256E (trellis F2-FastReg), 4,125 bits en capas densas/atencion (H4-Chirp), 4 bits en PLE en CPU/SSD |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 en los metadatos de Hugging Face; la model card indica AGPL 3.0 / comercial para el runtime WarpBit |
| Formato de pesos | safetensors (36,6 GB de tamano de repositorio); runtime propio WarpBit, libreria trellis |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal Gated DeltaNet con capas de atencion dispersa Qwen Sparse Attention en una disposicion de 40 capas agrupadas en 10 bloques. El componente MoE tiene 256 expertos enrutados con Top-8 activos mas un experto compartido por capa, con una dimension oculta de 2.048 y un vocabulario de 248.320 tokens. Ademas incluye una tabla de embeddings n-gram PLE (Engram) de 20,5B parametros, que es dispersa y de solo consulta, y una cabeza MTP (Multi-Token Prediction) de una capa para decodificacion especulativa nativa.

La cuantizacion WarpBit v0.6 es weight-only y sin datos de calibracion ni destilacion. Para evitar el colapso de perplejidad tipico de los cuantizadores MoE por debajo de 3 bits, aplica una pre-rotacion ortogonal F2-Chirp (H_128 D_F2 H_128) junto con un trellis con clave de 384 bytes y 1024 estados (F2-FastReg) para los 256 expertos enrutados. Las capas de atencion y GDN se aislaban en H4-Chirp a 4,125 bits por peso. La tabla PLE de 20,5B se almacena en 4 bits en SSD (9,84 GiB) y se transmite directamente desde disco con POSIX_FADV_RANDOM y 16 hilos de lectura, sin ocupar VRAM. El autor no documenta datos de entrenamiento adicionales ni procesos de RLHF o DPO; al ser una cuantizacion del modelo base, dichos procesos corresponderian al modelo original, cuyos detalles no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los metadatos del repositorio.
- Razonamiento multi-paso y soporte de agentes, heredado del modelo base.
- Decodificacion especulativa nativa mediante cabeza MTP de una capa, declarada como lossless y con 58,87 tok/s en RTX 3060.
- Contexto largo: 1.048.576 tokens nativos y modo WarpInf-F2 con hasta 10M+ tokens mediante paginacion en NVMe.
- Ejecucion en GPU de consumo gracias a la compresion a 1 bit y a la carga bajo demanda del PLE desde disco.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (se asume heredado del modelo base, pero no se documenta explicitamente).

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en 6,92 GiB de VRAM residente, lo que permite ejecutar un MoE de 56,8B en una RTX 3060 de 12 GB sin multi-GPU, con 40 tok/s en B=1 y 58,87 tok/s con MTP.
- Procesamiento de documentos largos en local: la ventana nativa de 1.048.576 tokens permite analizar libros, expedientes o bases de codigo completas en una sola pasada sin trocear el contexto.
- Analisis de contexto masivo con WarpInf-F2: para corpus de 1M-10M+ tokens, la paginacion sobre NVMe permite mantener 920.384 tokens residentes en GPU y el resto en disco, adecuado para busqueda y resumen sobre archivos historicos.
- Asistentes conversacionales multilingues en ingles y chino: el modelo conserva el tokenizador y la plantilla de chat del base, por lo que puede desplegarse como chatbot multi-turno en entornos con recursos limitados.
- Prototipado e investigacion de cuantizacion extrema: sirve como referencia reproducible de cuantizacion 1-bit sin calibracion sobre un MoE, con perplejidad WikiText-2 declarada de 15,8239.
- Despliegue en edge o estaciones de trabajo sin GPU de datacenter: al no requerir A100/H100 y cargar en 7,44 s en una RTX 3060, es adecuado para entornos de desarrollo, demos y pruebas de concepto.
- Evaluacion de decodificacion especulativa: la cabeza MTP integrada permite medir aceleraciones de inferencia sin modificar el modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados son los declarados por el autor en la model card, medidos sobre una RTX 3060 de 12 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor declarado |
|---|---|
| Perplejidad WikiText-2 Test (16.352 tokens) | 15,8239 |
| Velocidad B=1 sin especulacion | 40,00 tok/s |
| Velocidad con MTP lossless | 58,87 tok/s |
| VRAM residente / pico | 6,92 GiB / 7,39 GiB |
| VRAM pico con WarpInf-F2 (920.384 tokens) | 9,50 GiB |
| Tiempo de carga en frio (RTX 3060) | 7,44 s |
| Similitud coseno de logits vs. BF16 (2 bits / 4 bits) | 0,9862 / 0,9936 |
| Reduccion de huella GPU vs. BF16 | 16,4x |

## Requisitos de hardware

- VRAM estimada: 6,92 GiB residentes y 7,39 GiB en pico para el modelo completo; 9,50 GiB en pico con WarpInf-F2 y 920.384 tokens de contexto.
- GPU recomendadas: RTX 3060 12 GB verificada por el autor; cualquier GPU con 8-12 GB de VRAM deberia ser suficiente segun la huella declarada.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y modelos superiores con al menos 8 GB.
- Almacenamiento: el repositorio ocupa 36,6 GB; el PLE de 4 bits requiere 9,84 GiB en SSD para el streaming.
- Opciones de despliegue: runtime WarpBit v0.6 (repositorio de Lishu-Technologies) con carga directa de safetensors en GPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40,00 tok/s en B=1 y 58,87 tok/s con MTP en RTX 3060 12 GB; carga en frio de 7,44 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | VRAM | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | 1.048.576 | BF16 | ~113,6 GiB | Apache 2.0 |
| Qwen4-35B-A3B-WarpBit-1Bit | 56,8B totales, ~3B activos | 1.048.576 (+ WarpInf-F2) | 1 bit MoE / 4,125 bits denso | 6,92 GiB | Apache 2.0 (metadatos) / AGPL 3.0-comercial (runtime) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada. La comparativa directa con el modelo base muestra una reduccion de huella de 16,4x a cambio de cuantizacion agresiva, con una perplejidad WikiText-2 declarada de 15,8239.

## Limitaciones y advertencias

- La cuantizacion a 1 bit en los expertos MoE introduce degradacion frente a BF16; el autor reporta similitud coseno de logits de 0,9862 con 2 bits y 0,9936 con 4 bits, pero no se publican evaluaciones de tareas downstream.
- Los datos de rendimiento (perplejidad, tok/s, VRAM) son declarados por el autor y no se han verificado de forma independiente.
- La licencia presenta ambiguedad: los metadatos de Hugging Face indican Apache 2.0, mientras que la model card muestra AGPL 3.0 / comercial para el runtime WarpBit; conviene revisar la licencia comercial antes de un uso en produccion.
- El despliegue depende del runtime propietario WarpBit v0.6; no se documenta compatibilidad con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- El modo WarpInf-F2 requiere almacenamiento SSD/NVMe y paginacion desde disco, lo que puede introducir latencia variable segun el subsistema de almacenamiento.
- El modelo solo declara soporte de ingles y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- La tabla PLE de 20,5B se transmite desde disco en tiempo de inferencia, por lo que el rendimiento depende de la velocidad de lectura del SSD.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion del base, los sesgos del modelo original se conservan.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-1Bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen4-35B-A3B-WarpBit-1Bit
