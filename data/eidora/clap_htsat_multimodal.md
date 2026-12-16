# EIDORA/CLAP_HTSAT_Multimodal

## Resumen

CLAP_HTSAT_Multimodal es un paquete de inferencia en formato ONNX publicado por EIDORA que expone los dos codificadores del modelo LAION CLAP (`laion/clap-htsat-unfused`) para generar embeddings conjuntos de audio y texto en un espacio compartido de 512 dimensiones. No es un modelo nuevo: es un empaquetado de los grafos ONNX ya validados en las variantes solo-audio y solo-texto, orientado a ejecutarse dentro de la aplicación EIDORA (versión 0.3.2 o superior) sobre ONNX Runtime.

El modelo base, CLAP (Contrastive Language-Audio Pretraining), se entrenó de forma contrastiva para alinear grabaciones con descripciones textuales, de modo que la similitud coseno entre un embedding de audio y uno de texto sea alta cuando la descripción corresponde al sonido. Este paquete añade la posibilidad de combinar ambas modalidades en un único vector de 512 dimensiones mediante la media normalizada de los dos embeddings de componente, lo que permite indexar y recuperar ítems que tienen a la vez grabación y descripción.

Es relevante porque ofrece una vía sencilla de búsqueda multimodal (audio a texto, texto a audio y audio+texto a audio+texto) sin necesidad de gestionar dos pipelines por separado, con un tamaño de paquete de aproximadamente 602 MiB y soporte declarado para CPU, CUDA y CoreML. Sus límites son estrictos: 10 segundos de audio y 512 tokens de texto por ítem, y un batch fijo de 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP HTSAT (codificador de audio) + transformer de texto con proyecciones preentrenadas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de texto (incluyendo tokens especiales); 480.000 muestras de audio (10 s a 48 kHz) |
| Tipos de cuantizacion | no disponible (grafo ONNX en float32) |
| Idiomas soportados | no disponible (la model card indica que la calidad multilingüe no está establecida) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), batch fijo 1 |

## Arquitectura y entrenamiento

El paquete incluye dos grafos ONNX independientes: un codificador de audio CLAP HTSAT (aproximadamente 119,64 MiB) y un codificador de texto basado en un transformer con tokenizador RoBERTa empaquetado (aproximadamente 478,14 MiB). Cada codificador produce un embedding float32 de forma `[1, 512]`. Cuando se seleccionan ambas modalidades, la salida combinada es la media normalizada de los dos embeddings de componente, es decir, los dos vectores reciben el mismo peso. La comparación entre embeddings se realiza con normalización L2 y similitud coseno.

El modelo base `laion/clap-htsat-unfused` se entrenó con aprendizaje contrastivo sobre LAION-Audio-630K, una colección de aproximadamente 633.000 pares audio-descripción, según el paper arXiv:2211.06687 y la model card del checkpoint fijado en la revisión `8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a`. La model card de EIDORA advierte explícitamente de que no está establecido qué checkpoint no-fusionado exacto se convirtió, ni el subconjunto de entrenamiento, ni la distribución de idiomas, ni el historial de entrenamiento del codificador de texto heredado. Tampoco se debe asumir que las variantes de música o voz publicadas por separado describan este checkpoint.

## Capacidades

- Generación de embeddings de audio: vector de 512 dimensiones por grabación (hasta 10 segundos, mono, 48 kHz, 480.000 muestras).
- Generación de embeddings de texto: vector de 512 dimensiones por descripción (hasta 512 tokens incluyendo tokens especiales, con truncado y padding a la derecha por defecto).
- Embeddings combinados audio+texto: media normalizada de los dos vectores de componente, 512 dimensiones.
- Recuperación multimodal: búsqueda de grabaciones por descripción textual y viceversa mediante similitud coseno.
- Comparación de pares audio-descripción: permite agrupar y proyectar ítems que tienen ambas modalidades asociadas a un mismo Item en EIDORA.
- No soporta transcripción de voz ni interacciones aprendidas entre una grabación concreta y su descripción: la combinación es una media de representaciones alineadas, no un modelo de interacción.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo de extracción de características (`feature-extraction`).
- Proveedores de ejecución declarados: CUDA, CoreML y CPU. Validados: CPU y CUDA con TF32 deshabilitado (`NVIDIA_TF32_OVERRIDE=0`). CoreML no ha sido probado.

## Casos de uso

