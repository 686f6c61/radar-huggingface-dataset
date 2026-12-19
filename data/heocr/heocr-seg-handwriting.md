# HeOCR/heocr-seg-handwriting

## Resumen

HeOCR/heocr-seg-handwriting es un modelo de segmentación de líneas de texto para documentos manuscritos y páginas de manuscritos históricos, desarrollado por el proyecto HeOCR. No es un modelo de lenguaje ni un OCR completo: su función es detectar líneas de texto (baselines y polígonos de línea) en imágenes de páginas, tarea previa a la transcripción. Está pensado para integrarse en el pipeline de HeOCR, que lo descarga automáticamente cuando una página requiere segmentación de manuscritos.

Técnicamente es un segmentador de arquitectura `blla` de Kraken 7.2 (especificación VGSL por defecto) con aproximadamente 1,3 millones de parámetros, entrenado desde cero con `ketos segtrain` y sin inicialización a partir de pesos preentrenados de Kraken. El modelo tiene un foco claro en hebreo manuscrito, aunque entrenó mayoritariamente con datos de segmentación de manuscritos latinos (cBAD y Burchards Dekret Digital). Su relevancia radica en que cubre una carencia concreta: la segmentación de líneas en escritura hebrea manuscrita con licencia permisiva Apache-2.0 y sin contaminar el entrenamiento con fuentes no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kraken 7.2 `blla` (especificación VGSL por defecto) |
| Parametros totales | ~1,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (foco principal); entrenamiento mayoritario con manuscritos latinos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Kraken 7.2), 5.054.440 bytes |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `blla` de Kraken 7.2, un segmentador de líneas basado en redes convolucionales que predice baselines y clases de línea/región. La salida son baselines con una clase de línea (`default`) y una clase de región (`paragraph`); Kraken construye los polígonos de línea en inferencia. Los pesos se cargan mediante `kraken.tasks.SegmentationTaskModel.load_model` o a través del segmentador `kraken-own` de HeOCR. El fichero `heocr-seg-handwriting-v1.safetensors` tiene un sha256 verificable (`0399637e...`).

El entrenamiento se realizó desde cero con `ketos segtrain`, sin inicializar desde los pesos `blla` incluidos en Kraken. Se usaron únicamente splits de entrenamiento de tres fuentes con licencia verificada: Pinkas (15 páginas, 13 de entrenamiento y 2 de validación, CC BY 4.0, la única fuente en hebreo, repetida 8 veces por época), ICDAR 2019 cBAD (736 páginas, 699+37, CC BY 4.0) y Burchards Dekret Digital (1.444 páginas, 1.372+72, anotaciones CC BY 4.0 e imágenes de dominio público). Se excluyeron expresamente fuentes no comerciales como Muharaf, BiblIA o HHD/matan. El entrenamiento se hizo en una RTX 4090 con AdamW, learning rate 2e-4, 1.000 pasos de warmup y schedule coseno hasta 2e-5, con aumento de datos, semilla 20261213 y parada por límite temporal tras 20 épocas completas. El checkpoint final se seleccionó por recall de baseline y luego F1 sobre una porción reservada de las fuentes de entrenamiento.

## Capacidades

- Detección de líneas de texto (baselines) en páginas manuscritas y de manuscritos históricos.
- Segmentación de layout con una clase de línea (`default`) y una clase de región (`paragraph`).
- Generación de polígonos de línea a partir de las baselines mediante Kraken en inferencia.
- Integración directa en el pipeline de HeOCR (`pip install "heocr[handwriting]"`).
- Soporte de descarga anticipada del modelo con `heocr --download-model heocr-seg-handwriting-v1`.
- No es un modelo de reconocimiento de texto: no transcribe caracteres ni palabras.
- No soporta tool calling, agentes ni razonamiento multietapa (no aplica a un segmentador).

## Casos de uso

