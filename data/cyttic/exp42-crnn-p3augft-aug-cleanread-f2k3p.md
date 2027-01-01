# cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p

## Resumen

`exp42-crnn-p3augft-aug-cleanread-f2k3p` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de la serie experimental «exp42» (Pinkas pilot) y corresponde al ajuste fino (`read_f2_ft_s42`, semilla 42) del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k`.

El modelo está especializado en la lectura de líneas manuscritas del corpus histórico Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). Se entrenó con 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, plegado de rotación A1 fold 2) y páginas reservadas para evaluación (`pinkas:Page 112_2`, `127_2`, `131_1`, `116_2`, `105_2`, `113_1`).

Es relevante como pieza de un flujo de trabajo de OCR histórico de bajo coste computacional: con unos 5,3 millones de parámetros (frente a miles de millones en modelos multimodal generalistas), logra un CER de 0,1481 y un WER de 0,4786 en las 108 líneas de desarrollo (3 páginas, contraste estirado, decodificación greedy). Su licencia MIT y su formato `safetensors` facilitan su integración en pipelines de transcripción documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de OCR de línea, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre líneas manuscritas del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con salida CTC: un extractor convolucional procesa la imagen de la línea manuscrita, una capa recurrente modela la secuencia de rasgos y la cabeza CTC produce la transcripción sin necesidad de segmentación explícita por carácter. El checkpoint es un ajuste fino de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k`, inicializado a partir de un modelo previo entrenado sobre glifos Pinkas y datos generados por LLM.

El ajuste fino (`read_f2_ft_s42`) se realizó con semilla 42 sobre 83 líneas reales extraídas de 3 páginas de adaptación, con aumento de datos activado (plegado de rotación A1 fold 2). El conjunto de páginas retenidas para evaluación incluye `pinkas:Page 112_2`, `127_2`, `131_1`, `116_2`, `105_2` y `113_1`. El repositorio incluye el registro de entrenamiento (`train log`) y las predicciones de desarrollo (`dev_predictions.tsv`), lo que permite auditar el procedimiento. No se documenta en la información disponible el número de tokens de texto ni si se empleó RLHF o DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de líneas de texto manuscrito (OCR de línea completa) sobre imágenes del corpus Pinkas.
- Decodificación CTC greedy (según la evaluación publicada).
- Aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`.
- Salida de predicciones por línea en formato TSV (`dev_predictions.tsv`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de visión de propósito general.
- No se documenta capacidad multilingüe ni modos especiales de pensamiento.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo transcribe líneas de documentos Pinkas a texto plano, lo que permite indexar y buscar contenido en fondos documentales digitalizados.
- Pipelines de OCR por lotes en entornos sin GPU de gama alta: con 5,3 millones de parámetros, puede ejecutarse en CPU o en GPU de consumo para procesar colecciones completas de imágenes de líneas.
- Evaluación y ajuste continuo de modelos OCR: el repositorio incluye `dev_predictions.tsv` y el registro de entrenamiento, lo que facilita reproducir la evaluación (CER/WER) y ajustar hiperparámetros sobre nuevas páginas.
- Extracción de datos para proyectos de investigación en humanidades digitales: la salida TSV por línea se integra directamente en bases de datos o corpus anotados.
- Control de calidad de transcripciones manuales: comparar las predicciones del modelo con transcripciones humanas para detectar errores y priorizar revisiones.
- Prototipado de lectores CRNN personalizados: como punto de partida (fine-tuning) sobre nuevos dominios manuscritos con pocas líneas anotadas, dado el bajo coste de ajuste.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1481 |
| WER | 0,4786 |
| Lineas evaluadas | 108 (3 paginas de desarrollo) |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de OCR y no de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros (aproximadamente 21 MB en fp32), la huella de memoria es muy reducida.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU de consumo (por ejemplo, RTX 4090) o incluso CPU sería suficiente.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (dato inferido del número de parámetros; no confirmado en la model card).
- Opciones de despliegue: no disponibles (no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni similares; al ser un CRNN CTC, requeriría un runner de OCR específico).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia documentado es el checkpoint previo del que deriva:

| Modelo | Parametros | Licencia | Relacion |
|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p` | 5.329.926 | MIT | Checkpoint evaluado (CER 0,1481, WER 0,4786 en dev) |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k` | No disponible | No disponible | Modelo base del ajuste fino |

## Limitaciones y advertencias

- El modelo está entrenado sobre un corpus muy específico (Pinkas, manuscrito histórico); su generalización a otros dominios, escrituras o idiomas no está documentada.
- El WER de 0,4786 en desarrollo es alto: aproximadamente la mitad de las palabras presentan al menos un error, lo que limita su uso en producción sin revisión humana.
- El CER de 0,1481 implica que alrededor de 1 de cada 7 caracteres es incorrecto en el conjunto de desarrollo.
- Los resultados se obtuvieron con contraste estirado y decodificación greedy; no se documenta el comportamiento con otras condiciones de imagen ni con decodificación por haz.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: el modelo CTC puede producir caracteres plausibles pero erróneos en líneas degradadas o con iluminación irregular.
- No se documentan sesgos conocidos ni evaluación por subconjuntos (por página o por escriba).
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validación externa de la comunidad.
- No se documenta el pipeline de inferencia ni los scripts de ejecución; el repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
