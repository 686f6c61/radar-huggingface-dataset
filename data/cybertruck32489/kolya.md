# cybertruck32489/kolya

## Resumen

kolya v2 es un modelo de conversión de voz (voice conversion, no text-to-speech) entrenado con RVC v2 sobre la herramienta Applio, publicado por el usuario cybertruck32489 en Hugging Face. Su objetivo es transformar una locución de entrada en la voz de un hablante concreto ("Kolya") manteniendo el contenido fonético y la prosodia del audio original. Está especializado en ruso (código `ru`) y no genera texto ni audio desde cero: requiere un audio fuente.

El checkpoint recomendado es `kolya.pth` (época 220, step 8140), acompañado de un índice FAISS `kolya.index` de tipo `IndexFlatL2` con 20 016 vectores de 768 dimensiones extraídos con ContentVec. El modelo se ha afinado desde el pretrain `MUSTAR/SnowieV3.1-40k` con un dataset muy reducido (368,53 s de voz limpia, 141 fragmentos) y una frecuencia de muestreo de 40 kHz.

Su relevancia es acotada pero práctica: es un ejemplo de clonación de voz con muy pocos datos (menos de 5 minutos) y documentación detallada del proceso (curva de entrenamiento, métricas por época, ajustes de inferencia recomendados). El repositorio ocupa 0,9 GB e incluye muestras de audio de control por época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (generador + discriminador HiFi-GAN sobre pretrain `MUSTAR/SnowieV3.1-40k`, Applio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana de inferencia no especificada) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precisión de entrenamiento bf16) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (checkpoint PyTorch) e índice FAISS `.index` |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 40 kHz |
| Extractor de pitch (F0) | rmvpe (`include_mutes=2`) |
| Embedder | contentvec (768 dimensiones) |
| Índice FAISS | `IndexFlatL2`, 20 016 vectores × 768, 58,64 MB |
| Mediana F0 de la voz objetivo | 129,9 Hz (IQR 113,0–152,6 Hz; p10–p90 102,0–166,5 Hz) |
| Dataset de entrenamiento | 368,53 s (4 archivos, 48 kHz mono), 141 fragmentos tras Automatic Slicer |
| Épocas totales | 240 (`batch_size=4`, bf16, guardado cada 20 épocas) |
| Checkpoint recomendado | época 220, step 8140 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de RVC v2 en su implementación de Applio: un generador y un discriminador HiFi-GAN inicializados desde el pretrain `MUSTAR/SnowieV3.1-40k`, con extracción de pitch mediante rmvpe y representaciones de contenido mediante ContentVec. La inferencia combina la salida de la red con una búsqueda de vecinos en un índice FAISS (`IndexFlatL2`) que actúa como memoria de timbre; el parámetro `index_rate` controla el peso de esa mezcla.

El entrenamiento se hizo con `batch_size=4` en bf16, durante 240 épocas (8880 steps), guardando checkpoints cada 20 épocas. El dataset son 368,53 s de voz limpia a 48 kHz mono, normalizada en nivel (speech-leveled a ~-18,8 dBFS con techo de -1,0 dBFS), troceada en 141 fragmentos y sin procesamiento de efectos integrado. La curva de pérdidas baja de forma coherente: Mel Loss (media de 50) pasa de 23,8263 en la época 20 a 20,7014 en la época 220; KL de 1,4358 a 0,8626; y la adversarial del discriminador de 3,8295 a 3,3385. El índice expone 20 016 vectores de 768 dimensiones, sin IVF.

## Capacidades

- Conversión de voz en ruso: transforma un audio fuente en la voz "Kolya" de 40 kHz conservando el contenido del habla.
- Control de timbre mediante `index_rate` (la card recomienda 0,35–0,45 para una base de 5 minutos; 0,55 aumenta la densidad de timbre; 0,00 usa solo la red).
- Control de pitch mediante desplazamiento en semitonos, ajustado a la mediana objetivo de 129,9 Hz.
- Parámetro `protect=0.40` recomendado para conservar consonantes sordas rusas y aspiraciones.
- Mezcla de envolvente de volumen (`Volume envelope (RMS mix) = 0.25`).
- Selección de checkpoint por época: el repositorio incluye todos los guardados cada 20 épocas en `checkpoints/`.
- No soporta generación de texto, código, tool calling, agentes ni visión: no es un modelo de lenguaje.
- No genera voz desde texto: no es un modelo TTS.

