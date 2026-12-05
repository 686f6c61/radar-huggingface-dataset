# ahrazzle/silimuse-30b-v2

## Resumen

SiliMuse-Glimmer-30B v2 es una cuantización extrema del modelo denso `meta-models/Muse-Glimmer-30B`, publicada por el usuario ahrazzle bajo el identificador `ahrazzle/silimuse-30b-v2`. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado del checkpoint original en un único archivo binario propietario con extensión `.slqw` (versión v5) de 8,1677 GiB, diseñado para ejecutarse en un entorno de 8 GiB de VRAM y 31 GiB de RAM del sistema anfitrión. El objetivo declarado es comprimir un modelo de 30 mil millones de parámetros hasta un tamaño manejable en GPUs de consumo sin perder completamente la fidelidad de los pesos.

El modelo base es un transformer denso de 52 capas con atención de ventana deslizante (SWA-2048) en proporción 3:1 respecto a capas globales, sin codificación posicional rotatoria en las capas globales (NoPE), con dimensión oculta de 6656 y vocabulario de 202 048 tokens. La cuantización emplea varios códecs de bloque: D4_SHIFT256_H64 a 2,125 bits por peso para proyecciones lineales, E8_H64 a 4,125 bpw para el LM head, MXFP8_G32 a 8,25 bpw para los embeddings y FP32_RAW para 209 tensores sensibles (normalizaciones y similares).

