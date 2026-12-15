# lmxxf/Qwen3.8-Flash-Next-QSA-CrossLayer-Lens

## Resumen

`lmxxf/Qwen3.8-Flash-Next-QSA-CrossLayer-Lens` es un conjunto de 12 matrices de proyección lineal de rango completo en `BF16` (30 MiB en total) entrenadas para predecir, a partir de la activación residual de una capa cercana, la consulta del indexador de atención dispersa (`QSA`) de la capa objetivo en el modelo base `Qwen/Qwen3.8-Flash-Next`. No es un modelo de lenguaje en sí, sino un artefacto auxiliar de investigación orientado a experimentos de prefetch asíncrono de sectores KV desde SSD NVMe dentro del motor `lmxxf/Strata`.

El problema que aborda es el coste de lectura de la caché KV cuando el contexto alcanza 1M de tokens: si se puede anticipar qué bloques seleccionará el indexador de cada capa QSA antes de que esa capa se ejecute, es posible precargar esos sectores desde disco de forma solapada con el cálculo. Cada matriz `P_l` tiene forma `2560 × 512` y mapea el residual de la capa `l - d` (con `d ∈ {1, 2}`) a la consulta pre-RoPE del indexador de la capa `l`, para las 12 capas QSA del modelo base (`L03` a `L47`, cada 4 capas).

Es relevante ahora porque documenta con métricas reales, y no solo offline, el equilibrio entre ganancia de predicción y coste de hardware en un caso concreto: en una `RX 9070 XT 16 GB` con un pool caliente en VRAM de 512 MiB, el prefetch cruzado entre capas resulta net negativo (`23.31 → 18.44 tok/s` a 1M), lo que lo convierte en una línea base útil para investigación en almacenamiento e interconexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales de rango completo sobre el modelo base `Qwen3.8-Flash-Next` (`48` capas = `12 × [3 Gated DeltaNet + 1 QSA]`, `d_model = 2,560`, ancho de consulta del indexador QSA `4 × 128 = 512`) |
| Parametros totales | 12 matrices de `2560 × 512` en `BF16` (`2.5 MiB` por capa, `30.0 MiB` totales); parámetros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE); no disponible para el modelo base |
| Longitud de contexto | No disponible en la información proporcionada; los experimentos del autor se realizan a `1M` tokens sobre el modelo base |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `BF16` |
| Idiomas soportados | No disponibles en la metadata de Hugging Face; los datos de calibración son documentos largos bilingües inglés/chino de Wikipedia |
| Licencia | MIT |
| Formato de pesos | `projection.bf16` (binario propio: `uint8[12]` de pasos `d_l` + array contiguo `bfloat16` `[12, 512, 2560]`) y `projection.safetensors` (`qsa_layer_XX.proj_from_minus_D.weight`, `[512, 2560]`, `torch.bfloat16`) |

## Arquitectura y entrenamiento

El artefacto se compone de 12 matrices `P_l ∈ R^(2560 × 512)` en `BF16`, una por cada capa QSA del modelo base en las posiciones `L03, L07, L11, L15, L19, L23, L27, L31, L35, L39, L43, L47`. Cada matriz proyecta el residual de una capa anterior `x_(l-d)` a la consulta pre-RoPE del indexador QSA de la capa `l`. El paso de anticipación `d` se seleccionó en validación: `d=1` para 10 capas y `d=2` para `L39` y `L47`. El binario `projection.bf16` ocupa `31,457,292` bytes e incluye en sus 12 primeros bytes el vector de pasos `[1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2]`, seguido del array `[12, 512, 2560]` en orden de filas.

El entrenamiento es puramente de regresión sobre activaciones, sin ajuste del modelo base. Se usaron 100 documentos largos de Wikipedia bilingües inglés/chino estrictamente disjuntos: 70 de entrenamiento (`88,595` tokens), 14 de validación (`18,708` tokens) y 16 de test reservado (`16,991` tokens). El ajuste se resolvió en forma cerrada mediante regresión ridge `P_0 = (X^T X + λ I)^(-1) X^T Q`, seguido de un ajuste fino con pérdida de coseno ponderada por cabezas de atención, ejecutado en `DGX Spark`. El repositorio incluye scripts reproducibles (`calibrate.py`, `fit.py`, `score_lens.py`) y los registros `validation.json` y `heldout.json`.

