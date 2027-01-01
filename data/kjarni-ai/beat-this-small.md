# kjarni-ai/beat-this-small

## Resumen

Beat This! (beat-this-small) es un modelo de clasificación de audio especializado en *beat tracking* y *downbeat tracking*: localiza los tiempos de cada pulso musical y el primer pulso de cada compás en una grabación, con una resolución de 50 detecciones por segundo. Lo desarrollan Francesco Foscarin, Jan Schlüter y Gerhard Widmer (Institute of Computational Perception, JKU Linz) dentro del proyecto Beat This!, y esta variante es la versión pequeña (small0) de 2,16 millones de parámetros y unos 8 MB, publicada en el Hub por kjarni-ai como conversión a safetensors para su uso en el runtime Kjarni.

El modelo resuelve un problema clásico de MIR (Music Information Retrieval): la estimación de tempo y estructura rítmica sin postprocesado DBN, lo que simplifica el pipeline y reduce la latencia frente a aproximaciones clásicas. Incluye el banco de filtros mel (torchaudio, escala Slaney, 128 bandas de 30 Hz a 11 kHz) y las frecuencias de la rotary embedding dentro de los propios pesos, de modo que la inferencia es autocontenida.

Su relevancia actual radica en que es un checkpoint diminuto, con licencia MIT y portado a un formato estándar (safetensors), lo que permite ejecutarlo en CPU y en GPU de consumo para tareas de sincronización, análisis rítmico y alineación musical a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio con atención y rotary embeddings, operando sobre espectrograma mel; detalles completos no disponibles |
| Parametros totales | 2.166.840 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida son marcas temporales de beat y downbeat, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa audio representado como espectrograma mel de 128 bandas (torchaudio, escala Slaney, rango de 30 Hz a 11 kHz) y produce dos salidas de logits por paso temporal: beat y downbeat, a 50 Hz. La conversión a Kjarni mantiene los tensores originales sin cambios y añade dos tensores auxiliares extraídos del código original: `rotary.freqs` (frecuencias de la rotary embedding compartida por las capas de atención) y `mel.fb` (banco de filtros mel). Los hiperparámetros del checkpoint están en `config.json`.

El artículo asociado (Foscarin, Schlüter y Widmer, ISMIR 2024), titulado "Beat this! Accurate beat tracking without DBN postprocessing", propone la estimación directa de beats y downbeats sin postprocesado con redes bayesianas dinámicas. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Detección de beats (pulsos musicales) a una resolución de 50 detecciones por segundo.
- Detección de downbeats (primer pulso de cada compás).
- Procesamiento de grabaciones de audio de música, incluidas ventanas más largas que los 30 s del modelo (según la model card, el port reproduce los mismos tiempos en una grabación más larga que la ventana).
- Salida en forma de logits de beat y downbeat por paso temporal, convertibles a marcas temporales.
- No es un modelo de texto ni de visión: no dispone de generación de lenguaje, tool calling ni capacidades multilingües.

## Casos de uso

- Análisis rítmico masivo de catálogos musicales: extraer el tempo y la rejilla de compases de miles de pistas para construir bases de datos de MIR, aprovechando los 2,16 M de parámetros y el formato safetensors para procesar en lote en CPU.
- Sincronización de visualizaciones o luces con la música: usar los downbeats detectados para alinear cambios de escena, efectos o iluminación con el inicio de cada compás.
- Segmentación de compases para edición musical: dividir una grabación en compases para facilitar el corte, el remezclado o la creación de loops de un compás.
- Herramientas de práctica para músicos: generar un metrónomo o una pista de clics alineada con los beats detectados, con acento en los downbeats.
- Ajuste de rejilla en DAW y herramientas de DJ: alinear automáticamente pistas y loops a la rejilla detectada, útil en flujos de beatmatching y cuantización.
- Análisis musicológico de estructura: estudiar cambios de tempo y de métrica a lo largo de una grabación a partir de la serie temporal de beats y downbeats.
- Detección de anomalías rítmicas: comparar los beats detectados con una rejilla constante para identificar rubato, cambios de compás o errores de ejecución en grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica una equivalencia con el original: los logits de beat y downbeat del port de Kjarni coinciden con los del modelo original dentro de un margen de 2e-3, y produce los mismos tiempos de beat y downbeat en sus grabaciones de prueba, incluida una más larga que la ventana de 30 s. No se detallan métricas numéricas (F-measure, CMLc, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo (2,16 M de parámetros, unos 8 MB en safetensors en precisión nativa); el consumo real depende del búfer de audio y del espectrograma mel.
- GPU recomendadas: cualquiera con más de 1 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en CPU y en GPU integradas.
- Cabe en GPU de consumo: sí, en cualquier tarjeta consumer actual (RTX 4090, RTX 3060, etc.) y en la mayoría de GPUs integradas, con margen amplio.
- Opciones de despliegue: runtime Kjarni (librería `kjarni`, según la model card); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beat This! (beat-this-small) | 2.166.840 | 30 s de audio | Beat y downbeat tracking | MIT | Hugging Face (kjarni-ai/beat-this-small) y repositorio original CPJKU/beat_this |
| Beat This! (versión original, CPJKU/beat_this) | no disponible | 30 s de audio | Beat y downbeat tracking | MIT | GitHub CPJKU/beat_this |
| Otras variantes de Beat This! | no disponible | no disponible | Beat y downbeat tracking | MIT | no disponible |

No se dispone de datos comparativos de rendimiento con otros modelos de beat tracking en la información proporcionada.

## Limitaciones y advertencias

- Ventana de 30 s: el modelo está entrenado/definido para ventanas de 30 s; para grabaciones más largas es necesario un procesamiento por fragmentos o con solapamiento (la model card menciona que el port reproduce los mismos tiempos incluso en una grabación más larga, pero conviene validar el comportamiento en bordes).
- Sesgos musicales: no se documenta la composición del dataset de entrenamiento, por lo que se desconoce el sesgo hacia géneros, tempos o métricas concretas.
- Riesgo de errores en cambios de tempo, compases irregulares o música sin pulso claro; no hay métricas publicadas en la información disponible para cuantificarlo.
- Salida numérica (logits), no texto: requiere postprocesado para obtener marcas temporales.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de copyright y la licencia (el archivo `LICENSE` está incluido en el repo).
- Repositorio sin descargas ni likes en el momento de la consulta: conviene verificar el mantenimiento y la compatibilidad de la librería `kjarni` antes de integrarlo en producción.
- La model card está escrita en inglés; no hay documentación en castellano.

## Enlaces

- [Hugging Face: kjarni-ai/beat-this-small](https://huggingface.co/kjarni-ai/beat-this-small)
- [Repositorio original: CPJKU/beat_this](https://github.com/CPJKU/beat_this)
- [Repositorio de Kjarni](https://github.com/kjarni-ai/kjarni)
- Cita del artículo: Foscarin, Schlüter y Widmer, "Beat this! Accurate beat tracking without DBN postprocessing", ISMIR 2024.