- Digitalización de manuscritos hebreos: segmentar páginas de manuscritos hebreos antes de pasar la imagen a un modelo de reconocimiento de texto, gracias a que el modelo está entrenado específicamente con datos hebreos de Pinkas.
- Procesado de manuscritos históricos europeos: segmentar páginas de cBAD y de Burchards Dekret Digital, dos de las fuentes de entrenamiento, con métricas de baseline precisión 0,951 y recall 0,952 en la validación interna.
- Pipeline de OCR histórico en producción: encadenar la segmentación con Kraken o con el propio HeOCR para obtener transcripciones completas de páginas, aprovechando la salida estructurada de baselines y regiones.
- Investigación en humanidades digitales: obtener anotaciones de líneas para corpus manuscritos con licencia Apache-2.0, sin restricciones de uso comercial derivadas de las fuentes de entrenamiento.
- Integración en visores de documentos: usar las baselines y polígonos para resaltar líneas en interfaces de revisión de transcripciones.
- Evaluación y desarrollo de segmentadores: servir como baseline reproducible (semilla y configuración documentadas) para comparar nuevos segmentadores de líneas en manuscritos hebreos.
- Despliegue ligero en entornos con recursos limitados: con ~1,3 M de parámetros y pesos de ~5 MB, el modelo puede ejecutarse en CPU en pipelines de digitalización por lotes.

## Benchmarks y rendimiento

Validación sobre una porción reservada de las fuentes de entrenamiento (111 páginas nunca vistas: cBAD 37, Burchards Dekret 72, Pinkas 2), medida con `ketos segtest`. El autor advierte explícitamente de que no es un benchmark.

| Metrica | Valor |
|---|---|
| Precision de baseline | 0,951 |
| Recall de baseline | 0,952 |
| F1 | 0,944 |

No se han publicado resultados de benchmarks comparativos con otros segmentadores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~1,3 M de parámetros y un fichero de 5 MB, cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; el entrenamiento se realizó en una RTX 4090, pero la inferencia es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: Kraken 7.2 (`kraken.tasks.SegmentationTaskModel.load_model`) y el pipeline de HeOCR (`heocr --download-model heocr-seg-handwriting-v1`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR/heocr-seg-handwriting | ~1,3 M | no aplica (visión) | F1 0,944 en validación interna | Apache-2.0 | Hugging Face |
| Kraken `blla` incluido | no disponible | no aplica | no disponible | no disponible | incluido en Kraken |
| Otros segmentadores de líneas manuscritas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados con alternativas en la información proporcionada; la única referencia es que el modelo no se inicializó desde los pesos `blla` de Kraken, por lo que es una alternativa entrenada desde cero.

## Limitaciones y advertencias

- Solo 13 páginas de entrenamiento son en hebreo (un único libro de cuentas); se esperan resultados desiguales en otras manos y layouts hebreos.
- El tipo de línea no se etiqueta como manuscrita o impresa.
- La validación en hebreo se apoya en solo 2 páginas de Pinkas, insuficiente para conclusiones generales sobre páginas hebreas.
- El modelo segmenta líneas, no reconoce texto; no debe usarse como OCR.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir baselines espurias o faltantes en layouts atípicos no representados en el entrenamiento.
- La licencia Apache-2.0 cubre los pesos; las fuentes de entrenamiento tienen licencias propias (CC BY 4.0 y dominio público) que conviene revisar en `NOTICE` y `LICENSE`.
- El checkpoint se seleccionó con parada por límite temporal tras 20 épocas, no por convergencia completa.
- Descargas y likes registrados en Hugging Face: 0 en el momento de la consulta; el modelo es reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-seg-handwriting
- Repositorio HeOCR: https://github.com/HeOCR/heocr
- Pinkas (Zenodo): https://zenodo.org/records/3569694
- ICDAR 2019 cBAD (Zenodo): https://zenodo.org/records/3568023
- Burchards Dekret Digital (Zenodo): https://zenodo.org/records/10882817
