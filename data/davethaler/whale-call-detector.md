# davethaler/whale-call-detector

## Resumen

`whale-call-detector` es un modelo de clasificación de audio desarrollado por el usuario davethaler, obtenido mediante fine-tuning de MIT/ast-finetuned-audioset-10-10-0.4593, un Audio Spectrogram Transformer (AST) preentrenado en AudioSet. El modelo clasifica segmentos de audio en ocho categorías acústicas: Water, Resident, Transient, Humpback, Vessel, Jingle, Human, Bird y Hum, orientadas a la detección de cantos de ballena y la discriminación de ruidos marinos y antropogénicos en grabaciones de campo.

Con 86.195.721 parámetros (arquitectura basada en transformer aplicada a espectrogramas), el modelo se distribuye en formato safetensors bajo licencia BSD-3-Clause y pipeline `audio-classification` de la librería transformers. Su relevancia radica en que ofrece un detector especializado de cantos de ballena listo para usar con pesos abiertos, entrenado con un procedimiento reproducible documentado (8 épocas, lr 3e-5, AdamW fused) y con métricas por clase publicadas, lo que facilita su evaluación e integración en proyectos de bioacústica marina.

El repositorio tiene 627 descargas y 0 likes en el momento de la consulta, y la model card está generada automáticamente por el Trainer, por lo que las secciones de descripción, usos previstos y datos de entrenamiento no están cumplimentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), basada en transformer sobre espectrogramas |
| Parametros totales | 86.195.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio definida por el preprocesado AST; no se especifica en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MIT/ast-finetuned-audioset-10-10-0.4593, un Audio Spectrogram Transformer preentrenado en AudioSet que convierte el audio en espectrogramas de Mel y los procesa con un transformer estándar con atención bidireccional. Sobre esa base se ha realizado un fine-tuning de clasificación multiclase en ocho etiquetas acústicas (Water, Resident, Transient, Humpback, Vessel, Jingle, Human, Bird y Hum), típicas de un escenario de monitorización marina con orcas residentes y transeúntes, ballenas jorobadas, ruido de embarcaciones y sonidos ambientales.

El entrenamiento se ejecutó con el Trainer de transformers (versión 5.27.1, PyTorch 2.16.0, Datasets 5.1.0) durante 8 épocas, con batch de entrenamiento y evaluación de 8, learning rate de 3e-5, planificador lineal con 42 pasos de warmup, optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-8) y semilla 42. El dataset de entrenamiento no se identifica en la model card ("on the None dataset"), por lo que no se dispone de información sobre su tamaño, composición ni procedencia. No se documenta uso de RLHF, DPO ni técnicas de augmentación.

## Capacidades

- Clasificación de audio en ocho categorías acústicas: Water, Resident, Transient, Humpback, Vessel, Jingle, Human, Bird y Hum.
- Detección de cantos de ballena (Humpback) y vocalizaciones de orcas (Resident, Transient).
- Discriminación de ruido antropogénico marino (Vessel, Jingle) frente a fuentes naturales.
- Clasificación de audio de un solo segmento por inferencia (pipeline `audio-classification`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni modo de razonamiento.

## Casos de uso

- Monitorización pasiva de cetáceos (PAM): el modelo puede procesar grabaciones de hidrófonos en tramos y etiquetar automáticamente la presencia de cantos de jorobada o vocalizaciones de orcas, reduciendo el trabajo de revisión manual de horas de audio.
- Detección de ruido de embarcaciones en áreas marinas protegidas: la clase Vessel permite filtrar segmentos contaminados por tráfico marítimo antes de analizar la actividad biológica.
- Estudios de biodiversidad acústica: las clases Bird, Human, Water, Jingle y Hum permiten caracterizar el paisaje sonoro y separar fuentes biológicas, geofísicas y antropogénicas en un mismo dataset.
- Control de calidad de datasets bioacústicos: el modelo puede usarse como filtro previo para descartar segmentos con ruido de barco o sonidos humanos antes de entrenar otros modelos.
- Sistemas de alerta temprana en tiempo casi real: integrado en un pipeline de streaming con ventanas de audio, puede emitir alertas cuando detecta vocalizaciones de orcas o jorobadas en una zona concreta.
- Investigación en clasificación de audio con transformers: sirve como ejemplo reproducible de fine-tuning de AST sobre un problema de clasificación multiclase con métricas por clase publicadas.
- Etiquetado asistido (active learning): las predicciones del modelo pueden priorizar qué segmentos revisar manualmente en campañas de anotación.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluación, checkpoint final, época 6) son:

| Metrica | Valor |
|---|---|
| Loss | 0.4514 |
| Accuracy | 0.8857 |
| Precision | 0.9054 |
| Recall | 0.8857 |
| F1 | 0.9114 |
| F1 Water | 0.8235 |
| F1 Resident | 0.9020 |
| F1 Transient | 0.8667 |
| F1 Humpback | 0.9655 |
| F1 Vessel | 0.9565 |
| F1 Jingle | 0.7692 |
| F1 Human | 0.9412 |
| F1 Bird | 0.8421 |
| F1 Hum | 0.7273 |

La mejor accuracy registrada durante el entrenamiento fue 0.9143 en la época 3 (con F1 global 0.9174), mientras que el checkpoint final presenta mejor F1 global (0.9114) y mejor equilibrio en clases como Humpback y Vessel. No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de evaluación interna.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos (86,2 M de parámetros), más el overhead de activaciones y espectrogramas; en fp16/bf16 se reduce a unos 0,17 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia por lotes pequeños; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia offline.
- Opciones de despliegue: pipeline `audio-classification` de transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), exportación a ONNX no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño del repo (142,9 GB) indica que el repositorio incluye artefactos adicionales no especificados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davethaler/whale-call-detector | 86,2 M | no disponible | F1 0.9114 (evaluación interna) | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~87 M (AST base) | no disponible | mAP AudioSet (no indicado aquí) | no disponible en la información | Hugging Face |
| Alternativas específicas de detección de ballenas | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información es el modelo base MIT/ast-finetuned-audioset-10-10-0.4593, del que hereda arquitectura y tamaño; la diferencia es que el modelo base clasifica 527 clases de AudioSet y este está especializado en ocho clases marinas. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento no están cumplimentadas ("More information needed").
- El dataset de entrenamiento no se identifica ("on the None dataset"), por lo que se desconoce su tamaño, composición, dominio de grabación y posibles sesgos de procedencia geográfica o de equipo.
- Las métricas por clase muestran un rendimiento notablemente inferior en Jingle (F1 0.7692) y Hum (F1 0.7273), y algo menor en Water (0.8235) y Bird (0.8421), lo que indica mayor riesgo de confusión en esas categorías.
- Riesgo de alucinación en clasificación: el modelo siempre asigna una de las ocho etiquetas, por lo que puede clasificar erróneamente audio fuera de dominio (por ejemplo, grabaciones terrestres o con especies no representadas).
- No se documenta el umbral de confianza ni la calibración de probabilidades; en producción conviene aplicar umbrales y validación con datos propios.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero el modelo base MIT/ast-finetuned-audioset-10-10-0.4593 tiene su propia licencia que debe verificarse antes de uso comercial.
- El tamaño del repositorio (142,9 GB) es muy superior al de los pesos del modelo (0,35 GB en fp32), lo que sugiere la presencia de artefactos adicionales no documentados; conviene revisar los archivos antes de descargar.
- No hay información sobre el preprocesado exacto de audio (frecuencia de muestreo, duración de ventana, normalización), lo que dificulta reproducir la inferencia fuera del pipeline de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davethaler/whale-call-detector
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
