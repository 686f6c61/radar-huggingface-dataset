# jpllm/t5-rewriter

## Resumen

`jpllm/t5-rewriter` es un modelo encoder-decoder de tipo T5Gemma afinado por el usuario jpllm a partir de `google/t5gemma-s-s-ul2-it` para simplificación de texto y reescritura estilo ELI5 (explicar como a un niño). Su propósito es generar resúmenes cortos y accesibles de entre 60 y 85 tokens a partir de textos educativos en inglés, con el objetivo principal de producir datos sintéticos a gran escala para que modelos más pequeños adquieran fluidez, estructura y estilo accesible.

Lo más relevante es su reducción agresiva de tamaño: partiendo de los ~312M de parámetros del modelo base, se podó el vocabulario BPE de 256.000 a 32.768 tokens, eliminando el sesgo hacia inglés y manteniendo cierre de fusiones BPE, caracteres ASCII y los 256 tokens de byte-fallback, hasta dejar el modelo en 83,9M de parámetros y ~168 MB en `bfloat16`.

Se entrenó sobre 11.113 ejemplos de entrenamiento del dataset `jpllm/rewrite-mercury3`, compuesto por textos de `HuggingFaceFW/fineweb-edu` simplificados por el modelo mercury-3. Está orientado al throughput (hasta ~175 documentos/s en una NVIDIA L4), no a la exhaustividad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma encoder-decoder (transformer, base `google/t5gemma-s-s-ul2-it`) |
| Parametros totales | 83.928.064 (~83,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada en entrenamiento; generaliza a 1024 en inferencia; ~80-85 tokens de salida |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor demuestra `bfloat16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Otros datos de la ficha: ID `jpllm/t5-rewriter`, pipeline `summarization`, descargas 0 y likes 0 en el momento de la consulta, creado y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

Arquitectura encoder-decoder heredada de `google/t5gemma-s-s-ul2-it`. La innovación principal es la poda de vocabulario: en el modelo original ~84% de los parámetros (~262M) estaban en las dos matrices de embeddings de `256.000 × 512` (`encoder.embed_tokens` y `decoder.embed_tokens` atada a `lm_head`). Se recortó el vocabulario a 32.768 tokens manteniendo tokens especiales, los 256 tokens de byte-fallback, caracteres ASCII y los subwords ingleses más frecuentes con cierre de fusiones BPE, lo que da 0 tokens `<unk>` y permite ida y vuelta sin pérdida. Las dos matrices se recortaron a `32.768 × 512`, reduciendo los parámetros de 312,0M a 83,9M (-73,1%).

Entrenamiento de 2 épocas (694 pasos de optimizador, batch efectivo 32) con AdamW, `lr = 2e-5` con 5% de calentamiento lineal y decaimiento coseno hasta `2e-6`, pesos maestros en `fp32` con autocast en `bfloat16`. Datos de entrada hasta 512 tokens. No se documenta RLHF ni DPO; el objetivo es la generación masiva de datos sintéticos, priorizando throughput y estilo limpio sobre exhaustividad factual.

## Capacidades

- Simplificación y reescritura de textos educativos en inglés a resúmenes cortos, estilo ELI5 (60-85 tokens).
- Generación de datos sintéticos a escala para entrenar modelos pequeños (en la línea de TinyStories / FinePhrase).
- Lectura de prompts asistidos con plantilla de chat (`apply_chat_template`) con instrucción en inglés.
- Buena generalización a entradas de hasta 1024 tokens aunque se entrenó con 512.
- Decodificación determinista (`do_sample=False`) o con muestreo ligero (`temperature=0.6`, `top_p=0.9`) para aumentar diversidad léxica.
- Sin capacidades de visión, audio, tool calling ni razonamiento multi-paso documentadas.

## Casos de uso

- Generación de corpus sintético para preentrenamiento de modelos pequeños: el modelo reescribe documentos de FineWeb-Edu en resúmenes accesibles con throughput de ~175 docs/s en L4 (~631k docs/h), lo que permite crear millones de ejemplos en un día.
- Destilación de estilo accesible en modelos de juguete: se generan pares (texto complejo, resumen simple) para que un modelo pequeño aprenda estructura y fluidez lingüística.
- Simplicación de documentación educativa o técnica en inglés: la ventana de 512-1024 tokens cubre párrafos y noticias técnicas, produciendo salidas breves y legibles.
- Etiquetado de calidad de generación en pipelines de datos: procesar en lote y filtrar con el modelo como reescritor de referencia.
- Evaluación de la viabilidad de modelos podados en producción: sirve como ejemplo reproducible de poda de vocabulario para modelos multilingües que se restringe a inglés.
- Prototipado rápido en GPU de consumo o en CPU: los 83,9M de parámetros y 168 MB en `bfloat16` permiten pruebas locales sin gran infraestructura.
- Investigación sobre coste de vocabulario: permite medir el impacto de reducir 256k a 32k tokens en calidad por perplexidad frente a los resultados del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la información disponible. El autor sí reporta perplexidad de validación (300 ejemplos reservados) y throughput de inferencia:

| Etapa | Longitud encoder | Val loss | Val PPL |
|---|---:|---:|---:|
| Zero-shot (podado 32k) | 512 | 3,0070 | 20,23 |
| Tras época 1 | 512 | 2,4388 | 11,46 |
| Tras época 2 | 512 | 2,3256 | 10,23 |
| Tras época 2 (extrapolado) | 1024 | 2,2357 | 9,35 |

| Configuración | Batch máximo | Throughput end-to-end | VRAM pico |
|---|---:|---:|---:|
| 512 → 80 tokens | 512 | ~175 docs/s (~14.000 tok/s, ~631k docs/h) | 10,0 GB |
| 1024 → 80 tokens | 128 | ~76 docs/s (~6.100 tok/s, ~275k docs/h) | 9,8 GB |

Ambas medidas sobre NVIDIA L4 con `bfloat16` + `torch.compile` + `StaticCache`.

## Requisitos de hardware

- VRAM en `bfloat16`: ~168 MB de pesos; la VRAM pico reportada en inferencia por lotes es de ~10,0 GB (batch 512 a 512 tokens) y ~9,8 GB (batch 128 a 1024 tokens) en L4, dominada por la caché estática y las activaciones.
- Con batch pequeño (1 a 8), el modelo cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 3090, RTX 4090. En cuantización FP16/BF16 los pesos rondan los 0,17 GB, así que es desplegable también en CPU.
- GPU recomendadas para throughput alto: NVIDIA L4 (datos del autor), A10, A100 o H100, aunque el modelo es tan pequeño que el cuello de botella será la gestión de lotes y el tokenizador.
- Opciones de despliegue: librería `transformers` (`AutoModelForSeq2SeqLM`) con `torch.inference_mode()`; opciones de cuantización o ejecución en `llama.cpp`/`ollama`/`vLLM` no están documentadas por el autor y podrían ser limitadas al ser encoder-decoder.
- Latencia y throughput documentados: ~175 docs/s (L4, 512→80) y ~76 docs/s (L4, 1024→80) con `torch.compile`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `jpllm/t5-rewriter` | 83,9M | 512 (entrenamiento), 1024 (inferencia) | Inglés | No disponible | Hugging Face |
| `google/t5gemma-s-s-ul2-it` (base) | ~312M | ~1024 | Multilingüe (vocab 256k) | No disponible en esta ficha | Hugging Face |
| Modelos tipo T5-small | ~60M | 512 | Multilingüe | Apache 2.0 (según versión original T5) | Amplia |

La diferencia principal frente al modelo base es el tamaño (73,1% menos parámetros) y el vocabulario reducido, que abarata coste de memoria e inferencia a cambio de restringirse a inglés. Frente a T5-small, el modelo está afinado específicamente para simplificación estilo ELI5, no para tareas generales. Alternativas documentadas de forma oficial en esta ficha no disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar uso comercial. Verificar antes de desplegar.
- Idioma restringido a inglés: el vocabulario podado a 32k tokens y el entrenamiento sobre FineWeb-Edu hacen que no se espere buen rendimiento fuera de inglés.
- Prioriza estilo y fluidez sobre exhaustividad factual; el propio autor indica que no busca fidelidad factual estricta, así que puede introducir u omitir detalles.
- Riesgo de alucinación en resúmenes: al tratarse de un generador de texto corto sin verificación factual, los resúmenes deben validarse antes de usarse en aplicaciones sensibles.
- Ventana de entrenamiento de 512 tokens; aunque generaliza a 1024, entradas más largas requerirán truncado.
- Salida limitada (~60-85 tokens, `max_new_tokens=128` en ejemplo): no apto para resúmenes largos.
- Dataset sintético (simplificado por mercury-3): puede heredar sesgos y artefactos de FineWeb-Edu y del modelo generador.
- Sin benchmarks estándar publicados; la evaluación disponible es solo perplexidad de validación y throughput.
- Repositorio recién creado (0 descargas, 0 likes): ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpllm/t5-rewriter
- Modelo base: https://huggingface.co/google/t5gemma-s-s-ul2-it
- Dataset de entrenamiento: https://huggingface.co/datasets/jpllm/rewrite-mercury3
- Texto educativo origen: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Referencias del autor al enfoque TinyStories / FinePhrase (no se incluyen enlaces directos en la ficha original)