## Capacidades

- Predicción de la consulta pre-RoPE del indexador QSA de cada capa objetivo a partir del residual de una capa anterior, con pasos de anticipación `d=1` o `d=2`.
- Soporte de prefetch asíncrono de sectores KV desde SSD NVMe en `lmxxf/Strata` v0.2+ mediante los flags `--kv-ssd --kv-svd-lens`.
- Descarga y verificación automática de `projection.bf16` desde Hugging Face al lanzar el script si no se indica ruta local.
- Compatibilidad con el índice QSA en `FP32` por defecto; el autor advierte de omitir `--idx-int8` al probar el prefetch cruzado.
- Exportación estándar en SafeTensors para inspección en Python/PyTorch.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento de múltiples pasos por sí mismo.

## Casos de uso

- Investigación de prefetch de caché KV en contexto largo: usar las 12 matrices para anticipar los bloques que seleccionará cada capa QSA y solapar la lectura de sectores desde NVMe con el cálculo de las capas previas, midiendo el impacto en `tok/s` a 1M de contexto.
- Evaluación de arquitecturas de atención dispersa: comparar la similitud coseno de la consulta predicha frente a la real (`0.9555` calibrado frente a `0.8062` sin calibrar) para decidir si una política de prefetch es viable en un hardware dado.
- Diseño de sistemas de almacenamiento para inferencia: usar la métrica de `Top-512` overlap (`79.46%`) y el recall/precisión de sectores en pool frío (`63.86% / 44.46%`) para dimensionar el pool caliente en VRAM y el ancho de banda de PCIe necesarios.
- Línea base reproducible para papers: el repositorio incluye los scripts de recolección de activaciones, ajuste y puntuación, lo que permite replicar el experimento sobre otros modelos con capas QSA o con indexadores dispersos similares.
- Análisis de coste/beneficio en GPUs de consumo: el autor publica el resultado en `RX 9070 XT 16 GB` (`23.31 → 18.44 tok/s` a 1M), útil para justificar o descartar el prefetch cruzado en despliegues domésticos con `PCIe ×16`.
- Integración en el motor `Strata` para pruebas de regresión: ejecutar `.\run-1m-16g.bat --kv-ssd --kv-svd-lens` como comparativa frente a la caché SSD sin lente y validar que la salida mantiene `0-bit diff` con el modelo base.
- Estudio de calibración de lentes de interpretabilidad: el método de regresión ridge más ajuste coseno ponderado por cabeza es transferible a otros pares de capas para estudiar cómo evoluciona la consulta de atención a lo largo de la profundidad.

## Benchmarks y rendimiento

Métricas offline sobre el conjunto de test reservado y métricas en hardware real (`RX 9070 XT 16 GB`), según el autor:

| Metrica | Sin calibrar (`d=1`) | Lente calibrada (`projection.bf16`) |
|---|---:|---:|
| Similitud coseno de la consulta post-RoPE | 0.8062 | 0.9555 |
| Solapamiento `Top-512` de bloques (test reservado) | 55.88% | 79.46% |
| Recall / precision de sectores en pool frío | 23.51% / 8.34% | 63.86% / 44.46% |
| Recall de fallos en SSD en vivo a 1M (`512 MiB` de pool caliente) | — | 12.91% (precision 7.26%, amplificación de lectura SSD 2.66×) |

Métricas de sistema reportadas por el autor en `RX 9070 XT 16 GB`:

