# halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin

## Resumen

Muse-Glimmer-1.5-30B-W4A16-Merlin es una cuantización INT4 (W4A16, GPTQ en base rotada de Hadamard) del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicado por el usuario halt95 y diseñada para ejecutarse con el motor de inferencia Merlin (versión 3.0.3.2) junto al drafter DFlash2 de Meta. Reduce el peso en disco de 55,5 GiB a 18,8 GiB y permite servir la ventana de contexto completa de 1.048.576 tokens (1M) sobre dos o cuatro GPU RTX 3090 de 24 GB, algo que la versión BF16 original no puede hacer en ese hardware.

El modelo combina un decodificador de 52 capas con visión y soporta entradas image-text-to-text, además de vídeo (un clip por petición, leído como hasta 16 imágenes sin audio). La cuantización afecta al feed-forward, las proyecciones de atención y `lm_head`; las normas, el tower de visión y los embeddings se mantienen en BF16 (los embeddings residen en RAM del host durante el servicio). La caché KV usa FP8 E4M3, lo que maximiza el tamaño del pool de KV en contextos largos.

Es relevante ahora porque demuestra que un modelo multimodal de 30B con contexto de 1M puede caber en hardware Ampere de gama de consumo (RTX 3090, sm86) con decodificación especulativa, manteniendo una fidelidad razonable frente al original BF16: el 94,0 % de aciertos en el top-1 y una KLD inferior a 0,0305 en una evaluación de 24 textos (87.132 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas: 39 de ventana deslizante y 13 de atención completa) con tower de visión |
| Parametros totales | 30B (dato nominal del nombre y de la model card; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 grupo 128 simétrico, GPTQ, en base rotada de Hadamard); activaciones 8 bits en FFN, atención y cabeza de salida, 16 bits en el resto; KV cache FP8 E4M3 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); BF16 en embeddings, normas, tower de visión y drafter |
| Libreria / runtime | vllm (servidor compatible con OpenAI vía Merlin 3.0.3.2) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 20,2 GB |

## Arquitectura y entrenamiento

El modelo base es Meta Muse-Glimmer 1.5 30B, un transformer denso con atención híbrida: 39 de sus 52 capas usan ventana deslizante y 13 usan atención completa, lo que permite escalar a 1M de tokens sin coste cuadrático en todas las capas. En esta variante cuantizada las matrices de feed-forward, las proyecciones de atención y `lm_head` están en INT4 (grupo 128, simétrico, GPTQ) transformadas a una base rotada de Hadamard que solo el motor Merlin puede leer; las normas, el tower de visión y los embeddings permanecen en BF16. La cuantización afecta a los pesos, no al modelo base ni a sus datos de entrenamiento.

La calibración de GPTQ se realizó sobre 256 filas de texto (934.088 tokens, 55 con llamadas a herramientas), seleccionadas de un pool de datasets públicos que cubre chat, código, tool calling, matemáticas, salidas JSON y resúmenes de noticias. La última respuesta de cada fila fue generada por el modelo BF16 Qwen4-35B-A3B y todo el conjunto se renderizó con la plantilla de chat de Muse Glimmer; no se incluyeron imágenes. El drafter DFlash2, usado para decodificación especulativa, es un repositorio separado de Meta (5,5 GB, BF16) que no ha sido modificado.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento (etiquetas think) configurable en nivel de esfuerzo.
- Comprensión de imágenes: se escalan a un máximo de 4.096 tokens (unos 3,2 megapíxeles).
- Comprensión de vídeo: un clip por petición, procesado como hasta 16 imágenes, sin audio.
- Diálogo conversacional multi-turno con ventana de hasta 1M de tokens.
- Decodificación especulativa mediante el drafter DFlash2, que acelera la generación token a token.
- Atención a contextos largos (long-context) con caché KV en FP8 E4M3.
- Funcionamiento sobre GPUs Ampere (sm86, RTX 3090) con tensor parallelism TP2 y pipeline parallelism TP2×PP2.

## Casos de uso

- **Análisis de documentos largos en inglés**: con 1M de tokens de contexto, el modelo puede ingerir libros técnicos, contratos o registros completos y responder preguntas sobre ellos sin fragmentar el texto; el pool de KV de 2,36M o 7,86M tokens según se use 2 o 4 GPU permite mantener conversaciones largas en memoria.
- **Servicio de atención al cliente multimodal**: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) en inglés; la combinación de decodificación especulativa y 303-314 tok/s en un solo stream lo hace viable para chat interactivo sobre 2× o 4× RTX 3090.
- **Generación de código asistida en pipelines de CI/CD**: para tareas de revisión o generación de fragmentos en inglés sobre repositorios grandes, el contexto extendido permite adjuntar ficheros enteros, aunque conviene validar las salidas porque no hay informes públicos de benchmarks de código para esta cuantización.
- **Procesamiento de vídeo corto para descripción automática**: un clip por petición tratado como hasta 16 imágenes sirve para moderación, catalogación o generación de subtítulos descriptivos (sin audio) en inglés.
- **Extracción estructurada (JSON) sobre lotes masivos**: la calibración incluyó ejemplos de salidas JSON, por lo que el modelo es apropiado para convertir documentos e imágenes en registros estructurados; el throughput agregado de 887-975 tok/s con 8 streams concurrentes lo hace adecuado para procesar lotes.
- **Asistente de investigación sobre corpus técnico**: investigadores pueden cargar artículos y notas de hasta 1M de tokens y hacer preguntas de seguimiento, con el modo de pensamiento activado para razonamiento paso a paso.
- **Prototipado en máquinas con 2× RTX 3090**: no requiere GPU de datacenter; con P2P activo entre tarjetas se puede montar un servidor local compatible con la API de OpenAI y consumirlo desde aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí existen métricas de fidelidad de la cuantización y de rendimiento del servidor:

