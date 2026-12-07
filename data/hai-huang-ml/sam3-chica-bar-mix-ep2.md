# hai-huang-ml/sam3-chica-bar-mix-ep2

## Resumen

SAM3 Chica Bar — mix_ep2 es un checkpoint de SAM3 (Segment Anything Model 3) afinado por el usuario hai-huang-ml para una tarea de segmentación y seguimiento muy concreta: detectar eventos de "sentarse en la barra" (`sit_at_bar`) y "saludo del barman" (`bartender_greeting`) en el flujo de vídeo de la cámara Chica Camera 12. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un modelo de visión por computador derivado de `facebook/sam3` mediante un fine-tune completo del modelo sobre un dataset mixto propio (`chica12-mix-2026-12`).

El checkpoint corresponde a la versión `v2-mix-ep2-2026-12-07` (entrenado el 2026-12-05 y publicado el 2026-12-07) y se presenta explícitamente como un fine-tune nuevo desde el modelo base, no como una continuación del checkpoint anterior `d383cde`. El entrenamiento se hizo sobre 201 clips de entrenamiento y 29 de validación, con 79.981 pares frame-categoría, 2 épocas, batch 12 y 13.330 pasos.

Su relevancia es acotada pero clara: mejora al baseline `d383cde` en IoU de `sit_at_bar` (+0,0238) y en F1 de `bartender_greeting` (+0,0949), a costa de perder recall en el saludo (-0,0911). Es un artefacto pensado para integrarse en un pipeline de analítica de local/bar con una cámara y un preprocesado fijos, no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM3 (Segment Anything Model 3), fine-tune completo del modelo base `facebook/sam3`; detalles de arquitectura interna no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de vídeo muestreado a 5 FPS recomendados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas declaradas) |
| Licencia | no disponible |
| Formato de pesos | `sam3.pt` (checkpoint PyTorch); tamano del repo 3,5 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre `facebook/sam3`, un modelo de segmentación de imágenes/vídeo, y se ha afinado con un fine-tune completo (no LoRA ni adaptadores) de 2 épocas, batch 12, `lr_scale` 0,1 y 13.330 pasos. El dataset de entrenamiento es `chica12-mix-2026-12`, una mezcla de datos nuevos de Chica-12 y datos antiguos: 201 clips de entrenamiento (194 nuevos + 7 antiguos) y 29 de validación (28 nuevos + 1 antiguo), con 79.981 pares frame-categoría.

Los datos nuevos de Chica-12 comprenden 222 clips de tres fechas (179 del 2026-11-07, 15 del 2026-11-08 y 28 del 2026-11-09). En esta versión se eliminó la clase `table` (1.143 objetos de tabla eliminados), de modo que el modelo trabaja con dos categorías: `sit_at_bar` y `bartender_greeting`. El split solo-nuevos es de 194 clips de entrenamiento y 28 de validación. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) ni detalles sobre el dataset de preentrenamiento del modelo base.

## Capacidades

- Segmentación y seguimiento de objetos en vídeo para las categorías `sit_at_bar` y `bartender_greeting`.
- Detección de eventos de sentarse en la barra y de saludo del barman sobre el flujo de la cámara Chica Camera 12.
- Inferencia con prompts de texto correspondientes a las dos categorías entrenadas.
- Muestreo recomendado de 5 FPS, umbral de confianza 0,2 y umbral de máscara 0,5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de visión, no un LLM.
- No tiene capacidades multilingües declaradas ni modo de razonamiento (thinking).
- Los resultados deben tratarse como observaciones del modelo; la lógica de reducción posterior decide eventos de espera y alertas.

## Casos de uso

- Detección de sentadas en la barra: el modelo segmenta y sigue a las personas que ocupan asientos de barra en la cámara Chica-12, generando observaciones que un reductor posterior convierte en eventos de ocupación.
- Medición de tiempos de espera: combinando las detecciones de `sit_at_bar` con la lógica de negocio, se pueden estimar tiempos de espera por cliente, siempre con revisión humana en decisiones operativas de alto impacto.
- Aviso de llegada de cliente al barman: la categoría `bartender_greeting` permite marcar el momento en que un cliente es saludado, aunque con el recall actual (0,7622) se perderán algunos saludos.
- Analítica de ocupación de barra: agregación de eventos a lo largo del día para estudiar horas punta y rotación de asientos en un local concreto.
- Automatización de alertas operativas: integración de las observaciones del modelo en un pipeline que dispare alertas al personal cuando se detecte una sentada sin saludo asociado.
- Monitorización de una única cámara con preprocesado fijo: despliegue en producción anclado al tag `v2-mix-ep2-2026-12-07`, usando el `config.yaml` y el `sam3.pt` del repo, sin arrastrar `main` de forma implícita.
- Evaluación comparativa de checkpoints: uso del `metrics.json` y de `assets/per_clip_metrics.csv` para comparar esta versión con el baseline `d383cde` antes de promover un cambio en producción.

