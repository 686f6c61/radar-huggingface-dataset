# cyttic/trocr-bigram1-BY

## Resumen

trocr-bigram1-BY es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Transformer encoder-decoder para imagen-a-texto), publicado por el usuario cyttic en Hugging Face. Se trata de un fine-tuning del checkpoint cyttic/exp2-frozen-benyehuda-cont, que a su vez parece derivar de un modelo TrOCR preentrenado orientado a texto hebreo (la referencia "benyehuda" apunta al corpus Ben-Yehuda de hebreo). El modelo resuelve la transcripción de imágenes de texto a secuencia de caracteres, con un total de 299.495.168 parámetros.

La relevancia de esta ficha es acotada: el modelo tiene 12 descargas, cero likes, una model card autogenerada por el Trainer de Hugging Face sin descripción de datos de entrenamiento ni usos previstos, y resultados de benchmark vacíos en el model-index. Los únicos datos de rendimiento son las métricas de validación registradas durante el entrenamiento (CER 0,0292 y WER 0,0855 sobre el conjunto de evaluación del autor), que no son comparables directamente con benchmarks públicos de OCR al no especificarse el dataset.

Por tanto, debe considerarse un checkpoint experimental de investigación más que un modelo listo para producción. Su interés principal es como ejemplo de fine-tuning de TrOCR con congelación parcial de capas (el nombre del modelo base sugiere "frozen") sobre un corpus hebreo, con licencia MIT que permite reutilización comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): encoder de visión tipo ViT + decoder Transformer autorregresivo |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud máxima de secuencia del decoder, no declarada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (el nombre del modelo base sugiere hebreo; no se declara explícitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder en el que un encoder de visión tipo Vision Transformer procesa la imagen de entrada y un decoder Transformer autorregresivo genera la secuencia de tokens de texto. Con 299,5 millones de parámetros, el tamaño es coherente con la variante TrOCR-base. El checkpoint del que parte, cyttic/exp2-frozen-benyehuda-cont, indica una continuación de entrenamiento sobre un modelo previo con capas congeladas, probablemente el encoder de visión, práctica habitual para adaptar TrOCR a un alfabeto y un dominio concretos sin destruir las representaciones visuales preentrenadas.

Los hiperparámetros de entrenamiento sí están documentados: learning rate 2e-5 con scheduler lineal y 4.650 pasos de warmup, batch total de 16 (batch de 8 con 2 pasos de acumulación de gradiente), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, semilla 42 y 3 épocas completas, lo que equivale a 46.500 pasos. El conjunto de datos de entrenamiento no se especifica ("unknown dataset" en la model card), aunque la progresión de las métricas muestra una curva de aprendizaje estable y sin signos claros de sobreajuste: la pérdida de validación desciende de 1,7186 en el paso 2.000 a 0,5721 en el paso 46.500, y el CER baja de 0,1700 a 0,0292. No se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Reconocimiento óptico de caracteres: transcripción de imágenes de texto a secuencia de caracteres, tarea principal del modelo.
- Procesamiento imagen-a-texto en formato vision-encoder-decoder, compatible con la pipeline image-text-to-text de transformers.
- Entrenado para minimizar CER y WER, métricas propias de OCR, lo que orienta su uso a transcripción literal más que a comprensión semántica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; el linaje del modelo base apunta a hebreo, pero no se confirma en la model card.
- Capacidades especiales (modo thinking, visión general, audio): únicamente visión aplicada a OCR; no hay modo thinking ni audio.

## Casos de uso

- Digitalización de documentos históricos en hebreo: el linaje del modelo base (corpus Ben-Yehuda) y sus métricas de CER bajas en validación lo hacen candidato para transcribir textos escaneados de hebreo moderno temprano, siempre que se valide previamente sobre el corpus concreto.
- Extracción de texto en pipelines de archivo: integrado con la pipeline image-text-to-text de transformers, puede procesar lotes de imágenes de páginas y volcar la transcripción a un índice de búsqueda o a un repositorio documental.
- Preprocesamiento para OCR posterior con corrección lingüística: al ser un modelo seq2seq, su salida puede alimentar un modelo de lenguaje que corrija errores residuales; con CER del 2,92 % en validación, el margen de corrección necesaria es acotado en dominios similares al de entrenamiento.
- Base para fine-tuning específico de dominio: al tener licencia MIT y pesos en safetensors, sirve como punto de partida para adaptar OCR a tipografías, formularios o caligrafía concretos con un coste de entrenamiento moderado (299 M de parámetros).
- Investigación en adaptación de TrOCR con capas congeladas: el checkpoint documenta una receta reproducible (learning rate, warmup, épocas) útil para estudiar el efecto de congelar el encoder visual en tareas de OCR de alfabetos no latinos.
- Prototipado rápido en entornos con GPU de consumo: con 299 M de parámetros en fp32 (aproximadamente 1,2 GB de pesos), cabe en tarjetas de gama media y permite iterar sobre la pipeline sin infraestructura dedicada.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados (`results: []`). Los únicos datos disponibles son las métricas de validación registradas durante el entrenamiento, sobre un conjunto de evaluación no especificado:

| Metrica | Valor final (paso 46.500) |
|---|---|
| Loss de validacion | 0,5721 |
| CER | 0,0292 |
| WER | 0,0855 |

Evolución de las métricas a lo largo del entrenamiento (selección):

| Paso | Loss validacion | CER | WER |
|---|---|---|---|
| 2.000 | 1,7186 | 0,1700 | 0,3654 |
| 10.000 | 1,0734 | 0,0732 | 0,1948 |
| 20.000 | 0,7873 | 0,0430 | 0,1263 |
| 30.000 | 0,6481 | 0,0347 | 0,1012 |
| 40.000 | 0,5890 | 0,0306 | 0,0888 |
| 46.500 | 0,5721 | 0,0292 | 0,0855 |

No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible, y las métricas anteriores no son comparables con la literatura al desconocerse el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, más memoria de activaciones y del encoder de visión; en la práctica, entre 2 y 3 GB para lotes pequeños.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB de pesos; el cuello de botella real es la resolución de imagen de entrada y el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 (RTX 3050, RTX 4060, T4). Para entrenamiento o fine-tuning, se recomienda A100, H100 o RTX 4090 por el coste de memoria del encoder de visión con lotes mayores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas con 4 GB o más, incluidas GTX 1650 y superiores.
- Opciones de despliegue: transformers (pipeline image-text-to-text), vLLM no soporta de forma nativa esta arquitectura vision-encoder-decoder; llama.cpp y Ollama no ofrecen pesos GGUF publicados para este checkpoint. TGI requeriría conversión y verificación de compatibilidad.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-bigram1-BY | 299,5 M | No disponible | OCR imagen-a-texto | MIT | Hugging Face, 12 descargas |
| microsoft/trocr-base-printed | ~334 M | No disponible | OCR impreso en inglés | MIT | Hugging Face, ampliamente usado |
| microsoft/trocr-base-handwritten | ~334 M | No disponible | OCR manuscrito en inglés | MIT | Hugging Face, ampliamente usado |
| cyttic/exp2-frozen-benyehuda-cont | No disponible | No disponible | OCR (modelo base) | No disponible | Hugging Face |

La comparación con los TrOCR de Microsoft es la más pertinente por arquitectura y orden de magnitud de parámetros, pero no se dispone de métricas comunes para establecer una comparación de rendimiento rigurosa. El modelo base del autor no publica especificaciones en la información disponible.

## Limitaciones y advertencias

- Model card autogenerada por el Trainer y sin revisar: no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones, lo que impide evaluar su generalización.
- Las métricas CER y WER proceden de un conjunto de evaluación no identificado; no son comparables con benchmarks públicos de OCR ni garantizan el rendimiento en otros corpus.
- El idioma de trabajo no está declarado explícitamente. El linaje (benyehuda) sugiere hebreo, pero no se confirma; usarlo con alfabetos latinos o cirílicos probablemente produzca resultados degradados.
- Riesgo de alucinación en OCR: como todo modelo seq2seq, puede generar caracteres o palabras plausibles que no aparecen en la imagen, especialmente con imágenes de baja calidad, ruido o tipografías no vistas.
- Sesgos conocidos: no documentados; al desconocerse la composición del corpus de entrenamiento, no puede evaluarse el sesgo hacia tipografías, épocas o estilos concretos.
- Longitud de contexto del decoder no declarada: secuencias de texto muy largas pueden truncarse o degradarse.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales, pero el autor no ofrece garantías ni soporte.
- Madurez muy baja para producción: 12 descargas, cero likes, sin demo, sin paper y sin issues públicos; requiere validación propia antes de cualquier despliegue.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram1-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Perfil del autor: https://huggingface.co/cyttic
- Paper de TrOCR (TrOCR: Transformer-based Optical Character Recognition with Pre-trained Models): https://arxiv.org/abs/2109.10282
- Repositorio de referencia TrOCR en unilm: https://github.com/microsoft/unilm/tree/master/trocr
