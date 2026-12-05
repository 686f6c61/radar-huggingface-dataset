# cyttic/exp42-crnn-p0augft-aug-k6p-seed43

## Resumen

`exp42-crnn-p0augft-aug-k6p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie de experimentos (prefijo `exp42`) orientados al reconocimiento de texto en documentos históricos hebreos, concretamente en el corpus Pinkas. El modelo es un ajuste fino (fine-tune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 43.

El modelo resuelve la transcripción de líneas de texto manuscrito del dataset Pinkas, un conjunto de registros comunitarios judíos históricos publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). Se entrenó con 136 líneas reales distribuidas en 6 páginas adaptadas y con aumento de datos activado durante el entrenamiento. Su relevancia es acotada: es un artefacto de investigación de nicho, con un tamaño muy reducido (5,3 millones de parámetros) y un rendimiento modesto en su conjunto de validación (CER 0,1586, WER 0,5075).

No se trata de un modelo de lenguaje generativo ni de propósito general: es un modelo especializado de visión para OCR de líneas manuscritas, con licencia MIT y pesos en formato safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea de texto, una capa recurrente modela la secuencia y una cabeza CTC produce la transcripción sin necesidad de alineamiento carácter a carácter. El modelo es un ajuste fino del checkpoint `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 43 sobre 136 líneas reales del corpus Pinkas repartidas en 6 páginas adaptadas.

Durante el entrenamiento se aplicó aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. El conjunto de validación consta de 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de OCR). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (hebreo histórico).
- Transcripción a nivel de línea mediante decodificación CTC greedy.
- Aumento de datos integrado en el pipeline de entrenamiento (no en inferencia).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe de propósito general; su dominio es el manuscrito hebreo del Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de archivos comunitarios judíos históricos: el modelo transcribe líneas manuscritas del corpus Pinkas y puede integrarse en un pipeline de preservación documental junto con un detector de líneas previo.
- Investigación en OCR de manuscritos históricos: sirve como punto de partida (fine-tune) para experimentos con el dataset Pinkas y para comparar variantes de aumento de datos y semillas.
- Reproducción de experimentos académicos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite replicar y auditar los resultados reportados (CER 0,1586, WER 0,5075).
- Anotación asistida de corpus: puede generar transcripciones preliminares que un paleógrafo revise y corrija, reduciendo el esfuerzo manual en líneas de manuscrito hebreo.
- Evaluación de técnicas de aumento de datos: al ser un fine-tune con aumento activado y semilla fija, es útil para medir el impacto del data augmentation en OCR de bajo recurso.
- Prototipado ligero en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo es viable en CPU o GPU de gama baja para pruebas de concepto de OCR especializado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1586 |
| WER (Word Error Rate) | 0,5075 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 dado el tamaño de 5,3 millones de parámetros; holgadamente por debajo de 1 GB en cualquier cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura (PyTorch); no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos transformer de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN-CTC para OCR de manuscrito hebreo del corpus Pinkas) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Rendimiento limitado: un WER de 0,5075 implica que aproximadamente la mitad de las palabras se transcriben incorrectamente en el conjunto de desarrollo; no es apto para producción sin revisión humana.
- Dominio muy restringido: entrenado sobre 136 líneas de 6 páginas del corpus Pinkas; probablemente no generaliza a otros manuscritos, idiomas o estilos de escritura.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un corpus histórico concreto, puede reflejar las particularidades de ese material.
- Riesgo de alucinación: en OCR, el modelo puede producir caracteres o palabras plausibles pero incorrectos, especialmente en zonas de bajo contraste o escritura degradada.
- Limitaciones de idioma: no se declaran idiomas soportados; el uso previsto es el manuscrito hebreo del Pinkas.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es de 0,0 GB; conviene verificar la integridad de los artefactos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k6p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.
