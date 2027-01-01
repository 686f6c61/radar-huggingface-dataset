# cyttic/exp42-crnn-p3augft-aug-cleansim-f0k3p

## Resumen

`exp42-crnn-p3augft-aug-cleansim-f0k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Está especializado en la lectura de líneas de texto manuscrito del *Pinkas Dataset*, un corpus de registros históricos en hebreo (documentos de comunidad judía) desarrollado por Rabaev, Kurar Barakat y El-Sana.

Se trata de un ajuste fino (fine-tune) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k`, entrenado con semilla 42 sobre 108 líneas reales de 3 páginas de adaptación del corpus Pinkas. El resultado reportado por el autor en el conjunto de desarrollo es un CER (Character Error Rate) de 0,1360 y un WER (Word Error Rate) de 0,4359, con decodificación greedy sobre páginas con contraste estirado.

El modelo tiene 5.329.926 parámetros en total y un peso en safetensors de 0,0 GB (el repositorio apenas contiene el fichero de pesos). Es un modelo de nicho, orientado a la transcripción de manuscritos históricos en hebreo, con licencia MIT y sin datos de descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en hebreo manuscrito del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, típica de los sistemas de reconocimiento de texto en imagen (HTR/OCR). El pipeline combina capas convolucionales para extraer características visuales de la línea de texto, capas recurrentes para modelar la secuencia y una capa CTC para alinear la salida con la transcripción sin necesidad de segmentación a nivel de carácter.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k` y se ajusta con 108 líneas reales de 3 páginas de adaptación, con aumento de datos activado (módulo `exp42_pinkas/pinkas_augment.py`, rotación A1 fold 0). Las páginas de *held-out* son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (no aplica en un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imagen (transcripción línea a línea) sobre documentos del Pinkas Dataset.
- Decodificación CTC con estrategia greedy en inferencia.
- Aumento de datos en entrenamiento (rotación y transformaciones de contraste/estilo).
- Especialización en escritura hebrea histórica de registros comunitarios.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas manuscritas del Pinkas Dataset, permitiendo convertir registros comunitarios en texto indexable para bases de datos de archivo.
- Proyectos de humanidades digitales: investigadores pueden aplicar el modelo sobre páginas escaneadas para obtener transcripciones preliminares y reducir el trabajo manual de revisión.
- Pipeline de OCR especializado en hebreo manuscrito: integrar el modelo en flujos de procesamiento por lotes (por ejemplo, con `transformers` o `onnxruntime`) para transcribir colecciones completas.
- Reentrenamiento y adaptación a nuevos fondos: al ser un modelo pequeño (5,3 M de parámetros) y con licencia MIT, es viable hacer fine-tuning sobre un nuevo conjunto de páginas con escritura similar.
- Evaluación comparativa de sistemas HTR: sirve como línea base reproducible (CER 0,1360 / WER 0,4359 en dev) para comparar con otros modelos CRNN o transformer-based.
- Investigación en aumento de datos para HTR: el código de aumento (`pinkas_augment.py`) y el setup de folds permiten reproducir experimentos de robustez frente a rotaciones y variaciones de contraste.
- Transcripción asistida en entornos con recursos limitados: por su reducido tamaño, puede ejecutarse en CPU o en GPU de gama baja para prototipos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1360 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4359 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño (5,3 M de parámetros, pesos en safetensors de menos de 0,1 GB), la inferencia es viable en CPU y en GPU con muy poca memoria.
- GPU recomendadas: no disponible; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente dada la escala del modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM.
- Opciones de despliegue: no se documentan explícitamente; al usar safetensors y una arquitectura CRNN, sería desplegable con PyTorch/`transformers` (si el autor publica la configuración), `onnxruntime` o `torchscript`. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (HTR/OCR especializado en hebreo manuscrito del Pinkas Dataset) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado sobre un conjunto muy reducido (108 líneas de 3 páginas de adaptación); su generalización a otros fondos, manos o dominios no está demostrada.
- El WER en dev (0,4359) es alto en términos absolutos, lo que indica que la transcripción requiere revisión humana para uso de producción.
- Los resultados reportados emplean páginas con contraste estirado y decodificación greedy; condiciones diferentes pueden degradar el rendimiento.
- No se documentan sesgos específicos, pero al tratarse de un corpus histórico puede heredar sesgos de transcripción del dataset original.
- Riesgo de alucinación: en OCR la salida está restringida por el vocabulario de caracteres aprendido; no obstante, puede producir caracteres plausibles pero incorrectos en zonas de baja calidad de imagen.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del dataset Pinkas (CC-BY-4.0) si se redistribuyen datos derivados.
- El repositorio tiene 0 descargas y 0 likes, y la model card no incluye pipeline declarado; el soporte y mantenimiento del modelo no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansim-f0k3p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f0k3p-llmgen-50k
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo a Zenodo no incluido en la información proporcionada.
