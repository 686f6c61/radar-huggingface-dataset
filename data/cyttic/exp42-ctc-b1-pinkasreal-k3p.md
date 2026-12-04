# cyttic/exp42-ctc-b1-pinkasreal-k3p

## Resumen

exp42-ctc-b1-pinkasreal-k3p es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HTR) publicado por el usuario cyttic en Hugging Face. Se trata de un lector CTC basado en arquitectura ViT (Vision Transformer) entrenado para transcribir líneas de texto manuscrito del dataset Pinkas, un corpus de manuscritos hebreos históricos procedentes de libros de registro comunitarios (pinkasim). El modelo se ha afinado "from scratch" sobre 83 líneas reales del corpus, en la ejecución identificada como `b1_k3_s42` con semilla 42.

El modelo forma parte de una serie de experimentos piloto (exp42) orientados a evaluar la viabilidad de un lector CTC con backbone ViT sobre datos históricos manuscritos. Con cerca de 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para experimentación e investigación más que para producción. Su relevancia radica en el dominio tan específico: la transcripción automática de manuscritos hebreos históricos, un área con escasez de modelos públicos y donde los enfoques CTC sobre ViT empiezan a explorarse.

Los resultados publicados por el autor son modestos: CER de 0,5668 y WER de 1,0283 sobre las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy). Estos valores indican que el modelo está en una fase temprana de desarrollo y que su utilidad práctica directa es limitada, aunque sirve como base reproducible para experimentos posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo ViT con una cabeza de decodificación CTC (Connectionist Temporal Classification), un esquema habitual en reconocimiento de texto manuscrito porque permite alinear secuencias de imagen y texto sin segmentación explícita a nivel de carácter. El autor lo describe como "vit CTC reader", es decir, un lector de líneas de texto basado en Vision Transformer y CTC. No se dispone de detalles sobre el número de capas, dimensión oculta, número de cabezas de atención ni resolución de entrada.

El entrenamiento se realizó "from scratch" (sin inicialización desde un checkpoint previo) con semilla 42, sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo aumentación de datos más allá del estiramiento de contraste aplicado en la evaluación. Tampoco se documenta el uso de RLHF, DPO ni ninguna técnica de alineación, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea sobre imágenes de manuscritos del corpus Pinkas.
- Decodificación CTC greedy, tal como se emplea en la evaluación publicada.
- Procesamiento de imágenes con contraste estirado (contrast-stretched), condición bajo la cual se obtuvieron las métricas reportadas.
- Entrenamiento y evaluación reproducibles: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.
- No se documenta soporte multilingüe explícito; el dominio es manuscrito hebreo histórico.

## Casos de uso

- Investigación en HTR sobre manuscritos hebreos históricos: el modelo sirve como línea base reproducible para comparar arquitecturas ViT+CTC sobre el corpus Pinkas, gracias a que el autor publica predicciones de desarrollo y log de entrenamiento.
- Reproducción de experimentos: al incluir `results.json` y `dev_predictions.tsv`, permite verificar el CER/WER reportado y servir de punto de partida para réplicas con otras semillas o configuraciones.
- Fine-tuning sobre subconjuntos del Pinkas: con 87 M de parámetros y pesos en safetensors, es viable ajustarlo en una GPU de consumo para dominios documentales similares.
- Docencia y divulgación: ejemplo compacto de pipeline OCR con CTC y Vision Transformer, útil para explicar alineamiento CTC y evaluación CER/WER en clases o talleres.
- Prototipado de digitalización de archivos comunitarios: como prueba de concepto para evaluar si un lector CTC puede asistir en la transcripción de registros históricos, siempre con revisión humana dado el CER superior al 50 %.
- Generación de datos sintéticos o aumentados: las predicciones del modelo pueden emplearse para estudiar errores sistemáticos del OCR en escritura hebrea histórica y diseñar estrategias de corrección.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,5668 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 1,0283 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo coherente con la naturaleza de un modelo OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en fp32, los pesos ocupan aproximadamente 0,35 GB; en fp16, unos 0,17 GB. La VRAM total dependerá del tamaño de las imágenes de entrada y del batch, pero debería mantenerse por debajo de 2-4 GB en configuraciones habituales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para fine-tuning se recomienda una RTX 3060/4060 o superior.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: al ser un modelo ViT+CTC, requiere un pipeline personalizado (por ejemplo, con PyTorch y `transformers` o código propio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k3p | 87,3 M | no disponible | CER 0,5668 / WER 1,0283 (dev) | MIT | Hugging Face |
| Otros modelos HTR sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | no disponible para Pinkas | MIT | Hugging Face |
| Modelos OCR genericos (p. ej., Donut) | ~200 M | no aplica | no disponible para Pinkas | MIT | Hugging Face |

No se dispone de comparativas publicadas con modelos equivalentes sobre el mismo corpus Pinkas en la información proporcionada. Las alternativas genéricas como TrOCR o Donut no están entrenadas específicamente para manuscrito hebreo histórico, por lo que su comparación directa requeriría evaluación adicional.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,5668 y WER de 1,0283 indican que más de la mitad de los caracteres se transcriben incorrectamente en el conjunto de desarrollo; no es apto para producción sin revisión humana.
- Entrenamiento sobre muy pocos datos: solo 83 líneas reales de 3 páginas, lo que limita la generalización a otras páginas, estilos de escritura o condiciones de imagen.
- Dependencia del preprocesado: las métricas se obtuvieron con contraste estirado; el rendimiento puede degradarse con imágenes sin ese tratamiento.
- Sesgos y dominio: el modelo está especializado en manuscritos hebreos del corpus Pinkas; no se documenta comportamiento en otros idiomas o sistemas de escritura.
- Riesgo de alucinación: en OCR, el equivalente son transcripciones plausibles pero incorrectas; con CER superior al 50 %, este riesgo es alto.
- Licencia MIT: permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución al redistribuir datos derivados.
- Sin documentación de cuantizaciones ni de pipelines de despliegue estándar; requiere integración manual.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k3p
- Dataset Pinkas (Zenodo, 2019): referencia citada por el autor, Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, CC-BY-4.0 (no se proporciona URL directa en la información disponible).
