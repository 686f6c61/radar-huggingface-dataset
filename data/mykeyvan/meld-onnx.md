# mykeyvan/meld-onnx

## Resumen

MELD ONNX es una conversión comunitaria, no oficial, del modelo MELD a formato ONNX, publicada por el usuario mykeyvan. MELD es un modelo de detección de texto generado por IA basado en ModernBERT, desarrollado por el grupo anon-review-meld-2026 y descrito en el paper arXiv:2605.06903. El repositorio ofrece tres variantes de exportación —FP32, INT8 e INT4— del checkpoint fijado en el commit `1f6b099630b909a11fb9257f682c1eb41ba1f183`, sin fine-tuning ni recalibración adicional.

El modelo resuelve la tarea de clasificar documentos en inglés como humanos o generados por IA, devolviendo una puntuación por token (`ai_scores`) que se agrega a nivel de documento mediante la media del 25% superior de las puntuaciones de contenido. La versión INT8 es la recomendada por el autor: reproduce las decisiones de FP32 en los dos benchmarks evaluados con menor memoria pico, mientras que INT4 reduce el tamaño de descarga a costa de mayor deriva en las puntuaciones.

Su relevancia radica en que permite desplegar un detector de texto IA de alta precisión en entornos con recursos limitados (CPU o GPU modestas) usando ONNX Runtime, sin necesidad de cargar pesos de PyTorch en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) exportado a ONNX, opset 18 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana definida por `max_length` en `meld_config.json`; tope de truncado `cap_tokens` = 16384 |
| Tipos de cuantizacion | FP32, INT8 e INT4 (cuantizacion simétrica weight-only con `MatMulNBits`, block size 32, `accuracy_level=1` en 112 MatMuls del encoder; cabeza de scoring en FP32) |
| Idiomas soportados | inglés (`language: [en]`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) |

Tamaños aproximados de descarga por variante:

| Directorio | Descarga aproximada | Uso recomendado |
|---|---:|---|
| `fp32/` | 3.84 GiB | Referencia |
| `int8/` | 1.33 GiB | Recomendado |
| `int4/` | 0.89 GiB | El más pequeño; mayor deriva |

## Arquitectura y entrenamiento

El modelo base MELD emplea una arquitectura ModernBERT, un encoder transformer optimizado para contextos largos. La exportación ONNX mantiene el encoder y la cabeza de scoring, con las 112 matrices de multiplicación del encoder cuantizadas en las variantes INT8 e INT4 mediante `MatMulNBits` de ONNX Runtime 1.32.0. La cabeza de scoring permanece en FP32 en todas las variantes.

La inferencia opera por ventanas: el texto se tokeniza, se trunca a `cap_tokens` (16384 por defecto), se procesa en fragmentos de `max_length - 2` tokens y las puntuaciones por token se agregan tomando la media del `rho` (25%) superior de las puntuaciones de contenido. El umbral de decisión original es `4.697656`, calibrado para FPR 0.01.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión ONNX no implica fine-tuning ni recalibración: es una exportación directa del checkpoint upstream.

## Capacidades

- Detección de texto generado por IA en inglés a nivel de documento.
- Puntuación por token (`ai_scores`) que permite analizar qué fragmentos del documento tienen mayor probabilidad de ser generados por IA.
- Procesamiento de documentos largos mediante ventana deslizante con agregación del 25% superior de puntuaciones.
- Inferencia en CPU y GPU mediante ONNX Runtime, sin dependencia de pesos PyTorch en tiempo de ejecución.
- Tres niveles de cuantización para ajustar el equilibrio entre precisión y recursos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de contenido en plataformas educativas: el modelo puede puntuar ensayos y trabajos académicos en inglés para señalar posibles textos generados por IA, con umbral calibrado a FPR 0.01 y capacidad de procesar documentos de hasta 16384 tokens.
- Filtrado en pipelines de publicación de contenidos: integrado como paso previo a la publicación de artículos o reseñas, usando la variante INT8 en CPU para mantener latencia de cientos de milisegundos por documento.
- Auditoría de contenido en foros y comunidades: el scoring por token permite identificar qué secciones de un documento largo son sospechosas, útil para revisión humana posterior.
- Detección en entornos con GPU limitada: la variante INT8 reduce la VRAM pico a 4222 MiB en T4, adecuada para servidores con GPUs de gama media o entornos cloud con presupuesto ajustado.
- Despliegue en dispositivos edge o servidores sin GPU: la variante INT8 corre en CPU con ONNX Runtime, con latencia p50 de 364.5 ms en el benchmark T4 con dos hilos intra-op.
- Investigación en detección de texto IA: el repositorio incluye manifiestos con checksums y scripts de evaluación reproducibles sobre MELD-eval v1 y TextSight 2026, útil para comparar variantes de cuantización.
- Integración en pipelines de revisión editorial: como señal complementaria en flujos donde se requiere una puntuación numérica continua en lugar de una decisión binaria, permitiendo umbrales ajustables según el caso.

