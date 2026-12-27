# Abishek92004/whisper-small-hindi-ft

## Resumen

`whisper-small-hindi-ft` es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla `openai/whisper-small`, publicado por el usuario de Hugging Face Abishek92004. El modelo está orientado a la transcripción de voz, presumiblemente en hindi según indica su nombre, aunque la model card no documenta la composición del conjunto de datos de entrenamiento ni los idiomas soportados. Se distribuye en formato safetensors y es compatible con la librería `transformers` y con los endpoints de Hugging Face.

El modelo cuenta con 241.734.912 parámetros y se deriva del checkpoint base `whisper-small` de OpenAI, que emplea una arquitectura encoder-decoder tipo transformer con unos 30 segundos de ventana de audio por segmento (según las especificaciones del base model, no confirmadas en esta ficha). El autor declara resultados de evaluación de WER 22,4642 y CER 9,0532 sobre un conjunto de evaluación no especificado, entrenando durante 2000 pasos con una tasa de aprendizaje de 1e-05.

Su relevancia es limitada: se trata de un experimento de ajuste fino con cero descargas y cero "likes" en el momento de la consulta, sin documentación de uso previsto, limitaciones ni datos de entrenamiento. Es útil como referencia para quien quiera reproducir o comparar un fine-tuning de Whisper small sobre hindi, pero no como modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) según modelo base `openai/whisper-small` |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada) |
| Idiomas soportados | No disponible (el nombre sugiere hindi, no confirmado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openai/whisper-small`, un modelo de reconocimiento automático del habla con arquitectura encoder-decoder transformer. El autor no describe cambios estructurales respecto al modelo base. Los hiperparámetros documentados en la model card son: tasa de aprendizaje de 1e-05, tamaño de lote de entrenamiento de 16, tamaño de lote de evaluación de 16, semilla 42, pasos de acumulación de gradiente 2 (lote total efectivo de 32), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, planificador linear con 500 pasos de warmup, 2000 pasos de entrenamiento y precisión mixta nativa (Native AMP).

Se registran cuatro checkpoints de evaluación: en el paso 500 (epoch 1,5432) el WER es 28,5149 y el CER 10,7871; en el paso 1000 (epoch 3,0864) el WER baja a 23,8504 y el CER a 9,1900; en el paso 1500 (epoch 4,6296) el WER es 22,5303 y el CER 8,7841; y en el paso 2000 (epoch 6,1728) el WER es 22,4642 y el CER 9,0532. El dataset de entrenamiento y evaluación no está especificado ("unknown dataset" en la model card), y no se documenta el uso de RLHF, DPO ni innovaciones técnicas adicionales. Las versiones de framework usadas fueron Transformers 4.46.3, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.20.3.

## Capacidades

- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Generación de transcripciones a texto a partir de audio, heredada de la arquitectura Whisper.
- Probable transcripción en hindi según el nombre del modelo, aunque no confirmado en la documentación.
- Soporte de decodificación y uso vía `transformers` Pipeline.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de traducción, identificación de idioma, marcas temporales ni tool calling.

## Casos de uso

- Transcripción de reuniones o notas de voz en hindi: el modelo puede usarse como servicio de ASR pasando audio al pipeline de `transformers`. Adecuado para prototipos con audio limpio y hablantes claros, dado el WER declarado de ~22,5.
- Generación de subtítulos para vídeo en hindi: uso en postproducción mediante segmentación previa del audio en fragmentos de hasta 30 segundos y transcripción secuencial. El CER de ~9 lo hace aceptable para revisión humana posterior.
- Investigación comparativa de fine-tuning de Whisper: referencia reproducible para estudiar el efecto del ajuste sobre idiomas de bajos recursos, gracias a los hiperparámetros e histórico de evaluación documentados.
- Transcripción de llamadas telefónicas en centros de atención: utilizable en un pipeline off-line con corrección posterior, siempre que el dominio y la calidad del audio se validen antes de producción.
- Indexación y búsqueda de archivos de audio: convertir grabaciones a texto para alimentar un motor de búsqueda o un RAG interno.
- Evaluación interna de ASR: servir como línea base frente a Whisper small original u otros modelos ajustados en hindi, usando WER y CER como métricas.

## Benchmarks y rendimiento

La model card declara los siguientes resultados del conjunto de evaluación (dataset no especificado):

| Metrica | Valor |
|---|---|
| Loss | 0,2589 |
| WER | 22,4642 |
| CER | 9,0532 |

Evolución durante el entrenamiento:

| Step | Epoch | Validation loss | WER | CER |
|---|---|---|---|---|
| 500 | 1,5432 | 0,3101 | 28,5149 | 10,7871 |
| 1000 | 3,0864 | 0,2572 | 23,8504 | 9,1900 |
| 1500 | 4,6296 | 0,2556 | 22,5303 | 8,7841 |
| 2000 | 6,1728 | 0,2589 | 22,4642 | 9,0532 |

No se han publicado resultados de benchmarks estandar (como Common Voice, FLEURS o MMLU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,97 GB solo de pesos (241,7 M parámetros), más el overhead de activaciones y audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,48 GB de pesos, más overhead; cómodo en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (RTX 3050, RTX 3060, GTX 1660, etc.); en entornos profesionales, A10, L4, A100 o H100 son sobradamente suficientes.
- Cabe en GPU consumer sin dificultad, incluso en tarjetas de gama baja o en CPU con llama.cpp/whisper.cpp mediante conversión a GGUF.
- Opciones de despliegue: `transformers` Pipeline, Hugging Face Inference Endpoints, vLLM (soporte de Whisper bajo ciertas configuraciones), TGI (soporte no documentado para Whisper), whisper.cpp/llama.cpp tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la documentación. En GPU consumer de gama media un modelo de este tamaño suele procesar audio en tiempo real o más rápido, pero no hay medición oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Abishek92004/whisper-small-hindi-ft` | 241,7 M | No disponible (base Whisper small: ventana de 30 s) | Apache-2.0 | Hugging Face (0 descargas) | Fine-tuning no documentado, WER declarado 22,46 |
| `openai/whisper-small` | 244 M | Ventana de 30 s | Apache-2.0 | Hugging Face, uso extendido | Modelo base, multilingüe, benchmarks públicos disponibles |
| `openai/whisper-medium` | 769 M | Ventana de 30 s | Apache-2.0 | Hugging Face | Más precisión a mayor coste computacional |
| Fine-tunes de Whisper small para hindi en el Hub (varios) | ~244 M | Ventana de 30 s | Apache-2.0 en general | Hugging Face | Sin comparativa directa verificada en esta ficha |

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero "likes"; no hay evidencia de validación en producción ni en dominios variados.
- La model card indica "unknown dataset": se desconoce la procedencia, el tamaño y la composición del corpus de entrenamiento y evaluación, lo que impide reproducir resultados o evaluar sesgos.
- El WER declarado de 22,4642 sobre un conjunto desconocido no es comparable con cifras públicas de otros sistemas; el rendimiento real en audio de dominio abierto es incierto.
- No se documentan los idiomas soportados ni la capacidad de identificación de idioma; aunque el nombre apunta a hindi, no hay confirmación explícita.
- La model card no incluye secciones sustantivas de "Intended uses & limitations" ni "Model description"; el uso previsto debe considerarse no definido.
- Licencia Apache-2.0 permite uso comercial, pero no exime de auditar sesgos, calidad y adecuación del modelo antes de desplegarlo.
- Riesgo de alucinación presente en modelos ASR: Whisper puede inventar transcripciones en segmentos con silencio o ruido; requiere validación con segmentos de audio reales.
- El tamaño del repositorio (11,6 GB) sugiere múltiples checkpoints o artefactos de entrenamiento en el repo, lo que puede complicar la descarga inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abishek92004/whisper-small-hindi-ft
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper original de Whisper (referencia del base model): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- No se han encontrado enlaces adicionales (blog, demo, paper propio) en la información proporcionada.