La relevancia de esta publicación es doble: por un lado, explora técnicas de compresión agresiva (por debajo de 3 bits por peso de media) sobre un modelo grande; por otro, es honesta respecto a sus límites, ya que el propio autor indica que la verificación se ha limitado a comprobaciones en CPU (CRC-32, SHA-256 y SQNR de desquantización zero-shot), mientras que el ajuste real en 8 GiB de VRAM, el throughput de decodificación y la precisión downstream en hardware Ampere quedan pendientes de evaluación en etapa 3. El repositorio tiene cero descargas y cero likes en el momento de redactar esta ficha, lo que sugiere que es una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, atención híbrida SWA-2048 (3:1 respecto a capas globales), capas globales NoPE, dimensión oculta 6656 |
| Parametros totales | 30B (modelo base); el archivo cuantizado ocupa 8 770 051 200 bytes (8,1677 GiB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (objetivo de runtime, no verificado en etapa 2) |
| Tipos de cuantizacion | D4_SHIFT256_H64 (2,125 bpw), E8_H64 (4,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW (32 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Archivo binario propietario `.slqw` v5 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-30B` es un transformer denso de 52 capas con dimensión oculta 6656 y vocabulario de 202 048 tokens. Emplea una mezcla de atención: ventana deslizante de 2048 tokens en tres de cada cuatro capas y atención global en la restante, con las capas globales configuradas sin codificación posicional rotatoria (NoPE). Esta combinación busca reducir el coste de atención en contexto largo manteniendo capacidad de modelado global. El checkpoint empaquetado conserva 627 tensores y descarta 809 tensores correspondientes a la torre de visión y al proyector multimodal, por lo que la variante publicada es exclusivamente de texto.

Sobre el entrenamiento original (número de tokens, composición del dataset, si hubo RLHF o DPO) no se proporciona información en la model card. La contribución técnica de esta publicación no es el entrenamiento sino el esquema de compresión: un empaquetado en un único binario con cabecera que describe geometría (capas, oculto, vocabulario), histograma de códecs y tasas de almacenamiento por bloque. La verificación realizada en CPU comprobó la integridad del archivo (CRC-32, SHA-256, paridad con `SHA256SUMS`) y la calidad de desquantización zero-shot mediante SQNR sobre una muestra de tensores: mínimo 9,8396 dB (suelo calibrado ≥ 8,0 dB), media solo de tensores cuantizados 19,8011 dB (suelo ≥ 14,0 dB), exactitud de FP32_RAW 99,0 dB y media global 39,6008 dB, sin valores no finitos. No se ejecutaron pruebas de perplejidad, recuperación LoRA K=1 ni ejecución real en GPU Ampere de 8 GiB.

## Capacidades

- Generación de texto autoregresiva en modalidad exclusivamente textual (sin visión, audio ni vídeo).
- Razonamiento y respuesta a instrucciones heredados del modelo base, sujetos a la degradación introducida por la cuantización agresiva.
- Soporte de contexto de hasta 32 768 tokens como objetivo de runtime (no verificado).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Experimentación en investigación sobre cuantización extrema: el archivo `.slqw` v5 y sus recibos de SQNR permiten estudiar el impacto de códecs por debajo de 3 bpw en un modelo de 30B, comparando la fidelidad de pesos con el rendimiento downstream una vez validado el runtime.
- Despliegue en estaciones de trabajo con GPU de 8 GiB: el empaquetado apunta a un sobre de 8 GiB de VRAM y 31 GiB de RAM, lo que permitiría probar un modelo de 30B en hardware de consumo, siempre que se implemente el kernel de runtime correspondiente y se validen las métricas pendientes.
- Generación de texto offline en entornos con recursos limitados: una vez verificado el runtime, podría emplearse para tareas de redacción o resumen en local sin depender de servicios en la nube, aceptando la pérdida de precisión de la cuantización.
- Reproducción de pipelines de compresión: los recibos (`stage2_sqnr_receipt.json`, `SHA256SUMS`) y la especificación de códecs sirven como referencia para replicar o auditar el proceso de empaquetado sobre otros checkpoints.
- Evaluación comparativa de códecs de cuantización: los cuatro códecs activos (D4_SHIFT256_H64, E8_H64, MXFP8_G32, FP32_RAW) permiten analizar el compromiso entre tasa de bits y SQNR por tipo de tensor.
- Base para recuperación con LoRA: el autor menciona una prueba `K=1` LoRA recovery pendiente; si se valida, el modelo podría adaptarse a dominios concretos con bajo coste de memoria, aunque esto aún no está confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización (SQNR, RMSE, error absoluto máximo) sobre una muestra del 0,02 % de los elementos en los tensores de embeddings y LM head, y sobre el 100 % en dos tensores pequeños:

| Codec | Tensor | Elementos muestreados | SQNR (dB) | RMSE | Error abs. max. |
|---|---|---|---|---|---|
| E8_H64 | `lm_head.weight` | 259 584 / 1 344 831 488 (0,02 %) | 18,0155 | 0,007846 | 0,050049 |
| MXFP8_G32 | `embed_tokens.weight` | 259 584 / 1 344 831 488 (0,02 %) | 31,5482 | 0,001653 | 0,011719 |
| FP32_RAW | `layers.0.input_layernorm.weight` | 6656 / 6656 (100 %) | 99,0000 | 0,000000 | 0,000000 |
| D4_SHIFT256_H64 | `layers.0.self_attn.k_proj.weight` | 1 703 936 / 1 703 936 (100 %) | 9,8396 | 0,001974 | 0,012939 |

La perplejidad del modelo completo, la precisión en tareas y el rendimiento en GPU están marcados como `NOT_RUN_IN_STAGE2`.

## Requisitos de hardware

- VRAM estimada: 8 GiB (objetivo declarado del empaquetado, no verificado en runtime).
- RAM del sistema: 31 GiB (objetivo declarado).
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB como objetivo; no se especifican modelos concretos (podría tratarse de RTX 3060 Ti, RTX 3070, RTX 4060 Ti u otras con 8 GiB).
- Cabe en GPU de consumo de 8 GiB según el diseño, pero el ajuste real está pendiente de validación.
- Opciones de despliegue: no se documentan. El formato `.slqw` v5 y la librería `custom-cuda` implican que se requiere un runtime específico no incluido en el repositorio; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no medidos; la telemetría NVML está ausente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliMuse-Glimmer-30B v2 | 30B (cuantizado a 8,17 GiB) | 32 768 (objetivo) | `.slqw` v5 propietario | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-30B (base) | 30B | No disponible | safetensors | Apache 2.0 | Hugging Face (referenciado) |
| Otras cuantizaciones de 30B (GGUF/AWQ/GPTQ) | 30B | Variable | GGUF, safetensors | Según base | Amplia disponibilidad |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Modalidad exclusivamente textual: se han eliminado 809 tensores de visión y del proyector multimodal, por lo que no acepta imágenes, vídeo ni audio.
- Métricas de runtime no verificadas: el ajuste en 8 GiB de VRAM, el throughput de decodificación, el comportamiento de la caché KV y la precisión downstream en hardware Ampere están pendientes de la etapa 3.
- Calidad de cuantización limitada: el SQNR mínimo medido es de 9,8396 dB en un tensor de proyección, un valor bajo que sugiere degradación notable en algunas capas; la media de tensores cuantizados es de 19,8011 dB.
- Muestreo reducido: las métricas de embeddings y LM head se calculan sobre el 0,02 % de los elementos, lo que limita la representatividad.
- Sin soporte de tooling estándar: el formato `.slqw` y la librería `custom-cuda` no son compatibles con los ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI), lo que dificulta su integración en producción.
- Licencia: Apache 2.0 heredada del modelo base, que permite uso comercial, pero debe revisarse el texto completo en `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt` para confirmar obligaciones de atribución.
- Sin validación comunitaria: cero descargas y cero likes, sin evidencia de uso en producción.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Riesgo de alucinación: no evaluado para esta variante cuantizada; la degradación de pesos puede incrementarlo respecto al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahrazzle/silimuse-30b-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
- Commit fijado del modelo base: `1297fd7dfeac4598948a5d15886968435c81c2b7`
