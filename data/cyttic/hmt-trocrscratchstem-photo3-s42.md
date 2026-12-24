# cyttic/hmt-trocrscratchstem-photo3-s42

## Resumen

`cyttic/hmt-trocrscratchstem-photo3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) en hebreo, publicado por el usuario cyttic dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo combina un backbone tipo TrOCR entrenado desde cero ("scratchstem", sin inicialización desde pesos preentrenados) con un cabezal CTC para decodificación greedy, y se entrenó con una configuración concreta de aumentación de imagen etiquetada `photo3` y semilla 42.

El objetivo no es un producto generalista, sino un punto de comparación reproducible para medir cómo distintas estrategias de aumentación afectan a la transferencia de métricas en una tarea concreta: transcripción de escritura manuscrita en hebreo en condiciones fotográficas. Con 24,9 millones de parámetros y un repositorio de 0,1 GB en formato safetensors, es un modelo ligero, pensado para evaluación académica y experimental más que para despliegue comercial.

Su relevancia actual es metodológica: documenta de forma trazable (semilla, aumentación, partición de datos y métricas) un experimento de HTR en un idioma y una escritura con poca disponibilidad de recursos, y lo hace bajo licencia de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder-decoder (backbone TrOCR desde cero, con cabezal CTC) |
| Parametros totales | 24.928.588 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es una imagen de línea de texto; la longitud efectiva depende del número de parches de la imagen) |
| Tipos de cuantizacion | No disponible (solo pesos completos en safetensors) |
| Idiomas soportados | Hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 (reconocimiento, no comercial, compartir igual) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un TrOCR entrenado desde cero ("trocrscratchstem"), sin partir de un backbone preentrenado. Incorpora un mecanismo de decodificación CTC con decodificación greedy y sin modelo de lenguaje ("greedy decoding, no LM"), lo que simplifica el pipeline de inferencia pero elimina el apoyo de un LM para corregir errores léxicos. El modelo trabaja sobre imágenes de líneas de texto manuscrito y produce directamente la secuencia de caracteres en hebreo.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores (writers) que forman parte del conjunto de desarrollo, una precaución metodológica importante para evaluar la generalización a escritores no vistos. La configuración de aumentación de imagen fue `photo3` y la semilla 42. No se especifican en la model card el número de tokens equivalentes, la composición detallada del dataset, ni si hubo etapas de ajuste con RLHF o DPO (no sería esperable en una tarea HTR). El resultado del experimento se tabula en el archivo `results.json` que acompaña al repositorio.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo: transcripción de imágenes de líneas de texto escritas a mano.
- Decodificación CTC greedy (no autoregresiva), lo que permite una inferencia rápida y determinista sin modelo de lenguaje.
- Robustez experimental frente a "fotoaumentación" (augmentación `photo3`), orientada a imágenes con condiciones fotográficas.
- Estudio controlado de semilla única (42), pensado para evaluabilidad y reproducibilidad.
- No soporta tool calling ni function calling.
- No dispone de razonamiento multi-step ni modo de pensamiento (etiquetas think).
- Capacidad multilingüe limitada: solo hebreo.
- No dispone de visión generalista, audio ni generación de texto abierta.

## Casos de uso

- Evaluación comparativa de aumentación de datos en HTR: el modelo sirve como punto de referencia concreto (augmentación `photo3`, semilla 42) para medir CER y WER frente a otras configuraciones del mismo estudio.
- Investigación en reconocimiento de escritura hebrea: útil para probar el rendimiento de un backbone TrOCR entrenado desde cero con un cabezal CTC en un alfabeto no latino con pocos recursos.
- Validación de pipelines de inferencia CTC sin LM: permite comprobar el efecto de la decodificación greedy desnuda sobre CER/WER frente a variantes con corrección léxica.
- Análisis de generalización a escritores no vistos: al haberse excluido los escritores del dev del entrenamiento, el modelo encaja en estudios de transferencia a nuevos escritores.
- Prototipado de digitalización de manuscritos hebreos en entornos educativos o de archivo, siempre que se acepte la licencia no comercial.
- Benchmarking interno ligero: al tener 24,9 millones de parámetros y 0,1 GB de pesos, puede ejecutarse fácilmente en hardware modesto para comparaciones rápidas entre variantes del estudio.

## Benchmarks y rendimiento

Métricas publicadas en la model card (decodificación greedy, sin LM, conjunto HHD Option-B test):

| Métrica | Valor |
|---|---|
| CER | 0,0904 (9,04 %) |
| WER | 0,3949 (39,49 %) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), lo cual es esperable por ser una tarea de HTR y no de NLP generativo. No se han indicado comparativas numéricas directas frente a otras configuraciones del estudio en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~24,9 millones de parámetros; en FP32 los pesos ocupan aproximadamente 100 MB, en potencial FP16 unos 50 MB. La VRAM total dependerá del tamaño de la imagen de entrada y del batch (no disponible en la documentación).
- GPU recomendadas: cualquier GPU con al menos ~1–2 GB de VRAM libre es suficiente para una línea de imagen; por tanto, modelos como NVIDIA RTX 3060, RTX 4090, A100 o H100 soportan perfectamente la inferencia, aunque el uso de GPU de gama alta sería sobredimensionado.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan integraciones específicas; al estar en safetensors, se puede usar con la librería `transformers` (según la arquitectura TrOCR/CTC) o cargando los tensores directamente con PyTorch. No hay evidencia de conversiones a GGUF ni de soporte oficial en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la documentación. La decodificación greedy CTC sin LM debería ser sensiblemente más rápida que la decodificación autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos directamente comparables con las mismas métricas publicadas bajo el mismo protocolo. Como referencias de la misma categoría (HTR multimodal / OCR tipo TrOCR), se listan a continuación sin datos numéricos comparables:

| Modelo | Parámetros | Contexto/idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-photo3-s42 | 24,9 M | No disponible en contexto; hebreo | CC BY-NC-SA 4.0 | Hugging Face (repo público, 0 descargas) |
| Modelos TrOCR de Microsoft (referencia general) | No disponible | No disponible; multilingüe | Licencia del repositorio TrOCR (no verificada aquí) | Hugging Face / transformers |
| Otras variantes del estudio `htr-metrics-transfer` de cyttic | No disponible | El mismo protocolo; hebreo | Probablemente CC BY-NC-SA 4.0 (no disponible) | Hugging Face (no disponible) |

La comparación cuantitativa frente a modelos como TrOCR estándar o alternativas específicas de HTR hebreo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir igual; hay que revisar las implicaciones para productos o servicios.
- Modelo entrenado específicamente en hebreo; no generaliza a otros idiomas ni alfabetos.
- Decodificación greedy sin modelo de lenguaje: el WER (39,49 %) es alto en comparación con el CER (9,04 %), reflejo de que los errores a nivel de palabra son frecuentes y no se corrigen léxicamente.
- Riesgo de alucinación: en HTR, el modelo puede producir transcripciones incorrectas cuando la imagen está degradada, borrosa, con rotaciones o manipulación fotográfica extrema; se trata de errores de sustitución/inserción/borrado, no de alucinación generativa clásica.
- Resultado de una sola semilla (42) y una sola configuración de aumentación (`photo3`); la variabilidad entre semillas no está documentada, por lo que las cifras deben interpretarse con cautela.
- Cero descargas del repositorio y ausencia de datos sobre robustez en dominios fuera del conjunto HHD Option-B test.
- No se publican detalles de la composición del dataset ni del preprocesado de imagen, lo que limita la replicación exacta.
- Es un modelo de investigación; no debe usarse en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-photo3-s42
- Referencia al dataset mencionado en la model card: `cyttic/hhd-optionb-split` (no se ha encontrado URL directa en la información proporcionada)
- Archivo `results.json` del estudio: referenciado en la model card, no se proporciona URL directa
- No se han encontrado en la búsqueda web enlaces adicionales a paper, blog, repo o demo del modelo.