## Casos de uso

- Doblaje y localización al ruso: se pasa la locución original por el modelo con `pitch` ajustado para que la mediana del donante quede cerca de 129,9 Hz, obteniendo una voz coherente en toda la pieza.
- Producción de contenido con voz caracterizada: para un personaje fijo con pocos minutos de grabación, RVC v2 permite construir una voz reutilizable con el checkpoint de la época 220 y el índice incluido.
- Pruebas de prototipado de voice conversion para evaluar a Appliio y RVC v2: las métricas por época y las muestras de control permiten comparar 20e/40e/…/240e con el mismo audio `test_clean.wav`.
- Investigación sobre clonación con datos escasos: el repositorio documenta el ajuste (bf16, batch 4, normalización RMS, protección de consonantes) para bases de 5 minutos, lo que sirve de receta reproducible en experimentos con datasets reducidos.
- Comparación de estrategias de indexación: con `index_rate` a 0,00, 0,40 y 0,55 se puede medir el efecto de la memoria FAISS en glicths sobre fonemas poco frecuentes.
- Evaluación de calidad perceptiva en pipeline de audio: los renders de control están a niveles RMS entorno a -17,6/-17,9 dBFS, útiles como referencia auditiva para decisión de checkpoint antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de entrenamiento y niveles RMS de las muestras de validación:

| Epoch | Step | Mel Loss (avg50) | Gen Total (avg50) | KL (avg50) | Disc Adv (avg50) |
|---:|---:|---:|---:|---:|---:|
| 20 | 740 | 23,8263 | 39,4564 | 1,4358 | 3,8295 |
| 120 | 4440 | 21,3236 | 37,5203 | 0,9027 | 3,5147 |
| 200 | 7400 | 21,065 | 37,7065 | 0,8614 | 3,3737 |
| 220 | 8140 | 20,7014 | 37,7116 | 0,8626 | 3,3385 |
| 240 | 8880 | 20,7173 | 37,8658 | 0,7853 | 3,3108 |

No hay valores de MMLU, HumanEval, GSM8K ni métricas equivalentes, por no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. El repo ocupa 0,9 GB; un checkpoint RVC v2 de este tipo suele ejecutarse en GPUs de consumo, pero no hay datos de VRAM en la información.
- GPU recomendadas: no disponible. El entrenamiento usó bf16 en "ampere tensor cores", lo que implica GPUs Ampere o superiores; no se declara el modelo concreto.
- ¿Cabe en GPU de consumo? No se especifica. Por tamaño de checkpoint (dentro de 0,9 GB) es plausible, pero no está confirmado.
- Opciones de despliegue: Applio (mencionado como framework de entrenamiento; su uso en inferencia está implícito) y solo se dispone del formato `.pth` + `.index`, propio de RVC v2. No hay mención a vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Estructuralmente pertenece a la categoría de checkpoints RVC v2 (como los pretrains del tipo `MUSTAR/SnowieV3.1-40k` de los que parte), pero no hay métricas publicadas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar uso comercial; conviene contactar con el autor antes de emplearlo en producción.
- Dataset muy reducido (menos de 5 minutos, 4 archivos): alta probabilidad de sobreajuste y de glicths en fonemas raros que los 141 fragmentos no cubren.
- Solo ruso: la conversión en otros idiomas no está soportada y puede degradar la inteligibilidad.
- Dependencia de `index_rate` y `protect`: valores fuera de los recomendados (0,35–0,45 y 0,40) aumentan el riesgo de artefactos o de pérdida de consonantes sordas.
- Depende de un audio fuente de calidad (el dataset se normalizó a -18,8 dBFS con techo de -1,0 dBFS); entradas con ruido o en solapamiento pueden dar resultados pobres.
- Es un modelo de conversión de voz, no de texto ni de TTS; no debe esperarse generación de contenido.
- El repositorio no tiene descargas ni likes y se creó el 16 de diciembre de 2026: es un artefacto reciente y sin validación comunitaria.
- La entrada/salida es audio de persona: cuidado con clones de voz y con las restricciones legales sobre síntesis de voz en cada jurisdicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cybertruck32489/kolya
- Pretrain (referenciado en la model card): https://huggingface.co/MUSTAR/SnowieV3.1-40k
