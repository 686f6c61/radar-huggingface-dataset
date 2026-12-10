# arthrod/v1-deberta_small-token_level-0-6

## Resumen

`v1-deberta_small-token_level-0-6` es un modelo de clasificación de tokens (token classification) publicado por el usuario arthrod en Hugging Face, basado en `microsoft/deberta-v3-small` y orientado a la detección de información personal identificable (PII) y reconocimiento de entidades nombradas (NER) en portugués de Brasil e inglés. Se distribuye bajo la librería GLiNER, un framework de extracción de entidades de tipo zero-shot que combina un encoder transformer con una cabeza de clasificación token-level. El repositorio ocupa 21,6 GB e incluye pesos en formato PyTorch (`pytorch_model.bin`) y una exportación ONNX.

El dato más importante de esta ficha es que el propio autor lo marca explícitamente como un **entrenamiento fallido** y desaconseja su uso: la pérdida de entrenamiento, la pérdida de evaluación y la norma del gradiente se registraron como exactamente 0.0 desde el paso 10 hasta el paso 17.000, y el único benchmark disponible le otorgó 0.0000 en todas las métricas. El run se detuvo por un fallo de un worker del DataLoader en el paso 17.000 de los 60.000 previstos. Por tanto, el modelo no produce predicciones útiles y se conserva únicamente como registro histórico.

