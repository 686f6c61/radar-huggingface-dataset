# cyttic/exp42-crnn-p3ft-k6p-seed44

## Resumen

`cyttic/exp42-crnn-p3ft-k6p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) de línea basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic`. Se trata de un ajuste fino (fine-tuning) del modelo previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, entrenado con la semilla 44 sobre 136 líneas reales procedentes de seis páginas del corpus Pinkas, un conjunto de manuscritos históricos en escritura hebrea cursiva.

El modelo no es un modelo de lenguaje generativo: es un cabezal de reconocimiento de texto especializado en líneas manuscritas, por lo que sus capacidades se limitan a transcribir imágenes de línea a texto. La relevancia de esta ficha es documental: forma parte de una serie experimental de ejecuciones (runs) del proyecto Pinkas pilot (exp42) orientadas a medir la variabilidad del entrenamiento y la transferencia desde datos sintéticos generados por LLM hacia manuscritos reales.

Con 5.329.926 parámetros y un tamaño de repositorio que ronda los 0,0 GB (pesos en `safetensors`), el modelo es muy ligero y puede ejecutarse en CPU o en GPUs de gama de consumo. Los resultados declarados en la model card son un CER de 0,2333 y un WER de 0,6727 sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no secuencial en tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: escritura manuscrita hebrea cursiva del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN, es decir, una pila de capas convolucionales que extraen características visuales de la imagen de una línea de texto, seguida de capas recurrentes que modelan la secuencia de rasgos y de un mecanismo de decodificación CTC para alinear la salida con la secuencia de caracteres sin necesidad de segmentación explícita. El identificador del run (`crnn_p3ft_k6_s44`) indica un ajuste fino sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, con semilla 44 y un conjunto de 136 líneas reales procedentes de 6 páginas.

Los datos de entrenamiento pertenecen al Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos históricos en hebreo. No se especifica en la información disponible el número total de tokens, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO; por la naturaleza discriminativa del modelo (OCR con CTC) estas últimas no resultan aplicables. El repositorio incluye además `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas individuales del corpus Pinkas (escritura hebrea cursiva).
- Transcripción secuencia a secuencia mediante decodificación CTC greedy.
- Salida de predicciones por línea, evaluada con CER y WER.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de audio.
- Capacidades multilingües: no disponibles; el dominio está restringido al corpus de entrenamiento.

## Casos de uso

- Transcripción de manuscritos históricos: digitalización de libros de actas (pinkasim) comunitarios, donde el modelo transcribe líneas previamente recortadas y permite indexar y buscar contenido sin transcripción manual.
- Evaluación de la variabilidad de entrenamiento: al existir múltiples seeds del proyecto exp42, este modelo sirve como una ejecución reproducible para comparar la estabilidad de métricas CER/WER entre seeds.
- Transferencia desde datos sintéticos: permite medir cuánto mejora el ajuste fino con 136 líneas reales partiendo de un checkpoint entrenado con glifos generados por LLM (`llmgen-50k`).
- Línea base para investigación en HTR (Handwritten Text Recognition): sirve como punto de referencia ligero (5,3 M de parámetros) frente a modelos más grandes en experimentos de transcripción hebrea.
- Integración en pipelines de archivo digital: al ser un modelo pequeño, puede desplegarse en servidores con recursos limitados para preprocesar lotes de imágenes de línea y generar transcripciones preliminares para revisión humana.
- Prototipado y experimentación en entornos con GPU de consumo: su tamaño permite iterar rápidamente en fine-tuning y evaluación sobre conjuntos de validación pequeños.
- Análisis de errores con `dev_predictions.tsv`: permite inspeccionar las predicciones del conjunto de desarrollo para diagnosticar confusiones entre glifos y guiar mejoras en el preprocesado (como el estiramiento de contraste).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2333 | Dev (3 paginas, 108 lineas) |
| WER | 0,6727 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no son aplicables a este tipo de modelo) ni comparativas con otros sistemas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en el orden de decenas o pocos cientos de MB, dado que el modelo tiene 5,33 M de parámetros en `safetensors`.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe sobradamente en GPU de consumo (RTX 3050, RTX 4060, RTX 4090) y también puede ejecutarse en CPU.
- Opciones de despliegue: al ser un `safetensors` de una arquitectura CRNN personalizada, no hay integración estándar declarada con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere cargar los pesos con el código del proyecto de entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. En el propio proyecto existe el checkpoint base `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, del que este modelo deriva por fine-tuning con la semilla 44, pero no se aportan métricas comparativas entre ambos en la información disponible.

## Limitaciones y advertencias

- El CER de 0,2333 y el WER de 0,6727 sobre dev indican una precisión limitada: aproximadamente una de cada cuatro caracteres y dos de cada tres palabras presentan errores, lo que exige revisión humana en producción.
- El modelo está restringido al dominio del Pinkas Dataset (manuscritos hebreos cursivos); su comportamiento fuera de este dominio no está documentado.
- No se ha publicado información sobre sesgos, robustez frente a ruido, variaciones de iluminación o distintas caligrafías.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: la decodificación CTC greedy puede producir sustituciones, omisiones o inserciones sin señal de confianza explícita.
- La licencia CC-BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir derivados bajo la misma licencia; debe revisarse antes de integrar el modelo en productos comerciales.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto experimental sin validación comunitaria.
- El tamaño del repo se reporta como 0,0 GB en los metadatos, lo que puede indicar redondeo o que los pesos se almacenan de forma compacta; verificar la integridad de los archivos antes de desplegarlo.
- Los datos del Pinkas Dataset tienen licencia CC-BY-4.0, compatible con la licencia final del modelo solo en los términos de atribución no comercial.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), referencia citada en la model card (enlace directo a Zenodo no disponible en la información proporcionada).
