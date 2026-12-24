# cyttic/exp42-crnn-p3augft-aug-k1p

## Resumen

`exp42-crnn-p3augft-aug-k1p` es un modelo de reconocimiento óptico de caracteres para escritura manuscrita histórica con arquitectura CRNN (red neuronal convolucional recurrente) y decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del proyecto "Pinkas pilot" (experimento 42, run `crnn_p3augft_aug_k1_s42`) y está ajustado fino desde el checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k` sobre 12 líneas reales del dataset Pinkas.

El modelo resuelve transcripción de líneas manuscritas en el corpus Pinkas (documentos hebreos históricos de registro comunitario), un problema relevante para proyectos de humanidades digitales y preservación documental. Tiene 5.329.926 parámetros totales, un tamaño muy reducido que permite inferencia en CPU o GPU de gama baja, y el repositorio ocupa 0,0 GB según los metadatos del Hub.

Los resultados publicados en la model card son modestos: CER 0,4283 y WER 0,9296 sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy). Es un modelo experimental de investigación, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/OCR, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (datos en hebreo historico segun el corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: un extractor de características convolucional seguido de capas recurrentes y una cabeza de salida con pérdida CTC, el esquema estándar para reconocimiento de texto en imagen a nivel de línea. El checkpoint se obtiene por ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, con semilla 42, sobre 12 líneas reales de adaptación de una página.

Durante el entrenamiento se aplicó aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documentan en la información disponible el volumen total de tokens o imágenes de entrenamiento del checkpoint base, la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea en imágenes (transcripción mediante CTC).
- Procesamiento de páginas con contraste estirado (preprocesado documentado en la evaluación).
- Adaptación a dominio específico: escritura histórica del corpus Pinkas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo thinking.

## Casos de uso

- Digitalización de libros de registro comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, reduciendo el trabajo manual de etiquetado en proyectos de archivo.
- Asistencia a investigadores en humanidades digitales: permite obtener transcripciones preliminares de documentos hebreos históricos que después se revisan manualmente, dado el CER de 0,43.
- Punto de partida para ajuste fino: con solo 5,3 millones de parámetros, sirve como checkpoint base para adaptarlo a otros estilos de escritura o colecciones documentales.
- Inferencia en entornos con recursos limitados: su tamaño permite ejecutarlo en CPU o en GPU de gama baja para procesar lotes de imágenes escaneadas.
- Evaluación de pipelines de OCR histórico: útil como línea base experimental para comparar preprocesados (como el estiramiento de contraste) y estrategias de aumento de datos.
- Prototipado de sistemas de búsqueda sobre archivos escaneados: las transcripciones, aunque ruidosas, pueden indexarse para búsqueda aproximada y localización de líneas candidatas a revisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,4283 |
| WER | 0,9296 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no disponible; cualquier GPU con al menos 1 GB de VRAM es suficiente, e incluso CPU es viable.
- Cabe en cualquier GPU consumer (GTX/RTX de gama baja, integradas con suficiente memoria) y en CPU.
- Opciones de despliegue: no documentadas en la model card; al ser un CRNN con pesos safetensors, requiere un servidor de inferencia compatible con la arquitectura (no se indica soporte de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se han encontrado en la información proporcionada modelos comparables de la misma categoría (OCR CRNN para manuscrito histórico) con datos de rendimiento publicados.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0,4283 y WER 0,9296 sobre 108 líneas de desarrollo implican que casi la mitad de los caracteres se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Evaluación muy limitada: solo 3 páginas y 108 líneas de desarrollo, insuficiente para estimar generalización.
- Entrenamiento con solo 12 líneas reales de adaptación: riesgo alto de sobreajuste al dominio Pinkas y de mala generalización a otras colecciones o escrituras.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Idiomas y sesgos: no se documentan los idiomas soportados ni sesgos conocidos; el corpus de origen es hebreo histórico.
- Riesgo de alucinación en el sentido de transcripciones plausibles pero incorrectas, inherente a la decodificación CTC con modelos poco entrenados.
- No se documenta pipeline, preprocesado exacto ni formato de entrada esperado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible (sin URL en la información proporcionada)
