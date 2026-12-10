# dlwj/squintmark-v0

## Resumen

SquintMark v0 es un modelo de clasificación de tokens (token classification) de 32,22 MB en formato ONNX con cuantización INT8, desarrollado por el usuario dlwj y afinado a partir de `jhu-clsp/ettin-encoder-32m`, un encoder ModernBERT de 32 millones de parámetros con longitud máxima de 2048 tokens. Su función no es generar texto, sino producir una puntuación de saliencia continua y calibrada por token (campos `mark`, `spine` y `start`) que permite resaltar de forma interactiva las capas semánticas de un artículo: una vista superficial (skim) y una vista profunda (deep).

El modelo resuelve un problema concreto de interfaz de lectura: decidir qué frases de un texto son estructurales y cuáles son accesorias, sin reescribir ni resumir el contenido original. Está diseñado para ejecutarse íntegramente en el navegador mediante WebAssembly y ONNX Runtime, con una latencia declarada de 209,3 ms en un solo hilo (p50) sobre artículos de unas 300 palabras y seis párrafos, y un tiempo de re-decodificación de 0,23 ms al mover el control deslizante de profundidad.

Es relevante ahora porque demuestra que un encoder de 32M parámetros cuantizado a INT8 puede ofrecer una tarea semántica útil en el cliente, sin servidor, con paridad numérica prácticamente exacta respecto a PyTorch FP32 (coseno mínimo de 0,999451) y sin discrepancias de tokenización entre Python y JavaScript. El modelo está entrenado y evaluado únicamente en inglés, y existe una versión sucesora bilingüe inglés-chino (v1.1) publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base `jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | 32 millones (heredados del modelo base; no se detalla recuento exacto en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_len=2048` del modelo base) |
| Tipos de cuantizacion | INT8 weight-only per-channel (ONNX, `ir_version=9`); no se listan otras variantes |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`squintmark_v0_int8.onnx`, 32,22 MB) + `tokenizer.json` (ByteLevel BPE, 3,42 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros, tomado de `jhu-clsp/ettin-encoder-32m` y afinado para una tarea de etiquetado por token con tres cabezas de salida continua: `mark` (saliencia de la frase), `spine` (estructura vertebral del artículo) y `start` (inicio de span relevante). La salida no es discreta sino logits continuos calibrados, lo que permite umbrales ajustables en tiempo de inferencia sin reentrenar. El checkpoint distribuido está cuantizado a INT8 weight-only por canal y exportado a ONNX con `ir_version=9`.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un encoder de clasificación). La evaluación se realizó sobre 60 artículos en inglés no vistos y disjuntos por dominio, extraídos de FineWeb-Edu (`EXP-113`). El autor reporta métricas de paridad: coseno mínimo de 0,999451 entre ONNX INT8 y PyTorch FP32, cero discrepancias de tokenización ByteLevel BPE entre Python y JavaScript, y coseno de logits de 1,000000 entre WASM y Python. El repositorio incluye un vector dorado de paridad (`wasm_parity_vector.json`) y predicciones precalculadas (`showcase_predictions.json`).

## Capacidades

- Clasificación de tokens con saliencia continua (`mark`, `spine`, `start`) para resaltado semántico por capas.
- Segmentación de artículos en frases estructurales (spine) y frases accesorias (mark), sin reescritura del texto.
- Inferencia en navegador vía WebAssembly y ONNX Runtime, con un solo hilo y SIMD.
- Re-decodificación en vivo del umbral de profundidad (0,23 ms) para interacción tipo control deslizante.
- Tokenización ByteLevel BPE con paridad exacta entre Python y JavaScript.
- No soporta generación de texto, tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; es un modelo discriminativo de etiquetado.
- Capacidad multilingüe limitada al inglés en esta versión (la variante v1.1 añade chino).

## Casos de uso