- Búsqueda de grabaciones por descripción textual: indexar un archivo de sonidos ambientales o grabaciones de campo generando un embedding de audio por clip y consultar con descripciones en texto; la similitud coseno devuelve los clips más cercanos semánticamente.
- Búsqueda de descripciones por audio: el caso inverso, útil para catalogar archivos de audio sin metadatos y recuperar descripciones candidatas de un catálogo existente.
- Agrupación y proyección de colecciones sonoras: generar embeddings combinados audio+texto por ítem y proyectarlos para explorar visualmente colecciones de sonidos ambientales con sus descripciones asociadas.
- Enriquecimiento de catálogos de archivos de audio: para cada ítem con grabación y descripción, calcular un vector combinado que sirva como clave de búsqueda unificada en un motor de recuperación vectorial.
- Detección de descripciones mal emparejadas: comparar el embedding de audio con el de su descripción mediante similitud coseno para señalar ítems cuyo texto no corresponde al sonido, como control de calidad de catálogos.
- Búsqueda de similitud entre grabaciones: comparar embeddings de audio entre sí para encontrar clips acústicamente parecidos dentro de un archivo de grabaciones de campo.
- Integración en pipelines de catalogación dentro de EIDORA: usar el paquete directamente en la aplicación (versión 0.3.2 o superior) seleccionando fuente de audio, de texto o ambas en el diálogo del modelo, con asociación explícita de grabación y descripción al mismo Item.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del paquete en ejecución: aproximadamente 602 MiB de activos de runtime (grafo de audio de unos 119,64 MiB y grafo de texto de unos 478,14 MiB). El repositorio ocupa 0,6 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los grafos en float32 y el batch fijo de 1, el consumo debería ser del orden de 1-2 GB, pero no hay dato publicado.
- GPU recomendadas: no disponible. Los proveedores declarados son CUDA, CoreML y CPU; CUDA requiere TF32 deshabilitado (`NVIDIA_TF32_OVERRIDE=0`) para cumplir la tolerancia de validación.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de grafo, pero no hay validación publicada en GPUs concretas como RTX 4090.
- Opciones de despliegue: ONNX Runtime con proveedores CUDA, CoreML o CPU; integrado en la aplicación EIDORA (versión mínima 0.3.2 según la declaración del paquete; la model card menciona 0.3.3 o superior en la nota de aviso). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El batch está fijo a 1, lo que limita el throughput en procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Modalidad | Dimension del embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/CLAP_HTSAT_Multimodal | Audio, texto y audio+texto combinado | 512 | 10 s de audio / 512 tokens de texto | Apache 2.0 | ONNX en Hugging Face, integrado en EIDORA |
| laion/clap-htsat-unfused (modelo base) | Audio y texto | 512 | 10 s de audio / 512 tokens de texto | Apache 2.0 (según el paquete derivado) | Checkpoint Transformers en Hugging Face |
| EIDORA/CLAP_HTSAT_Audio | Solo audio | 512 | 10 s de audio | Apache 2.0 | ONNX en Hugging Face |
| EIDORA/CLAP_HTSAT_Text | Solo texto | 512 | 512 tokens | Apache 2.0 | ONNX en Hugging Face |

La diferencia principal frente al checkpoint base es el formato (ONNX con batch fijo 1 frente a pesos Transformers) y la capacidad de combinar ambas modalidades en un solo vector. Frente a las variantes unimodales de EIDORA, este paquete añade la salida combinada audio+texto.

## Limitaciones y advertencias

- Los vectores combinados promedian dos representaciones alineadas; el modelo no aprende interacciones entre una grabación concreta y su descripción.
- No transcribe voz ni reconoce contenido hablado.
- La calidad multilingüe no está establecida; la distribución de idiomas del entrenamiento es desconocida.
- Límite estricto de 10 segundos de audio por ítem (480.000 muestras a 48 kHz, tomadas desde el principio por defecto) y de 512 tokens de texto con truncado a la derecha; las grabaciones largas deben trocearse previamente.
- El batch está fijo a 1 en el grafo ONNX, lo que penaliza el rendimiento en procesamiento masivo.
- En CUDA, la precisión por defecto no cumple la tolerancia de validación: es obligatorio deshabilitar TF32 (`NVIDIA_TF32_OVERRIDE=0`).
- CoreML está declarado pero no ha sido probado.
- El ruido, el silencio, las descripciones incompletas y las diferencias de idioma o de condiciones de grabación afectan a las similitudes.
- El emparejamiento de audio y descripción debe establecerse explícitamente asociando ambos al mismo Item; que los nombres de archivo coincidan no crea la relación.
- No está establecido qué checkpoint no-fusionado exacto se convirtió al ONNX, ni el subconjunto de entrenamiento o el historial del codificador de texto; no se deben asumir las variantes de música o voz publicadas por separado.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base `laion/clap-htsat-unfused`.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las similitudes pueden ser engañosas si los datos de entrada son ruidosos o las descripciones no corresponden al audio; la model card recomienda escuchar las grabaciones originales y leer las descripciones al interpretar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/EIDORA/CLAP_HTSAT_Multimodal
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Revisión fijada del modelo base: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Paper: https://arxiv.org/abs/2211.06687
- Variante solo audio: https://huggingface.co/EIDORA/CLAP_HTSAT_Audio
- Variante solo texto: https://huggingface.co/EIDORA/CLAP_HTSAT_Text
- Notas de publicación de CLAP: https://github.com/LAION-AI/CLAP#pretrained-models
