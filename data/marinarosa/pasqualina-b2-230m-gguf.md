# marinarosa/pasqualina-b2-230m-GGUF

## Resumen

Pasqualina B2 230M GGUF es la exportación cuantizada en formato GGUF del modelo `marinarosa/pasqualina-b2-230m`, un modelo de 229.693.184 parámetros (aproximadamente 230M) afinado para corrección gramatical en inglés americano y para la detección y corrección de calcos del portugués al inglés. Lo desarrolla el usuario marinarosa y se construye sobre el modelo base `LiquidAI/LFM2.5-230M`, una arquitectura de tipo LFM2 (familia de Liquid AI). El modelo resuelve una tarea muy concreta: la edición mínima de texto, es decir, corregir errores gramaticales y calcos sin reescribir aquello que ya es correcto.

La relevancia de esta ficha radica en que el GGUF permite ejecutar el modelo con `llama.cpp` y Ollama en hardware muy modesto (el fichero q4_k_m ocupa 146,3 MiB) con una latencia baja y sin GPU dedicada. El autor publica resultados de regresión verificados sobre 2.702 frases, lo que convierte a este modelo en un caso interesante de ajuste fino especializado, orientado a la investigación y con licencia restrictiva (research-only).

El contexto de longitud, la composición exacta del dataset de entrenamiento y los detalles de la arquitectura interna no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM2.5-230M de LiquidAI) |
| Parametros totales | 229.693.184 (aproximadamente 230M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 (GGUF) |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | Research-only (licencia base LFM Open License v1.0) |
| Formato de pesos | GGUF (exportado desde el modelo BF16 original) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base `LiquidAI/LFM2.5-230M` de 230M de parámetros. La model card no describe la arquitectura interna más allá de la referencia al modelo base LFM2.5, por lo que no se dispone de detalles sobre si emplea atención estándar, atención lineal u otra variante. Tampoco se indica el número de tokens de entrenamiento ni la composición del dataset.

Lo que sí se documenta es que el entrenamiento incluyó los corpus W&I+LOCNESS y FCE, lo que explica la licencia research-only. El objetivo del ajuste es la corrección gramatical con edición mínima en inglés americano y la corrección de calcos del portugués al inglés. El autor advierte de un detalle técnico importante: el `generation_config.json` del modelo base incluía `repetition_penalty=1.05`, que quedó incrustado en las cabeceras de los GGUF; usar ese valor penaliza el copiado de tokens de entrada y degrada la tasa de falsos positivos en texto limpio del 4,0% al 7,0%, además de bajar la métrica F0.5 de calcos de 89,4 a 85,1. Por ello se recomienda usar `--repeat-penalty 1.0` y `temperature=0.0`.

## Capacidades

- Generación de texto orientada a edición mínima: corrige gramática e idioma en inglés americano sin reescribir innecesariamente.
- Detección y corrección de calcos lingüísticos del portugués al inglés.
- Preservación de texto ya correcto: si no hay cambios que hacer, devuelve el texto tal cual (con una tasa de falsos positivos en texto limpio del 4,0% en la configuración recomendada).
- Modo conversacional: la model card incluye un ejemplo de uso con roles `system` y `user` en formato chat completions.
- Capacidad de seguir instrucciones de edición mediante prompt de sistema.
- No se documentan capacidades de razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Corrección de textos académicos en inglés americano: el modelo aplica ediciones mínimas sobre párrafos de estudiantes o investigadores, preservando estilo y contenido, con una tasa de falsos positivos baja (4,0%) que evita reescribir frases correctas.
- Revisión de traducciones portugués-inglés: detecta calcos como "make a question" y los sustituye por la expresión idiomática correcta, con una F0.5 de 89,41 en la cuantización Q4_K_M.
- Pretratamiento en pipelines de publicación: integrado antes de un corrector ortográfico o de un LLM mayor, limpia errores gramaticales de bajo nivel en textos generados o traducidos automáticamente.
- Asistente de escritura local sin conexión: al pesar 146,3 MiB en Q4_K_M, puede ejecutarse en portátiles o incluso en entornos con CPU de dos núcleos (207,8 tok/s de prompt y 42,5 tok/s de generación en `llama-bench`).
- Filtrado de calidad en datasets: el modelo puede marcar frases con calcos o errores gramaticales en corpus bilingües antes de usarlos para entrenar otros modelos.
- Servicio HTTP ligero de corrección: desplegado con `llama-server` en un puerto local, expone un endpoint compatible con la API de chat completions para integrarlo en editores o formularios web.
- Evaluación de sistemas de traducción: como juez automático de naturalidad en inglés americano, midiendo cuántas frases requieren edición.

## Benchmarks y rendimiento

Resultados de regresión verificados sobre 2.702 frases (configuración recomendada `repeat_penalty=1.0`):

| Fichero | Tamano | CoNLL-14 AmE F0.5 (P / R) | CoNLL-14 Full | PT-EN Calque F0.5 | Clean FPR (1.200) | CPU llama-bench (pp64 / tg32) |
|---|---:|---:|---:|---:|---:|---:|
| pasqualina-b2-230m-q4_k_m.gguf | 146,3 MiB | 52,57 (63,9 / 30,7) | 52,48 | 89,41 | 4,08% (49) | 207,8 / 42,5 tok/s |
| pasqualina-b2-230m-q8_0.gguf | 235,2 MiB | 52,61 (65,3 / 29,6) | 52,48 | 88,72 | 4,00% (48) | 92,1 / 28,8 tok/s |
| pasqualina-b2-230m-f16.gguf | 440,5 MiB | 52,64 (65,3 / 29,6) | 52,53 | 88,86 | 4,08% (49) | 151,7 / 19,7 tok/s |
| BF16 vLLM reference (L4) | 439,0 MiB | 52,36 (64,1 / 30,2) | 52,14 | 89,34 | 4,83% (58) | — |

Efecto de `repeat_penalty` (1,05 por defecto frente a 1,0 recomendado):

| Fichero | repeat_penalty=1.05 | repeat_penalty=1.0 |
|---|---|---|
| f16 | CoNLL 51,93 / Calque 85,38 / Clean FPR 7,00% | CoNLL 52,64 / Calque 88,86 / Clean FPR 4,08% |
| q8_0 | CoNLL 51,79 / Calque 85,07 / Clean FPR 7,00% | CoNLL 52,61 / Calque 88,72 / Clean FPR 4,00% |
| q4_k_m | CoNLL 50,12 / Calque 85,09 / Clean FPR 7,17% | CoNLL 52,57 / Calque 89,41 / Clean FPR 4,08% |

Las mediciones en GPU se realizaron en una NVIDIA T4 con `llama-b13517` y `-ngl 99`; las de CPU con `llama-bench -p 64 -n 32 -r 3` en una CPU de dos núcleos de Colab.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cualquier cuantización (146,3 MiB para Q4_K_M, 235,2 MiB para Q8_0, 440,5 MiB para F16).
- GPU recomendadas: cualquier GPU con capacidad de ejecución razonable; el autor verificó en NVIDIA T4. También es viable en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso iGPU) y en CPU de dos núcleos.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-bench`), Ollama, y exportaciones ONNX disponibles en `marinarosa/pasqualina-b2-230m-ONNX`.
- Latencia y throughput: en CPU de dos núcleos, 207,8 tok/s de prompt y 42,5 tok/s de generación con Q4_K_M; 92,1 / 28,8 tok/s con Q8_0; 151,7 / 19,7 tok/s con F16. No se reportan cifras de throughput en GPU.
- Ajuste crítico: usar `--repeat-penalty 1.0` y `temperature=0.0`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `LiquidAI/LFM2.5-230M` es el único punto de comparación directo documentado (mismo tamaño, 230M parámetros, licencia LFM Open License v1.0). No se han publicado comparativas con otros correctores gramaticales en la información disponible.

## Limitaciones y advertencias

- Licencia research-only: el entrenamiento incluyó W&I+LOCNESS y FCE, por lo que el uso comercial del modelo ajustado no está permitido. La licencia base LFM Open License v1.0 permite uso comercial solo por debajo de 10M USD de ingresos anuales, pero la licencia del ajuste es más restrictiva.
- Sesgo hacia inglés americano: el modelo está ajustado para inglés americano y calcos portugués-inglés; no se documenta soporte para otras variantes ni idiomas.
- Riesgo de falsos positivos: incluso en la configuración recomendada, la tasa de falsos positivos en texto limpio es del 4,0%, lo que implica que aproximadamente 1 de cada 25 frases correctas podría ser alterada.
- Riesgo de alucinación: no se documenta, pero al ser un modelo de 230M parámetros, la generación libre fuera de la tarea de edición mínima no está respaldada por datos.
- Configuración obligatoria: si se usa el `repeat_penalty=1.05` incrustado en las cabeceras GGUF, el rendimiento se degrada notablemente (Clean FPR 7,0%, Calque F0.5 85,1).
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en documentos largos.
- Modelo de nicho: no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Modelo BF16 principal: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportaciones ONNX: https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Código y reportes: https://github.com/amphetamarina/pasqualina-b2
- Ejemplo de inferencia GGUF: https://github.com/amphetamarina/pasqualina-b2/blob/main/examples/inference_gguf.py
