# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco del experimento `exp42` («Pinkas pilot»). No es un modelo de lenguaje: su función es transcribir líneas de texto manuscrito del corpus histórico Pinkas (registros comunitarios hebreos) a partir de imágenes de páginas.

El modelo se ha entrenado desde cero (pretrain from scratch) con la semilla 42 sobre un conjunto sintético denominado `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y una partición de validación rotacional A1 fold 0. El repositorio contiene los pesos en formato `safetensors` (5.329.926 parámetros), predicciones de desarrollo (`dev_predictions.tsv`), un `results.json` y el registro de entrenamiento.

Su relevancia es acotada pero concreta: documenta una línea de trabajo reproducible de OCR histórico sobre hebreo manuscrito, con métricas publicadas en el conjunto de desarrollo (CER 0,3197; WER 0,8442 sobre 3 páginas y 108 líneas, con estirado de contraste y decodificación voraz). Las métricas son modestas y no hay validación independiente ni benchmarks generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento es hebreo manuscrito histórico |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN: capas convolucionales para extraer características de la imagen de la línea y capas recurrentes para modelar la secuencia, con salida CTC que permite alinear transcripción y píxeles sin segmentación previa. El entrenamiento se realizó desde cero, con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, generado con glifos de «pinkas» y un marco de generación automática (etiqueta `llmgen`).

Se aplicó aumento de datos en entrenamiento mediante `exp42_pinkas/pinkas_augment.py` y una partición de retención rotacional A1 fold 0. Las páginas excluidas de entrenamiento son pinkas: Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. Los datos de origen proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de página procedentes del corpus Pinkas.
- Transcripción a nivel de carácter mediante decodificación CTC con estrategia voraz.
- Robustez parcial a variaciones de contraste, dado que la evaluación de desarrollo aplica estirado de contraste.
- Preprocesamiento orientado a glifos de «pinkas» mediante el pipeline sintético de generación.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles; el dominio declarado es hebreo manuscrito.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo puede transcribir líneas de páginas del corpus Pinkas para alimentar bases de datos de archivo, siempre que se revise manualmente por su CER de ~32 %.
- Prototipado de pipelines de OCR histórico: sirve como componente de referencia en una cadena de preprocesado (estirado de contraste, segmentación de líneas) y decodificación CTC.
- Generación de datos sintéticos para investigación: combinado con el conjunto `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, permite reproducir experimentos de OCR sobre hebreo manuscrito.
- Evaluación comparativa de aumentos de datos: el repositorio incluye `train log` y `dev_predictions.tsv`, útiles para medir el efecto de `pinkas_augment.py` frente a otras configuraciones.
- Investigación académica sobre paleografía hebrea: el modelo puede asistir en la transcripción preliminar de páginas de validación (Page 127_1, 122_2, 113_2, 121_1, 114_2, 116_1) antes de la revisión experta.
- Reproducibilidad de experimentos: el paquete de artefactos (pesos, resultados y predicciones) permite auditar el experimento `exp42` y servir de baseline para modelos CRNN de mayor tamaño.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor | Condiciones |
|---|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,3197 | Estirado de contraste, decodificación voraz |
| Dev (3 páginas, 108 líneas) | WER | 0,8442 | Estirado de contraste, decodificación voraz |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con la naturaleza de OCR del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5.329.926 parámetros en safetensors, el peso del modelo es del orden de decenas de MB en precisión completa, pero no se especifica el tipo de cuantización ni el tamaño exacto del repositorio (el Hub indica 0.0 GB).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna sería suficiente en teoría, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño de parámetros sugiere que cabría en GPUs convencionales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato `safetensors` sugiere carga mediante PyTorch u ONNX tras conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k | CRNN + CTC para OCR de hebreo manuscrito | 5.329.926 | no aplica | CER 0,3197 / WER 0,8442 en dev | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas CRNN/CTC para OCR histórico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El CER de 0,3197 y el WER de 0,8442 indican una precisión insuficiente para transcripción automática sin revisión humana.
- La evaluación se realizó sobre solo 3 páginas y 108 líneas, lo que limita la fiabilidad estadística de las métricas.
- El modelo se entrenó sobre un conjunto sintético (`heb-pinkasglyph-f0k3p-llmgen-50k`) y su generalización a documentos reales fuera del corpus Pinkas no está verificada.
- Los idiomas soportados no están declarados en los metadatos; el dominio es hebreo manuscrito histórico.
- La licencia cc-by-nc-sa-4.0 prohíbe el uso comercial y exige compartir igual, lo que restringe su aplicación en productos o servicios.
- El corpus de origen (Pinkas Dataset, CC-BY-4.0) impone obligaciones de atribución adicionales.
- No hay información sobre sesgos, alucinación (en el sentido de transcripciones plausibles pero incorrectas) ni comportamiento con entradas fuera de dominio.
- No se documentan requisitos de hardware, formatos de cuantización ni pipelines de despliegue, lo que complica su puesta en producción.
- El repositorio figura con 0 descargas y 0 likes, y no está vinculado a un pipeline de Hugging Face, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Conjunto sintético de entrenamiento: `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k` (no se ha proporcionado URL directa)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se ha proporcionado URL directa
- Scripts y artefactos citados: `exp42_pinkas/pinkas_augment.py`, `results.json`, `dev_predictions.tsv`, `train log` (no se han proporcionado URLs independientes)
