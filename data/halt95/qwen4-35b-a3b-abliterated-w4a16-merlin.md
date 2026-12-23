# halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-abliterated-W4A16-Merlin es un checkpoint cuantizado en INT4 de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, con soporte de visión. Lo publica el usuario halt95 a partir de la versión abliterada (editada para eliminar rechazos) de huihui-ai, que a su vez deriva del Qwen4-35B-A3B oficial de Qwen. La cuantización W4A16 (pesos INT4, activaciones BF16) reduce el peso a 42,3 GiB y permite servir el contexto completo de 1.048.576 tokens (1M) en dos o cuatro GPU de 24 GB.

El checkpoint está pensado para ejecutarse exclusivamente con el motor Merlin (versión 3.0.3.1), ya que los expertos enrutados se almacenan en una base rotada por transformada de Hadamard propia de ese motor. Incorpora además decodificación especulativa con un drafter DFlash2, caché KV en FP8 con escalas calibradas y una capa MTP (multi-token prediction) en BF16. Su relevancia radica en que hace viable un modelo MoE de 35B con ventana de 1M y visión sobre hardware Ampere de consumo (RTX 3090), algo inusual en esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (30 capas) + atención completa (10 capas), 40 capas, 256 expertos enrutados por capa, con torre de visión |
| Parametros totales | 35B (según nombre del modelo); tabla PLE de n-gramas de 20B parámetros |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simétrico en base rotada Hadamard; tabla PLE en FP8 E4M3; resto (DeltaNet, atención, expertos compartidos, routers, embeddings, lm_head, torre de visión, capa MTP) en BF16; caché KV en FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm; requiere el motor Merlin |

## Arquitectura y entrenamiento

La arquitectura combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa, con 256 expertos enrutados por capa y expertos compartidos. La tabla de embeddings de n-gramas (PLE, 20B parámetros) se mantiene en RAM del host durante el servicio. Se incluye una capa MTP en BF16 para decodificación especulativa, junto con un drafter DFlash2 entrenado sobre el modelo base.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La edición de abliteración (eliminación de rechazos) fue realizada por huihui-ai en las capas 3 a 31 según su model card, y este checkpoint es la cuantización W4A16 de esa versión, en la revisión `ab982bc91941d8fb1404683ba9e8d3baef3ebe39` (2026-12-10). La cuantización emplea una receta propia de Merlin con rotación de Hadamard, legible solo por ese motor.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (thinking), con niveles de esfuerzo configurables (los benchmarks usan effort high).
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión en BF16).
- Contexto largo de hasta 1M tokens con caché KV en FP8.
- Decodificación especulativa mediante capa MTP y drafter DFlash2.
- Capacidad de mezcla de expertos con 3B parámetros activos por token para inferencia eficiente.
- Comportamiento sin rechazos por la edición de abliteración (ver limitaciones).
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1M tokens en una sola pasada, adecuado para revisar contratos, informes o bases de código completas sin trocear el contexto.
- Atención al cliente automatizada: conversaciones multi-turno en inglés con contexto muy largo, desplegable en servidor OpenAI-compatible sobre 2 o 4 RTX 3090.
- Procesamiento de imágenes con texto asociado: descripción de capturas, extracción de información de documentos escaneados o moderación de contenido visual mediante la torre de visión.
- Investigación sobre seguridad y alineación: al ser un modelo abliterado, sirve para estudiar el efecto de la eliminación de rechazos en el comportamiento del modelo.
- Evaluación de cuantización W4A16: permite medir la pérdida de calidad de INT4 frente a BF16 en un MoE de 35B con contexto largo.
- Despliegue en hardware de consumo: inferencia local en estaciones con dos o cuatro RTX 3090 con P2P, con throughput medido de 268-274 tok/s en un stream y 941-1.063 tok/s con 8 streams.
- Recuperación de aguja en contexto largo: el checkpoint reporta 5 de 6 agujas encontradas a 1M en la rama FP8 n-gram (6 de 6 en la rama `ple-bf16`), útil para tareas de búsqueda en contexto masivo.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor con el motor Merlin 3.0.3.1 (thinking on, effort high):

