# cyttic/exp42-crnn-p0augft-aug-k1p

## Resumen

`exp42-crnn-p0augft-aug-k1p` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` en el marco de su proyecto experimental "exp42". El modelo está especializado en la lectura de líneas de texto en escritura hebrea histórica, concretamente en los manuscritos del corpus Pinkas (registros comunitarios judíos de la época moderna temprana). No es un modelo de lenguaje generativo, sino un lector de líneas entrenado para transcribir imagen a texto.

El modelo es un ajuste fino (*finetune*) del checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, realizado con 12 líneas reales del conjunto Pinkas y aumentación de datos activada en tiempo de entrenamiento. Con 5.329.926 parámetros totales, es un modelo muy compacto, orientado a una tarea vertical y con un rendimiento en desarrollo modesto (CER 0.3914, WER 0.9234 sobre 3 páginas y 108 líneas).

Su relevancia es limitada y experimental: se trata de un artefacto de investigación de un pipeline de OCR histórico, no de un modelo de propósito general. Resulta útil como referencia para quienes trabajan en reconocimiento de escritura manuscrita hebrea o en el corpus Pinkas, y su licencia MIT facilita su reutilización y estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (por la naturaleza del corpus, escritura hebrea histórica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea, una capa recurrente modela la secuencia y la decodificación CTC alinea la salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter. El modelo parte de un checkpoint previo (`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ajusta con 12 líneas reales del corpus Pinkas, con aumentación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py` y semilla 42.

El volumen de datos de ajuste es muy reducido (12 líneas de 1 página de adaptación), lo que explica el elevado error en desarrollo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de OCR). Los datos Pinkas proceden del *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico (transcripción imagen a texto).
- Decodificación CTC codiciosa (*greedy*) sobre las predicciones del modelo.
- Ajuste específico al dominio del corpus Pinkas mediante *finetune* con aumentación.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el modelo está orientado a escritura hebrea del corpus.
- No dispone de modo de razonamiento (*thinking*) ni de visión general más allá de la lectura de líneas.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas de manuscritos Pinkas, útil para proyectos de archivo que necesiten un primer borrador automático de transcripción sobre escritura hebrea moderna temprana.
- Investigación en OCR histórico: sirve como punto de partida o línea base para experimentos de reconocimiento de escritura manuscrita hebrea con arquitecturas CRNN.
- Ajuste fino sobre dominios concretos: al ser un checkpoint compacto (5,3 M de parámetros) y con licencia MIT, puede reentrenarse con pocos datos para otras colecciones de manuscritos similares.
- Evaluación comparativa de pipelines de OCR: sus métricas en desarrollo (CER 0.3914, WER 0.9234) permiten contrastar mejoras de aumentación o de arquitectura.
- Docencia y reproducción experimental: el repo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita reproducir el experimento.
- Procesamiento por lotes de bajo coste: por su tamaño reducido, puede ejecutarse en CPU o GPU modesta para pretranscribir grandes volúmenes de líneas antes de una revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.3914 |
| WER (Word Error Rate) | 0.9234 |
| Páginas de desarrollo | 3 |
| Líneas de desarrollo | 108 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sin problemas de memoria.
- Cabe en GPU de consumo: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un checkpoint CRNN en safetensors, requiere el código del proyecto exp42 para cargar y ejecutar la inferencia; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de OCR manuscrito hebreo ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Rendimiento en desarrollo bajo: CER de 0.3914 y WER de 0.9234 indican una transcripción poco fiable, insuficiente para producción sin revisión humana.
- Entrenamiento con muy pocos datos (12 líneas reales), lo que limita la generalización a otras páginas o colecciones.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico concreto, puede reflejar las particularidades de ese material.
- Riesgo de alucinación: en OCR, el equivalente son sustituciones y omisiones de caracteres; con este nivel de error, es esperable.
- Limitaciones de contexto e idioma: orientado a líneas de escritura hebrea del corpus Pinkas; no se documentan otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento Pinkas están bajo CC-BY-4.0, lo que conviene verificar si se redistribuyen derivados.
- Caveat para producción: el repo no incluye pipeline de inferencia estándar; requiere el código del proyecto exp42, y el tamaño del repo es de 0,0 GB, por lo que los artefactos pueden ser mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la información proporcionada.
