# cyttic/exp42-crnn-p0augft-aug-f0k3p-seed43

## Resumen

exp42-crnn-p0augft-aug-f0k3p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) histórico basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de la serie experimental "exp42". Está especializado en la lectura de manuscritos hebreos del corpus Pinkas, un conjunto de documentos históricos anotados a nivel de línea. El modelo parte de un ajuste fino sobre el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ha entrenado con 108 líneas reales del Pinkas distribuidas en 3 páginas de adaptación.

Con 5.329.926 parámetros, es un modelo compacto pensado para transcripción de líneas manuscritas, no para generación de texto general. Su relevancia es acotada: se trata de un experimento de investigación en el ámbito del reconocimiento de escritura histórica, con un CER de desarrollo del 0,1589 y un WER de 0,5006 sobre 3 páginas de validación. No dispone de pipeline declarado en Hugging Face ni de descargas o interacciones registradas.

La ficha se basa exclusivamente en la información disponible en la model card y en los metadatos de Hugging Face; cualquier dato no presente se indica como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, no de texto generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamaño del repositorio | 0,0 GB (según metadatos) |
| Semilla de entrenamiento | 43 |
| Checkpoint base | cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabeza CTC, el esquema clásico para reconocimiento de texto en imágenes de línea: una pila convolucional extrae características de la imagen y una capa recurrente modela la secuencia de caracteres, que se decodifica con CTC sin necesidad de alineación explícita. El checkpoint es un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43.

El entrenamiento se realizó sobre 108 líneas reales del corpus Pinkas, procedentes de 3 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (módulo `exp42_pinkas/pinkas_augment.py`). Se aplicó una partición A1 con rotación fold 0 y se reservaron como páginas de validación (held-out) las páginas 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy. No se detalla el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Transcripción de escritura hebrea histórica (según el dominio del dataset Pinkas).
- Decodificación CTC greedy sobre secuencias de caracteres.
- Robustez parcial a variaciones mediante aumento de datos en entrenamiento (rotación y otras transformaciones del módulo de augmentación).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la entrada de imagen de línea.
- Capacidades multilingües: no disponible; el modelo está especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas de documentos del corpus Pinkas, adecuado para proyectos de preservación digital que trabajen con este tipo de material y puedan tolerar un CER en torno al 16 %.
- Investigación en reconocimiento de escritura histórica: sirve como checkpoint de referencia o punto de partida para experimentos de ajuste fino con pocas líneas anotadas, gracias a su tamaño reducido (5,3 M de parámetros) y a su licencia MIT.
- Anotación asistida de corpus: puede generar transcripciones preliminares que un revisor humano corrija después, reduciendo el coste de anotación en colecciones de documentos similares.
- Reproducción de experimentos académicos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite replicar y comparar la configuración A1 con rotación fold 0.
- Búsqueda y indexación de archivos históricos: las transcripciones permiten construir índices de texto sobre colecciones de imágenes de manuscritos para búsqueda posterior.
- Evaluación comparativa de arquitecturas CRNN-CTC: su reducido coste computacional lo hace útil como línea base en estudios que comparen modelos de OCR histórico con distintos tamaños y estrategias de aumento de datos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del propio autor sobre 3 páginas (108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,1589 |
| WER (dev) | 0,5006 |
| Páginas de dev | 3 |
| Líneas de dev | 108 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos benchmarks no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,3 M de parámetros, el modelo en precisión completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una GTX 1060 o superior basta para inferencia por lotes.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo CRNN-CTC con pesos safetensors, requiere un script de inferencia propio o el código del proyecto exp42. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, se trata de un modelo de la misma familia experimental que su checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, del que deriva por ajuste fino; no se han encontrado otras alternativas documentadas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f0k3p-seed43 | 5.329.926 | no disponible | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización muy estrecha: entrenado con solo 108 líneas de 3 páginas del corpus Pinkas; su generalización a otros manuscritos, autores o épocas es incierta y probablemente limitada.
- Métricas de validación sobre un conjunto muy pequeño (3 páginas), por lo que el CER de 0,1589 y el WER de 0,5006 tienen alta varianza y no deben extrapolarse como rendimiento en producción.
- El WER del 0,5006 indica que aproximadamente la mitad de las palabras se transcriben con algún error; requiere revisión humana para cualquier uso crítico.
- Riesgo de alucinación en el sentido de inserciones o sustituciones de caracteres propias de la decodificación CTC, especialmente en zonas de baja calidad o contraste.
- No se documentan sesgos específicos, aunque el modelo hereda los del corpus de entrenamiento y de su checkpoint base.
- Licencia MIT: permite uso comercial y modificación, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que deben respetarse las condiciones de atribución de los datos.
- No hay pipeline declarado ni documentación de API de inferencia; la integración en producción exige implementar el preprocesado de imagen y la decodificación CTC.
- Sin descargas ni validación por parte de la comunidad: no hay evidencia externa de su comportamiento fuera del conjunto de desarrollo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019): referencia citada en la model card como Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, CC-BY-4.0; no se proporciona URL directa en la información disponible.
