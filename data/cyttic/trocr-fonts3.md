# cyttic/trocr-fonts3

## Resumen

trocr-fonts3 es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Transformer-based Optical Character Recognition), desarrollado por el usuario cyttic. Se trata de un ajuste fino (fine-tuning) del modelo cyttic/exp2-frozen-benyehuda-cont, que a su vez deriva de la familia TrOCR de Microsoft. El modelo resuelve la tarea de conversión de imágenes de texto a texto transcrito, es decir, image-to-text aplicado a OCR.

Con 299.495.168 parámetros (aproximadamente 300 millones), trocr-fonts3 se sitúa en la gama de modelos ligeros de OCR, lo que lo hace adecuado para despliegues con recursos moderados. La arquitectura es vision-encoder-decoder: un codificador de visión procesa la imagen y un decodificador de texto genera la transcripción. El repositorio ocupa 2,4 GB y los pesos están en formato safetensors.

El modelo es relevante para tareas de digitalización de documentos, extracción de texto de imágenes y pipelines de OCR donde se requiera un modelo de código abierto con licencia MIT. Sin embargo, la información pública disponible es limitada: la model card está generada automáticamente y no detalla el dataset de entrenamiento ni los idiomas soportados. Los resultados declarados en el conjunto de evaluación son loss 0.4888, CER 0.0260 y WER 0.0731.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

trocr-fonts3 emplea la arquitectura TrOCR, un modelo vision-encoder-decoder compuesto por un codificador de imágenes tipo ViT (Vision Transformer) y un decodificador de texto autorregresivo basado en transformer. El codificador procesa la imagen de entrada y el decodificador genera la secuencia de texto correspondiente. El modelo se inicializa desde cyttic/exp2-frozen-benyehuda-cont, un checkpoint intermedio del mismo autor, y se ajusta finamente sobre un dataset no especificado en la model card.

El entrenamiento se realizó durante 2 épocas con un total de 31.000 pasos, learning rate de 2e-05, batch size efectivo de 16 (batch 8 con 2 pasos de acumulación de gradiente), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con warmup del 10% y semilla 42. Se utilizaron Transformers 5.9.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2. No se detalla la composición del dataset de entrenamiento ni si hubo técnicas de RLHF o DPO, algo esperable en un modelo de OCR. La innovación principal es el ajuste fino sobre un checkpoint previo para mejorar la transcripción en un dominio específico (presumiblemente tipografías o fuentes concretas, dado el nombre "fonts3").

## Capacidades

- Reconocimiento óptico de caracteres (OCR): transcripción de imágenes de texto a texto plano.
- Conversión image-text-to-text: pipeline declarado en Hugging Face como image-text-to-text.
- Procesamiento de imágenes de documentos con tipografías específicas (el nombre "fonts3" sugiere entrenamiento sobre fuentes concretas).
- Generación de texto autorregresiva a partir de representaciones visuales.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se ha documentado modo thinking, visión general (más allá de OCR), audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir imágenes de texto impreso a texto editable, adecuado para archivos históricos o administrativos gracias a su naturaleza OCR especializada.
- Extracción de texto en pipelines de procesamiento documental: integrable en flujos que reciben imágenes (facturas, formularios, tickets) y necesitan texto estructurado, con un modelo ligero de 300M de parámetros que reduce costes de inferencia.
- Reconocimiento de tipografías específicas: dado el nombre "fonts3" y su ajuste fino, es adecuado para transcribir textos con fuentes concretas donde los OCR genéricos fallan.
- Automatización de entrada de datos: conversión de capturas o fotos de documentos a texto para sistemas de gestión, reduciendo la introducción manual.
- Preprocesamiento para búsqueda y indexación: generar transcripciones de imágenes de archivo para motores de búsqueda o sistemas de recuperación de información.
- Accesibilidad: convertir imágenes de texto en texto legible por lectores de pantalla o sistemas de síntesis de voz.
- Verificación de calidad en impresión: comparar el texto impreso capturado en imagen con el texto esperado mediante métricas CER/WER para detectar defectos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card corresponden al conjunto de evaluación interno, no a benchmarks estándar públicos. No se han publicado resultados de benchmarks en la información disponible (el model-index aparece vacío).

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0.4888 |
| CER (Character Error Rate) | 0.0260 |
| WER (Word Error Rate) | 0.0731 |

Evolución del entrenamiento (selección de hitos):

| Epoca | Paso | Validation loss | CER | WER |
|---|---|---|---|---|
| 0.1290 | 2000 | 1.8901 | 0.1587 | 0.3491 |
| 0.5161 | 8000 | 0.9302 | 0.0644 | 0.1624 |
| 1.0323 | 16000 | 0.6285 | 0.0370 | 0.1002 |
| 1.5484 | 24000 | 0.5245 | 0.0290 | 0.0801 |
| 2.0 | 31000 | 0.4888 | 0.0260 | 0.0731 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (300M parámetros × 4 bytes), más memoria para activaciones y el codificador de visión; en la práctica se recomienda al menos 4-6 GB.
- En fp16/bf16: aproximadamente 600 MB para pesos; con activaciones, 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes. Para alto throughput, A100 o H100 permiten procesar lotes grandes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: transformers (pipeline image-text-to-text), endpoints compatibles (tag endpoints_compatible), TGI; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trocr-fonts3 | 299M | no disponible | MIT | Hugging Face |
| TrOCR base (Microsoft) | ~334M | no disponible | MIT | Hugging Face |
| TrOCR large (Microsoft) | ~558M | no disponible | MIT | Hugging Face |
| Donut (Clova AI) | ~200M | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados para trocr-fonts3 frente a estas alternativas en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas soportados ni los usos previstos, lo que dificulta evaluar su generalización.
- Riesgo de alucinación: como modelo generativo autorregresivo, puede producir texto plausible pero incorrecto en imágenes de baja calidad o con tipografías no vistas.
- El ajuste fino sobre "fonts3" sugiere especialización en fuentes concretas; el rendimiento puede degradarse en tipografías, idiomas o dominios distintos a los del entrenamiento.
- No se especifican los idiomas soportados; no asumir multilingüismo.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del modelo base cyttic/exp2-frozen-benyehuda-cont y de la familia TrOCR original.
- Solo 15 descargas y 0 likes: modelo con validación comunitaria mínima; no hay evidencia de uso en producción.
- No se documentan limitaciones de contexto ni restricciones de longitud de imagen/texto.
- Para producción, se recomienda evaluar CER/WER en el dominio objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-fonts3
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Paper TrOCR (Microsoft): https://arxiv.org/abs/2109.10282
- Repositorio TrOCR en transformers: https://huggingface.co/docs/transformers/model_doc/trocr
- Repositorio Donut (comparativa): https://huggingface.co/docs/transformers/model_doc/donut
