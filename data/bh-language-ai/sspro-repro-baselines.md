# BH-Language-AI/sspro-repro-baselines

## Resumen

`BH-Language-AI/sspro-repro-baselines` no es un modelo de lenguaje en sentido estricto, sino un repositorio de reproducibilidad que publica predicciones por ítem (1.581 filas en formato JSONL) de cinco modelos de GUI grounding evaluados sobre el benchmark ScreenSpot-Pro. Lo desarrolla BH-Language-AI y su propósito es permitir que cualquiera recalcule las métricas de precisión (accuracy global, text e icon) con un script incluido (`score.py`), eliminando la dependencia de cifras agregadas publicadas por terceros.

El repositorio cubre modelos como `intelligence-indeed/Indeed-UI-32B`, `mPLUG/GUI-Owl-1.5-32B-Instruct`, `intelligence-indeed/Indeed-UI-8B`, `vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315` y `Qwen/Qwen3.5-27B`, además de un LoRA propio (`BH-Language-AI/lumi-vl-27b-lora`). Incluye una corrección explícita de una cifra publicada erróneamente (GUI-Owl-1.5-32B pasó de 80,86 % a 81,09 % al recalcularse desde el fichero por ítem), lo que ilustra el valor del enfoque.

Es relevante ahora porque la evaluación de agentes de computer-use y GUI grounding depende de métricas reproducibles; publicar predicciones por ítem con un protocolo idéntico (harness, preprocesado, decodificación, métrica) permite auditar resultados y detectar discrepancias entre lo reportado y lo medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de predicciones y evaluador, no un modelo) |
| Parametros totales | No disponible (contiene predicciones de modelos de 8B a 32B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluación en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; ficheros JSONL por ítem (`sspro_<model>.jsonl`) y `summary.json` |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye pesos: contiene únicamente números y predicciones, sin los pesos de modelos de terceros (que se descargan de sus repos originales). El protocolo de evaluación es idéntico para todos los modelos: harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding` en la ruta Qwen-VL, 1.581 anotaciones (977 text, 604 icon), preprocesado con `max_pixels=1e8`, `smart_resize(factor=32)` y `min_pixels=32×32`, decodificación greedy (`do_sample=False`, `enable_thinking=False`), métrica `point-in-bbox` inclusiva sin tolerancia y un zoom fijo del 50 % alrededor del centro con retorno a coordenadas originales.

La evaluación se ejecutó en LUMI-G con 8× AMD MI250X (64 GB/GCD) en bf16. El formato de fila incluye `id`, `application`, `ui_type`, `instruction`, `img_size`, `bbox`, `pred` (x, y), `coord_space` (siempre `pixel`), `model_space` (`0-1000`), `parse_ok` y `correct`. Los fallos de parseo fueron 0 en todos los modelos salvo GUI-Owl (1 ítem, contado como incorrecto).

## Capacidades

- Publicación de predicciones por ítem para 1.581 ejemplos de ScreenSpot-Pro en JSONL.
- Script `score.py` para recalcular accuracy global, text e icon desde los ficheros por ítem.
- Modo de verificación (`python3 score.py --check .`) que compara todos los resultados con `summary.json` y devuelve código de salida 1 si no coinciden.
- Protocolo de evaluación documentado y replicable (harness, preprocesado, decodificación, métrica, zoom).
- Corrección trazable de cifras previamente publicadas (GUI-Owl-1.5-32B: 80,86 % → 81,09 %).
- Referencia a un sistema en cascada propio (`BH-Language-AI/gama-cascade-sspro`) con 85,71 % (1.355/1.581).
- No incluye pesos de modelos ni capacidades de inferencia propias.

## Casos de uso

- Auditoría de resultados publicados: recalcular con `score.py` la accuracy de cada modelo desde el JSONL y compararla con la cifra reportada por los autores (columna Δ de la tabla).
- Reproducción de benchmarks en investigación: usar el protocolo documentado (harness Qwen-VL, `smart_resize`, greedy, `enable_thinking=False`, zoom 50 %) para evaluar nuevos modelos de GUI grounding en condiciones idénticas.
- Integración en pipelines de CI: ejecutar `score.py --check .` como test de regresión que falla si las métricas agregadas dejan de coincidir con `summary.json`.
- Análisis de errores por tipo de UI: filtrar los JSONL por `ui_type` (text vs icon) para estudiar por qué los modelos rinden peor en iconos (aproximadamente 62-70 %) que en texto (aproximadamente 86-90 %).
- Comparación de modelos de grounding en producción: decidir entre Indeed-UI-32B (82,61 %), GUI-Owl-1.5-32B (81,09 %) o Indeed-UI-8B (80,33 %) con datos por ítem y no solo con agregados.
- Investigación de técnicas de adaptación: comparar el efecto de un LoRA propio (`lumi-vl-27b-lora`, 78,05 %) frente al modelo base sin entrenar (`Qwen/Qwen3.5-27B`, 77,48 %) sobre el mismo conjunto.
- Verificación de licencias antes de uso comercial: el repositorio documenta que KV-Ground-8B es CC-BY-NC-SA (no comercial) frente a Apache-2.0 en Indeed-UI, GUI-Owl y Qwen3.5.

## Benchmarks y rendimiento

Resultados medidos por el repositorio sobre ScreenSpot-Pro (1.581 ítems; 977 text, 604 icon):

| Modelo | Medición propia | Reportado por autores | Δ | text | icon |
|---|---|---|---|---|---|
| `intelligence-indeed/Indeed-UI-32B` | 82,61 % (1.306) | 82,7 % | −0,09 | 90,48 % | 69,87 % |
| `mPLUG/GUI-Owl-1.5-32B-Instruct` | 81,09 % (1.282) | 80,3 % | +0,79 | 89,56 % | 67,38 % |
| `intelligence-indeed/Indeed-UI-8B` | 80,33 % (1.270) | 81,0 % | −0,67 | 89,15 % | 66,06 % |
| `vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315` | 80,20 % (1.268) | 80,5 % | −0,30 | 89,25 % | 65,56 % |
| `Qwen/Qwen3.5-27B` (stock, sin entrenar) | 77,48 % (1.225) | — | — | 86,49 % | 62,91 % |
| `BH-Language-AI/lumi-vl-27b-lora` (LoRA propio) | 78,05 % (1.234) | — | — | 87,10 % | 63,41 % |

Sistema en cascada propio (`BH-Language-AI/gama-cascade-sspro`): 85,71 % (1.355/1.581).

## Requisitos de hardware

- El repositorio en sí no requiere GPU: solo Python para ejecutar `score.py` sobre ficheros JSONL.
- Para reproducir la evaluación completa de los modelos subyacentes, el autor indica LUMI-G con 8× AMD MI250X (64 GB/GCD) en bf16.
- VRAM estimada para inferencia de los modelos evaluados: no disponible en la información proporcionada (los modelos van de 8B a 32B; en bf16 un 8B requiere del orden de 16 GB de pesos y un 32B del orden de 64 GB, pero el repositorio no publica mediciones).
- Opciones de despliegue: no disponibles en la información proporcionada; el protocolo usa la ruta Qwen-VL del harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa de los modelos evaluados en el repositorio (misma tarea: GUI grounding en ScreenSpot-Pro):

| Modelo | Parámetros | Accuracy medida | Licencia | Disponibilidad |
|---|---|---|---|---|
| `intelligence-indeed/Indeed-UI-32B` | 32B | 82,61 % | Apache-2.0 | Hugging Face |
| `mPLUG/GUI-Owl-1.5-32B-Instruct` | 32B | 81,09 % | Apache-2.0 | Hugging Face |
| `intelligence-indeed/Indeed-UI-8B` | 8B | 80,33 % | Apache-2.0 | Hugging Face |
| `vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315` | 8B | 80,20 % | CC-BY-NC-SA | Hugging Face |
| `Qwen/Qwen3.5-27B` (base) | 27B | 77,48 % | Apache-2.0 | Hugging Face |
| `BH-Language-AI/lumi-vl-27b-lora` | 27B + LoRA | 78,05 % | Apache-2.0 (repo) | Hugging Face |

Contexto y arquitectura de cada modelo: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no se puede descargar ni ejecutar inferencia desde este repositorio; solo contiene predicciones y evaluador.
- Los resultados son específicos de ScreenSpot-Pro y del protocolo fijado (greedy, `enable_thinking=False`, zoom 50 %, métrica sin tolerancia); no son extrapolables a otros benchmarks o configuraciones de decodificación.
- El repositorio advierte de que los espejos automáticos (GitCode/AtomGit, CSDN y similares) no se actualizan y pueden contener versiones obsoletas (por ejemplo, la corrección del tokenizer de 2026-12-05).
- `KV-Ground-8B` tiene licencia CC-BY-NC-SA, por lo que su uso comercial está restringido aunque se evalúe junto a modelos Apache-2.0.
- La evaluación se realizó en hardware AMD MI250X; los resultados pueden variar ligeramente en otras plataformas por diferencias numéricas en bf16.
- Un ítem de GUI-Owl falló el parseo y se contabiliza como incorrecto (`parse_ok=false`).
- El repositorio no publica requisitos de hardware, latencias ni throughput de los modelos evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/sspro-repro-baselines
- Sistema en cascada relacionado: `BH-Language-AI/gama-cascade-sspro` (referenciado en la model card; URL no disponible)
- Harness de evaluación: `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (referenciado; URL no disponible)
- Benchmark `cua` (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio `cua`: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas `gama-mandate` 1.0.58 (DOI): https://doi.org/10.5281/zenodo.24732646