| Metrica | Valor |
|---|---|
| Llamadas a 1M que finalizan antes de la capa objetivo | 98.75% (1,422 / 1,440) |
| Bloques ancla predecibles interceptados por el pool caliente de 512 MiB | 90.72% |
| Coste de escanear el índice QSA `FP32` de 1.50 GiB en el subgrafo GPU | 11.49 ms/token |
| Espera en primer plano de E/S `IOCP` | 3.10 ms/token |
| Rendimiento a 1M con y sin prefetch cruzado | 23.31 → 18.44 tok/s |

## Requisitos de hardware

- VRAM adicional para las lentes: 30.0 MiB en `BF16` para las 12 matrices, más el índice QSA en `FP32` del modelo base (`1.50 GiB` según la medición del autor).
- Memoria del pool caliente: el experimento de referencia usa un pool compartido de `512 MiB` en VRAM.
- GPU recomendadas: el autor valida en `RX 9070 XT 16 GB` (ROCm HIP) y menciona soporte en Windows CUDA; no se publican requisitos para `A100`, `H100` ni `RTX 4090`.
- Cabe en GPU de consumo: sí, con 16 GB de VRAM en el caso medido; el cuello de botella es el escaneo del índice `FP32` y el ancho de banda de `PCIe ×16`, no la memoria de las lentes.
- Opciones de despliegue: `lmxxf/Strata` v0.2+ con `--kv-ssd --kv-svd-lens`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están soportadas por este artefacto, que no es un modelo servible.
- Latencia y throughput: `11.49 ms/token` de escaneo del índice en GPU frente a `3.10 ms/token` de espera de E/S en primer plano; resultado neto `23.31 → 18.44 tok/s` a 1M con el prefetch activado.

## Comparativa con modelos similares

No se han identificado alternativas públicas directas a este artefacto (lentes de proyección cruzada entre capas para indexadores de atención dispersa). La comparación se plantea frente a configuraciones del mismo motor `Strata`:

| Configuracion | Prediccion de bloques | Coste adicional | Resultado a 1M |
|---|---|---|---|
| Sin lente, con `--kv-ssd` | No aplica | Solo E/S en primer plano | Línea base del motor |
| Con `--kv-svd-lens` y pool caliente de 512 MiB | `79.46%` de solapamiento `Top-512` offline | `11.49 ms/token` de escaneo del índice `FP32` | `23.31 → 18.44 tok/s` (regresión) |
| Con `--kv-svd-lens` y pool caliente mayor | Igual predicción offline | Igual coste de escaneo | No disponible |

## Limitaciones y advertencias

- El artefacto no es un modelo de lenguaje: no genera texto ni puede desplegarse como servicio de inferencia; depende del modelo base `Qwen/Qwen3.8-Flash-Next` y del motor `lmxxf/Strata`.
- En el hardware medido (`RX 9070 XT 16 GB`, `PCIe ×16`), el prefetch cruzado reduce el rendimiento (`23.31 → 18.44 tok/s` a 1M) porque el escaneo del índice `FP32` (`11.49 ms/token`) supera la espera de E/S (`3.10 ms/token`) y el pool caliente ya intercepta el `90.72%` de los bloques ancla predecibles.
- El recall real de fallos en SSD en vivo a 1M es bajo (`12.91%`, con `2.66×` de amplificación de lectura), muy inferior al `79.46%` de solapamiento offline.
- La calibración se hizo con 100 documentos de Wikipedia bilingües inglés/chino; el comportamiento fuera de ese dominio no está documentado.
- El paso de anticipación `d` está fijado por capa (`d=2` solo en `L39` y `L47`); no se documenta si es óptimo para otros modelos o contextos.
- Requiere el índice QSA en `FP32`; el autor indica omitir `--idx-int8` al probar el prefetch cruzado, lo que impide combinar esta técnica con la cuantización del índice.
- Licencia MIT para las lentes, pero el uso del modelo base queda sujeto a la licencia de `Qwen/Qwen3.8-Flash-Next`, no detallada en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmxxf/Qwen3.8-Flash-Next-QSA-CrossLayer-Lens
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor `Strata`: https://github.com/lmxxf/Strata
