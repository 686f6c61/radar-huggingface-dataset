# EduardoMora/ColdSnow-Qwen3.8-27B-v2

## Resumen

ColdSnow-Qwen3.8-27B-v2 es un ajuste fino (finetune) de Qwen/Qwen3.8-27B desarrollado por el usuario EduardoMora, orientado a la toma de decisiones probabilísticas tipadas. En lugar de generar texto token a token, el modelo ejecuta una única pasada de prefill y lee directamente los logits de la posición final para emitir decisiones estructuradas de tres tipos: elección entre candidatos (`choice`), binaria (`noul`) y puntuación ordinal (`score`). El token de salida generado es siempre cero (`output_tokens = 0`), lo que reduce la latencia a una sola pasada de prefill.

El modelo se distribuye en dos revisiones de precisión del mismo ajuste: una variante FP8 dinámica (`compressed-tensors`, rama `main`, unos 30 GB y ~28,4 GiB de VRAM en vLLM) pensada para servir en producción, y una variante BF16 completa (rama `bf16`, unos 54 GB) para hardware sin tensor cores FP8. Aplica calibración posterior por temperatura (`calibration.json`) por tipo de decisión y está evaluado con el conjunto público de JevBench: 231 ítems no vistos, con una exactitud global de 0,892 en FP8 y 0,905 en BF16 frente al 0,831 del modelo base.

