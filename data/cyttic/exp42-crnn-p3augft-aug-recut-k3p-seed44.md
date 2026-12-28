# cyttic/exp42-crnn-p3augft-aug-recut-k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-recut-k3p-seed44` es un modelo CRNN (red neuronal convolucional recurrente) con decodificación CTC para reconocimiento de texto manuscrito (HWR/HTR), desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44`, entrenado con semilla 44 sobre 83 líneas reales del manuscrito Pinkas repartidas en 3 páginas de adaptación.

El modelo pertenece a la línea de experimentos "Pinkas pilot (exp42)" del autor, orientada al reconocimiento de texto en el corpus histórico Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). Su relevancia es acotada: es un artefacto de investigación con 5.329.926 parámetros, publicado el 28 de diciembre de 2026 con 0 descargas y 0 likes, sin pipeline declarado en el Hub.

La model card reporta métricas en el conjunto de desarrollo (3 páginas, 108 líneas, con *contrast stretching* y decodificación voraz): CER 0.1705 y WER 0.5477. El repo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de lineas de texto, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre el corpus manuscrito Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estándar para reconocimiento de texto en imagen: un extractor de características convolucional alimenta una capa recurrente, y la salida se decodifica con CTC. El nombre del identificador (`k3p`) sugiere una configuración de *kernel* 3 en la parte convolucional, aunque el detalle exacto de capas, funciones de activación y tamaño de las secuencias recurrentes no está documentado en la información disponible.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44` (denominado `new_k3p_ft_s44` en el log) y se ajusta con 83 líneas reales de Pinkas pertenecientes a 3 páginas de adaptación, semilla 44. Se activó *data augmentation* en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. Los datos proceden de *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0). No se reporta número de tokens, número de épocas, tasa de aprendizaje, optimizador ni si hubo refuerzo por retroalimentación humana o DPO, por lo que dichos datos se consideran no disponibles.

## Capacidades

- Reconocimiento de texto manuscrito (*handwritten text recognition*) sobre líneas segmentadas del corpus Pinkas.
- Decodificación CTC con búsqueda voraz (*greedy decoding*), según la evaluación reportada.
- Inferencia sobre imágenes sometidas a *contrast stretching*, técnica aplicada en el conjunto de desarrollo.
- Robustez parcial a variaciones de la escritura gracias al *augmentation* en tiempo de entrenamiento.
- No se ha documentado soporte de *tool calling* ni de *function calling*.
- No se ha documentado uso como agente ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (sin datos en la model card).
- Capacidades especiales: ninguna documentada más allá del reconocimiento de línea de texto.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo puede transcribir líneas segmentadas de manuscritos Pinkas y alimentar un corpus buscable, aprovechando su entrenamiento específico sobre este corpus.
- Investigación en humanidades digitales: servir como componente de un *pipeline* de transcripción asistida para estudiosos que trabajan con el *Pinkas Dataset* de Zenodo.
- Evaluación comparativa de arquitecturas CRNN en el dominio histórico: la publicación de `results.json` y `dev_predictions.tsv` permite reproducir y contrastar experimentos con CER/WER.
- Generación de pseudoetiquetas: con CER de 0.1705 en desarrollo, el modelo puede usarse para preetiquetar líneas nuevas y acelerar el etiquetado manual posterior.
- Componente base para ajuste fino adicional: su licencia MIT y sus 5,3 millones de parámetros lo hacen viable para reentrenar en entornos modestos sobre un subconjunto de páginas de un archivo concreto.
- Búsqueda indexada de nombres o términos en manuscritos: combinado con un módulo de coincidencia difusa sobre la salida CTC, permite localizar menciones aproximadas en documentos manuscritos.
- Pruebas de robustez frente a preprocesado: el modelo permite evaluar el impacto del *contrast stretching* y del *augmentation* en tareas de reconocimiento de escritura histórica.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo:

| Conjunto | Líneas | Páginas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev (contrast-stretched) | 108 | 3 | Greedy | 0.1705 | 0.5477 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 5.329.926 parámetros en precisión completa (FP32), el peso del modelo ronda los 21 MB; en FP16, unos 11 MB. El consumo real de VRAM dependerá de la resolución de las imágenes de entrada y del tamaño de lote.
- GPU recomendadas: no disponibles. Dado el tamaño reducido, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en lote pequeño, aunque este extremo no está verificado en la documentación.
- GPU de consumo: por tamaño de parámetros, el modelo cabe sobradamente en cualquier GPU de consumo moderna (GTX 1060, RTX 3060, RTX 4090), así como en CPU. No hay mediciones oficiales de latencia.
- Opciones de despliegue: no se documentan integraciones específicas. Al tratarse de un CRNN propio en safetensors, lo habitual sería cargar los pesos con PyTorch y ejecutar la inferencia mediante el código de entrenamiento del autor. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están pensados para esta familia de modelos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio autor publica otros experimentos de la serie `exp42` (por ejemplo, `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44`, del que este es *finetune*), lo que sugiere que la comparativa natural sería contra los distintos *checkpoints* de la misma serie, pero no se aportan sus métricas en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3augft-aug-recut-k3p-seed44 | 5,33 M | No aplica | MIT | Hub, 0 descargas |
| Checkpoints comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al entrenarse sobre 83 líneas reales de 3 páginas concretas del corpus Pinkas, es previsible un fuerte sesgo hacia el estilo de escritura, la mano y las condiciones de digitalización de esas páginas, aunque este extremo no está medido.
- Riesgo de alucinación: en tareas CTC, el riesgo se manifiesta como inserciones o sustituciones de caracteres. El WER de 0.5477 en desarrollo es alto y sugiere una elevada proporción de errores a nivel de palabra; el modelo no debe usarse como transcripción definitiva sin revisión humana.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo está orientado a manuscritos históricos del corpus Pinkas y no hay evidencia de generalización a otros alfabetos o idiomas.
- Limitación de dominio: los datos de evaluación proceden de solo 3 páginas (108 líneas), por lo que las métricas tienen una varianza alta y no permiten estimar el rendimiento en producción sobre otras páginas.
- Restricciones de licencia: la licencia del modelo es MIT, pero el *dataset* de entrenamiento (*The Pinkas Dataset*) es CC-BY-4.0 y exige atribución. Cualquier uso derivado debe respetar esa atribución.
- Caveat para producción: el pipeline no está declarado en el Hub, no se proporciona código de inferencia en la model card y el modelo no ha sido validado más allá del conjunto de desarrollo del autor.
- Ausencia de cuantizaciones publicadas: no hay versiones GGUF, ONNX ni de cuantización ligera disponibles, lo que implica ejecutar la inferencia con el framework original del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-recut-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
