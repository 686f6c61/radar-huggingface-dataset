# firstoff/animalmind-audio-classifier

## Resumen

Animalmind-audio-classifier es un modelo de clasificación de audio publicado por el usuario firstoff en Hugging Face, construido sobre la arquitectura wav2vec2 y asociado al ecosistema de la aplicación PeloNaRoupa. Su propósito declarado es clasificar vocalizaciones de animales (ladridos, maullidos y sonidos similares) para integrarse en los flujos de producto de dicha aplicación. El modelo cuenta con 94.570.118 parámetros y un repositorio de 0,4 GB, con pesos en formato safetensors y licencia MIT.

La relevancia actual del modelo es limitada y, sobre todo, debe interpretarse con cautela: la propia model card indica, en una actualización de diciembre de 2026, que la versión publicada procede de una única época de entrenamiento en modo dry-run con ruido sintético, y que no distingue entre clases. La precisión medida en pruebas reales es del 12,5%, por debajo del azar (16,7% con seis clases), y el autor ha retirado la cifra de 92,10% que figuraba anteriormente por carecer de respaldo en los ficheros de métricas del proyecto.

Se trata, por tanto, de un modelo en estado de retrabajo, útil únicamente como referencia de pipeline de clasificación de audio con wav2vec2 y como ejemplo de publicación transparente de métricas negativas, pero no apto para uso en producción ni para evaluación de capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer para representaciones de audio) |
| Parametros totales | 94.570.118 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2, un transformer preentrenado de forma auto-supervisada sobre audio sin etiquetar y afinado posteriormente para clasificación. En este caso, el autor indica que la única corrida registrada fue un dry-run de una época con ruido sintético, y que los datasets ESC-50 y AudioSet mencionados en versiones anteriores de la model card no se utilizaron en el entrenamiento. El script de entrenamiento lanza una excepción `NotImplementedError` al procesar datos reales, lo que explica que no exista un ajuste efectivo.

No se documenta el número de tokens ni la composición del dataset de entrenamiento real. El siguiente paso anunciado por el autor es un retrabajo con el dataset `firstoff/animalmind-sounds` durante 20 épocas, con medición sobre un conjunto de test separado. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de audio en categorías de vocalizaciones animales, según el pipeline `audio-classification` de transformers.
- Integración con la librería transformers mediante `pipeline("audio-classification", ...)`.
- Endpoint compatible con la infraestructura de Hugging Face (tag `endpoints_compatible`).
- Capacidad multilingüe: no disponible; el modelo declara únicamente portugués.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio generativo: no disponible.
- En el estado actual, la capacidad efectiva de discriminación entre clases es nula o inferior al azar.

## Casos de uso

- Prototipado de pipelines de clasificación de audio: sirve como esqueleto para probar la carga de un modelo wav2vec2 con transformers y verificar el flujo de inferencia antes de sustituirlo por pesos entrenados.
- Integración en la aplicación PeloNaRoupa: el modelo está pensado para el ecosistema de dicha app, aunque en su estado actual no produce clasificaciones fiables.
- Referencia de transparencia en documentación de modelos: útil como ejemplo de model card que retira métricas no respaldadas y publica resultados negativos.
- Pruebas de infraestructura de despliegue: permite validar endpoints compatibles con Hugging Face y la carga de safetensors de 0,4 GB en entornos de test.
- Docencia y experimentación con wav2vec2: adecuado para ilustrar el proceso de fine-tuning de audio y sus pitfalls (dry-runs, datos sintéticos, métricas mal reportadas).
- Base para un futuro retrabajo: el autor planea reentrenar con `firstoff/animalmind-sounds`; los desarrolladores pueden monitorizar la actualización antes de adoptarlo.

## Benchmarks y rendimiento

| Metrica | Valor | Metodo de medida |
|---|---|---|
| Precision (test en vivo) | 12,5% (1 de 8) | 11 muestras reales (ESC-50 + silencio) via endpoint del Space, 2026-12-10 |
| Azar (6 clases) | 16,7% | Referencia |
| ECE (fichero de entrenamiento) | 17,21% | `training/audio_training_metrics.json` |
| Epocas entrenadas | 1 (dry-run) | Script de entrenamiento lanza `NotImplementedError` con datos reales |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La precisión de 92,10% publicada anteriormente fue retirada por el autor al no estar respaldada por ningún fichero de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 94,5 millones de parámetros y pesos safetensors, el modelo es de tamaño reducido y probablemente quepa en GPUs de consumo, aunque no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño (0,4 GB de repo) es plausible que quepa en tarjetas como RTX 3060 o superiores, pero no se aporta dato oficial.
- Opciones de despliegue: transformers (pipeline de audio-classification), endpoints compatibles con Hugging Face; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de vocalizaciones animales con wav2vec2) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está en retrabajo y el autor advierte explícitamente de que no debe usarse como fiable.
- La versión publicada procede de un dry-run de una época con ruido sintético y no distingue entre clases.
- Precisión medida del 12,5%, por debajo del azar (16,7% con seis clases).
- La cifra de 92,10% publicada anteriormente fue retirada por falta de respaldo en métricas del proyecto.
- Los datasets ESC-50 y AudioSet no se usaron en el entrenamiento, pese a lo indicado en versiones previas de la model card.
- Solo reconoce las vocalizaciones presentes en el dataset de entrenamiento (que, de facto, no se ha aplicado).
- No sustituye evaluación veterinaria profesional; los resultados son estimaciones, no diagnósticos médicos.
- Idioma declarado únicamente portugués; no se documenta soporte multilingüe.
- Licencia MIT: permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en producción.
- Riesgo alto de alucinación en el sentido de clasificaciones sin fundamento, dado que el modelo no discrimina clases.

## Enlaces

- [Hugging Face: firstoff/animalmind-audio-classifier](https://huggingface.co/firstoff/animalmind-audio-classifier)
- [PeloNaRoupa - App](https://pelonaroupa.app)
