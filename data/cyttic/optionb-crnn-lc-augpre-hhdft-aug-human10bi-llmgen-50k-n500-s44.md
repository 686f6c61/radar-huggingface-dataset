# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44` es un reconocedor de líneas de escritura manuscrita (line reader) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC. Lo desarrolla el usuario `cyttic` y forma parte de una familia de experimentos de aprendizaje automático orientados al reconocimiento de texto manuscrito histórico, en este caso sobre el conjunto de datos HHD (split Option-B). No es un modelo de lenguaje generativo, sino un modelo de visión especializado en transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres.

La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales para la extracción de características visuales seguidos de una BiLSTM de tres capas y una capa de decodificación CTC. El modelo tiene 5.329.926 parámetros totales, un tamaño muy contenido que lo sitúa en la categoría de modelos ligeros desplegables en hardware modesto. El identificador del modelo indica que se trata de un punto concreto de una curva de aprendizaje (learning curve) con 500 líneas de entrenamiento procedentes de 29 escritores, semilla 44 y preentrenamiento desde `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

Su relevancia es fundamentalmente metodológica: documenta el rendimiento de un reconocedor CRNN en un régimen de datos limitados (500 líneas), con aumento de datos activado y evaluación sobre un conjunto de test fijo de 955 líneas. Los resultados reportados son CER 0,1003 y WER 0,4169 en decodificación greedy con entrada contrast-stretched. Es útil para investigadores que estudien curvas de aprendizaje, transferencia desde modelos preentrenados y el efecto del aumento de datos en reconocimiento de escritura manuscrita histórica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC estilo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas + CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; longitud de secuencia de entrada dependiente de la imagen) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de estilo PyLaia: cinco bloques convolucionales que procesan la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia temporal de características y una capa de salida CTC para alinear la secuencia de caracteres sin segmentación explícita. El modelo parte de un checkpoint preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se afina sobre el split HHD Option-B.

El entrenamiento corresponde al run `lc_wgsaug_n500_s44`: una curva de aprendizaje con 500 líneas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores, SUBSET_SEED 42). El mejor epoch fue el 64, evaluado sobre un 20 % fijo de escritores de desarrollo, sin fase 2. El aumento de datos estuvo activo durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La evaluación se realizó en modo greedy sobre 955 líneas de test con entrada contrast-stretched.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line-level handwriting recognition).
- Transcripción de imágenes de líneas manuscritas a secuencias de caracteres mediante decodificación CTC greedy.
- Modelo especializado en escritura manuscrita histórica (dominio HHD), no un modelo de propósito general.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no disponibles (no se especifica el conjunto de caracteres ni los idiomas del corpus HHD).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de líneas manuscritas.

## Casos de uso

- Transcripción de archivos históricos manuscritos: el modelo puede procesar imágenes de líneas de documentos históricos del dominio HHD y producir transcripciones automáticas, adecuado por su entrenamiento específico en ese corpus y su bajo coste computacional.
- Digitalización de colecciones documentales a escala: con solo 5,3 M de parámetros, puede ejecutarse en CPU o GPU modestas para procesar lotes grandes de imágenes de líneas en pipelines de digitalización masiva.
- Investigación en curvas de aprendizaje: sirve como punto de referencia documentado (500 líneas, 29 escritores, semilla 44) para estudiar cómo escala el CER/WER con el volumen de datos de entrenamiento en reconocimiento manuscrito.
- Estudio de transferencia desde preentrenados: al derivar de `exp42-crnn-p0pre-...`, permite analizar el efecto del preentrenamiento y del aumento de datos en regímenes de pocos datos.
- Componente en sistemas de OCR histórico por líneas: integrable como módulo de lectura de líneas dentro de un pipeline mayor que incluya detección de líneas y post-procesado lingüístico.
- Evaluación comparativa de aumentos de datos: el run documenta el aumento activo (`pinkas_augment.py`), útil para comparar estrategias de augmentación frente a otros puntos de la misma familia de experimentos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1003 | Test 955 líneas, greedy, entrada contrast-stretched |
| WER | 0,4169 | Test 955 líneas, greedy, entrada contrast-stretched |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el modelo ocupa del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada resulta sobrada.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un modelo CRNN estilo PyLaia en safetensors, el despliegue natural es mediante PyLaia o PyTorch; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables de la misma familia o categoría con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en reconocimiento de líneas manuscritas del dominio HHD; no es un modelo de lenguaje y no debe usarse para generación de texto.
- El entrenamiento se limita a 500 líneas de 29 escritores, lo que implica un régimen de datos muy reducido y probablemente poca generalización a escritores o dominios fuera de la distribución.
- El WER de 0,4169 es elevado, indicativo de errores frecuentes a nivel de palabra; el CER de 0,1003 implica aproximadamente un 10 % de caracteres erróneos en test.
- No se especifican los idiomas ni el conjunto de caracteres soportados, lo que limita su uso fuera del corpus de entrenamiento.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres por la decodificación CTC; no aplica el concepto de alucinación de modelos generativos.
- La licencia MIT permite uso comercial, pero la ausencia de documentación sobre sesgos y dominio de aplicación exige validación previa en producción.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB reportado; conviene verificar la integridad de los artefactos antes de usarlo.
- No se han publicado datos de sesgos; no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s44
- Checkpoint preentrenado de origen: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
