# dhanush5180/ltx25-raw-videos

## Resumen

`dhanush5180/ltx25-raw-videos` es un repositorio de Hugging Face que contiene un dataset de vídeo con audio sincronizado destinado al entrenamiento de un LoRA sobre el modelo LTX-2.5, un modelo de generación de vídeo a partir de imagen (image-to-video) con soporte de audio. Lo publica el usuario `dhanush5180` y se presenta como un dataset de 90 clips etiquetado como "private explicit-adult dataset", con una división en train (74 clips), validación (8) y test (8).

El repositorio no contiene pesos de un modelo, sino material de entrenamiento (metadatos `splits/train.jsonl`, captions con un trigger token `6l0Wj0b`) con un tamaño total de 0,3 GB. La relevancia es acotada: sirve para reproducir o auditar un fine-tuning concreto de LTX-2.5, no para desplegar un modelo en producción. El aviso del propio autor ("Verify access policy and model license before distribution") indica que el contenido es sensible y que la licencia es "other", sin condiciones detalladas.

La información disponible es muy escasa: no hay descripción de arquitectura del modelo base, ni parámetros, ni benchmarks, ni idiomas. Esta ficha documenta lo que el repositorio declara y marca explícitamente todo lo demás como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un dataset para LoRA sobre LTX-2.5, no un modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` (condiciones no detalladas en la model card) |
| Formato de pesos | No disponible (el repo contiene clips de vídeo y metadatos JSONL, no pesos) |

Datos adicionales del dataset declarados por el autor:

| Parámetro | Valor |
|---|---|
| Número de clips | 90 |
| División | train=74, validation=8, test=8 |
| Criterio de división | Vídeo fuente (los IDs de identidad no estaban disponibles; verificar separación manualmente) |
| Resolución y FPS | 720x1088, 24 FPS, 121 frames |
| Audio | Estéreo sincronizado a 48 kHz |
| Bucket de preprocesado recomendado | `704x1088x121` |
| Trigger token | `6l0Wj0b` (ya presente una vez en cada caption; no pasar `--lora-trigger`) |
| Metadatos del entrenador | `splits/train.jsonl` |
| Tamaño del repositorio | 0,3 GB |
| Tarea declarada (tags) | `ltx-2.5`, `image-to-video`, `audio-video`; task_categories: `text-to-video` |
| Descargas / likes | 0 / 0 |
| Fecha de creación y actualización | 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base LTX-2.5 en la información proporcionada. El repositorio documenta únicamente el dataset de entrenamiento: 90 clips de vídeo de 720x1088 a 24 FPS con 121 frames y audio estéreo a 48 kHz, agrupados en 74 clips de entrenamiento, 8 de validación y 8 de test. La división se hizo por vídeo fuente porque los identificadores de identidad no estaban disponibles, y el propio autor advierte de que la separación de identidades debe verificarse manualmente.

El material está preparado para un entrenamiento LoRA: cada caption incluye el trigger token `6l0Wj0b` una sola vez, y se indica que no se pase `--lora-trigger` al entrenador. El bucket de preprocesado recomendado es `704x1088x121`. No se especifican hiperparámetros, número de pasos, learning rate, ni si hubo etapas de RLHF o DPO (no aplicables a un dataset de vídeo de este tipo). Tampoco se detalla la composición del dataset más allá de la etiqueta "private explicit-adult dataset".

## Capacidades

- El repositorio no expone un modelo desplegable, por lo que no tiene capacidades de inferencia propias.
- Proporciona material para entrenar un LoRA de image-to-video con audio sincronizado sobre LTX-2.5.
- Los clips incluyen audio estéreo a 48 kHz, lo que permite entrenar la generación conjunta de vídeo y audio.
- Las captions incluyen un trigger token (`6l0Wj0b`) para activar el concepto aprendido.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se declara modo thinking, visión, ni otras capacidades especiales más allá de la generación de vídeo con audio.

## Casos de uso

- Reproducción de un fine-tuning LoRA de LTX-2.5: el repositorio incluye `splits/train.jsonl` y captions con trigger, lo que permite relanzar el entrenamiento con el bucket `704x1088x121` y verificar resultados sobre los 8 clips de test.
- Auditoría de un dataset sensible: al estar etiquetado como "private explicit-adult dataset", puede usarse para revisar políticas de acceso y licencia antes de cualquier distribución, tal como advierte el autor.
- Evaluación de separación de identidades: al no haber IDs de identidad, el split por vídeo fuente permite comprobar manualmente si hay fuga de identidad entre train y test.
- Investigación sobre generación de vídeo con audio sincronizado: los clips a 24 FPS con audio a 48 kHz sirven como referencia para medir la sincronía audio-vídeo en modelos image-to-video.
- Estudio de técnicas de trigger token en LoRA de vídeo: el uso de `6l0Wj0b` en cada caption permite analizar cómo influye un token raro en la activación del concepto aprendido.
- Benchmark interno de calidad de generación: los 8 clips de test permiten comparar variantes del LoRA o del preprocesado (por ejemplo, `704x1088x121` frente a otras resoluciones) con una métrica común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no contiene pesos, solo 0,3 GB de clips de vídeo y metadatos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este repositorio, que no es un modelo.
- Latencia y throughput: no disponibles.
- Para el entrenamiento del LoRA sobre LTX-2.5, los requisitos dependen del modelo base y no se detallan en la model card.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida. El repositorio es un dataset de entrenamiento, no un modelo, por lo que una comparativa de parámetros, contexto o rendimiento no es aplicable con los datos disponibles.

## Limitaciones y advertencias

- Contenido sensible: el autor lo etiqueta como "private explicit-adult dataset" y pide verificar la política de acceso y la licencia antes de distribuirlo.
- Licencia `other` sin condiciones detalladas: no se especifica si se permite uso comercial, redistribución ni entrenamiento de modelos derivados.
- División train/validation/test por vídeo fuente sin IDs de identidad: riesgo de fuga de identidad entre splits; el autor recomienda verificación manual.
- Tamaño reducido: 90 clips en total (74 de entrenamiento), lo que limita la generalización del LoRA resultante.
- No hay pesos ni modelo desplegable: no puede usarse directamente para inferencia.
- No se declaran idiomas soportados ni metadatos de arquitectura del modelo base.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni evidencia de reproducibilidad.
- El trigger token `6l0Wj0b` ya está en cada caption; pasarlo de nuevo con `--lora-trigger` duplicaría el token y podría degradar el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dhanush5180/ltx25-raw-videos
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
