# cyttic/exp42-crnn-real-aug-fixed100-f1k12p

## Resumen

`exp42-crnn-real-aug-fixed100-f1k12p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR-HTR) de tipo CRNN con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto del «Pinkas pilot» (experimento 42), una serie de pruebas sobre escritura manuscrita histórica. El modelo no es un LLM ni un modelo generativo de propósito general: es un lector de líneas de texto entrenado específicamente para transcribir líneas manuscritas del conjunto de datos Pinkas.

El entrenamiento se realizó desde cero (finetune from scratch, semilla 42) sobre 374 líneas reales de 12 páginas adaptadas del corpus Pinkas, con aumento de datos activado durante el entrenamiento (A1 rotation fold 1). El resultado es un modelo compacto de 5.329.926 parámetros totales, distribuido en formato safetensors bajo licencia MIT, orientado a experimentación académica en HTR sobre documentos históricos.

Su relevancia actual es limitada pero específica: sirve como referencia reproducible de un pipeline CRNN+CTC con un calendario fijo de 100 épocas y páginas de desarrollo reservadas, publicado junto con predicciones de dev (`dev_predictions.tsv`) y registro de entrenamiento, lo que facilita la auditoría de resultados en CER y WER sobre manuscritos del corpus Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas, no de secuencia larga) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye `results.json`, `dev_predictions.tsv` y train log) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente) con salida CTC, el esquema clásico para reconocimiento de líneas manuscritas: un extractor convolucional procesa la imagen de la línea y una capa recurrente genera la secuencia de caracteres, que se decodifica mediante CTC en modo greedy. El modelo se entrenó desde cero, no mediante finetune de un checkpoint previo, con la semilla 42.

Los datos de entrenamiento son 374 líneas reales procedentes de 12 páginas adaptadas del corpus Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py` (A1 rotation fold 1). El calendario fue fijo: 100 épocas, tomando el modelo final sin selección guiada por las páginas de desarrollo («the dev pages chose nothing»). Las páginas de desarrollo reservadas fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`; sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy se obtuvo un CER de 0,1586 y un WER de 0,5038. No se menciona uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Reconocimiento de líneas manuscritas (HTR/OCR) sobre imágenes del corpus Pinkas.
- Decodificación greedy de la salida CTC a secuencia de caracteres.
- Inferencia por línea, no por documento completo; el modelo no gestiona layout ni segmentación de página.
- No dispone de capacidad multimodall conversacional ni de generación de texto libre.
- No hay datos publicados sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.
- No se describe modo «thinking» ni etiquetas think; el modelo es puramente discriminativo sobre imagen.

## Casos de uso

- Transcribir líneas manuscritas del corpus Pinkas en pipelines de investigación en HTR: el modelo consume imágenes de línea normalizadas con contraste estirado y devuelve texto decodificado por CTC, útil para comparar configuraciones de aumento de datos (A1 rotation fold 1 frente a otras).
- Reproducción de experimentos académicos: la publicación de `results.json`, `dev_predictions.tsv` y el registro de entrenamiento permite reproducir el CER 0,1586 / WER 0,5038 sobre las 3 páginas de dev (108 líneas) y auditar el calendario fijo de 100 épocas.
- Establecer una línea base compacta (5,3 M de parámetros) frente a modelos HTR más grandes, para decidir si un corpus reducido (374 líneas de entrenamiento) justifica modelos mayores.
- Evaluación de robustez al contraste: los resultados de dev se calcularon con imágenes de contraste estirado, por lo que sirve para estudiar el impacto del preprocesado en el reconocimiento de manuscritos históricos.
- Detección de errores en la transcripción mediante el análisis de la distancia entre predicciones greedy y transcripciones de referencia, al estar disponibles las predicciones línea a línea.
- Prototipado educativo de modelos seq2seq/discriminativos sobre imagen: el tamaño reducido y el formato safetensors permiten inspeccionar pesos y arquitectura en un entorno de pruebas pequeño.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden a las páginas de desarrollo del autor:

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1586 | 3 páginas de dev, 108 líneas, contraste estirado, greedy |
| WER | 0,5038 | 3 páginas de dev, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K ni equivalentes de HTR frente a terceros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible explícitamente; con 5.329.926 parámetros y pesos safetensors, el modelo cabe holgadamente en GPUs de consumo, aunque el consumo real depende también del tamaño de lote de líneas y de la resolución de entrada, no especificados.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU de consumo (p. ej. RTX 3060 o superiores) o inferencia en CPU debería ser viable, aunque las cifras de rendimiento no se han publicado.
- Cabe en GPU de consumo: sí, por tamaño del checkpoint, sin cifras de latencia confirmadas.
- Opciones de despliegue: no disponibles; el repo solo incluye pesos safetensors y artefactos de evaluación. Requeriría un loader compatible con CRNN/CTC (p. ej. PyTorch) y un preprocesado de imagen equivalente al usado en desarrollo (línea, contraste estirado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/secuencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k12p | 5.329.926 | No disponible (línea a línea) | CER 0,1586 / WER 0,5038 en 108 líneas de dev | MIT | Hugging Face (0 descargas, 0 likes) |
| Otros modelos HTR de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la comparativa con alternativas concretas no está disponible.

## Limitaciones y advertencias

- Entrenado con solo 374 líneas reales de 12 páginas: la generalización fuera del corpus Pinkas es muy incierta y no se ha medido.
- El WER de 0,5038 (frente a CER 0,1586) indica una tasa elevada de errores a nivel de palabra incluso en datos de desarrollo con contraste estirado y decodificación greedy.
- Las páginas de dev no se usaron para seleccionar el modelo («the dev pages chose nothing»): el modelo final corresponde a la época 100 sin cribado, por lo que no hay garantía de que sea el óptimo intermedio.
- Dependencia fuerte del preprocesado: los resultados se reportan con contraste estirado; imágenes con otras condiciones pueden degradar la precisión.
- No hay información sobre sesgos, idiomas cubiertos ni composición textual del corpus más allá de la referencia a Pinkas.
- Licencia MIT permite uso comercial y modificación, pero no se documentan garantías de calidad ni soporte; el modelo no está mantenido (0 descargas, 0 likes en el Hub).
- No apto para como LLM ni para tareas fuera del reconocimiento de líneas manuscritas.
- Producido el 2026-12-27; metadatos muy escasos (sin pipeline declarado, sin idiomas declarados).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k12p
- Dataset de referencia (Pinkas): Zenodo, Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, 2019, licencia CC-BY-4.0 (URL no proporcionada en la información disponible)
- No se han encontrado en la búsqueda enlaces adicionales a papers, blogs, repositorios o demos.
