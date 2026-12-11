# DAS-DeepAudioSegmenter/perch2-torch

## Resumen

PERCH 2 PyTorch es una implementación en PyTorch del modelo de audio PERCH 2, orientada a la clasificación bioacústica y a la extracción de embeddings de audio de 1536 dimensiones. Lo publica la organización DAS-DeepAudioSegmenter como conversión del modelo original en ONNX (`justinchuby/Perch-onnx`) y del checkpoint EfficientNet-B3 de `wrice/perch-v2-efficientnet-b3`, ambos bajo licencia Apache-2.0. El resultado es un modelo que acepta formas de onda mono a 32 kHz y devuelve logits sobre 14 795 clases, además de representaciones internas reutilizables.

El interés práctico está en que elimina la dependencia de ONNX Runtime: el modelo se carga con PyTorch estándar mediante `torch.hub` y expone directamente el embedding global, el embedding espacial sin agrupar y el espectrograma log-mel, lo que facilita integrarlo en pipelines de investigación en bioacústica ya escritos en PyTorch. Para el caso de uso de solo embeddings existe una variante reducida, `perch2-torch-embed`, de 47,6 MB frente a los 408 MB del modelo completo.

No es un modelo generativo ni un LLM: es un clasificador de audio con cabeza de etiquetas de vocabulario cerrado, heredado de la taxonomía de la release original de PERCH. Su utilidad depende de calibrar umbrales sobre los datos objetivo, ya que los logits son no calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo EfficientNet-B3 (backbone) con frontend de espectrograma log-mel y cabeza de clasificación; implementación PyTorch del modelo PERCH 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 5 segundos a 32 kHz (160 000 muestras), con procesamiento en ventanas solapadas y pooling para audio más largo |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`perch_v2_torch.pt`, 408 MB); variante `torch.export` de 47,6 MB en `perch2-torch-embed` |

## Arquitectura y entrenamiento

La arquitectura combina un frontend que convierte la forma de onda mono a 32 kHz en un espectrograma log-mel y un backbone convolucional basado en EfficientNet-B3, del que se extrae un embedding de 1536 dimensiones. Sobre ese embedding actúa una cabeza de clasificación que produce 14 795 logits correspondientes a la taxonomía de clases de PERCH. La salida `spatial_embedding` conserva las dimensiones temporal y frecuencial antes del pooling, lo que permite análisis localizado en el tiempo y la frecuencia en lugar de una única representación global.

Esta ficha se refiere a la conversión a PyTorch, no al entrenamiento original: no se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino supervisado o preferencias. La innovación destacable es de ingeniería: la conversión verifica la equivalencia con el modelo ONNX de referencia, expone el grafo completo en PyTorch y ofrece pooling automático de ventanas solapadas para audio de duración arbitraria, algo que el formato ONNX original no facilita de forma nativa.

## Capacidades

- Clasificación de audio bioacústico en 14 795 clases, con especial orientación a cantos de aves.
- Extracción de embeddings globales de audio de 1536 dimensiones, útiles para búsqueda por similitud, clustering y aprendizaje por transferencia.
- Extracción de embeddings espaciales sin agrupar `(batch, time, frequency, 1536)` para análisis tiempo-frecuencia.
- Devolución del espectrograma log-mel intermedio, reutilizable por otros componentes del pipeline.
- Procesamiento de audio de cualquier duración mediante ventanas solapadas de 5 segundos y pooling.
- Entrada por lotes: acepta tensores de forma `(time,)` o `(batch, time)`.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües ni de modalidad de texto, visión o audio generativo.

## Casos de uso