## Benchmarks y rendimiento

Evaluación en inglés sobre Tesla T4 con ONNX Runtime 1.32.0, batch uno, dos hilos intra-op de CPU, TF32 deshabilitado. Latencia medida como scoring en caliente de `ai_scores` (incluye transferencias GPU, excluye preprocesado). VRAM pico muestreada por worker.

### MELD-eval v1 clean (500 documentos humanos, 500 IA, seed 42)

| Precisión | Acuerdo vs FP32 | Falsos positivos | IA detectada | AUROC | Solapamiento top-token | p50 / p95 ms | VRAM pico MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP32 | 100.00% | 0/500 | 486/500 | 1.0000 | 100.00% | 316.5 / 688.6 | 6270 |
| INT8 | 100.00% | 0/500 | 486/500 | 1.0000 | 99.29% | 364.5 / 754.8 | 4222 |
| INT4 | 99.50% | 0/500 | 485/500 | 1.0000 | 90.47% | 375.7 / 769.5 | 3198 |

### TextSight 2026 (338 documentos humanos, 56 IA, seed 42)

Los resultados de esta evaluación están referenciados en la model card (ficheros `evaluation/textsight-2026/benchmark.json` y `summary.csv`), pero la tabla completa no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM pico medida en Tesla T4 durante el benchmark: 6270 MiB (FP32), 4222 MiB (INT8), 3198 MiB (INT4).
- GPU recomendadas: Tesla T4 es la GPU de referencia evaluada; por tamaño de memoria, caben también en RTX 3090, RTX 4090, A100, H100 y GPUs con al menos 6-7 GiB de VRAM para FP32 o 4-5 GiB para INT8.
- Cabe en GPU consumer: sí, en GPUs con 6 GiB o más para FP32 y 4 GiB o más para INT8/INT4.
- Despliegue: ONNX Runtime 1.32.0 (CPU o GPU). La model card indica explícitamente que estos bundles no usan el pipeline de clasificación de Transformers ni la CLI de PyTorch upstream. Requiere `transformers==5.8.0`, `huggingface_hub`, `numpy`, `safetensors` y PyTorch CPU solo para importar el canonicalizador upstream.
- Latencia (T4, batch 1, dos hilos intra-op): p50/p95 de 316.5/688.6 ms (FP32), 364.5/754.8 ms (INT8), 375.7/769.5 ms (INT4). La cuantización no redujo la latencia medida; el beneficio es la reducción de memoria y tamaño de descarga.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La model card únicamente compara las tres variantes de cuantización del propio modelo (FP32, INT8, INT4) entre sí, cuyos datos figuran en la sección de benchmarks.

## Limitaciones y advertencias

- Conversión no oficial: el repositorio es una exportación comunitaria de mykeyvan, sin fine-tuning, recalibración ni respaldo del autor original de MELD.
- Idioma: el modelo solo está entrenado y evaluado en inglés; el rendimiento en otros idiomas no está caracterizado.
- Riesgo de falsos positivos y negativos: en MELD-eval v1 detectó 486/500 documentos IA (14 no detectados) con 0 falsos positivos; en INT4 se pierde un documento IA adicional respecto a FP32.
- Deriva por cuantización: INT8 mantiene el 99.29% de solapamiento top-token respecto a FP32; INT4 baja al 90.47%, con mayor drift en las puntuaciones aunque las decisiones de documento apenas cambian.
- La cuantización no mejora la latencia: en el benchmark en T4, INT8 e INT4 fueron más lentos que FP32 en p50 y p95. El beneficio es memoria y tamaño.
- Carga de código Python: el ejemplo de uso importa `meld.py` del bundle, que es código Python ejecutado localmente; la model card advierte de cargar solo bundles de confianza.
- Dependencias específicas: requiere ONNX Runtime 1.32.0 y `transformers==5.8.0`; los bundles no son compatibles con el pipeline de clasificación estándar de Transformers.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia del modelo base `anon-review-meld-2026/meld` antes de uso en producción.
- El umbral de decisión (`4.697656`) está calibrado para FPR 0.01 en el benchmark; en dominios distintos puede requerir recalibración.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en textos no ingleses o dominios especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mykeyvan/meld-onnx
- Modelo base: https://huggingface.co/anon-review-meld-2026/meld/tree/1f6b099630b909a11fb9257f682c1eb41ba1f183
- Paper MELD: https://arxiv.org/abs/2605.06903
- Dataset MELD-eval v1: https://huggingface.co/datasets/odeveloper/meld-eval/tree/b0c10f3bdf7737aae2b61f6d0332f47c291a1319
- Dataset TextSight 2026: https://huggingface.co/datasets/textsightai/ai-text-detection-benchmark-2026/tree/423b1768f0827675295fd6dc3cd255ad2f411183
