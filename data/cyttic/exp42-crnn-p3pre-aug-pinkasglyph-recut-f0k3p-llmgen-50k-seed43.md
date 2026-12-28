# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed43

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed43`, publicado por el usuario `cyttic` en Hugging Face, es un lector OCR/HTR basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado desde cero para reconocer texto manuscrito hebreo del *Pinkas Dataset*. No es un modelo de lenguaje generativo: es un modelo de reconocimiento de líneas de texto, con 5.329.926 parámetros, que se distribuye en formato `safetensors` bajo licencia MIT.

Se trata de una ejecución concreta de un barrido experimental (exp42, run `new_f0k3p_pre_s43`, semilla 43) entrenada sobre un conjunto sintético propio denominado `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k`, generado con un pipeline de "llmgen". El modelo incorpora aumento de datos en tiempo de entrenamiento (rotación A1, pliegue 0) y se evalúa sobre páginas retenidas del Pinkas Dataset con métricas de CER y WER.

Su relevancia es limitada y muy específica: sirve como referencia reproducible de un pipeline de OCR histórico en hebreo con generación sintética previa al entrenamiento. Los resultados reportados son modestos (CER 0,3283 y WER 0,8461 sobre 3 páginas de desarrollo, 108 líneas, en modo greedy), por lo que debe considerarse un checkpoint de investigación, no un sistema listo para producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de lenguaje) |
| Tipos de cuantización | no disponible (solo se distribuyen pesos en `safetensors`) |
| Idiomas soportados | no disponible en metadatos; la model card indica escritura manuscrita hebrea (Pinkas) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar para reconocimiento de texto: extractor convolucional seguido de capas recurrentes y cabeza CTC, entrenada "from scratch" (sin inicializar desde un modelo preentrenado). El identificador del run (`crnn`, `p3pre`, `seed43`) confirma el tipo de red y la semilla. No hay información disponible sobre número de capas, canales, tipo de celda recurrente (LSTM/GRU), ni sobre el número de tokens o épocas de entrenamiento, salvo que el conjunto sintético contiene 50.000 muestras según el nombre del dataset.

El entrenamiento combinó datos del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) con un conjunto sintético de glifos hebreos recortados (`heb-pinkasglyph-recut-f0k3p-llmgen-50k`). Se aplicó aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con rotación del grupo A1, pliegue 0. La validación se realizó sobre páginas retenidas concretas (Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1) y el conjunto de *dev* comprendió 3 páginas (108 líneas) con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo (HTR) a partir de imágenes, mediante decodificación CTC.
- Transcripción a nivel de línea, no de documento completo ni de página entera sin segmentación previa.
- Entrenamiento con aumento de datos (rotación), lo que aporta cierta robustez ante inclinaciones leves del texto, limitada al fold A1.
- Capacidad multilingüe: no disponible; el modelo está especializado en escritura hebrea histórica.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión general o audio: no aplica; no es un modelo de lenguaje.
- Capacidad especial: generación de predicciones por línea (`dev_predictions.tsv`) y registro de métricas (`results.json`) incluidos en el repositorio.

## Casos de uso

- Digitalización de archivos históricos en hebreo: sirve como línea base reproducible para transcribir líneas manuscritas de libros de registro tipo *pinkas*, con la advertencia de que el WER reportado (0,8461) exige revisión humana posterior.
- Investigación en HTR de escrituras no latinas: el checkpoint permite comparar el efecto de preentrenamiento sintético frente a entrenamiento puro con datos reales, dado que el run está etiquetado como `p3pre` y documenta el conjunto sintético exacto.
- Evaluación de pipelines de aumento de datos: al venir con `pinikas_augment.py`, pliegue de rotación A1 y semilla fija (43), permite reproducir experimentos de ablación sobre el impacto del aumento.
- Generación y validación de datos sintéticos: el nombre del dataset (`llmgen-50k`) indica que puede usarse para estudiar qué calidad de síntesis de glifos es necesaria para preentrenar un CRNN desde cero.
- Prototipado de lectores OCR en entornos con recursos limitados: con ~5,3 millones de parámetros, es un modelo pequeño que puede ejecutarse en CPU o en GPU consumer para pruebas rápidas de decodificación CTC.
- Formación y benchmarking interno: las métricas CER y WER sobre páginas retenidas permiten usar el modelo como referencia en tareas de investigación con el *Pinkas Dataset* como estándar.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3283 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,8461 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros sistemas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, los pesos ocupan del orden de 20-25 MB en precisión de 32 bits, sin necesidad de cuantización.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB libres.
- Opciones de despliegue: el repositorio solo incluye pesos `safetensors` y un archivo `results.json`; no se dispone de `processor` ni `config` de Hugging Face `transformers`, por lo que el despliegue requiere el código de inferencia del autor. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-pinkas (este) | 5.329.926 | CRNN + CTC para HTR hebreo | MIT | Hugging Face (`cyttic`) |
| Modelos HTR basados en transformers (p. ej. arquitecturas tipo TrOCR) | no disponible en la información proporcionada | encoder-decoder de visión/texto | no disponible | no disponible |
| Modelos comerciales de OCR (Google Cloud Vision, Azure OCR) | no disponible | propietario | propietaria | API en la nube |

No se dispone de modelos comparables con datos verificables en la información proporcionada. Las alternativas citadas se incluyen únicamente como categorías de referencia, sin datos de parámetros, contexto o licencia confirmados.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0,3283 y WER 0,8461 sobre solo 3 páginas de desarrollo (108 líneas). El WER superior al 80 % implica que la mayoría de las palabras no se transcriben correctamente sin corrección posterior.
- Conjunto de evaluación muy pequeño: 3 páginas y 108 líneas no son una muestra representativa suficientes para extrapolar el comportamiento a rangos documentales completos.
- Sesgos de dominio: entrenado exclusivamente con datos del *Pinkas Dataset* y sintéticos derivados. Es probable que degrade fuera de esa caligrafía, soporte o resolución.
- Riesgo de alucinación en OCR: la decodificación CTC puede producir secuencias plausibles pero incorrectas en regiones degradadas o ruidosas; el contraste estirado en evaluación sugiere sensibilidad a la iluminación y al preprocesado.
- Idioma: no se documentan capacidades fuera del hebreo manuscrito.
- Licencia: MIT para el modelo; el *Pinkas Dataset* (Zenodo 2019) tiene licencia CC-BY-4.0, por lo que su uso derivado debe mantener atribución a Rabaev, Kurar Barakat y El-Sana.
- Caveats de producción: el repositorio no incluye `config.json` ni `preprocessor_config.json` estándar de Hugging Face, y el tamaño del repo figura como 0,0 GB pese a los 5,3 millones de parámetros, por lo que conviene verificar la integridad de los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed43
- Conjunto sintético referenciado: `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k` (no se ha podido verificar la URL directa en la información proporcionada)
- *The Pinkas Dataset*: Rabaev, Kurar Barakat y El-Sana, Zenodo 2019 (CC-BY-4.0); no se ha proporcionado el enlace directo