- Monitorización acústica pasiva de aves: el modelo clasifica grabaciones continuas de sensores de campo en ventanas de 5 segundos, y el pooling de ventanas solapadas permite cubrir horas de audio sin segmentación manual previa.
- Búsqueda por similitud en archivos de sonido: usando el embedding de 1536 dimensiones como índice vectorial se pueden recuperar grabaciones acústicamente parecidas sin depender de etiquetas, útil para descubrir vocalizaciones raras en grandes archivos.
- Etiquetado asistido para curación de datasets: los logits sobre 14 795 clases permiten preanotar corpus bioacústicos y reducir el esfuerzo de revisión humana, siempre con calibración de umbrales sobre el dominio objetivo.
- Investigación en ecología y biodiversidad: el embedding espacial permite estudiar patrones de actividad por franjas de frecuencia y tiempo, por ejemplo para separar especies que solapan en banda.
- Integración en pipelines PyTorch existentes: al cargarse con `torch.hub` y ejecutarse en GPU o CPU sin ONNX Runtime, encaja en flujos de entrenamiento con aumento de datos, ajuste fino de la cabeza o extracción de características en lote.
- Detección de eventos acústicos en tiempo casi real: la variante `perch2-torch-embed` de 47,6 MB reduce el coste de carga y memoria, adecuada para despliegue en dispositivos con recursos limitados donde solo se necesita el embedding.
- Segmentación de audio de larga duración: combinado con herramientas de segmentación (el propio nombre de la organización, DAS, apunta a *Deep Audio Segmenter*), los embeddings por ventana sirven para delimitar eventos y agruparlos después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras oficiales. Como referencia de orden de magnitud, el fichero de pesos completo ocupa 408 MB, por lo que la inferencia en FP32 requiere previsiblemente menos de 2 GB de VRAM incluyendo activaciones para lotes pequeños; la variante de embeddings de 47,6 MB reduce sustancialmente ese requisito.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria; para procesamiento por lotes de audio largo conviene una GPU de datacenter (A100, H100, L40S) o una consumer de gama alta (RTX 4090, RTX 3090).
- Cabe en GPU consumer: sí, en modelos con 4 GB o más, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch nativo, `torch.hub`, `torch.export` (variante de embeddings) y TorchScript si se exporta; no se publican artefactos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perch2-torch (esta ficha) | no disponible | 5 s a 32 kHz, ventanas solapadas | 1536-d embedding + 14 795 logits | Apache-2.0 | Hugging Face, `torch.hub` |
| justinchuby/Perch-onnx | no disponible | misma ventana (modelo de origen) | mismas salidas vía ONNX | Apache-2.0 | Hugging Face, ONNX Runtime |
| wrice/perch-v2-efficientnet-b3 | no disponible | backbone sin cabeza de etiquetas | embedding | Apache-2.0 | Hugging Face |
| perch2-torch-embed | no disponible | misma ventana | solo embeddings (47,6 MB) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los logits son no calibrados: los umbrales de decisión deben ajustarse sobre datos del dominio objetivo antes de usarlos en producción.
- Vocabulario cerrado de 14 795 clases: las especies o eventos acústicos ausentes de la taxonomía no pueden detectarse como tales, solo como clases próximas.
- Riesgo de falsos positivos y de clasificación forzada en audio con ruido, viento o fuentes antropogénicas no representadas en el entrenamiento.
- No se documentan sesgos demográficos ni geográficos, pero al tratarse de un modelo bioacústico la cobertura taxonómica y regional del dataset original condiciona su rendimiento real.
- La ficha no aporta datos sobre el entrenamiento original (tokens, composición del dataset, ajuste), lo que limita la evaluación de su robustez fuera del dominio.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige conservar los avisos de atribución a los modelos de origen (`justinchuby/Perch-onnx`, `wrice/perch-v2-efficientnet-b3` y la taxonomía de `cgeorgiaw/Perch`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación externa de la conversión más allá del comando de verificación del autor.
- El tamaño del repositorio (0,4 GB) implica descarga considerable en el primer uso mediante `torch.hub`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAS-DeepAudioSegmenter/perch2-torch
- Variante de solo embeddings: https://huggingface.co/DAS-DeepAudioSegmenter/perch2-torch-embed
- Repositorio de conversión y demo: https://github.com/janclemenslab/perch2_torch
- Modelo base ONNX: https://huggingface.co/justinchuby/Perch-onnx
- Checkpoint EfficientNet-B3: https://huggingface.co/wrice/perch-v2-efficientnet-b3
- Release original de PERCH (taxonomía de clases): https://huggingface.co/cgeorgiaw/Perch
