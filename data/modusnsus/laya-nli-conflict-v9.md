# Modusnsus/laya-nli-conflict-v9

## Resumen

`laya-nli-conflict-v9` es un checkpoint de clasificación de texto desarrollado por el usuario Modusnsus, afinado a partir del modelo base `convaiinnovations/laya-multilingual`. Está especializado en inferencia de relación de implicación natural (NLI) orientada a la detección de conflictos de memoria, dentro de una línea de trabajo etiquetada como "system-one" y "typed-decisions" con decisiones tipadas. El modelo se entrenó sobre el dataset `nyu-mll/multi_nli` y se publica bajo licencia Apache 2.0 con pesos en formato safetensors.

Es relevante ahora no por su rendimiento operativo, sino como artefacto de investigación: la propia model card lo declara explícitamente como un archivo de investigación ("research archive") que no superó las puertas de aceptación de su ronda y nunca fue distribuido como modelo de producción. La versión vigente de la línea es `slow-stack/laya-nli-conflict-v12`, publicada el 7 de octubre de 2026, que sustituyó a la v4. La v9 se subió el 2 de octubre de 2026 con fines de trazabilidad y respaldo mientras la ronda 11 esperaba cuota de GPU en Kaggle.

Con 321.908.998 parámetros y un repositorio de 0,7 GB, el modelo se enmarca en la categoría de clasificadores transformer de tamaño medio, con cabecera de clasificación y pipeline `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de `convaiinnovations/laya-multilingual`; encoder citado en configuración: `jhu-clsp/mmBERT-base`) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de la línea `convaiinnovations/laya-multilingual` y se ajusta como clasificador de texto con cabecera de decisión tipada. La configuración de agente RL asociada (`rl_agent_config.json`) indica un encoder `jhu-clsp/mmBERT-base` en precisión bf16 y un parámetro τ(noul) = 1.1233. El campo `no_rl` de `metrics.json` vale `true`, lo que indica que en esta ronda no se aplicó refuerzo por aprendizaje (RL) sobre el checkpoint final.

El entrenamiento de la ronda 9 (30 de septiembre de 2026) se ejecutó en un kernel de GPU de Kaggle (`daphnelaurent/laya-nli-conflict-ce` v5) sobre el dataset `daphnelaurent/nli-conflict-pairs` v14. Respecto al corpus de la v8, se añadieron 400 filas con bloques portados byte a byte: 200 de refuerzo de atributos (incluidas 79 de 120 formas isomorfas B2), 40 de control inverso de atributos, 120 de "waver" y 40 de "cambio ya ocurrido". El ajuste se realizó sobre `nyu-mll/multi_nli` como dataset de referencia. Como innovación metodológica destacable, la ronda incorpora un recorte conformal con regla dual y un presupuesto de selección de 0,34 fijado en las herramientas de evaluación, además de volcados de probabilidades de validación congelada (`val_probs.json`) para análisis de calibración.

## Capacidades

- Clasificación de texto para NLI: determina relaciones de implicación, contradicción y neutralidad entre pares de enunciados.
- Detección de conflictos de memoria: etiquetado de pares con conflicto explícito, orientado a memorias de agentes o sistemas conversacionales.
- Decisiones tipadas ("typed-decisions"): salidas estructuradas con tipo de decisión asociado.
- Calibración de probabilidades: métrica ECE reportada (0,0201 en validación), con volcado de probabilidades para análisis posterior.
- Capacidad de "waver" y de "cambio ya ocurrido": manejo de casos donde la afirmación vacila o el cambio de estado ya se ha producido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es un clasificador, no un generador.
- Capacidades multilingües: el nombre del modelo base sugiere multilingüismo, pero no se declaran idiomas concretos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Detección de conflictos en memorias de agentes conversacionales: el modelo clasifica pares de afirmaciones almacenadas en la memoria de un agente para marcar contradicciones antes de que el sistema las use en una respuesta. Es adecuado porque su tarea principal es precisamente el etiquetado de conflicto NLI sobre pares.
- Control de consistencia en bases de conocimiento: en un pipeline de ingesta, se comparan tripletas o hechos nuevos contra los existentes y se marcan los pares con relación de contradicción para revisión humana.
- Filtrado de respuestas en sistemas RAG: dado un contexto recuperado y una afirmación candidata, el clasificador señala si existe conflicto entre ambos, permitiendo descartar o marcar respuestas antes de mostrarlas.
- Auditoría de trazas de diálogo: análisis por lotes de conversaciones registradas para localizar pares de turnos con información contradictoria, útil en control de calidad y cumplimiento.
- Evaluación de calibración en investigación: el volcado `val_probs.json` y la métrica ECE permiten estudiar curvas de calibración y umbrales conformales en modelos de clasificación NLI.
- Referencia de trazabilidad para experimentos: al ser un archivo de investigación con manifiesto SHA256 y tabla de puertas de aceptación, sirve como punto de comparación reproducible en estudios sobre protocolos de evaluación (rondas, varianza entre ejecuciones, falsificación de dosis-respuesta).
- Prototipado de decisiones tipadas: en un sistema de reglas con salidas tipadas, el modelo puede alimentar la capa de decisión con etiquetas NLI y su confianza calibrada.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la validación congelada de 1000 pares de la ronda 9, no a benchmarks estándar externos:

| Metrica | Resultado | Nota |
|---|---|---|
| Exactitud en validación principal (1000 pares) | 0,9050 | Mejor resultado del programa hasta la fecha |
| val_soft | 0/300 | Primer cero desde la v4 |
| Sonda en distribución | 30/30 | — |
| ECE en validación | 0,0201 | n_val = 1000 |
| B2 | 0,7491 → 0,889 | Fallo: duplicar la dosis isomorfa empeoró el resultado |
| old-20 | 18/20 | Fallo: inversiones en bordes finos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros en bf16, los pesos ocupan aproximadamente 0,64 GB; en fp16 serían unos 0,64 GB y en int8 unos 0,32 GB. El repositorio completo ocupa 0,7 GB. La VRAM total depende del tamaño de lote y de la longitud de secuencia, que no se especifica.
- GPU recomendadas: no se declaran requisitos específicos. Por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM libre (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: sí, con holgura, dado el tamaño del checkpoint.
- Opciones de despliegue: el modelo es compatible con `transformers` y con endpoints compatibles (`endpoints_compatible` en los tags). No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| `Modusnsus/laya-nli-conflict-v9` | 321,9 M | No disponible | val_accuracy 0,9050; ECE 0,0201 (validación propia) | Apache 2.0 | Archivo de investigación, no distribuido |
| `slow-stack/laya-nli-conflict-v12` | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Versión de producción vigente (entregada 2026-10-07) |
| `convaiinnovations/laya-multilingual` | No disponible | No disponible | No disponible | No disponible | Modelo base de la línea |

No se dispone de datos de benchmarks comparables con modelos externos de la misma categoría (clasificadores NLI de tamaño similar), por lo que la comparativa con alternativas fuera de la línea laya queda como no disponible.

## Limitaciones y advertencias

- El modelo no es un modelo entregado: la model card lo marca explícitamente como archivo de investigación que no superó las puertas de aceptación de la ronda 9. No debe usarse en producción; la versión vigente es `slow-stack/laya-nli-conflict-v12`.
- Fallo en la prueba B2: la duplicación de la dosis isomorfa empeoró el rendimiento (0,7491 → 0,889), lo que falsifica la hipótesis de dosis-respuesta a esa dosis. La ronda 10 mostró además que las lecturas B2 de una sola ejecución están dominadas por la varianza entre ejecuciones.
- Fallo en old-20: 18/20, con inversiones en bordes finos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en pares ambiguos o de borde, como muestran los fallos de old-20.
- Sesgos conocidos: no disponibles. El entrenamiento sobre `nyu-mll/multi_nli` puede heredar los sesgos de ese corpus.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los idiomas soportados están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de archivo de investigación y los fallos de aceptación desaconsejan su uso en producción con independencia de la licencia.
- Caveat de producción: `checkpoint_latest/` no se subió intencionadamente, y los artefactos de evaluación son propios de la ronda 9; cualquier reproducción debe usar el manifiesto SHA256 y la tabla de puertas de aceptación del repositorio GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v9
- Versión de producción vigente (v12): https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Manifiesto SHA256 del archivo: https://github.com/modusensus/laya/blob/main/kaggle_eval/archive_sha256_manifest.txt
- Registro de la ronda y tabla de puertas: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V9.md
