# cyttic/exp42-crnn-p3augft-pinkasadapt

## Resumen

`exp42-crnn-p3augft-pinkasadapt` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de la serie experimental `exp42` y corresponde a la ejecución `crnn_p3augft_s42`, un ajuste fino (finetune) con semilla 42 del modelo previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`.

El modelo está especializado en la lectura de líneas manuscritas del corpus Pinkas (manuscritos históricos en hebreo), con 564 líneas reales de 18 páginas de adaptación como datos de ajuste. Sobre las 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy) el autor reporta una tasa de error de caracteres (CER) de 0,0978 y una tasa de error de palabras (WER) de 0,3367.

Es relevante ahora porque ejemplifica el flujo habitual en OCR histórico: partir de un modelo preentrenado con datos sintéticos generados por LLM y adaptarlo con una cantidad muy reducida de líneas reales etiquetadas. El modelo tiene 5.329.926 parámetros totales según los metadatos del Hub, por lo que es ligero y desplegable en hardware modesto, aunque su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible en los metadatos del Hub; el dominio de entrenamiento son manuscritos del corpus Pinkas (hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (junto con `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, es decir, un extractor de características convolucional seguido de una secuencia recurrente y una salida CTC para la transcripción de líneas de texto sin segmentación previa de caracteres. El modelo se obtiene por ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, con semilla 42.

El conjunto de ajuste son 564 líneas reales del corpus Pinkas procedentes de 18 páginas de adaptación. La augmentación en tiempo de entrenamiento está desactivada (`Train-time augmentation: off`), lo que indica que esta ejecución mide la contribución del ajuste con datos reales sin perturbaciones sintéticas adicionales. Los datos provienen del *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documentan en la información disponible detalles sobre el número de tokens, la composición interna del dataset, ni el uso de RLHF o DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Transcripción de líneas históricas del corpus Pinkas (manuscritos en hebreo).
- Acepta páginas con estirado de contraste como preprocesado, según la evaluación de desarrollo.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento ni capacidades de visión, audio o generación de texto libre.
- Capacidades multilingües: no disponible; el entrenamiento se circunscribe al dominio Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas individuales del corpus Pinkas y puede integrarse en un pipeline previo de detección de líneas para volcar transcripciones a un motor de búsqueda documental.
- Investigación en humanidades digitales: permite obtener transcripciones preliminares de páginas con contraste realzado, útiles como borrador para revisión humana en estudios de paleografía.
- Evaluación de estrategias de adaptación de dominio: al ser una ejecución experimental concreta (semilla 42, sin augmentación), sirve como punto de comparación reproducible frente a otras ejecuciones de la serie `exp42`.
- Prototipado de OCR de bajo coste: con unos 5,3 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de lectura de líneas.
- Generación de datos de entrenamiento: las predicciones del modelo (`dev_predictions.tsv` se publica en el repo) pueden emplearse como pseudoetiquetas para ampliar el conjunto de ajuste de modelos mayores.
- Análisis de calidad de corpus: comparando CER y WER por página se pueden identificar páginas con mayor degradación (manchas, contraste deficiente) y priorizar su reetiquetado manual.

## Benchmarks y rendimiento

El autor reporta en la model card la evaluación sobre 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy):

| Conjunto | Líneas | Preprocesado | CER | WER |
|---|---|---|---|---|
| Dev (3 páginas) | 108 | Estirado de contraste, greedy | 0,0978 | 0,3367 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (5,3 millones de parámetros); en FP32 los pesos ocupan aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican en la información disponible; cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: no se documentan en la información disponible; al publicarse en safetensors, el despliegue habitual sería con PyTorch y un pipeline de inferencia propio. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje y no a CRNN/CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (ni dentro de la serie `exp42` ni de otros proyectos de OCR histórico). Los metadatos del Hub no incluyen referencias a alternativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-pinkasadapt` | 5.329.926 | no aplica (OCR de línea) | CER 0,0978 / WER 0,3367 en dev | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Otros modelos de OCR histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; esto limita su uso en productos o servicios comerciales.
- Ámbito muy restringido: entrenado sobre 564 líneas de 18 páginas del corpus Pinkas; la generalización a otros manuscritos, escribas o idiomas no está demostrada.
- WER elevado (0,3367) pese al CER moderado (0,0978): indica errores frecuentes a nivel de palabra que requieren revisión humana antes de publicar transcripciones.
- Riesgo de alucinación y errores de sustitución propios de la decodificación CTC greedy; no se documenta búsqueda con modelo de lenguaje ni corrección posterior.
- Preprocesado sensible: la evaluación de desarrollo usa estirado de contraste, por lo que el rendimiento puede degradarse con imágenes sin ese tratamiento.
- Sin metadatos de idioma declarados en el Hub; la documentación solo indica el dominio Pinkas.
- Descargas y likes en el Hub: 0 en el momento de la consulta; no hay evidencia de adopción ni mantenimiento continuado.
- Tamaño del repo reportado de 0.0 GB en los metadatos del Hub, lo que sugiere que los artefactos pueden no estar completos o que el cálculo del tamaño no refleja los ficheros reales; conviene verificarlo antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-pinkasadapt
- Modelo base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