- Lectura interactiva en el navegador: integrar el ONNX en una extensión o web app para resaltar en tiempo real las frases vertebrales de un artículo mientras el usuario ajusta el nivel de detalle con un control deslizante, aprovechando los 0,23 ms de re-decodificación.
- Procesamiento de boletines y artículos largos sin servidor: ejecutar la inferencia en el cliente con WASM para evitar enviar el texto a un backend, útil en entornos con requisitos de privacidad.
- Herramientas de accesibilidad cognitiva: ofrecer una vista "skim" que oculte o atenúe frases accesorias (mark bajo) y mantenga la estructura (spine alto), pensada para lectores con dificultades de atención.
- Preprocesado para pipelines de resumen: usar las puntuaciones de saliencia como señal previa para seleccionar frases candidatas antes de un modelo generativo, reduciendo el coste de contexto.
- Anotación asistida de corpus: generar etiquetas de estructura y saliencia sobre artículos en inglés para revisión humana, con el vector de paridad y las predicciones de muestra como referencia de validación.
- Filtrado de contenido en agregadores: puntuar artículos de FineWeb-Edu u otras fuentes para decidir qué párrafos mostrar en vistas condensadas de un lector de noticias o un boletín.
- Demostración educativa de ML en navegador: servir como ejemplo reproducible de exportación ONNX INT8 con paridad numérica verificada entre Python y JavaScript.

## Benchmarks y rendimiento

Evaluación ciega sobre 60 artículos en inglés no vistos y disjuntos por dominio (FineWeb-Edu, `EXP-113`):

| Modelo / baseline | Spine AUROC | Mark AUROC | Macro AUROC | Mark F1 @ 18% | Spine F1 @ 6% |
|---|---:|---:|---:|---:|---:|
| Baseline de frase inicial (lead-sentence) | 0,6696 | 0,5718 | 0,6207 | 0,2711 | — |
| Baseline TF-IDF | 0,5463 | 0,5436 | 0,5450 | 0,2704 | — |
| **SquintMark v0 (Ettin-32M INT8)** | **0,8367** | **0,7553** | **0,7960** | **0,4464** | **0,3823** |

Métricas adicionales reportadas por el autor: `decoded_p0_share = 0,1169` (sin sesgo hacia la frase inicial), 7,43 párrafos marcados por artículo y 6,99 palabras de media por span. Paridad y velocidad: `min_ort_cos = 0,999451` frente a PyTorch FP32, 0 discrepancias de tokenización Python-JS, coseno WASM-Python de 1,000000, 209,3 ms p50 en WASM SIMD a un hilo sobre artículos de ~300 tokens y 6 párrafos, y 0,23 ms de re-decodificación del control deslizante.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo (ejecución en navegador vía WASM); el artefacto pesa 32,22 MB y cabe holgadamente en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y WASM. Para inferencia en servidor con ONNX Runtime, cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, con enorme margen, aunque no es su caso de uso previsto.
- Opciones de despliegue: ONNX Runtime (nativo o Web), WebAssembly con SIMD, y cualquier runtime compatible con ONNX (`ir_version=9`).
- Latencia y throughput: 209,3 ms p50 a un hilo en WASM SIMD sobre artículos de ~300 tokens; 0,23 ms por re-decodificación del umbral. No se publican cifras de throughput por lote.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de etiquetado semántico en la información disponible. Los únicos puntos de referencia son los baselines incluidos en la propia evaluación (frase inicial y TF-IDF), ya recogidos en la tabla de benchmarks. Como alternativas de la misma familia cabe citar el propio modelo base `jhu-clsp/ettin-encoder-32m` (sin la cabeza de saliencia) y la variante sucesora `dlwj/squintmark-v1-bilingual` (inglés y chino), para la que no se detallan métricas en esta información.

## Limitaciones y advertencias

- Solo inglés: no se ha evaluado ni declara soporte para otros idiomas en esta versión.
- Modelo discriminativo: no genera texto ni resúmenes; produce puntuaciones de saliencia que requieren una capa de presentación para convertirse en una experiencia de lectura.
- Evaluación limitada: 60 artículos de un único dominio de origen (FineWeb-Edu); el comportamiento en otros géneros (técnico, legal, conversacional) no está documentado.
- Riesgo de sesgo: no se reportan análisis de sesgo demográfico, temático ni de estilo; la saliencia aprendida puede favorecer convenciones de escritura periodística o académica.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones pueden marcar como estructurales frases que no lo son en textos atípicos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene revisar las condiciones del modelo base `jhu-clsp/ettin-encoder-32m` por si añade requisitos.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: madurez y mantenimiento no verificables.
- Dependencia de ONNX Runtime con soporte WASM SIMD para alcanzar las latencias declaradas; en navegadores sin SIMD el rendimiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/squintmark-v0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Sucesor bilingüe v1.1: https://huggingface.co/dlwj/squintmark-v1-bilingual
- Demo en vivo (Zero-Server): https://huggingface.co/spaces/dlwj/squintmark
