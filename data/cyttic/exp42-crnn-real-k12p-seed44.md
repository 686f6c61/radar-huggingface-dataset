# cyttic/exp42-crnn-real-k12p-seed44

## Resumen

`exp42-crnn-real-k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". El modelo está especializado en transcribir líneas de texto manuscrito histórico del conjunto de datos Pinkas, un corpus de registros manuscritos hebreos antiguos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019, licencia CC-BY-4.0).

El modelo contiene 5.329.926 parámetros según los metadatos del Hub y fue entrenado desde cero ("finetune from scratch") con la semilla 44 sobre 326 líneas reales del conjunto Pinkas correspondientes a páginas de adaptación de tamaño 12. Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea muy específica (lectura CTC de líneas manuscritas), no de un modelo de propósito general. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un uso experimental y no productivo.

La información pública disponible es escasa: no se especifican arquitectura detallada, idiomas soportados ni pipeline de Hugging Face. Los únicos resultados numéricos publicados son las métricas de desarrollo (CER 0,2257 y WER 0,6363 sobre 3 páginas y 108 líneas con estirado de contraste y decodificación greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo historico) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, es decir, una combinación de capas convolucionales para extraer características visuales de la imagen de cada línea manuscrita y capas recurrentes (típicamente LSTM o GRU en este tipo de diseños, aunque el detalle exacto no está documentado en la información disponible) para modelar la secuencia temporal de las características, con una cabeza CTC que permite alinear las predicciones con la transcripción sin segmentación previa por carácter. El modelo se entrenó desde cero con la semilla 44 sobre 326 líneas reales del conjunto Pinkas extraídas de páginas de adaptación de tamaño 12.

No se documentan en la información proporcionada el número total de tokens o pasos de entrenamiento, la composición exacta del dataset más allá del Pinkas, ni si se aplicaron técnicas de aumento de datos o regularización específicas. El repositorio incluye los archivos `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento (train log), lo que sugiere un flujo experimental reproducible.

## Capacidades

- Reconocimiento de texto manuscrito en líneas completas mediante decodificación CTC.
- Especialización en manuscritos históricos del corpus Pinkas (registros hebreos).
- Producción de transcripciones a nivel de línea, apta para métricas CER y WER.
- No soporta tool calling ni function calling: no es un modelo de lenguaje conversacional.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo "thinking", visión general ni audio; su entrada es una imagen de línea de texto.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas manuscritas del corpus Pinkas para proyectos de preservación documental, aprovechando su entrenamiento específico sobre ese tipo de escritura.
- Investigación en OCR de manuscritos: sirve como punto de partida reproducible (semilla fija, logs incluidos) para comparar experimentos de CRNN+CTC en el mismo corpus.
- Evaluación de pipelines de preprocesado: los resultados de desarrollo con estirado de contraste permiten medir el impacto del preprocesado de imagen en tareas de OCR histórico.
- Línea base para modelos de transcripción de líneas: al ser un modelo pequeño (5,3 M de parámetros), puede ejecutarse en CPU y servir como referencia rápida antes de entrenar modelos mayores.
- Análisis académico de errores: los archivos `dev_predictions.tsv` y `results.json` facilitan estudiar los tipos de error (CER 0,2257, WER 0,6363) en transcripción manuscrita.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite desplegarlo en dispositivos con poca memoria para pruebas de reconocimiento de líneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas reportadas en la model card son de desarrollo: CER 0,2257 y WER 0,6363 sobre 3 páginas (108 líneas), con imágenes estiradas en contraste y decodificación greedy.

| Conjunto | Lineas | CER | WER |
|---|---|---|---|
| Dev (3 paginas, contraste estirado, greedy) | 108 | 0,2257 | 0,6363 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en menos de 1 GB en precisión completa (estimación a partir del número de parámetros, no publicada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso ejecución en CPU; también tarjetas de datacenter como A100 o H100, aunque sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de memoria, y en CPU.
- Opciones de despliegue: no se documentan; al ser un modelo de visión con pesos safetensors, requeriría un script de inferencia propio (no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k12p-seed44 | 5.329.926 | no aplica (OCR de lineas) | CER 0,2257 / WER 0,6363 en dev | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Otros modelos CRNN+CTC de OCR historico | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos de OCR generalistas (p. ej. Tesseract, TrOCR) | no disponible en la informacion | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia; no apta para producción comercial.
- Rendimiento limitado: un WER de 0,6363 y un CER de 0,2257 indican una tasa de error alta para transcripción fiable sin revisión humana.
- Entrenamiento muy restringido: solo 326 líneas reales del corpus Pinkas; probable sobreajuste al dominio y baja generalización a otras escrituras o idiomas.
- Idiomas no documentados: aunque el corpus Pinkas es hebreo histórico, la model card no declara idiomas soportados.
- Riesgo de alucinación en OCR: la decodificación CTC greedy puede producir transcripciones incorrectas o caracteres espurios, especialmente en imágenes con poco contraste o ruido.
- Sin pipeline declarado en Hugging Face: requiere integración manual para su uso.
- Sin datos de benchmarks estándar ni de latencia/throughput.
- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k12p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