| GPUs | Decode, 1 stream (4K / 1M) | 8 streams simultáneos | Prefill en frío (32K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 (24 GB) | 268 / 241 tok/s | 1.063 tok/s | 15.750 tok/s | 1M |
| 2× RTX 3090 (24 GB) | 274 / 254 tok/s | 941 tok/s | 9.093 tok/s | 1M |

El decode es un 3,7 % (un stream) y un 4,6 % (8 streams) inferior al pack por defecto en una comparativa A/B del mismo día, porque el drafter DFlash2 se entrenó sobre el modelo base y acepta menos tokens en este fine-tune. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en disco y se sirve en 2 o 4 GPU de 24 GB; una sola tarjeta de 24 GB no es suficiente.
- GPU compatibles: RTX 3090 (Ampere, sm86) probadas; se necesita P2P funcional entre tarjetas (`nvidia-smi topo -p2p r` debe mostrar `OK`). Existe una matriz de hardware del motor Merlin para otras tarjetas.
- RAM del host: 69 GiB disponibles, de los cuales unos 20 GiB se usan para la tabla de n-gramas y el embedding de tokens.
- Disco: 42,3 GiB para el checkpoint, más el motor y cachés.
- Despliegue: exclusivamente con el motor Merlin 3.0.3.1 (servidor compatible con OpenAI en `127.0.0.1:8000`); no es compatible con vLLM estándar, llama.cpp ni Ollama por el formato rotado de los expertos.
- Layouts probados: 2× TP2+EP y 4× TP2×PP2+EP.
- Pool de KV: 1.477.361 tokens en 2× RTX 3090 y 4.644.803 tokens en 4× RTX 3090.
- Throughput y latencia: ver tabla de benchmarks (268-274 tok/s en un stream, 9.093-15.750 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-W4A16-Merlin (este) | 35B totales, 3B activos | 1M | Apache-2.0 | Hugging Face (safetensors, solo Merlin) |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | no disponible | Apache-2.0 (según base) | Hugging Face, pesos sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | Hugging Face, modelo base oficial |

La ventaja de este checkpoint frente a sus dos predecesores es la reducción a 42,3 GiB en INT4 y la optimización específica para 2-4 RTX 3090 con contexto de 1M; su desventaja es la dependencia exclusiva del motor Merlin y la pérdida de rechazos por la abliteración. No hay datos de benchmarks de calidad para comparar el rendimiento entre los tres.

## Limitaciones y advertencias

- Es un modelo abliterado: no rechaza peticiones como el modelo base y su comportamiento de seguridad difiere del de Qwen; la responsabilidad de uso recae en el operador.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados.
- En contexto de 1M, la recuperación de aguja es imperfecta: 5 de 6 agujas en la rama FP8 n-gram (6 de 6 en `ple-bf16`).
- Dependencia exclusiva del motor Merlin 3.0.3.1: los pesos no son legibles por vLLM estándar ni por llama.cpp por la base rotada de Hadamard.
- Requiere P2P entre GPU y 69 GiB de RAM del host; no funciona en una sola tarjeta de 24 GB.
- Rendimiento de decodificación un 3,7-4,6 % inferior al pack por defecto por el desajuste del drafter DFlash2 con este fine-tune.
- Licencia Apache-2.0 permite uso comercial, pero la edición de abliteración puede implicar riesgos legales y de reputación en producción.
- El recuento de parámetros del repositorio no está verificado por Hugging Face.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin
- Rama `ple-bf16`: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin/tree/ple-bf16
- Modelo fuente (abliterado): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/main/benchmarks/2026-12-14/Qwen4-35B-A3B-abliterated-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/main/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/main/docs/merlin/hardware-matrix.md