El interés de esta ficha es, por tanto, documental y de aprendizaje: ilustra un caso de fallo silencioso en el entrenamiento de modelos GLiNER desde cero, con pérdida nula y pesos que nunca se actualizaron de forma significativa. Para detección de PII en portugués de Brasil, el autor redirige a sus modelos actuales de la suite (`gliner-mmbert-small-ptbr-pii-full-3x-v1` y `gliner-opf-ptbr-pii-v1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small) con cabeza GLiNER token-level |
| Parametros totales | No disponible (el checkpoint pesa 617 MB en `pytorch_model.bin`; DeBERTa-v3-small tiene del orden de 140M de parametros, pero no se confirma en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos PyTorch y exportacion ONNX) |
| Idiomas soportados | Portugues (pt) e ingles (en); el autor enfatiza portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch) y `onnx/model.onnx` (opset 19) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small`, un encoder transformer con tokenizador SentencePiece, y le añade una cabeza de clasificación token-level propia de GLiNER para la extracción de entidades. El entrenamiento se realizó desde cero sobre el encoder (`prev_path: "none"`), es decir, sin inicializar desde un checkpoint GLiNER previo, usando el mismo corpus sintético de PII de aproximadamente 1,03 millones de ejemplos que el modelo hermano `v1-deberta_large-token_level-1-7`. El run, denominado `h-gliner-token-full-v1` (config `configs/vanilla_h.yaml`), se ejecutó en una única GPU AMD MI300X entre el 24 y el 25 de febrero de 2026, en paralelo con el run del modelo large.

El entrenamiento fue un fracaso técnico: la pérdida de entrenamiento, la pérdida de evaluación y la norma del gradiente permanecieron en 0.0 exacto desde el paso 10 hasta el paso 17.000, lo que indica que los pesos nunca se actualizaron con un objetivo funcional. El proceso se interrumpió por un crash de un worker del DataLoader en el paso 17.000 de los 60.000 planificados. El autor documenta dos causas plausibles en el repositorio `arthrod/attempt_vanilla`: el paso de `prev_path: "none"` como cadena de texto y un `class_token_index` codificado a fuego. La causa raíz nunca se confirmó. No se menciona RLHF, DPO ni ninguna innovación de decodificación.

## Capacidades

- En teoría, el pipeline declarado es `token-classification` con GLiNER, orientado a NER y detección de PII.
- Idiomas declarados: portugués (pt) e inglés (en), con énfasis en portugués de Brasil.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- En la práctica, el autor indica que el modelo **no funciona**: las predicciones son vacías o sin significado. El benchmark registrado le otorga 0.0000 en todas las métricas.

## Casos de uso

- Forense de entrenamiento: cargar el checkpoint para inspeccionar cómo se comporta un modelo con pérdida nula y verificar que las predicciones son vacías o degeneradas; útil para depurar pipelines de GLiNER.
- Reproducción de fallos: servir como referencia negativa en experimentos sobre causas de pérdida cero en entrenamientos desde cero con `prev_path: "none"`.
- Auditoría de configuraciones: comparar `gliner_config.json` y `training_args.bin` con los de runs exitosos para identificar diferencias de configuración.
- Validación de exportaciones ONNX: usar `onnx/model.onnx` como caso de prueba de un grafo exportado desde un modelo degenerado.
- Docencia y divulgación: ejemplo real de fallo silencioso en el que las métricas de entrenamiento no alertan del problema.
- No se recomienda ningún caso de uso en producción, atención al cliente, generación de código ni análisis de datos reales, porque el modelo no produce extracciones fiables.

## Benchmarks y rendimiento

El autor indica que el único benchmark registrado le otorgó 0.0000 en todas las métricas. No se detallan los conjuntos de evaluación ni las métricas concretas en la información disponible.

| Metrica | Resultado |
|---|---|
| Benchmark unico registrado (metricas no detalladas) | 0.0000 en todas las metricas |

No se han publicado resultados de benchmarks útiles en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint PyTorch pesa 617 MB y la exportación ONNX 618 MB, por lo que en fp32 cabría en GPUs consumer con 4 GB o más, pero al tratarse de un modelo no funcional la estimación carece de interés práctico.
- GPU recomendadas: no aplica para uso real; el entrenamiento se ejecutó en una AMD MI300X.
- GPU consumer: el tamaño de pesos permitiría cargarlo en tarjetas como RTX 3060 o superiores, pero no se recomienda.
- Opciones de despliegue: el autor solo documenta la carga mediante `gliner.GLiNER.from_pretrained` con `snapshot_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| `arthrod/v1-deberta_small-token_level-0-6` | No disponible (checkpoint de 617 MB) | No disponible | 0.0000 en todas las metricas | Apache-2.0 | Fallido, no usar |
| `arthrod/v1-deberta_large-token_level-1-7` | No disponible | No disponible | Tiene metricas de evaluacion (no detalladas) | No disponible | Legacy, con evaluacion |
| `arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1` | No disponible | No disponible | No disponible | No disponible | Recomendado por el autor para PII pt-BR |
| `arthrod/gliner-opf-ptbr-pii-v1` | No disponible | No disponible | No disponible | No disponible | Recomendado por el autor para PII pt-BR |

## Limitaciones y advertencias

- El modelo no funciona: pérdida de entrenamiento, evaluación y norma del gradiente a 0.0 desde el paso 10 hasta el 17.000, y benchmark de 0.0000 en todas las métricas.
- El autor lo etiqueta como `legacy` y `failed-run`, y advierte explícitamente "do not use".
- Riesgo alto de predicciones vacías o sin significado; no es apto para producción ni para datos reales.
- El entrenamiento se interrumpió en el paso 17.000 de 60.000 por un crash del DataLoader.
- La causa raíz del fallo nunca se confirmó; se sospecha de `prev_path: "none"` como cadena y de un `class_token_index` codificado a fuego.
- El repositorio contiene un `hub_token` con el placeholder literal `<HUB_TOKEN>` en `gliner_config.json`, lo que puede afectar a la carga.
- Hubo un problema de carga histórico por desajuste entre embeddings guardados (128100) y esperados (128004), corregido el 2026-03-19 ajustando `vocab_size` a 128100.
- Aunque la licencia es Apache-2.0, la licencia no compensa la falta de funcionalidad del modelo.
- El sufijo `0-6` del nombre del repositorio no está explicado en ninguna parte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/v1-deberta_small-token_level-0-6
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Log del experimento: https://huggingface.co/arthrod/attempt_vanilla
- Modelo recomendado para PII pt-BR (mmBERT-small): https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Modelo recomendado para PII pt-BR (OpenAI Privacy Filter): https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Modelo hermano legacy (DeBERTa-large): https://huggingface.co/arthrod/v1-deberta_large-token_level-1-7
- Modelos Ettin de la suite actual: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1 y https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- Checkpoints Ettin top50k: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1-checkpoints/tree/main/gliner-ettin-68m-ptbr-pii-top50k-v1
- Benchmark de la suite actual: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Dataset de comparación de salidas GLiNER: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- Demo interactiva de la suite actual: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Modelo legacy mDeBERTa-v3-base span: https://huggingface.co/arthrod/c3750-mdeberta_base-vanilla-1-2
- Modelo legacy DeBERTa-base token-level: https://huggingface.co/arthrod/c5k-deberta_base-token_level-1-2
- Modelo legacy Ettin-68M token-level: https://huggingface.co/arthrod/v0-ettin68m-token_level-0-3
