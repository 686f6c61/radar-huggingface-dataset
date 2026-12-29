# cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una arquitectura CRNN con decodificación CTC, entrenado por el usuario cyttic como parte del experimento exp44 para evaluar un método de «páginas sin etiquetar». El modelo lee líneas de escritura hebrea sefardí del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV).

Se trata de un modelo pequeño (5.329.926 parámetros según los metadatos del Hub) entrenado desde cero sobre 50.000 líneas sintéticas (conjunto local `mt_glyph_c_f1_50k`), sin inicialización previa. Su relevancia es acotada: es un artefacto de investigación reproducible (seed 44, fold 1) para validar metodologías de entrenamiento con datos sintéticos en HTR hebreo, no un modelo de propósito general.

La model card reporta un CER de 0,2381 y un WER de 0,8545 en 2 páginas de desarrollo (152 líneas) con decodificación greedy, lo que indica que el rendimiento es experimental y todavía lejos de calidad de producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo por línea, sin ventana de contexto) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se publica GGUF ni otras variantes) |
| Idiomas soportados | hebreo (escritura sefardí manuscrita; no se detallan otros) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una CRNN (red convolucional recurrente) seguida de decodificación CTC, un esquema clásico de reconocimiento de líneas de texto manuscrito. El entrenamiento se realizó desde cero (pretrain from scratch) con la semilla 44 y fold 1, dentro del experimento exp44 sobre el método de «páginas sin etiquetar» (unlabelled-pages method).

Los datos de entrenamiento son 50.000 líneas sintéticas del conjunto local `mt_glyph_c_f1_50k`, generadas específicamente para este manuscrito. El manuscrito objetivo es *Mishneh Torah*, British Library Or. 10037 (siglo XV, escritura sefardí). Las transcripciones proceden del HTR Winter School 2025 (grupo de hebreo, liderado por Bianca Plattner, licencia CC BY-SA 4.0) y las imágenes del proyecto Ktiv (British Library / National Library of Israel). No se documenta uso de RLHF, DPO ni otras técnicas de alineamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea en escritura hebrea sefardí.
- Decodificación CTC con salida de transcripción de secuencias.
- Entrenado específicamente para un manuscrito concreto (*Mishneh Torah*, Or. 10037), por lo que no se documenta generalización a otros scripts o manos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacities multilingües más allá del hebreo.

## Casos de uso

- Investigación en HTR hebreo: reproducir el experimento exp44 y comparar el método de páginas sin etiquetar con otras estrategias de entrenamiento.
- Transcripción asistida de manuscritos sefardíes similares: como punto de partida para evaluación cualitativa en líneas del *Mishneh Torah*, asumiendo un CER alto (0,2381) que exige revisión humana.
- Generación de datos sintéticos para HTR: el conjunto `mt_glyph_c_f1_50k` y el modelo sirven como referencia para calibrar pipelines de datos sintéticos en escritura hebrea.
- Validación de reproducibilidad: al fijar seed 44 y fold 1, permite verificar que la metodología es replicable en otros manuscritos del mismo corpus.
- Baseline académico: útil como línea base en artículos o trabajos de fin de máster sobre HTR histórico en hebreo, frente al cual medir mejoras de modelos posteriores.
- Pruebas de integración de decodificación CTC: permite validar pipelines de inferencia CTC (por ejemplo, en un framework de OCR) con un modelo pequeño y ligero antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Conjunto | CER (greedy) | WER (greedy) | Líneas |
|---|---|---|---|
| Páginas de desarrollo (2 páginas) | 0,2381 | 0,8545 | 152 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no corresponde a un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (5,33 M de parámetros ≈ 21 MB de pesos), muy inferior a cualquier GPU consumer.
- GPU recomendadas: funciona en CPU; cualquier GPU consumer (GTX 1060 en adelante, RTX 3060/4090) es más que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI; al ser una CRNN CTC en safetensors, requiere un wrapper de inferencia específico (por ejemplo, PyTorch + decodificador CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada modelos comparables del mismo autor o de la misma tarea (HTR hebreo con CRNN CTC) con datos públicos de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- CER de 0,2381 y WER de 0,8545: calidad insuficiente para transcripción automática en producción sin revisión humana.
- Sesgo de dominio: entrenado exclusivamente para un manuscrito concreto (*Mishneh Torah*, Or. 10037); el rendimiento en otros manuscritos, manos o scripts hebreos no está documentado.
- Riesgo de alucinación en transcripciones: la decodificación CTC puede producir caracteres o palabras plausibles pero incorrectas, especialmente en zonas degradadas del manuscrito.
- Entrenado desde cero con datos sintéticos: puede no capturar variabilidad real de escriba y soporte.
- Licencia MIT para el modelo, pero las transcripciones subyacentes son CC BY-SA 4.0 y las imágenes pertenecen a la British Library / National Library of Israel (proyecto Ktiv), por lo que el uso de datos y derivados debe respetar esas condiciones.
- Las imágenes y los conjuntos sintéticos no se publican en el repositorio, limitando la reproducibilidad completa del entrenamiento.
- Repositorio con 0 descargas y 0 likes; sin pipeline declarado en el Hub, lo que sugiere que no está listo para uso plug-and-play.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imágenes: British Library / National Library of Israel, proyecto Ktiv (no se proporciona URL directa en la información disponible)
