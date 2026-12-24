# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) desarrollado por el usuario cyttic. Se trata de un CRNN (red neuronal convolucional recurrente) con cabeza CTC, entrenado desde cero para leer líneas de texto manuscrito. La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, con un total de 5.329.926 parámetros.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el conjunto de datos HHD en su partición "Option-B" (`cyttic/hhd-optionb-split`). La ejecución concreta (`lc_hhdonly_n2000_s43`, semilla 43) se entrenó con solo 2000 líneas de entrenamiento procedentes de 177 escritores, con aumentación de datos activada y sin fase 2 de refinamiento. El objetivo es medir el rendimiento del reconocimiento con volúmenes de datos reducidos.

Su relevancia es metodológica: proporciona un punto de referencia reproducible (checkpoint, predicciones de test y registros de entrenamiento) para estudiar cómo escala el HTR con el número de líneas y escritores. En test alcanza un CER de 0,0799 y un WER de 0,3415 sobre 955 líneas, con decodificación greedy sobre entrada con estiramiento de contraste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas completas, sin ventana de contexto definida) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN de reconocimiento de líneas de escritura manuscrita con salida CTC. La parte convolucional consta de cinco bloques que extraen características de la imagen de la línea; a continuación, una BiLSTM de tres capas modela la secuencia y la cabeza CTC permite alinear la salida con la secuencia de caracteres sin segmentación previa. El patrón reproduce el del framework PyLaia.

El entrenamiento se realizó desde cero sobre la partición HHD Option-B, con 2000 líneas de entrenamiento provenientes de 177 escritores (subconjuntos anidados de escritores con SUBSET_SEED 42). Se aplicó aumentación de datos en tiempo de entrenamiento (el autor cita `exp42_pinkas/pinkas_augment.py`). La mejor época fue la 94, evaluada sobre el 20 % fijo de escritores de desarrollo, y no se ejecutó fase 2. No se indica información sobre RLHF, DPO ni datos adicionales externos.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas completas (HTR de línea).
- Transcripción a nivel de carácter mediante decodificación CTC (greedy).
- Alineación secuencial sin segmentación previa de caracteres o palabras.
- Entrenado específicamente sobre el conjunto HHD (inglés manuscrito histórico/handwriting), según la nomenclatura del split.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- Sin capacidades de visión genérica más allá de la lectura de líneas manuscritas; sin soporte de audio.

## Casos de uso

- Digitalización de documentos manuscritos históricos o de archivo: el modelo transcribe líneas de escritorio escaneadas a texto, aprovechando su entrenamiento sobre un dataset de escritura manuscrita real.
- Investigación en curvas de aprendizaje de HTR: sirve como punto de referencia (2000 líneas, 177 escritores, semilla 43) para estudios de escalado de datos.
- Evaluación comparativa de pipelines de OCR/HTR: los archivos `test_predictions.tsv` y `results.json` permiten reproducir y comparar métricas CER/WER frente a otros modelos.
- Preprocesado para sistemas de búsqueda en fondos documentales: convertir líneas manuscritas a texto indexable antes de aplicar búsqueda o NLP.
- Prototipos de transcripción en entornos de investigación con GPU de consumo, por el reducido tamaño del modelo (5,3 M de parámetros).
- Validación de técnicas de aumentación de datos (augmentation) sobre escritura manuscrita, comparando esta ejecución con otras del mismo autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto de test de 955 líneas, decodificación greedy, entrada con estiramiento de contraste):

| Métrica | Valor |
|---|---|
| CER | 0,0799 |
| WER | 0,3415 |
| Época óptima | 94 |
| Líneas de entrenamiento | 2000 (177 escritores) |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- Con 5,3 M de parámetros, la inferencia cabe holgadamente en cualquier GPU de consumo (incluso GPUs de gama baja), aunque no se proporcionan mediciones de VRAM.
- No hay datos de latencia ni throughput publicados.
- El despliegue típico se haría con PyLaia o inferencia personalizada con PyTorch/TorchScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje, no a CRNN/CTC).
- El modelo se puede ejecutar en CPU para lotes pequeños, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n2000-s43 | 5,3 M | no aplica | CER 0,0799 / WER 0,3415 (test HHD) | cc-by-nc-sa-4.0 | Hub (cyttic) |
| Otras ejecuciones del mismo autor (lc_hhdonly...) | no disponible | no aplica | no disponible | cc-by-nc-sa-4.0 | Hub (cyttic) |
| Modelos HTR tipo PyLaia genéricos | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de comparativas con modelos de referencia como TrOCR o Kraken en la información proporcionada; se indica "no disponible" para evitar inventar datos.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso comercial restringido (non-commercial) y obligación de compartir igual.
- Entrenado solo con 2000 líneas, por lo que la cobertura de estilos y escritores es limitada; el WER de 0,3415 indica errores frecuentes a nivel de palabra.
- No se declara el idioma ni el dominio de los textos; la generalización fuera de la partición HHD no está garantizada.
- Riesgo de sobreajuste a la partición de desarrollo/escritores concretos, al ser un experimento de curva de aprendizaje.
- Sin información sobre cuantización ni despliegue en producción; el repo pesa 0,0 GB (solo metadatos/archivos ligeros), y no se detallan requisitos de runtime.
- No apto para tareas de lenguaje general, razonamiento, código o agentes; es un modelo especializado exclusivamente en transcripción de líneas manuscritas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s43
- Conjunto de datos del split: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado como `cyttic/hhd-optionb-split`)
- Repositorio de aumentación citado por el autor: `exp42_pinkas/pinkas_augment.py` (sin URL pública en la información disponible)
- No se han encontrado papers, blogs, demos ni otros repositorios en la búsqueda web disponible.
