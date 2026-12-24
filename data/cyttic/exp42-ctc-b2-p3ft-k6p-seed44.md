# cyttic/exp42-ctc-b2-p3ft-k6p-seed44

## Resumen

`cyttic/exp42-ctc-b2-p3ft-k6p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura hebrea manuscrita histórica, concretamente para líneas de manuscritos del corpus Pinkas. Lo publica el usuario `cyttic` como parte de una serie experimental denominada "exp42" y se corresponde con el run `b2_k6_s44`, un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` con seed 44 y 136 líneas reales del conjunto Pinkas.

El modelo emplea un esquema de lectura CTC (Connectionist Temporal Classification) sobre secuencias de líneas, con el objetivo de transcribir texto manuscrito sin necesidad de segmentación explícita a nivel de carácter. Cuenta con 87.279.756 parámetros según los metadatos del Hub y un repositorio de 0,3 GB en formato safetensors.

Su relevancia es acotada pero específica: se trata de un experimento reproducible y documentado (incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento) orientado a la investigación en transcripción de manuscritos históricos en hebreo, un nicho con pocos modelos públicos y con datos de referencia escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC reader sobre líneas (arquitectura interna no detallada en la model card) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE según la documentación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin indicación de cuantizaciones publicadas) |
| Idiomas soportados | no disponibles como etiqueta Hub; el dominio del entrenamiento es hebreo manuscrito histórico |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", lo que sugiere un Vision Transformer como encoder y un cabezal de decodificación CTC. El entrenamiento parte de un modelo previo (`cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`) y se ajusta con 136 líneas reales de Pinkas correspondientes a 6 páginas de adaptación, con seed 44. No se detallan la profundidad, el número de cabezales, el tamaño de los parches de imagen ni la longitud máxima de secuencia.

Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se indica el número de tokens de texto de entrenamiento (no aplica en la misma medida a un modelo de visión), ni el uso de RLHF o DPO, que no figuran en la documentación. Tampoco se describe ninguna innovación técnica adicional más allá del propio esquema CTC y del ajuste fino desde un checkpoint previo de la misma serie.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre líneas de página de manuscritos históricos del corpus Pinkas.
- Decodificación CTC codiciosa (greedy) documentada para la evaluación en el conjunto de desarrollo.
- Transcripción de líneas de 6 páginas de adaptación del mencionado corpus.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del dominio hebreo del dataset de entrenamiento.
- No se documentan modos especiales (thinking, visión general, audio) distintos del reconocimiento de imagen de línea.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir líneas de páginas escaneadas del corpus Pinkas sin segmentación manual de caracteres, gracias a la decodificación CTC.
- Investigación en humanidades digitales: investigadores que trabajen con el Pinkas Dataset pueden evaluar y comparar variantes del pipeline exp42 usando los ficheros `results.json` y `dev_predictions.tsv` publicados junto al modelo.
- Reproducción experimental: el run incluye seed fija (44) y log de entrenamiento, lo que facilita la replicación de resultados en entornos de investigación.
- Punto de partida para ajustes finos: al ser un checkpoint de la serie exp42 derivado de un modelo entrenado con datos generados (llmgen), puede servir como base para adaptar el lector a otros lotes de líneas reales del mismo corpus.
- Evaluación de técnicas de contraste en preprocesado: la model card indica que la evaluación en desarrollo se realizó con "contrast-stretched", lo que permite estudiar el efecto del preprocesado de imagen en el CER/WER.
- Línea base en proyectos de OCR histórico en hebreo: con un CER de 0,3253 y un WER de 0,8436 en desarrollo, resulta útil como referencia cuantitativa para medir mejoras de modelos posteriores.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de validación (dev):

| Conjunto | Páginas | Líneas | Decodificación | Preprocesado | CER | WER |
|---|---|---|---|---|---|---|
| Dev | 3 | 108 | Greedy | Contrast-stretched | 0.3253 | 0.8436 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB y el modelo tiene 87,3 M de parámetros, por lo que la inferencia cabe holgadamente en GPU de consumo.
- Estimación de memoria para pesos en fp32: en torno a 350 MB; en fp16/bf16, unos 175 MB. La VRAM total dependerá del tamaño de las imágenes de entrada y del tamaño de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficientes; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan despliegues específicos (vLLM, llama.cpp, Ollama, TGI) ni el modelo está preparado aparentemente para esos ecosistemas, al tratarse de un modelo de visión con cabezal CTC. La carga puede hacerse con `transformers` u otras librerías de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b2-p3ft-k6p-seed44` | 87,3 M | no disponible | Dev CER 0,3253 / WER 0,8436 | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` | no disponible | no disponible | no disponible en esta información | no disponible | Hugging Face (checkpoint base citado) |
| Otros modelos de OCR histórico para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables fuera de la propia serie exp42.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia.
- El rendimiento en desarrollo es bajo en términos absolutos: WER de 0,8436 y CER de 0,3253 sobre 108 líneas, lo que indica que la transcripción aún requiere corrección humana en la mayoría de casos.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y procede del mismo corpus que el ajuste, por lo que no hay evidencia de generalización a otros manuscritos o dominios.
- No se documentan idiomas oficialmente soportados ni sesgos; el dominio es exclusivamente hebreo manuscrito histórico.
- No hay datos sobre alucinación en sentido estricto, pero en un modelo CTC los errores se manifiestan como sustituciones, inserciones y eliminaciones de caracteres, con riesgo de transcripciones incorrectas en glifos ambiguos.
- El pipeline del Hub no está definido ("Pipeline: no disponible"), lo que puede complicar la carga automática en `transformers`.
- La model card no detalla la arquitectura exacta ni los hiperparámetros de entrenamiento, lo que limita la reproducibilidad fina.
- El modelo ha sido ajustado con solo 136 líneas reales; el riesgo de sobreajuste a esas páginas es elevado.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k6p-seed44
- Checkpoint base citado en la model card: `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`
- Dataset de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
