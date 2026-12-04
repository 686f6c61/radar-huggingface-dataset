# Firworks/Ergo-dspark-GGUF

## Resumen

Ergo-dspark-GGUF es una conversión a formato GGUF de Ergo-dspark, el modelo borrador (draft model) oficial de decodificación especulativa del modelo Amazon Ergo 1.1T. Lo desarrolla Firworks a partir del modelo base de Amazon-FMR, y su función no es generar texto de forma autónoma, sino acelerar la inferencia del modelo grande prediciendo varios tokens futuros que luego el modelo objetivo verifica en paralelo. Con 3.238.110.721 parámetros totales, es un modelo auxiliar de pequeño tamaño relativo pensado para integrarse en pipelines de llama.cpp.

La relevancia de esta ficha es práctica: documenta cómo convertir y ejecutar correctamente el draft model en llama.cpp, incluyendo dos detalles críticos de configuración (uso obligatorio de caché KV del draft en BF16 y parches en el código del modelo Ergo) que, si se ignoran, degradan el modelo a una tabla de bigramas de Markov con una aceptación de en torno al 3,5 %. Con la configuración correcta, el autor reporta tasas de aceptación de hasta el 90,5 % en código Python y aceleraciones del 60 % sobre inferencia solo en CPU.

El modelo está disponible únicamente en inglés, bajo la licencia amazon-ergo-open-weight-license, y se distribuye en tres cuantizaciones (BF16, Q8_0 y Q4_K_M) con tamaños de 6,1 GiB, 3,3 GiB y 1,8 GiB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (draft model de decodificación especulativa, 5 capas, block-8, con cabezas Markov de rango 256 y cabeza de confianza) |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (ventana deslizante del draft KV cache); el modelo objetivo Ergo admite 65.536 en la configuración de ejemplo |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | GGUF (convertido desde safetensors con convert_hf_to_gguf.py) |

## Arquitectura y entrenamiento

Ergo-dspark es un modelo borrador de decodificación especulativa de 5 capas con block size 8, diseñado para leer los estados ocultos del modelo objetivo en las capas [2, 17, 32, 47, 62] (parámetro `dflash.target_layers`). Incorpora una cabeza Markov de rango 256, una cabeza de confianza (`dflash.has_confidence_head = true`) y muestreo desde ancla (`dflash.sample_from_anchor = true`). La conversión a GGUF preserva estos metadatos junto con el tokenizador y la configuración de Amazon-FMR/Ergo.

El modelo fue entrenado en BF16 con magnitudes de proyección lineal inusualmente grandes (por ejemplo, `layers.4.self_attn.v_proj.weight` con rms = 23,9 y max = 174), lo que provoca desbordamiento a +Inf en FP16 en la capa 4. Esta característica del entrenamiento condiciona toda la configuración de inferencia: es imprescindible usar `-ctkd bf16 -ctvd bf16` para el caché KV del draft. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Amazon Ergo 1.1T y sus cuantizaciones GGUF (incluida Firworks/Ergo-IQ2_S-GGUF).
- Predicción multi-token con block size 8 y verificación paralela por el modelo objetivo.
- Cabeza de confianza integrada para filtrar borradores de baja probabilidad (`--spec-draft-p-min`).
- Mayor aceptación en código directo y salida estructurada que en cadenas de razonamiento largas.
- No es un modelo conversacional autónomo: no genera texto final por sí mismo, sino que acelera al modelo objetivo.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio, tool calling ni agentes propias del draft model.

## Casos de uso

- Aceleración de inferencia de Ergo 1.1T en llama.cpp: cargar el draft con `-hfd Firworks/Ergo-dspark-GGUF:Q4_K_M` y `--spec-type draft-dspark` para reducir la latencia por token del modelo grande.
- Servidores de código en CPU-only: con `--spec-draft-n-max 4 --spec-draft-n-min 1 --spec-draft-p-min 0.35` se sostienen en torno a 4,5-4,6 tokens por paso y un 90,5 % de aceptación en Python, lo que justifica el uso en entornos sin GPU.
- Despliegue en hardware híbrido GPU/CPU: usar Q8_0 o BF16 con `--spec-draft-n-max 7` u 8 para maximizar la longitud media aceptada cuando hay margen de memoria.
- Reducción de coste en servidores de chat: la configuración verificada en `/v1/chat/completions` alcanza un 86,7 % de aceptación y un 59 % de mejora de throughput.
- Generación de salida estructurada y código en pipelines de CI/CD: la aceptación es significativamente mayor con `--reasoning off`, por lo que encaja en tareas de autocompletado y transformación de código.
- Investigación en decodificación especulativa: sirve como caso de estudio reproducible de draft models con cabeza de confianza y taps de estados ocultos en llama.cpp.
- Evaluación de cuantizaciones para drafts: permite comparar BF16, Q8_0 y Q4_K_M en términos de aceptación y velocidad con el mismo modelo objetivo.

