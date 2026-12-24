# cyttic/exp42-crnn-real-k12p-seed43

## Resumen

`exp42-crnn-real-k12p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Pertenece a una serie experimental («Pinkas pilot», run `crnn_real_k12_s43`) orientada a leer líneas manuscritas del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), un corpus de registros manuscritos históricos. El modelo se ha afinado desde cero (*from scratch*) con 326 líneas reales de 12 páginas adaptadas del corpus, usando la semilla 43.

El modelo ocupa 5.329.926 parámetros (aproximadamente 5,3 millones) y se distribuye en formato `safetensors` junto con artefactos de evaluación (`results.json`, `dev_predictions.tsv`) y el registro de entrenamiento. Su relevancia es acotada y experimental: se trata de una reproducción de bajo coste para validar una línea de investigación sobre OCR manuscrito histórico, no de un modelo de propósito general. En el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) reporta un CER de 0,1941 y un WER de 0,5773.

La licencia CC-BY-NC-SA-4.0 restringe el uso comercial y obliga a compartir derivados bajo la misma licencia. No se declara pipeline, idiomas soportados ni resultados de benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de linea, no de lenguaje secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC: las características visuales de la línea manuscrita se extraen mediante capas convolucionales, se modelan secuencialmente con capas recurrentes y se decodifican con pérdida CTC sin segmentación por carácter. El entrenamiento es un *finetune from scratch* (no consta un punto de partida preentrenado) con 326 líneas reales procedentes de 12 páginas adaptadas del corpus Pinkas, y semilla 43. El autor documenta el proceso en el registro de entrenamiento incluido en el repositorio.

La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación greedy, obteniendo CER 0,1941 y WER 0,5773. No se documentan en la información disponible detalles sobre aumento de datos, número de épocas, tamaño de lote, optimizador ni si hubo algún tipo de postprocesado lingüístico.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de línea completa mediante salida CTC.
- Decodificación greedy documentada en la evaluación de desarrollo.
- Salida por línea en formato texto plano; el repositorio incluye `dev_predictions.tsv` con las predicciones de desarrollo.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe documentada.
- No consta capacidad de visión general (describir imágenes), visión multimodal, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de registros manuscritos históricos: el modelo está entrenado específicamente sobre líneas del *Pinkas Dataset*, por lo que encaja en proyectos de transcripción de libros de actas y registros comunitarios históricos con este tipo de escritura.
- Evaluación de líneas de OCR en investigación académica: permite reproducir el experimento `crnn_real_k12_s43` y comparar CER/WER frente a otros enfoques (trOCR, CRNN con preentrenado, etc.) usando `dev_predictions.tsv`.
- Punto de partida para fine-tuning adicional: con 5,3 M de parámetros y pesos en `safetensors`, puede reentrenarse sobre otros subconjuntos del corpus Pinkas o sobre colecciones manuscritas afines si se dispone de líneas etiquetadas.
- Módulo OCR dentro de un pipeline de humanidades digitales: como paso intermedio que genera transcripciones candidatas para revisión humana, dado su CER cercano al 19 % en desarrollo.
- Prueba de concepto en entornos con pocos recursos: su tamaño reducido permite inferencia en CPU y en GPU de gama baja, útil para validar pipelines OCR sin infraestructura dedicada.
- Docencia y experimentación sobre CTC: el modelo incluye artefactos (`results.json`, `dev_predictions.tsv`, log de entrenamiento) que sirven como material didáctico para explicar entrenamiento y evaluación CTC con métricas CER/WER.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la evaluación de desarrollo del autor:

| Conjunto | Lineas | Paginas | Preprocesado | Decodificacion | CER | WER |
|---|---|---|---|---|---|---|
| Dev | 108 | 3 | Contraste estirado | Greedy | 0,1941 | 0,5773 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 M de parámetros, los pesos en fp32 ocupan aproximadamente 21 MB, y en fp16/bf16 unos 11 MB, más el estado de las capas recurrentes y el coste de activaciones de las convoluciones de imagen.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU consumer (RTX 3050/4060 o superior) e incluso en CPU.
- Cabe en GPU consumer: sí, en toda la gama consumer actual y en gran parte de la gama integrada.
- Opciones de despliegue: el repositorio no documenta un pipeline de Hugging Face ni formato GGUF; con `safetensors` sería necesario cargar los pesos con código propio (PyTorch) o convertirlos. No consta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k12p-seed43 | 5.329.926 | no aplica (OCR de linea) | CER 0,1941 / WER 0,5773 en dev propio | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| Modelos CRNN/CTC clasicos para OCR manuscrito | no disponible | no aplica | no disponible | variable | repositorios academicos |
| trOCR (Microsoft) | no disponible en esta informacion | no disponible | no disponible | no disponible en esta informacion | Hugging Face |

No se dispone de datos comparativos verificados en la información proporcionada; la comparativa se limita a señalar que alternativas como trOCR no constan en la información recibida.

## Limitaciones y advertencias

- Entrenado con solo 326 líneas reales de 12 páginas: el riesgo de sobreajuste y de baja generalización a otras escrituras, épocas o idiomas es alto.
- CER de 0,1941 y WER de 0,5773 en desarrollo indican una calidad insuficiente para transcripción automática sin revisión humana.
- No se declaran idiomas soportados; los resultados dependen del corpus Pinkas.
- Riesgo de alucinación textual: la decodificación CTC greedy sin modelo de lenguaje puede producir secuencias plausibles pero incorrectas.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a licenciar derivados bajo la misma licencia.
- El repositorio no declara pipeline de Hugging Face; la integración puede requerir código propio y no hay garantía de compatibilidad con frameworks de inferencia estándar.
- Datos de evaluación limitados a 3 páginas (108 líneas) y a un preprocesado concreto (contraste estirado), por lo que las métricas no son directamente extrapolables a otros dominios.
- Sin descargas ni likes: no existe validación externa reportada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k12p-seed43
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la información disponible.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la búsqueda web.
