# cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) publicado por cyttic, correspondiente al experimento 42 ("Pinkas pilot"), ejecución `both_f0_s43`. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, afinado a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43` con la semilla 43.

El modelo se entrena específicamente sobre el dataset Pinkas (manuscrito hebreo histórico), con 108 líneas reales etiquetadas de 3 páginas de adaptación más 160 líneas de otras páginas con etiquetas generadas por el modelo de 3 páginas, sin transcripciones humanas adicionales. Incluye aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y un pliegue de rotación A1.

Su relevancia es acotada: es un checkpoint experimental de investigación, con 0 descargas y 0 likes en el Hub, orientado a la transcripción de líneas manuscritas en hebreo del corpus Pinkas. No es un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de líneas, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (Convolutional Recurrent Neural Network) con salida CTC para transcripción de líneas de texto manuscrito a nivel de carácter. El modelo parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43`) y se afina con 108 líneas reales de 3 páginas de adaptación del corpus Pinkas más 160 líneas de otras páginas cuyas etiquetas provienen de predicciones del modelo de 3 páginas, sin usar transcripciones humanas para esas líneas adicionales.

El entrenamiento emplea aumento de datos definido en `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación A1 y semilla 43. Las páginas reservadas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta en la información proporcionada el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO (no aplicable en un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) con salida de caracteres mediante CTC.
- Transcripción de líneas manuscritas en hebreo del corpus Pinkas.
- Evaluación con estiramiento de contraste y decodificación greedy (según datos del autor).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe ni de visión general más allá del reconocimiento de imagen de línea de texto.
- No se documenta modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Digitalización de registros históricos hebreos: transcripción automática de líneas del corpus Pinkas mediante un modelo CRNN CTC entrenado y afinado sobre ese mismo corpus, con CER de 0,1297 y WER de 0,4322 en las páginas de desarrollo indicadas.
- Investigación en HTR: línea base reproducible para experimentos de adaptación de dominio con pocas líneas etiquetadas (108 líneas reales de 3 páginas) y etiquetas auto-generadas.
- Validación de pipelines de preprocesado (estiramiento de contraste): el checkpoint permite comparar el efecto del preprocesado sobre CER y WER con decodificación greedy.
- Anotación asistida: generación de transcripciones candidatas para revisión humana en archivos manuscritos, dado que el WER de 0,4322 indica que requiere corrección posterior en producción.
- Estudio de aumento de datos: el script `pinikas_augment.py` y el pliegue de rotación A1 permiten reproducir y comparar estrategias de aumentación en HTR.
- Experimentos de destilación o etiquetado automático: al haberse entrenado con 160 líneas etiquetadas por el modelo de 3 páginas, sirve como caso de estudio de self-training en reconocimiento de manuscritos.

## Benchmarks y rendimiento

| Conjunto | Páginas | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev (3 páginas, estiramiento de contraste) | 3 | 108 | Greedy | 0,1297 | 0,4322 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 5.329.926 parámetros, el peso en fp32 ocupa aproximadamente 21 MB, por lo que cabe en GPU de consumo muy modesta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: sí, por el tamaño de los pesos.
- Opciones de despliegue: no se documentan (no hay pipeline declarado en el Hub); el checkpoint está en safetensors y requiere el código de inferencia del autor, no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (CRNN CTC para HTR sobre el corpus Pinkas) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de investigación: 0 descargas y 0 likes en el Hub, sin pipeline declarado; no está orientado a uso en producción.
- WER de 0,4322 en dev: la tasa de error a nivel de palabra es alta, por lo que las transcripciones requieren revisión humana.
- Especificidad de dominio: entrenado sobre manuscrito hebreo del corpus Pinkas; no se documenta capacidad de generalización a otros idiomas o dominios.
- Idiomas soportados no disponibles en los metadatos.
- Riesgo de alucinación y sesgos: no documentados por el autor; en HTR se manifiesta como errores de transcripción de caracteres y palabras.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que deben respetarse las atribuciones del dataset.
- No se documentan requisitos de hardware ni procedimiento de despliegue.
- Fecha de creación y actualización: 2026-12-28.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p-seed43
- Checkpoint base: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43` (referenciado en la model card; enlace no disponible en la información proporcionada)
- Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace no disponible en la información proporcionada
- Archivos citados: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log (referenciados en la model card)
