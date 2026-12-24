# cyttic/exp42-crnn-p3ft-k6p-seed43

## Resumen

`exp42-crnn-p3ft-k6p-seed43` es un modelo de reconocimiento de texto manuscrito histórico basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el autor `cyttic` dentro de la serie experimental `exp42` sobre el corpus Pinkas. El modelo corresponde a un ajuste fino (pilot run `crnn_p3ft_k6_s43`, semilla 43) sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, entrenado con 136 líneas reales del conjunto Pinkas procedentes de 6 páginas de adaptación.

La relevancia del modelo es acotada y experimental: no es un modelo de propósito general ni un LLM, sino un lector de líneas manuscritas orientado a la transcripción de documentos históricos del corpus Pinkas. Su rendimiento publicado en las 3 páginas de desarrollo (108 líneas, con estiramiento de contraste y decodificación greedy) es de CER 0,2205 y WER 0,6482, lo que indica un error por carácter superior al 22 % y un error por palabra superior al 64 %. El repositorio ocupa 0,0 GB según los metadatos del Hub y no registra descargas ni likes en el momento de la consulta.

La arquitectura es una CRNN con CTC, el tamaño de pesos completo reportado por el Hub es de 5.329.926 parámetros y la licencia es CC-BY-NC-SA-4.0, restrictiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR sobre lineas de imagen, no basado en tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN con salida CTC, habitual en OCR de texto manuscrito: una pila convolucional extrae características visuales de la imagen de la línea, una capa recurrente modela la secuencia resultante y una cabeza CTC produce la transcripción sin necesidad de segmentación por carácter. El checkpoint es un ajuste fino desde `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, con la variante `crnn_p3ft_k6_s43` y semilla 43. El ajuste fino se realizó con 136 líneas reales del corpus Pinkas procedentes de 6 páginas de adaptación.

No se especifican en la model card el número de tokens de texto vistos durante el entrenamiento, la composición completa del dataset más allá de las líneas Pinkas citadas, ni si se empleó RLHF o DPO (en un modelo OCR con CTC no sería el procedimiento estándar). El dataset Pinkas se atribuye a Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni mecanismos de razonamiento.

## Capacidades

- Transcripción de líneas de texto manuscrito histórico mediante OCR secuencial con salida CTC.
- Reconocimiento a nivel de línea sobre imágenes preprocesadas con estiramiento de contraste.
- Evaluación con métricas CER y WER sobre conjuntos de desarrollo.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni tool calling.
- No dispone de capacidades multilingües documentadas ni de modo thinking.
- No soporta function calling ni uso como agente multi-paso; es un componente especializado de tubería OCR.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas segmentadas y realza la accesibilidad de registros comunitarios históricos.
- Evaluación experimental de ajuste fino en OCR: sirve como punto de partida reproducible (semilla 43) para contrastar variantes de CRNN con CTC en líneas reales del corpus.
- Línea base para investigación en OCR de escritura histórica: proporciona métricas CER/WER y predicciones de desarrollo (`dev_predictions.tsv`) para comparar arquitecturas en condiciones similares.
- Preprocesado de corpus para humanidades digitales: la transcripción automática alimenta búsquedas y análisis sobre colecciones históricas con revisión humana posterior dada la tasa de error.
- Construcción de tuberías OCR de dos etapas: el modelo puede operar como lector de líneas tras un detector de líneas en un pipeline mayor, con reetiquetado o corrección posterior.
- Experimentación académica con licencia no comercial: adecuado para tesis y proyectos de investigación sin ánimo de lucro, por su licencia CC-BY-NC-SA-4.0.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los de evaluación en desarrollo:

| Conjunto | Paginas | Lineas | CER | WER | Decodificacion |
|---|---|---|---|---|---|
| Dev (Pinkas) | 3 | 108 | 0,2205 | 0,6482 | Greedy con contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Dichos benchmarks no aplican a un modelo OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 5,33 M de parámetros (del orden de decenas de MB en precisión completa); cabe con holgura en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una GPU consumer (RTX 3060, RTX 4090) acelera el procesamiento de lotes de líneas, pero CPU es viable para experimentación.
- Cabe en consumer GPU: sí, en cualquier modelo con más de 1 GB de VRAM y también en CPU.
- Opciones de despliegue: no se documentan ollama, vLLM, TGI ni llama.cpp; al ser un checkpoint de OCR en safetensors, requiere cargarlo con su framework de entrenamiento original (no disponible en la model card). La decodificación se especifica como greedy.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3ft-k6p-seed43 | 5,33 M | no aplica (OCR por línea) | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k | no disponible en la informacion | no aplica | no disponible en la informacion | Hugging Face (checkpoint base del ajuste fino) |
| Otros lectores CRNN/CTC para escritura histórica | no disponible en la informacion | no aplica | no disponible | no disponible |

Solo se dispone de la referencia al checkpoint previo del mismo autor como alternativa comparable directa; no se han encontrado modelos comparables adicionales en la informacion disponible. No se conocen datos de rendimiento del checkpoint base para comparar.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0,2205 y WER 0,6482 en desarrollo indican que aproximadamente una de cada cuatro o cinco transcripciones a nivel de carácter falla, por lo que requiere revisión humana.
- Evaluación sobre tan solo 108 líneas y 3 páginas de desarrollo: las métricas tienen alta varianza y no garantizan generalización a otras colecciones.
- Sesgos conocidos: no disponibles; no se ha documentado el análisis de sesgos del corpus ni de las predicciones.
- Riesgo de alucinación: en un modelo CTC los errores son de sustitución, omisión o inserción de caracteres, sin generación libre; la severidad depende de la degradación de la imagen.
- Limitaciones de idioma y contexto: no se documentan los idiomas soportados; el modelo se ha ajustado sobre líneas de textos Pinkas y está especializado en ese dominio.
- Restricciones de licencia: CC-BY-NC-SA-4.0 impide el uso comercial y exige compartir derivados bajo la misma licencia; además debe respetarse la licencia CC-BY-4.0 del dataset Pinkas atribuida a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- Caveat para producción: el modelo es un experimento piloto sin descargas ni mantenimiento documentado, con tamaño de repo de 0,0 GB y sin framework de inferencia especificado; su uso en producción no está respaldado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k6p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0). No se ha proporcionado el enlace directo.
- Archivos citados en la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log` (ubicados en el repositorio de Hugging Face).
