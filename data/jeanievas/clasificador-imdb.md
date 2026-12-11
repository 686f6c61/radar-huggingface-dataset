# Jeanievas/clasificador-imdb

## Resumen

`Jeanievas/clasificador-imdb` es un modelo de clasificación de texto obtenido mediante fine-tuning del checkpoint `mrm8488/electricidad-base-discriminator`, un ELECTRA base preentrenado en castellano. El autor lo publica bajo el pipeline `text-classification` de Transformers y lo orienta, por el nombre, a la clasificación de reseñas de IMDb, aunque la model card no documenta el conjunto de datos de entrenamiento ni el etiquetado utilizado.

El modelo cuenta con 109.852.418 parámetros y se distribuye en formato safetensors dentro de un repositorio de 1,0 GB. La información publicada es mínima: la model card es la generada automáticamente por el `Trainer` de Hugging Face y no ha sido completada con descripción, usos previstos ni detalles del corpus.

El dato más relevante es que los resultados declarados por el autor son prácticamente equivalentes a una clasificación aleatoria binaria: accuracy de 0,4965 y pérdida de validación de 0,6931 durante las tres épocas de entrenamiento. Esto sugiere que el ajuste no llegó a converger o que el etiquetado de los datos presentaba problemas. Cualquier uso en producción debería ir precedido de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder con preentrenamiento tipo discriminador) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (el modelo base es de castellano, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es ELECTRA, un transformer encoder entrenado con una tarea de detección de tokens sustituidos: un generador propone tokens plausibles y un discriminador aprende a distinguir los originales de los reemplazados. El checkpoint base, `mrm8488/electricidad-base-discriminator`, es la variante discriminadora de ELECTRA base adaptada al castellano. Sobre ella, este modelo añade una cabeza de clasificación de secuencias.

El fine-tuning se realizó durante 3 épocas con learning rate 5e-5, batch size de 8 en entrenamiento y evaluación, semilla 42, optimizador AdamW (variante `ADAMW_TORCH_FUSED`) y scheduler lineal. El conjunto de datos de entrenamiento no se especifica en la model card (aparece como `None`). No se documenta RLHF, DPO ni ninguna técnica de alineación adicional. Las versiones de framework declaradas son Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: devuelve etiquetas y puntuaciones para una secuencia de entrada mediante la cabeza de clasificación.
- Especialización nominal en reseñas de IMDb, según el nombre del modelo, aunque no se documenta el esquema de etiquetas.
- Procesamiento de texto en castellano heredado del modelo base (no confirmado explícitamente en la model card).
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingües más allá del posible sesgo hacia el castellano del checkpoint base.

## Casos de uso

- Clasificación de reseñas de cine o productos en castellano: el modelo puede recibir una reseña y devolver una etiqueta binaria o multiclase, siempre que se valide antes el esquema de etiquetas y la calidad real del ajuste, dado el accuracy declarado cercano al azar.
- Filtrado de opiniones en pipelines de moderación: útil como primer paso para separar comentarios positivos y negativos en foros o tiendas, combinado con un umbral de confianza y revisión humana.
- Etiquetado asistido de corpus: puede emplearse para preanotar grandes volúmenes de reseñas y reducir el coste de anotación manual, con revisión posterior por anotadores.
- Análisis de sentimiento en encuestas abiertas: clasificación rápida de respuestas textuales cortas en castellano dentro de un proceso de análisis de satisfacción.
- Prototipado de clasificadores de texto: sirve como punto de partida para fine-tuning adicional sobre dominios específicos, aprovechando que el checkpoint base ya está adaptado al castellano.
- Experimentación académica con ELECTRA: útil para reproducir pipelines de clasificación con Transformers y comparar el comportamiento de un ELECTRA base frente a otros encoders.
- Detección de reseñas potencialmente problemáticas: como componente de un sistema de triaje que derive casos dudosos a revisión manual, sin tomar decisiones automáticas por el bajo rendimiento declarado.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card para el conjunto de evaluación, sin especificar el corpus:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,6931 |
| Accuracy (validacion) | 0,4965 |

Evolución durante el entrenamiento:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1 | 3750 | 0,6958 | 0,6931 | 0,5035 |
| 2 | 7500 | 0,6941 | 0,6942 | 0,4965 |
| 3 | 11250 | 0,6936 | 0,6931 | 0,4965 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El `model-index` de la model card está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 440 MB solo para pesos (109,85 M de parámetros × 4 bytes), más memoria para activaciones y tokenización; en la práctica, menos de 1 GB en total para secuencias cortas.
- VRAM estimada en fp16 o bf16: alrededor de 220 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar el modelo con holgura. Para lotes grandes, una A10G o L4 permiten mayor throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference (TGI) para clasificación, o exportación a ONNX. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeanievas/clasificador-imdb | 109,85 M | no disponible | Accuracy 0,4965 (validacion) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |
| RoBERTa-base BNE (Plan TL) | ~125 M | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |

La comparación se limita a la categoría de encoders base en castellano. No se dispone de resultados de benchmarks comparables publicados para este modelo ni para los alternativos en la información proporcionada.

## Limitaciones y advertencias

- El accuracy declarado (0,4965) es compatible con una clasificación aleatoria en un problema binario; el modelo no demuestra haber aprendido la tarea.
- La pérdida de validación se mantiene en torno a 0,6931 durante las tres épocas, lo que indica ausencia de convergencia o un problema en los datos o el etiquetado.
- La model card no documenta el conjunto de datos, el esquema de etiquetas ni el proceso de anotación, lo que impide reproducir el entrenamiento.
- No se declara licencia, por lo que el uso comercial queda en una situación jurídica indeterminada.
- No se declaran idiomas soportados; el comportamiento en textos que no sean castellano es incierto.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de predicciones erróneas con alta confianza aparente.
- No se han documentado sesgos; al desconocerse los datos de entrenamiento, no es posible evaluarlos.
- El repositorio tiene un tamaño de 1,0 GB para un modelo de 110 M de parámetros, lo que sugiere que puede contener checkpoints intermedios o artefactos adicionales.
- No recomendado para producción sin una evaluación previa sobre un conjunto de validación propio y, preferiblemente, un reentrenamiento con datos y esquema de etiquetas documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeanievas/clasificador-imdb
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