Su relevancia actual radica en un patrón de despliegue poco común: un modelo de 27B-parámetros reconvertido en clasificador calibrado de una sola pasada, con prefijo común entre preguntas para reutilizar la caché KV, y con divulgación explícita de que no se usaron ítems de JevBench (públicos ni sellados) en el ajuste ni en la calibración.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3.5; el checkpoint contiene además un codificador de visión no utilizado en modo texto) |
| Parametros totales | 27B, según la denominación del modelo base (recuento no verificado por el autor) |
| Parametros activos | No aplica (no es un modelo MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinámico (`FP8_DYNAMIC`, `compressed-tensors`, rama `main`); BF16 sin cuantizar (rama `bf16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de distribución: la revisión por defecto (`main`) es FP8 y ocupa ~30 GB en disco; la rama `bf16` ocupa ~54 GB en disco. El tamaño total del repositorio indicado por Hugging Face es de 85,1 GB, coherente con alojar ambas revisiones. El pipeline declarado es `text-classification`.

## Arquitectura y entrenamiento

ColdSnow-Qwen3.8-27B-v2 es un ajuste fino de Qwen/Qwen3.8-27B con `base_model_relation: finetune`, especializado en lectura de logits en una sola pasada de prefill. La interfaz de inferencia fija `enable_thinking=False`, emplea un diseño de prompt unificado que empieza por `State:` (lo que permite reutilizar la caché KV entre preguntas que comparten el mismo estado) y termina con el prefijo `"Answer:\n"`. La decisión se obtiene restringiendo la predicción al vocabulario de candidatos de cada tipo y aplicando una calibración de temperatura a posteriori por tipo, almacenada en `calibration.json`.

No se han publicado en la información disponible detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO. El autor declara en la model card que no se emplearon ítems de JevBench (públicos ni sellados) durante el ajuste fino ni durante la calibración. La v2 sustituye a la versión anterior (EduardoMora/ColdSnow-Qwen3.8-27B) e introduce el prefijo común `State:` para caché de prefijo entre preguntas, la calibración nativa con FP8 y una consistencia de paráfrasis del 100 %. La cuantización FP8 dinámica viaja en el propio repositorio como rama `main`, con una paridad medida frente a BF16 del 98,70 % en coincidencia de argmax por ítem (228 de 231) y una diferencia L∞ mediana de probabilidad máxima de 0,0014.

## Capacidades

- Toma de decisiones probabilísticas tipadas en una sola pasada de prefill, sin generar tokens: `choice` (elección entre candidatos), `noul` (decisión binaria con umbral de abstención) y `score` (puntuación ordinal).
- Salida de probabilidades calibradas sobre un vocabulario restringido de candidatos, con masa de vocabulario candidato media de 0,9996 y mínima de 0,9973 en la evaluación pública de JevBench.
- Desacople de la generación autoregresiva: `output_tokens = 0` mediante lectura con `logits_to_keep=1` y `max-logprobs 64` en vLLM.
- Razonamiento acotado a una pasada por consulta: el modo de pensamiento extendido está desactivado de forma explícita (`enable_thinking=False`).
- Reutilización de contexto compartido entre consultas mediante prefijo `State:` común y caché de prefijo en vLLM.
- Abstención calibrada en decisiones binarias: banda 0,20/0,80 con tasa de abstención del 33,8 % (FP8) y 36,5 % (BF16).
- Procesamiento solo texto: el encoder de visión del checkpoint base no se carga en el servicio (`--language-model-only`).
- Capacidades multilingües: no declaradas en la información disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible / no es el tipo de salida del modelo.

## Casos de uso

- Enrutado de decisiones con umbral de abstención en pipelines de APIs: el modelo acepta un estado en formato `State:` y devuelve una probabilidad calibrada sobre dos alternativas (`noul`). La banda 0,20/0,80 permite responder con abstención automática cuando la evidencia es ambigua, sin coste de una cadena generativa.
- Revisión de contenido y moderación con clasificación ordinal: las decisiones `score` admiten etiquetas en escala. La masa media de candidatos de 0,9996 indica que la predicción se concentra en etiquetas válidas y no en tokens de relleno.
- Evaluación de agentes y scoring de JevBench: el autor incluye `jevbench_adapter.py` con la clase `Qwen38JevAdapter`, que aplica `calibration.json` y emite lectura de logits en una pasada, por lo que el modelo puede servir como evaluador de procesos de decisión de otros sistemas sin generar tokens.
- Selección entre herramientas o rutas en un orquestador: con `choice` y prefijo de estado compartido, la caché KV entre consultas del mismo contexto reduce latencia cuando se evalúan continuamente muchos candidatos sobre el mismo estado.
- Puntuación calibrada de respuestas generadas: con ECE de 0,0343 (FP8) y 0,0380 (BF16) en JevBench, las probabilidades son utilizables como puntuaciones de confianza en la orquestación de un segundo modelo o en control de calidad.
- Servicio de clasificación de baja latencia: en FP8 el modelo ocupa ~28,4 GiB en vLLM. Al no generar tokens, el coste de cada decisión es una pasada de prefill y la variante BF16 (54 GB) es la alternativa para GPUs sin tensor cores FP8.
- Auditoría de consistencia entre paráfrasis: la medida de consistencia del 100 % (36 de 36 pares) en la versión v2 lo hace apto para sistemas donde la decisión debe permanecer estable ante reformulaciones del estado de entrada.

## Benchmarks y rendimiento

JevBench, conjunto público sin vistos (N = 231: tiers `easy`, `original` y `hard`), con el evaluador oficial y `calibration.json` aplicado.

| Tramo | N | Base Acc ↑ | v2 FP8 Acc ↑ | v2 BF16 Acc ↑ | Base → FP8 / BF16 Brier ↓ | FP8 / BF16 ECE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 231 | 0,831 | 0,892 (+6,1 pts) | 0,905 (+7,4 pts) | 0,2036 → 0,1467 / 0,1432 | 0,0343 / 0,0380 |
| tier/easy | 48 | 1,000 | 1,000 | 1,000 | 0,0015 → 0,0000 / 0,0000 | 0,0027 / 0,0030 |
| tier/original | 72 | 0,944 | 1,000 (+5,6 pts) | 1,000 (+5,6 pts) | 0,0767 → 0,0304 / 0,0296 | 0,0645 / 0,0633 |
| tier/hard | 111 | 0,685 | 0,775 (+9,0 pts) | 0,802 (+11,7 pts) | 0,3733 → 0,2857 / 0,2787 | 0,0713 / 0,0606 |
| type/choice | 139 | 0,878 | 0,885 | 0,892 | 0,1750 → 0,1487 / 0,1460 | 0,0416 / 0,0370 |
| type/noul (binario) | 74 | 0,757 | 0,932 (+17,5 pts) | 0,960 (+20,3 pts) | 0,2600 → 0,1351 / 0,1315 | 0,0872 / 0,1124 |
| type/score | 18 | 0,778 | 0,778 | 0,778 | 0,1931 → 0,1796 / 0,1694 | 0,1516 / 0,1493 |

Métricas adicionales de JevBench:

| Métrica | Base | v2 FP8 (`main`) | v2 BF16 (`bf16`) |
|---|---:|---:|---:|
| Exactitud corregida por azar ↑ | 0,7219 | 0,8434 | 0,8665 |
| NLL ↓ | 0,3517 | 0,2691 | 0,2595 |
| Sobreconfianza (más cercano a 0, ↓) | -0,0035 | -0,0094 | -0,0214 |
| Consistencia ante paráfrasis (36 pares) ↑ | 0,917 (33/36) | 1,000 (36/36) | 1,000 (36/36) |
| Noul banda 0,20/0,80, Acc / abstención | 0,568 / 40,5 % | 0,662 / 33,8 % | 0,622 / 36,5 % |
| Noul JevBench CC (`JevCC`) ↑ | +13,51 | +32,43 | +24,32 |
| MAE ordinal (`score`, n=18) ↓ | 0,1469 | 0,2206 | 0,2078 |
| Masa de vocabulario candidato (media / mín.) ↑ | 0,8813 / 0,1664 | 0,9996 / 0,9973 | 0,9996 / 0,9974 |

Paridad FP8 frente a BF16: acuerdo de argmax por ítem del 98,70 % (228 de 231) y diferencia L∞ mediana de probabilidad máxima de 0,0014.

## Requisitos de hardware

- VRAM en FP8: ~28,4 GiB en vLLM (~30 GB en disco). Requiere tensor cores FP8 en la GPU para obtener el rendimiento previsto.
- VRAM en BF16: ~54 GB en disco; no se publica el consumo de VRAM en la información disponible, si bien el propio formato implica al menos esa huella de pesos.
- GPU recomendadas: no se indican modelos concretos en la información disponible; la rama `bf16` está destinada explícitamente a hardware sin tensor cores FP8.
- Uso en GPU de consumo: no se confirma ninguno. Por huella de pesos, FP8 (~30 GB) queda fuera de GPUs de 24 GB como la RTX 4090; BF16 (~54 GB) exige memoria superior a 48 GB.
- Despliegue: vLLM es la ruta oficial, con `--enable-prefix-caching`, `--max-logprobs 64` y, en FP8, `--language-model-only` (evita cargar el encoder de visión y libera ~1 GiB de VRAM). También hay un shim HTTP `/v1/systemone` compatible con TypeSafe/JevBench y un adaptador en proceso (`jevbench_adapter.py`, clase `Qwen38JevAdapter`, alias `Qwen38JevV3Adapter`).
- Latencia y throughput: no publicados. La única medida estructural es que la generación es de cero tokens y que la lectura de logits se restringe con `logits_to_keep=1`.

## Comparativa con modelos similares

| Modelo | Relación | Precisiones | Tamaño | Licencia | Rendimiento en JevBench público |
|---|---|---|---|---|---|
| EduardoMora/ColdSnow-Qwen3.8-27B (v1) | Versión anterior del mismo autor | BF16 | No disponible | Apache 2.0 | No disponible |
| Qwen/Qwen3.8-27B | Modelo base | No disponible | 27B | Apache 2.0 | Acc 0,831; Brier 0,2036; ECE no disponible |
| ColdSnow-Qwen3.8-27B-v2 (este) | Este modelo | FP8 y BF16 | 27B | Apache 2.0 | Acc 0,892 (FP8) / 0,905 (BF16); Brier 0,1467 / 0,1432; ECE 0,0343 / 0,0380 |

Las dos variantes de la v2 se comparan entre sí en la sección de benchmarks (paridad del 98,70 %). No hay más modelos comparables identificados en la información disponible, por lo que el resto de la categoría queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se informa de evaluaciones de sesgo ni de sesgos documentados en la información disponible.
- Riesgo de alucinación: el modelo no genera texto y su salida se restringe a un vocabulario de candidatos. El riesgo no es de alucinación verbal, sino de sobreconfianza en la opción elegida: la sobreconfianza medida es de -0,0094 (FP8) y -0,0214 (BF16), y el ECE en `type/score` sube a 0,1516 / 0,1493, muy por encima del global.
- Calibración: `calibration.json` es imprescindible. Usar el modelo sin aplicar la temperatura por tipo degrada las métricas al comportamiento del modelo base.
- Tamaño de muestra: `type/score` tiene solo 18 ítems y `tier/easy` 48; las cifras de estos tramos tienen gran varianza. En `score`, además, la precisión no mejora respecto al base (0,778) y el MAE ordinal empeora de 0,1469 a 0,2206 (FP8).
- Prompt: el rendimiento depende del formato exacto (`State:` primero, prefijo final `"Answer:\n"`, `enable_thinking=False`). Cualquier desviación en la maquetación invalida la extrapolación de las métricas.
- Frontera de entrenamiento: el autor declara no haber usado ítems de JevBench ni de los conjuntos sellados, pero ese extremo no se puede verificar de forma independiente con la información disponible.
- Idiomas: no disponibles; un clasificador de este tipo solo es utilizable en los idiomas de sus datos de ajuste, que no se especifican.
- Licencia: Apache 2.0 permite uso comercial y modificación, con obligación de incluir el aviso de licencia y cambios.
- Uso en producción: el repo no presenta descargas ni likes (0/0) en el momento de la consulta; no hay evidencia de despliegue ajeno al autor. El modelo es un finetune de una versión concreta del base, pero no es una versión oficial de Qwen.
- Restricción operativa: el checkpoint contiene un encoder de visión sin usar; conviene `--language-model-only` en vLLM para no cargarlo.
- Incompleta documentación: no se publican contexto máximo, idiomas, número de tokens de entrenamiento ni throughput; no son aptas para estimar capacidad más allá de la tarea para la que fueron entrenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.8-27B-v2
- Versión anterior: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Rama BF16: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.8-27B-v2/tree/bf16
- Archivos de uso en el repo (mencionados en la model card): `calibration.json`, `shim.py`, `jevbench_adapter.py` (clase `Qwen38JevAdapter`, alias `Qwen38JevV3Adapter`)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
