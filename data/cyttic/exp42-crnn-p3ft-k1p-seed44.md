# cyttic/exp42-crnn-p3ft-k1p-seed44

## Resumen

`exp42-crnn-p3ft-k1p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HWR/OCR) desarrollado por el usuario `cyttic` en el marco del proyecto experimental "Pinkas pilot (exp42)". Se trata de un modelo CRNN (red neuronal convolucional recurrente) con decodificación CTC, entrenado específicamente para leer líneas de texto manuscrito del conjunto de datos Pinkas (documentos históricos en hebreo), no para generación de lenguaje.

El modelo es un ajuste fino (fine-tune) del checkpoint `exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` con semilla 44, entrenado con 12 líneas reales del corpus Pinkas en una página de adaptación. Su relevancia es acotada: se trata de un experimento de investigación técnica en reconocimiento de texto manuscrito histórico, no un modelo de propósito general.

Cuenta con 5.329.926 parámetros y un tamaño de repositorio de 0.0 GB (archivo `model.safetensors`), y sus resultados de validación (CER 0.6067, WER 0.9843 sobre 3 páginas de desarrollo) indican un rendimiento de investigación exploratorio, aún lejos de uso productivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas en hebreo histórico) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red neuronal convolucional recurrente) con salida CTC para transcripción de líneas de texto manuscrito. Es un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`, ejecutado con semilla 44 y entrenado con 12 líneas reales del corpus Pinkas correspondientes a 1 página de adaptación.

El conjunto de datos de origen es el Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), compuesto por manuscritos históricos en hebreo. El repositorio incluye los archivos `model.safetensors`, `results.json`, `dev_predictions.tsv` y un registro de entrenamiento (`train log`). No se dispone de información sobre el número de tokens, composición detallada del dataset ni técnicas de alineación adicionales más allá del CTC estándar.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en hebreo histórico (corpus Pinkas).
- Decodificación greedy de secuencias con CTC.
- Generación de predicciones por línea, evaluadas frente a transcripciones de referencia (CER/WER).
- No se dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- Multilingüismo: no disponible; el modelo está especializado en hebreo histórico del corpus Pinkas.

## Casos de uso

- Investigación académica en reconocimiento de escritura manuscrita histórica: sirve como punto de partida para estudiar el efecto del ajuste fino con pocas muestras (few-shot) sobre líneas reales del corpus Pinkas.
- Digitalización de archivos históricos en hebreo: uso exploratorio para transcribir líneas de documentos Pinkas, evaluando previamente el CER/WER con datos propios.
- Reproducibilidad experimental: el repositorio incluye logs, predicciones y `results.json`, lo que permite reproducir el experimento `crnn_p3ft_k1_s44` con semilla 44.
- Benchmarking de modelos OCR/CRNN en escritura no latina: sirve como baseline débil frente al que comparar arquitecturas más recientes o preentrenados de mayor tamaño.
- Generación de datos etiquetados auxiliares: las predicciones (con CER ~0.60) pueden usarse para preetiquetado y revisión humana en pipelines de anotación.
- Estudio de técnicas de adaptación de dominio (fine-tune sobre una sola página): aporta evidencia sobre el sobreajuste y la degradación del modelo con pocas líneas reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.6067 |
| WER (Word Error Rate) | 0.9843 |
| Líneas evaluadas | 108 (3 páginas) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (5.3 M de parámetros); muy baja al ser un modelo CRNN de pequeño tamaño.
- GPU recomendadas: no se especifican; cabe en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) y en CPU para inferencia de una línea.
- Caben en consumer GPU: sí, en todas las GPU consumer actuales y en hardware embebido.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; requiere un entorno de inferencia propio compatible con la arquitectura CRNN/CTC del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3ft-k1p-seed44 | 5.329.926 | no disponible | CC-BY-NC-SA 4.0 | safetensors en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy limitado: CER 0.6067 y WER 0.9843 sobre datos de desarrollo; no apto para producción sin una fase de mejora significativa.
- Riesgo elevado de alucinación y errores de transcripción, especialmente en palabras completas (WER cercano al 100 %).
- Sesgo de dominio: entrenado exclusivamente sobre 12 líneas reales del corpus Pinkas; no generaliza a otros manuscritos, tipografías o idiomas.
- Idiomas no documentados más allá del hebreo histórico.
- Licencia CC-BY-NC-SA 4.0: uso comercial prohibido y obligación de compartir igual y atribuir al autor.
- Se trata de un experimento piloto (exp42) sin pipeline de inferencia documentado; el repo no incluye código de despliegue ni configuración de cuantización.
- Sin información sobre composición del dataset, régimen de entrenamiento o métricas por página; la validez estadística de la evaluación (3 páginas) es muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k1p-seed44
- Modelo base: cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k (referenciado en la model card)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), referenciado en la model card; enlace directo no disponible en la información proporcionada.
