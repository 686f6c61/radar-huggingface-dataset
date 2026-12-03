# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, publicado por el usuario cyttic en Hugging Face, es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. No es un modelo de lenguaje generativo pese a que su nombre incluya el sufijo "llmgen": ese sufijo hace referencia al conjunto de datos sintético empleado durante el entrenamiento (`cyttic/heb-pinkasglyph-k3p-llmgen-50k`), no a la arquitectura del modelo. El modelo está diseñado específicamente para leer texto manuscrito hebreo procedente del corpus Pinkas.

El modelo se presenta como un "piloto Pinkas" (experimento 42, ejecución `crnn_p3pre_aug_k3`) con entrenamiento desde cero y semilla 42. Su propósito es la transcripción de líneas de manuscritos históricos en hebreo, un dominio donde los OCR convencionales rinden mal por la caligrafía cursiva y la variabilidad de los escribanos. Cuenta con 5.329.926 parámetros totales, un tamaño muy reducido que lo sitúa en la categoría de modelos ligeros desplegables en hardware modesto.

La relevancia de este modelo es acotada: se trata de un artefacto de investigación con métricas de validación modestas (CER 0,3432 y WER 0,8549 sobre tres páginas de desarrollo) y sin descargas ni interacciones registradas. Su interés reside en documentar un punto de partida reproducible para la transcripción de manuscritos hebreos, no en su uso como componente de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito historico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, es decir, una pila de capas convolucionales que extraen rasgos visuales de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia de caracteres, y una capa de salida CTC que permite alinear imagen y transcripción sin segmentación explícita a nivel de carácter. El entrenamiento parte de cero ("pretrain from scratch"), sin inicialización desde un modelo previo, con semilla 42.

El conjunto de entrenamiento es el set sintético `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, generado a partir de glifos del corpus Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos fuente proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documenta en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (lo cual es esperable que no, dado que no es un modelo generativo).

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea mediante decodificación CTC.
- Transcripción de imágenes de líneas de manuscritos históricos del corpus Pinkas.
- Decodificación greedy sobre imágenes con contraste estirado (contrast-stretched).
- Robustez parcial ante variaciones de escritura gracias al aumento de datos aplicado en entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo de texto: no produce respuestas conversacionales.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni capacidades multimodales fuera del OCR.
- Capacidad multilingüe: limitada al hebreo manuscrito del dominio Pinkas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede procesar imágenes de líneas de manuscritos del corpus Pinkas para generar transcripciones preliminares que un humanista revise después, reduciendo el coste de transcripción manual.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla 42, pipeline documentado) para comparar mejoras en aumento de datos, arquitecturas CRNN o estrategias de decodificación CTC.
- Etiquetado asistido de corpus: las predicciones del modelo pueden emplearse para pre-anotar líneas y acelerar la creación de conjuntos de entrenamiento corregidos por expertos.
- Experimentación con datos sintéticos: el modelo demuestra un flujo completo de generación de glifos sintéticos (`llmgen`) y entrenamiento sobre ellos, útil para estudiar la transferencia de datos sintéticos a manuscritos reales.
- Despliegue en entornos con recursos limitados: con 5,3 millones de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para tareas de OCR por lotes.
- Docencia y formación: como ejemplo didáctico de pipeline CRNN-CTC aplicado a un dominio real con métricas de validación publicadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0,3432 | 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy) |
| WER | 0,8549 | 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza del modelo, que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamaño de 5,3 millones de parámetros en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 3060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere cargarlo con el código del autor (no disponible en la información proporcionada); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje transformer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k | 5,3 M | no aplica | OCR manuscrito hebreo | MIT | Hugging Face |
| Tesseract (LSTM) | no disponible | no aplica | OCR generalista | Apache 2.0 | Codigo abierto |
| Kraken (modelos de linea) | variable | no aplica | OCR historico multiidioma | Apache 2.0 | Codigo abierto |

No se dispone de datos de rendimiento comparables entre estos sistemas en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Métricas de validación débiles: CER de 0,3432 y WER de 0,8549 sobre solo tres páginas indican que una fracción importante de caracteres y palabras se transcribe incorrectamente.
- Evaluación muy reducida: 108 líneas de desarrollo no permiten extrapolar el rendimiento a otros escribanos, épocas o calidades de escaneo.
- Dominio estrecho: entrenado sobre glifos sintéticos derivados del corpus Pinkas; es probable que generalice mal fuera de ese estilo caligráfico.
- Sesgo de dominio: el modelo hereda las características del corpus Pinkas y de la generación sintética de glifos, sin documentación sobre sesgos adicionales.
- Riesgo de alucinación: en OCR, el equivalente es la inserción de caracteres o palabras no presentes en la imagen; con un WER superior al 85 %, este riesgo es alto.
- Licencia MIT para el modelo, pero los datos fuente (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento ni tareas conversacionales.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni informes independientes de calidad.
- El repositorio no incluye código de inferencia documentado en la información disponible; el despliegue requiere reconstruir el pipeline a partir de los archivos auxiliares (`results.json`, `dev_predictions.tsv`, log de entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3234367 (referencia citada en la model card; el identificador exacto no se detalla en la información disponible)