| Metrica | Valor |
|---|---|
| Fidelidad frente a BF16 (24 textos, 87.132 tokens) | KLD ≥ 0,0305 (cota inferior usando top 20); acierto top-1 del 94,0 % |
| Decode 1 stream, 4K / 1M, 4× RTX 3090 | 314 / 284 tok/s |
| Decode 1 stream, 4K / 1M, 2× RTX 3090 | 303 / 246 tok/s |
| Throughput 8 streams simultáneos (4K), 4× / 2× | 975 / 887 tok/s |
| Prefill en frío 32K, 4× / 2× | 6.101 / 3.535 tok/s |
| Pool de KV máximo, 4× / 2× RTX 3090 | 7.860.528 / 2.360.018 tokens |

Estos datos corresponden al modo thinking con esfuerzo medio y con el drafter DFlash2 activo.

## Requisitos de hardware

- **VRAM**: el CHECKPOINT ocupa 18,8 GiB en pesos INT4; el modelo está probado sobre configuraciones de 2× y 4× RTX 3090 de 24 GB (TP2 y TP2×PP2). El autor indica que una única tarjeta de 24 GB no tiene perfil válido.
- **GPU recomendadas**: RTX 3090 (Ampere, sm86) en configuraciones de 2 o 4 unidades; el repositorio enlaza una matriz de hardware para otras tarjetas.
- **P2P obligatoria**: entre las GPU debe funcionar la comunicación peer-to-peer (`nvidia-smi topo -p2p r` debe mostrar `OK`).
- **RAM del host**: 20,4 GiB con dos tarjetas y 31,5 GiB con cuatro (medidos); una caché KV opcional en RAM suma consumo adicional. Los embeddings residen en RAM del host durante el servicio.
- **Disco**: 18,8 GiB del checkpoint más 5,2 GiB del drafter, además del motor y cachés.
- **Despliegue**: motor Merlin 3.0.3.2 (servidor compatible con OpenAI en `127.0.0.1:8000`); la librería declarada en el repo es vllm. No hay instrucciones para llama.cpp, Ollama o TGI.
- **Latencia y throughput**: ver la tabla de benchmarks; un stream a 4K ronda 303-314 tok/s y 8 streams agregados alcanzan 887-975 tok/s según número de tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16 original) | 30B | 1M | Texto + imagen + vídeo | Apache-2.0 | safetensors BF16 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-W4A16-Merlin (este) | 30B | 1M | Texto + imagen + vídeo | Apache-2.0 | safetensors INT4 (rotado, solo Merlin) | Hugging Face (halt95) |
| Modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo base: la versión BF16 necesita hardware mucho mayor (55,5 GiB de pesos frente a 18,8 GiB) y no tiene perfiles publicados para 2× o 4× RTX 3090 con contexto de 1M. No se dispone de comparativas con otros modelos cuantizados de 30B multimodal de terceros.

## Limitaciones y advertencias

- **Solo funciona con el motor Merlin**: los pesos están en una base rotada de Hadamard que únicamente puede leer Merlin 3.0.3.2; no son utilizables directamente con vLLM estándar, llama.cpp ni otros runtimes aunque el repo declare `library_name: vllm`.
- **Requiere 2 o 4 GPU con P2P**: una sola tarjeta de 24 GB no tiene perfil; el despliegue exige una configuración multi-GPU con comunicación P2P operativa.
- **Idioma**: solo inglés; el rendimiento en castellano u otros idiomas no está soportado ni evaluado.
- **Calibración sin imágenes**: el conjunto de calibración de GPTQ fue únicamente de texto, por lo que la fidelidad de la cuantización en tareas de visión no ha sido medida y puede ser peor que la del texto.
- **Pérdida de fidelidad frente a BF16**: KLD ≥ 0,0305 y 94,0 % de acierto top-1 en 24 textos; en tareas sensibles a la precisión conviene validar las salidas frente al original BF16.
- **Riesgo de alucinación**: como cualquier modelo de lenguaje, puede inventar contenido; no hay benchmarks publicados que acoten este riesgo en esta cuantización.
- **Vídeo limitado**: un clip por petición, máximo 16 imágenes procesadas, sin audio.
- **Política de uso del modelo base**: Meta publica una política de uso (USAGE_POLICY.md) que indica que el modelo no está destinado a personas menores de 18 años; conviene revisarla antes de un despliegue en producción.
- **Licencia Apache-2.0**: permite uso comercial, siempre que se cumplan los términos de la licencia y se conserve el aviso NOTICE del autor de la cuantización.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin)
- [Modelo base: Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Drafter DFlash2: Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant)
- [Motor Merlin (GitHub)](https://github.com/halt95/merlin-engine)
- [Bench card](https://github.com/halt95/merlin-engine/blob/main/benchmarks/2026-12-24/Muse-Glimmer-1.5-30B-BENCH-CARD.md)
- [Changelog de Merlin](https://github.com/halt95/merlin-engine/blob/main/docs/CHANGELOG.md)
- [Matriz de hardware](https://github.com/halt95/merlin-engine/blob/main/docs/merlin/hardware-matrix.md)
- [Licencia](https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin/blob/main/NOTICE)
- [Política de uso de Muse Glimmer](https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin/blob/main/USAGE_POLICY.md)