## Benchmarks y rendimiento

Resultados verificados por el autor con Firworks/Ergo-IQ2_S-GGUF + Ergo-dspark-Q4_K_M.gguf, `-ctkd bf16 -ctvd bf16`, `--spec-draft-n-max 4 --spec-draft-n-min 1 --spec-draft-p-min 0.35`, solo CPU en 2× Intel Xeon E5-2690 v3, dual-NUMA intercalado, `-t 32 --poll 50 -fa on`:

| Carga de trabajo | Sin draft | Con Ergo-dspark-Q4_K_M | Aceptación | Longitud media aceptada | Aceleración |
|---|---:|---:|---:|---:|---:|
| Código Python (`--temp 0`, `--reasoning off`) | 2,0 t/s | 3,2 t/s | 90,5 % | 4,62 | +60 % |
| Código Python (`--temp 0.8`, `--reasoning off`) | 2,0 t/s | 3,2 t/s | 89,1 % | 4,52 | +60 % |
| `/v1/chat/completions` en vivo (`--temp 0.6`, `--reasoning off`) | 2,0 t/s | 3,18 t/s | 86,7 % | no disponible | +59 % |
| Chat con thinking + código (`--temp 0.8`) | 2,1 t/s | 2,2 t/s | 55,3 % | 3,02 | +5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el draft: aproximadamente 6,1 GiB en BF16, 3,3 GiB en Q8_0 y 1,8 GiB en Q4_K_M.
- Caché KV del draft: unos 640 MiB con ventana deslizante de 32K y `-ctkd bf16 -ctvd bf16`.
- GPU recomendadas: no especificadas por el autor; el modelo está pensado para acompañar al modelo objetivo Ergo, cuyo requisito de memoria domina el despliegue.
- Cabe en GPU de consumo: el draft Q4_K_M (1,8 GiB) es apto para GPUs de consumo, aunque el modelo objetivo Ergo 1.1T condiciona la viabilidad global.
- Opciones de despliegue: llama.cpp (llama-server) con `--spec-type draft-dspark`; carga directa desde Hugging Face con `-hfd`.
- Latencia y throughput: medidos solo en CPU en el hardware indicado; no hay datos de GPU publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Formato |
|---|---:|---|---|---|---|
| Ergo-dspark-GGUF (este) | 3,24 B | 32K (draft KV) | Draft de decodificación especulativa para Ergo 1.1T | amazon-ergo-open-weight-license | GGUF |
| Amazon-FMR/Ergo-dspark | 3,24 B | no disponible | Modelo base del draft, en safetensors | amazon-ergo-open-weight-license | safetensors |
| Firworks/Ergo-IQ2_S-GGUF | no disponible | 65.536 en la configuración de ejemplo | Modelo objetivo cuantizado a IQ2_S | amazon-ergo-open-weight-license | GGUF |

No se dispone de datos sobre otros draft models comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el modelo objetivo Ergo no produce texto útil.
- Configuración crítica: con el caché KV del draft en f16 o f32 (con `-fa on`) la capa 4 desborda a +Inf y el modelo se degrada a una tabla de bigramas con en torno al 3,5 % de aceptación. Es obligatorio `-ctkd bf16 -ctvd bf16`.
- Requiere un parche en `src/models/ergo.cpp` (asignaciones `res->t_layer_inp`) para que el draft lea los estados ocultos; sin él, la compilación aborta con `GGML_ASSERT`.
- La aceptación cae al 55,3 % en modo thinking con código, con una aceleración de solo el 5 %; conviene `--reasoning off` para tareas directas.
- Solo soporta inglés.
- Licencia amazon-ergo-open-weight-license: revisar los términos antes de uso comercial.
- Riesgo de alucinación heredado del modelo objetivo; el draft no corrige errores semánticos, solo acelera.
- Sin descargas ni likes en el momento de la consulta; proyecto reciente y poco validado por la comunidad.
- Los benchmarks proceden del propio autor y de un único entorno CPU; no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Firworks/Ergo-dspark-GGUF
- Modelo base del draft: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Modelo objetivo: https://huggingface.co/Amazon-FMR/Ergo
- Cuantización del objetivo: https://huggingface.co/Firworks/Ergo-IQ2_S-GGUF
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-dspark/blob/main/LICENSE.md
