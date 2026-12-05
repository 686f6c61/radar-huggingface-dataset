# cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed44

## Resumen

El modelo `cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed44` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *Handwritten Text Recognition*) basado en un transformer de visión con cabeza CTC, desarrollado por el autor `cyttic` en el marco de una línea de experimentos denominada "exp42" centrada en el corpus histórico *Pinkas*. El modelo parte de un *finetune* del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` y se entrena con 564 líneas reales procedentes de 18 páginas del dataset Pinkas, aplicando aumentación de datos en tiempo de entrenamiento.

La relevancia de este modelo es acotada y muy específica: no es un modelo de lenguaje generalista ni un modelo multimodal de propósito amplio, sino un lector CTC especializado en la transcripción de manuscritos históricos del corpus Pinkas. Con 87,28 millones de parámetros y un tamaño de repositorio de 0,3 GB, está pensado para integrarse en pipelines de digitalización de archivos y humanidades digitales, no para tareas conversacionales.

Se trata de un artefacto de investigación reproducible (semilla 44, registro de entrenamiento y predicciones de validación incluidos en el repositorio), publicado bajo licencia MIT, lo que facilita su reutilización y auditoría por parte de otros grupos que trabajen en HTR sobre documentación histórica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión con cabeza CTC (lector de líneas manuscritas) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (orientado a escritura manuscrita histórica del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer de visión con decodificación CTC (*Connectionist Temporal Classification*), un esquema habitual en HTR porque permite alinear secuencias de imagen de línea con transcripciones sin necesidad de segmentación a nivel de carácter. El checkpoint se obtiene por *finetune* del modelo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`, que actúa como punto de partida preentrenado dentro de la misma familia experimental.

El entrenamiento se realizó sobre 564 líneas reales extraídas de 18 páginas del corpus Pinkas, con aumentación de datos activada mediante el módulo `exp42_pinkas/pinkas_augment.py`. La ejecución corresponde a la semilla 44 del experimento `vit_p3augft_aug_k18_s44`. El repositorio incluye el registro de entrenamiento, el fichero `results.json` y las predicciones de validación (`dev_predictions.tsv`), lo que permite reproducir y auditar el proceso. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de línea sobre documentos históricos del corpus Pinkas.
- Transcripción de secuencias de texto a partir de imágenes de línea, con salida alineada mediante CTC.
- Aumentación de datos en entrenamiento para mejorar la robustez frente a variaciones de trazo y contraste.
- Evaluación cuantitativa mediante CER (*Character Error Rate*) y WER (*Word Error Rate*).
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen.
- No se documentan capacidades multilingües explícitas.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite convertir imágenes de páginas en texto indexable para catálogos y buscadores de archivo.
- Humanidades digitales e investigación histórica: investigadores pueden obtener transcripciones preliminares de documentos hebreos históricos y revisarlas manualmente, reduciendo el coste de transcripción manual.
- *Pipeline* de HTR en producción documental: al ser un modelo CTC de 87 M de parámetros, puede ejecutarse en lote sobre colecciones de imágenes y generar transcripciones con métricas de error conocidas (CER 0,1690 en validación).
- Control de calidad y evaluación de modelos HTR: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que lo hace útil como referencia reproducible para comparar variantes de aumentación o *finetune*.
- Investigación en aumentación de datos: el módulo `pinkas_augment.py` y la semilla fija permiten estudiar el impacto de la aumentación en el rendimiento de un lector CTC.
- Prototipado académico: por su tamaño reducido (0,3 GB) y licencia MIT, es adecuado para experimentos en entornos con recursos limitados y para su integración en cuadernos de investigación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de validación del propio autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1690 | 3 páginas de dev (108 líneas, contraste ajustado, decodificación greedy) |
| WER | 0,5276 | 3 páginas de dev (108 líneas, contraste ajustado, decodificación greedy) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87 M de parámetros, ~0,35 GB en fp32), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090 o A100 son más que suficientes y permiten procesar lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo actual e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de visión con cabeza CTC, requeriría un *wrapper* propio (por ejemplo, PyTorch + Transformers o un servidor de inferencia personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed44 | 87,28 M | no disponible | CER 0,1690 / WER 0,5276 en dev | MIT | Hugging Face |
| cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR del corpus Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base del que deriva.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado sobre un corpus muy reducido (564 líneas de 18 páginas) y su generalización a otros manuscritos o dominios no está documentada.
- Riesgo de sobreajuste: el conjunto de validación es de solo 3 páginas (108 líneas), por lo que las métricas tienen alta varianza y deben interpretarse con cautela.
- WER elevado: un WER de 0,5276 indica que aproximadamente la mitad de las palabras presentan errores, lo que limita su uso directo en producción sin revisión humana.
- Sesgos conocidos: no documentados, pero al derivar de un corpus histórico concreto puede heredar sesgos de estilo, caligrafía y convenciones del corpus Pinkas.
- Riesgo de alucinación: en modelos CTC el riesgo se manifiesta como sustituciones o inserciones de caracteres, no como texto inventado libre; aun así, la salida requiere verificación.
- Limitaciones de idioma y contexto: no se documentan idiomas soportados ni longitud de contexto; el modelo está orientado a escritura manuscrita histórica.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas, Zenodo 2019, CC-BY-4.0) impone obligaciones de atribución que deben respetarse.
- Caveat para producción: no se documentan cuantizaciones, formatos de despliegue ni integraciones con servidores de inferencia estándar, por lo que la puesta en producción requiere trabajo de ingeniería adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.