## Benchmarks y rendimiento

Evaluación sobre los 28 clips nuevos de validación, según la model card:

| Modelo | sit IoU | sit hit@0.5 | greeting union IoU | greeting P | greeting R | greeting F1 |
|---|---:|---:|---:|---:|---:|---:|
| `d383cde` (baseline) | 0,7576 | 0,8806 | 0,0586 | 0,0938 | 0,8533 | 0,169 |
| **`mix_ep2`** | **0,7814** | **0,9164** | **0,1071** | **0,1596** | 0,7622 | **0,2639** |

Delta frente a `d383cde`: sit IoU +0,0238; sit hit@0.5 +0,0358; greeting union IoU +0,0485; greeting precision +0,0658; greeting recall -0,0911; greeting F1 +0,0949.

Falsos positivos en clips sin saludo:

| Modelo | Media predicha activa | Clips >5 s | Precisión media |
|---|---:|---:|---:|
| `d383cde` | 22,12 s | 8/12 | 0,0 |
| **`mix_ep2`** | **10,05 s** | **5/12** | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 3,5 GB, lo que da una cota inferior orientativa del peso del checkpoint en `sam3.pt`.
- GPU recomendadas: no disponibles; al tratarse de un modelo de segmentación de vídeo, se recomienda una GPU con suficiente memoria para el checkpoint y el procesado de frames a 5 FPS.
- ¿Cabe en GPU de consumo? No confirmado; depende del tamaño real del modelo base SAM3, que no se detalla.
- Opciones de despliegue: carga directa del checkpoint `sam3.pt` con el `config.yaml` del repo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles; el único parámetro operativo indicado es el muestreo recomendado de 5 FPS.

## Comparativa con modelos similares

| Modelo | Base | Categorías | sit IoU | greeting F1 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| `hai-huang-ml/sam3-chica-bar-mix-ep2` | `facebook/sam3` | `sit_at_bar`, `bartender_greeting` | 0,7814 | 0,2639 | no disponible | Hugging Face, tag `v2-mix-ep2-2026-12-07` |
| `d383cde` (baseline del autor) | `facebook/sam3` | `sit_at_bar`, `bartender_greeting` (+ tabla en versiones previas) | 0,7576 | 0,169 | no disponible | checkpoint previo del mismo autor |
| `facebook/sam3` (modelo base) | — | segmentación genérica | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de segmentación comparables en la información proporcionada.

## Limitaciones y advertencias

- El recall de `bartender_greeting` baja respecto al baseline (0,7622 frente a 0,8533): se perderán algunos saludos.
- La oclusión, las escenas concurridas y los huecos largos en la detección de sentadas pueden provocar falsos eventos de asiento o sesgar los tiempos de espera.
- La validación se hace sobre 28 clips nuevos de la misma cámara; no demuestra rendimiento en otras cámaras ni locales.
- En clips sin saludo, el modelo sigue prediciendo actividad una media de 10,05 s (5 de 12 clips superan los 5 s), con precisión media 0,0; persisten falsos positivos.
- El modelo no es de seguridad crítica: para decisiones operativas de alto impacto se requiere revisión humana.
- La entrada debe ser la misma vista de cámara y el mismo pipeline de preprocesado usados en entrenamiento; fuera de ese dominio no hay garantías.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- El despliegue debe anclarse al tag o commit concreto; no se debe arrastrar `main` de forma implícita.
- No hay información sobre sesgos demográficos ni sobre el rendimiento con distintos tipos de personas o condiciones de iluminación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hai-huang-ml/sam3-chica-bar-mix-ep2
- Modelo base: https://huggingface.co/facebook/sam3
- Ficheros del repo: `sam3.pt`, `config.yaml`, `metrics.json`, `data_manifest.json`, `CHANGELOG.md`, `assets/per_clip_metrics.csv`
- Paper, blog o demo del modelo: no disponible en la información proporcionada.
