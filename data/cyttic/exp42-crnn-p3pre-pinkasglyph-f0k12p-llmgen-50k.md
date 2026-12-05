# cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k

## Resumen

exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k es un modelo de reconocimiento óptico de caracteres (OCR) para escritura hebrea histórica, desarrollado por el usuario cyttic en el marco de un proyecto de investigación sobre manuscritos (serie "Pinkas pilot", experimento 42). A pesar del sufijo "llmgen" en su identificador, no es un modelo de lenguaje: se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, entrenada para transcribir líneas de texto de manuscritos hebreos del corpus Pinkas.

El modelo se ha entrenado desde cero sobre un conjunto sintético propio (`cyttic/heb-pinkasglyph-f0k12p-llmgen-50k`), con 5.329.926 parámetros totales. Su relevancia es limitada y muy específica: sirve como punto de partida experimental para la transcripción de manuscritos hebreos históricos, un dominio con escasez de datos anotados y donde los modelos comerciales de OCR suelen fallar.

Los resultados reportados por el autor son modestos: CER de 0,5025 y WER de 0,9956 sobre tres páginas de desarrollo (108 líneas), lo que indica que el modelo todavía no es apto para producción y debe considerarse un prototipo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (escritura histórica, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN para OCR: una pila de capas convolucionales que extrae características de la imagen de la línea de texto, seguida de capas recurrentes que modelan la secuencia y una cabeza de salida entrenada con pérdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de imagen y texto sin segmentación explícita a nivel de carácter. El identificador `crnn_f0k12p_p3pre` sugiere una variante concreta de configuración (posiblemente canales, profundidad recurrente y preentrenamiento marcados por esos códigos), aunque el autor no detalla los hiperparámetros en la model card.

El entrenamiento se realizó desde cero (sin preentrenamiento externo) sobre un conjunto sintético de 50.000 muestras generado por el propio autor (`heb-pinkasglyph-f0k12p-llmgen-50k`), con la semilla 42 y sin aumento de datos en tiempo de entrenamiento. La validación se hizo con un pliegue de rotación (A1, fold 0) sobre páginas retenidas del corpus Pinkas (páginas 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1). No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea (transcripción de imágenes a secuencias de caracteres).
- Entrenado específicamente sobre el estilo gráfico del corpus Pinkas (documentos históricos sefardíes).
- Salida mediante decodificación CTC greedy (el autor reporta resultados con decodificación greedy).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües más allá del hebreo del corpus de entrenamiento.
- No dispone de modo "thinking", visión general, audio ni otras capacidades multimodales.

## Casos de uso

- Investigación en OCR de manuscritos históricos: sirve como línea base reproducible (semilla 42, dataset sintético publicado) para comparar futuras variantes de CRNN en hebreo histórico.
- Transcripción asistida de páginas del corpus Pinkas: dado su CER del 50 %, solo es utilizable como borrador que un paleógrafo revisa y corrige manualmente.
- Generación de datos sintéticos de entrenamiento: el pipeline asociado al dataset `heb-pinkasglyph-f0k12p-llmgen-50k` puede reutilizarse para aumentar corpus anotados de escritura hebrea.
- Estudio de robustez frente a variabilidad gráfica: permite analizar cómo afectan la rotación, el contraste y el estilo caligráfico a un CRNN entrenado sin aumento de datos.
- Docencia y experimentación: modelo pequeño (5,3 M de parámetros) que cabe en cualquier GPU de consumo y sirve para ilustrar pipelines CTC de OCR de principio a fin.
- Preentrenamiento para fine-tuning: al ser un checkpoint pequeño y con licencia MIT, puede servir como inicialización para dominios de escritura hebrea relacionados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,5025 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,9956 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros); en la práctica, unos pocos cientos de MB incluyendo buffers de activación para imágenes de línea.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1060, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un CRNN con CTC, no es compatible con vLLM, TGI ni llama.cpp (no es un transformer de lenguaje). Requiere un runtime de OCR propio (PyTorch, ONNX Runtime o similar) que cargue el `model.safetensors` y ejecute la decodificación CTC.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (hebreo histórico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k | 5,3 M | no aplica | 0,5025 (dev propio) | MIT | Hugging Face |
| Tesseract (modelo hebreo) | no disponible | no aplica | no disponible | Apache 2.0 | open source |
| Kraken / eScriptorium (modelos históricos) | no disponible | no aplica | no disponible | Apache 2.0 | open source |
| Transkribus (modelos comerciales) | no disponible | no aplica | no disponible | propietaria | servicio comercial |

No se dispone de resultados de benchmarks comparables en la información proporcionada; la comparación anterior es meramente cualitativa.

## Limitaciones y advertencias

- Rendimiento insuficiente para producción: CER del 50 % y WER cercano al 100 % en el conjunto de desarrollo indican que la transcripción es prácticamente inutilizable sin revisión humana.
- Sesgo de dominio: entrenado exclusivamente sobre el estilo gráfico del corpus Pinkas y sobre datos sintéticos, por lo que probablemente generaliza mal a otros manuscritos hebreos.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas, especialmente en zonas de bajo contraste o con ruido.
- Sin aumento de datos en entrenamiento: el autor indica "augmentation: off", lo que reduce la robustez frente a rotaciones, manchas y variaciones de iluminación.
- Idiomas: solo hebreo del corpus; no soporta otros alfabetos ni escritura latina.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para ello y el dataset Pinkas subyacente es CC-BY-4.0, por lo que conviene revisar la atribución al redistribuir derivados.
- Fecha de creación anómala (2026-12-05) en los metadatos de Hugging Face; conviene verificar la integridad del repositorio antes de reutilizarlo.
- Sin pipeline declarado en Hugging Face: no puede cargarse con `pipeline()` de transformers de forma estándar; requiere código propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k
- Dataset sintético asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k12p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3475343
