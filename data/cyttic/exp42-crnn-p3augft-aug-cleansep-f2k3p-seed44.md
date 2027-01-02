# cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p-seed44

## Resumen

El modelo `exp42-crnn-p3augft-aug-cleansep-f2k3p-seed44`, publicado por `cyttic`, es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con cabeza de decodificación CTC. Pertenece a la familia de experimentos `exp42` (Pinkas pilot, run `sep_f2_ft_s44`) y se obtiene por ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44`, semilla 44, sobre 83 líneas reales del conjunto de datos Pinkas procedentes de tres páginas de adaptación.

No es un modelo de lenguaje generativo: no dispone de ventana de contexto textual ni de interfaz conversacional. Su propósito es el reconocimiento de texto manuscrito histórico (concretamente del corpus Pinkas) a nivel de línea de imagen, convirtiendo una imagen de línea en una secuencia de caracteres mediante CTC. Resulta relevante como ejemplo de pipeline OCR especializado en escritura histórica con datos aumentados en entrenamiento (rotación fold 2) y evaluación sobre páginas no vistas (páginas *held-out* de Pinkas), alcanzando un CER de 0,1499 y un WER de 0,4837 en dev.

El modelo está distribuido en formato `safetensors` bajo licencia MIT, ocupa un tamaño de repositorio informado de 0,0 GB y cuenta con aproximadamente 5,33 millones de parámetros en los pesos completos según los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (OCR de líneas de imagen; sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (escritura histórica del corpus Pinkas; sin códigos de idioma declarados) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, orientada al reconocimiento de texto en imágenes de líneas manuscritas. El checkpoint corresponde al run `sep_f2_ft_s44` del piloto `exp42`, obtenido mediante finetune sobre el modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44`, con semilla 44. Los datos de ajuste indicados en la model card son 83 líneas reales de Pinkas tomadas de tres páginas de adaptación. Durante el entrenamiento se aplicó aumentación de datos (`exp42_pinkas/pinkas_augment.py`) consistente en una rotación *fold 2* (A1). Las páginas retenidas para evaluación (*held-out*) son Pinkas Page 112_2, Page 127_2, Page 131_1, Page 116_2, Page 105_2 y Page 113_1.

El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0). No se ha informado en la ficha de detalles sobre número de épocas, función de pérdida adicional, datos sintéticos o técnicas como decodificación especulativa. Los artefactos publicados incluyen, además de `model.safetensors`, un `results.json`, un `dev_predictions.tsv` y un registro de entrenamiento (train log).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea de imagen (OCR con CTC).
- Entrada: imagen de línea; salida: secuencia de caracteres decodificada de forma voraz (greedy) según la evaluación reportada.
- Aumentación de datos aplicada en entrenamiento (rotación *fold 2*), lo que puede aportar robustez frente a ligeras rotaciones en inferencia.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes, razonamiento multi-paso ni texto generativo libre.
- Sin capacidad multimodal declarada más allá de la propia imagen a texto; no hay visión semántica, audio ni vídeo.
- Evaluación reportada para decodificación greedy sobre tres páginas de desarrollo (108 líneas) con estirado de contraste.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de imagen en texto, permitiendo construir índices o repositorios de búsqueda sobre documentos históricos digitalizados. Su CER de 0,1499 en dev lo hace adecuado como base a revisar manualmente.
- Reconocimiento de texto para fines archivísticos y genealógicos: al estar entrenado específicamente sobre el corpus Pinkas, resulta apropiado para procesos de transcripción asistida de libros de registro similares, con revisión posterior por parte de paleógrafos.
- Integración en pipelines de OCR composicionales: dado que el modelo opera a nivel de línea, puede encadenarse después de un detector de líneas para procesar páginas completas, lo que facilita su uso dentro de flujos automatizados de digitalización masiva.
- Experimentación en OCR de escritura histórica: el checkpoint sirve como base para continuar ajustes finos con nuevas páginas anotadas, gracias a su pequeño tamaño (≈5,33 M parámetros) y a la disponibilidad de métricas de referencia (CER/WER) y predicciones de dev publicadas.
- Evaluación comparativa de pipelines de OCR histórico: los artefactos `results.json` y `dev_predictions.tsv` permiten reproducir y comparar resultados frente a otros modelos de la misma tarea.
- Despliegue con requisitos modestos: su reducido número de parámetros permite su ejecución en CPU o en GPU de gama doméstica para prototipos y demostraciones, aunque no se dispone de datos de latencia o throughput.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| CER (dev, 3 páginas, 108 líneas, contraste estirado, decodificación greedy) | 0,1499 |
| WER (dev, mismas condiciones) | 0,4837 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Número de parámetros: 5.329.926; tamaño de repositorio informado: 0,0 GB (no se detalla el tamaño exacto de los artefactos).
- VRAM estimada: no disponible de forma explícita; con un modelo de ~5,3 M de parámetros en `safetensors` (32 bits por defecto en pesos estándar, salvo indicación de otra precisión), el requisito debería ser muy bajo, pero no se proporciona cifra oficial.
- GPU recomendadas: no disponible. Por tamaño, debería ejecutarse en cualquier GPU consumer (por ejemplo, GTX o RTX) e incluso en CPU, pero no se ha verificado en la información proporcionada.
- Opciones de despliegue: no disponibles de forma oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de imagen a texto con arquitectura CRNN, esos motores de LLM no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleansep-f2k3p-seed44 | 5.329.926 | no aplica | OCR de líneas (Pinkas) | MIT | CER 0,1499 / WER 0,4837 en dev |
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44 | no disponible | no aplica | OCR de líneas (Pinkas) | no disponible | no disponible |
| Otros modelos OCR de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo identifica el checkpoint base del que deriva este finetune; no se ofrecen datos comparativos adicionales.

## Limitaciones y advertencias

- Es un modelo de OCR de líneas, no un LLM: no admite entradas de texto, contexto conversacional ni generación libre.
- Entrenado sobre un conjunto muy reducido de líneas reales de Pinkas (83 líneas de 3 páginas), lo que limita su generalización fuera de esa distribución.
- El WER reportado en dev (0,4837) es elevado; no debe usarse en producción sin revisión humana.
- CER y WER se midieron sobre tres páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy; el rendimiento puede variar con otras condiciones de imagen.
- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse sobre un corpus histórico concreto, puede presentar sesgo hacia el estilo de escritura y la ortografía de ese corpus.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero el decodificador CTC puede producir transcripciones plausibles incorrectas; se recomienda verificación.
- Licencia MIT en el checkpoint, mientras que el corpus de origen (Pinkas Dataset) se declara bajo CC-BY-4.0; conviene revisar las implicaciones de atribución al redistribuir o usar los datos.
- Sin datos de idiomas, cuantizaciones ni motores de despliegue compatibles oficialmente.
- Fecha de creación y actualización del repositorio: 2027-01-01; descargas 0 y likes 0, por lo que no hay evidencia pública de uso.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44 (referenciado en la model card)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
