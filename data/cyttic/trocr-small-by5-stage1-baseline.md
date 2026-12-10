# cyttic/trocr-small-BY5-stage1-baseline

## Resumen

trocr-small-BY5-stage1-baseline es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (VisionEncoderDecoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino del checkpoint cyttic/trocr-hebrew-small-untrained, un modelo TrOCR "small" sin entrenar orientado al alfabeto hebreo, y representa una etapa inicial (stage1) de un pipeline de entrenamiento por fases cuyo objetivo parece ser la transcripción de texto manuscrito o impreso en hebreo.

El modelo tiene 235 millones de parámetros, emplea una licencia MIT y se distribuye en formato safetensors a través de la librería transformers. Su pipeline declarado es image-text-to-text, es decir, recibe una imagen y genera la secuencia de texto correspondiente. El repositorio ocupa 2,8 GB, lo que incluye los pesos y los artefactos del entrenador.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint intermedio de un proyecto de OCR en hebreo, un idioma con recursos limitados en comparación con el inglés; por otro, sus métricas de evaluación (CER de 0,7764 y WER de 1,2183) indican que el modelo todavía no es funcional para producción y debe considerarse un punto de partida dentro de un entrenamiento más amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (TrOCR, encoder de visión + decoder transformer de texto) |
| Parametros totales | 235.097.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo base está orientado al hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a TrOCR en configuración "small", implementada mediante `VisionEncoderDecoderModel` de la librería transformers. TrOCR combina un encoder de imágenes tipo ViT (Vision Transformer) que procesa la imagen del texto y un decoder autorregresivo de tipo transformer que genera la secuencia de caracteres o tokens. En este caso el checkpoint parte de un modelo "untrained" específico para hebreo, lo que sugiere que el vocabulario y la configuración del decoder están adaptados a ese alfabeto.

El entrenamiento se realizó durante una única época (1.0) con 15.500 pasos, batch total de 16 (batch de 8 con 2 pasos de acumulación de gradiente), learning rate de 5e-05 con scheduler lineal y 1.550 pasos de warmup, optimizador AdamW fused y precisión mixta nativa (AMP). La model card no especifica la composición del dataset de entrenamiento ni el número de tokens o imágenes utilizadas. El nombre "BY5-stage1" sugiere una primera fase de un entrenamiento por etapas, probablemente seguida de fases posteriores de refinamiento.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes que contienen texto, generando la transcripción como secuencia de texto.
- Arquitectura encoder-decoder de visión a texto, adecuada para líneas o regiones de texto recortadas.
- Orientación al alfabeto hebreo por herencia del modelo base (trocr-hebrew-small-untrained).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el modelo está especializado en hebreo.
- Modo thinking, visión general, audio: no disponible (solo transcripción de texto en imagen).

## Casos de uso

- Investigación en OCR de hebreo: el checkpoint sirve como punto de partida o baseline para experimentos de ajuste fino sobre TrOCR en hebreo, dado que parte de un modelo base específico para ese alfabeto.
- Reproducción de experimentos: al documentar hiperparámetros completos (learning rate, warmup, batch, épocas), permite reproducir la etapa 1 de un pipeline de entrenamiento por fases.
- Evaluación comparativa de arquitecturas OCR: útil como referencia "small" frente a modelos TrOCR base o large en tareas de reconocimiento de texto hebreo.
- Desarrollo de pipelines de digitalización de documentos: potencialmente integrable en flujos de escaneo de manuscritos o impresos en hebreo, siempre que se complete el entrenamiento en fases posteriores.
- Extracción de texto en imágenes para tareas de indexación o búsqueda: una vez refinado, podría alimentar sistemas de búsqueda sobre corpus escaneados en hebreo.
- Base para destilación o adaptación a dominios específicos: al ser un modelo pequeño (235 M de parámetros), es manejable para ajustes finos en dominios concretos (formularios, manuscritos históricos).

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 6,0938 |
| CER (Character Error Rate) | 0,7764 |
| WER (Word Error Rate) | 1,2183 |

Evolución durante el entrenamiento (extracto):

| Epoca | Paso | Validation loss | CER | WER |
|---|---|---|---|---|
| 0,1290 | 2000 | 6,5431 | 0,8336 | 1,3404 |
| 0,5161 | 8000 | 6,1883 | 0,7629 | 1,1179 |
| 1,0 | 15500 | 6,0938 | 0,7764 | 1,2183 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 235 M de parámetros en fp32, los pesos ocupan aproximadamente 0,94 GB; en fp16, unos 0,47 GB. La VRAM total necesaria depende del tamaño de las imágenes de entrada y del batch, pero se estima por debajo de 2-4 GB en fp16 para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomiendan RTX 3060/4060 o superiores para comodidad. Para entrenamiento, se emplearon GPUs con AMP nativo (no se especifica el modelo exacto).
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060, etc.).
- Opciones de despliegue: transformers con PyTorch (soporte nativo de `VisionEncoderDecoderModel`); exportación a ONNX o TensorRT posible, aunque no documentada. No hay pesos GGUF publicados, por lo que llama.cpp/Ollama no están soportados de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cyttic/trocr-small-BY5-stage1-baseline | 235 M | no disponible | MIT | Hugging Face | Checkpoint intermedio, CER 0,7764 |
| microsoft/trocr-small-printed | ~62 M (encoder+decoder small) | no disponible | MIT | Hugging Face | TrOCR small original, inglés impreso |
| microsoft/trocr-base-printed | ~334 M | no disponible | MIT | Hugging Face | TrOCR base, inglés impreso |
| microsoft/trocr-large-printed | ~558 M | no disponible | MIT | Hugging Face | TrOCR large, mayor precisión en inglés |

La comparación con los TrOCR originales de Microsoft es la más directa por arquitectura; sin embargo, este checkpoint está especializado en hebreo y se encuentra en una fase temprana de entrenamiento, por lo que su rendimiento no es directamente comparable con los modelos publicados por Microsoft, que están entrenados y evaluados en inglés.

## Limitaciones y advertencias

- Rendimiento insuficiente para producción: CER de 0,7764 y WER de 1,2183 indican que más de la mitad de los caracteres se reconocen incorrectamente; el modelo no es utilizable tal cual.
- Checkpoint intermedio: el nombre "stage1-baseline" sugiere que forma parte de un pipeline por fases y no es un modelo final.
- Dataset de entrenamiento no documentado: la model card indica "unknown dataset" y "More information needed", lo que impide evaluar sesgos y cobertura.
- Idiomas: orientado al hebreo; no se documenta soporte para otros idiomas.
- Sesgos conocidos: no disponibles por falta de documentación.
- Riesgo de alucinación: en OCR, el decoder puede generar caracteres o palabras no presentes en la imagen, especialmente con un modelo poco entrenado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el origen de los datos de entrenamiento.
- Model card autogenerada: contiene secciones vacías y advertencias del propio Trainer, por lo que la información debe tratarse con cautela.
- Sin variantes cuantizadas publicadas: la integración en entornos de inferencia ligera (llama.cpp, Ollama) requeriría conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-stage1-baseline
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
- Paper de TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Repositorio oficial de TrOCR en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/trocr
- Modelos TrOCR de Microsoft: https://huggingface.co/microsoft/trocr-small-printed
