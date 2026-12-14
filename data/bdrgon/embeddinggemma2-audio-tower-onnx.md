# bdrgon/embeddinggemma2-audio-tower-onnx

## Resumen

EmbeddingGemma 2 audio tower ONNX es una exportación a formato ONNX del codificador de audio del modelo multimodal google/embeddinggemma-2, publicada por el usuario bdrgon. El repositorio contiene seis grafos ONNX que cubren dos niveles de abstracción (la torre de audio cruda y el embedding final de 512 dimensiones) en tres precisiones (FP32, INT8 dinámico e INT4 weight-only), con un sidecar de pesos FP32 de 2,31 GB. El objetivo es permitir la extracción de embeddings de audio en entornos de inferencia nativa sin depender de PyTorch.

La relevancia del artefacto es doble: por un lado, expone la parte de audio de un modelo de embeddings de Google en un formato portable (Opset 18, ONNX Runtime); por otro, documenta un proceso de validación numérica reproducible contra la implementación upstream de Transformers, incluyendo comparación de vecinos coseno y pruebas de continuidad sintéticas. El autor marca explícitamente todos los artefactos como experimentales.

El repositorio no debe confundirse con un modelo entrenado de forma independiente: es una conversión de pesos del modelo base google/embeddinggemma-2, fijado al commit 914f7f89142e33e77833254d9c9b90c3cef7303b. No se publican datos sobre arquitectura interna del modelo original, número de parámetros totales ni longitud de contexto, por lo que esos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportación ONNX del codificador de audio de google/embeddinggemma-2 (arquitectura interna del modelo base no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible (audio limitado a los primeros 30 segundos en la validación) |
| Tipos de cuantizacion | FP32, INT8 dinámico, INT4 weight-only |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Opset 18) con sidecar de datos externo en FP32; INT4 requiere soporte de `com.microsoft::MatMulNBits` en ONNX Runtime |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: exporta a ONNX el codificador de audio de google/embeddinggemma-2. Se ofrecen dos puntos de salida. El primero, `audio_tower*.onnx`, devuelve estados intermedios sin pooling con forma `[1, audio_tokens, 1536]` junto a una máscara booleana `[1, audio_tokens]`, donde el número de tokens varía con la duración del audio. El segundo, `audio_embedding*.onnx`, integra el codificador de texto y el pooling para producir un embedding final L2-normalizado de forma `[1, 512]`, y acepta tanto `input_ids`/`attention_mask` como `input_features`/`input_features_mask`.

La exportación se realiza con dos scripts independientes, `export_tower.py` y `export_embedding.py`, que comparten primitivas en `export_common.py`. El entorno de referencia fijado es Python 3.13, torch 2.8.0 y Transformers 5.19.0. Los parches de atención específicos de ONNX se limitan al trazado y se restauran incluso si este falla, de modo que un exportador no contamina la referencia del otro. El preprocesado es externo: decodificación con SoundFile, mezcla a mono en float32, recorte a los primeros 30 segundos y remuestreo a 16 kHz con SciPy. No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Extracción de embeddings de audio: genera un vector L2-normalizado de 512 dimensiones a partir de audio mono a 16 kHz.
- Extracción de características intermedias: la torre devuelve estados no agrupados de 1536 dimensiones por token de audio, útiles para tareas que requieren representaciones por frame.
- Procesamiento multimodal de entrada: el grafo de embedding final combina entradas de texto (`input_ids`, `attention_mask`) y de audio (`input_features`, `input_features_mask`).
- Búsqueda y recuperación por similitud: la salida normalizada permite comparación directa mediante producto escalar o distancia coseno.
- Cuantización para despliegue ligero: variantes INT8 e INT4 reducen el tamaño de 2,31 GB a 583,1 MB y 777,1 MB respectivamente en el grafo de embedding final.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.

## Casos de uso

- Búsqueda de audio por similitud: indexar un catálogo de clips con el grafo `audio_embedding_int8.onnx` y recuperar los más próximos mediante coseno; el tamaño de 583,1 MB permite mantener el índice y el modelo en el mismo nodo.
- Clasificación de samples musicales: la validación del autor usa el split `train` de yojul/one-shot-hip-hop-drums con siete categorías de percusión, un escenario directamente replicable para etiquetado automático de one-shots.
- Deduplicación de librerías de audio: comparar embeddings de 512 dimensiones para detectar clips repetidos o casi idénticos antes de publicar un banco de sonidos.
- Extracción de características para modelos downstream: usar `audio_tower_int8.onnx` (307,7 MB) para alimentar un clasificador propio con representaciones por token de 1536 dimensiones, sin reentrenar el codificador.
- Despliegue en entornos sin PyTorch: integrar el grafo ONNX en servicios con ONNX Runtime en CPU, útil cuando el stack de producción no admite torch.
- Filtrado previo en pipelines de datos: procesar lotes de audio a 16 kHz y descartar clips irrelevantes por similitud con un conjunto de referencia antes de un etiquetado manual costoso.
- Prototipado de sistemas de recomendación musical: combinar el embedding de audio con metadatos para generar candidatos por vecindad en un espacio de 512 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente validaciones de paridad numérica (similitud coseno, error absoluto máximo, RMSE y acuerdo de vecinos coseno entre FP32, INT8 e INT4), sin métricas de calidad de recuperación. El propio README advierte que la paridad numérica en entradas de prueba no establece calidad de retrieval ni idoneidad para producción.

## Requisitos de hardware

- VRAM estimada: el grafo de embedding final FP32 ocupa 2,31 GB en disco (4,88 MB de grafo más 2,31 GB de sidecar); INT8 baja a 583,1 MB e INT4 a 777,1 MB. La torre cruda ocupa 1,22 GB en FP32, 307,7 MB en INT8 y 164,5 MB en INT4. El consumo en memoria supera ligeramente el tamaño de los pesos por las activaciones.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, las variantes INT8 e INT4 caben en GPUs de consumo con 8 GB o más; la FP32 requiere al menos 4 GB solo para pesos.
- Cabe en GPU de consumo: sí, especialmente las variantes cuantizadas; la torre INT4 de 164,5 MB es la opción más ligera.
- Opciones de despliegue: ONNX Runtime (obligatorio para INT4, que necesita `com.microsoft::MatMulNBits`); los scripts de validación admiten ejecución en CPU con `--workers N` y `--threads N`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La validación se ejecuta en CPU con workers independientes, cada uno cargando sus propias copias del modelo.

## Comparativa con modelos similares

| Modelo | Formato | Salida | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| bdrgon/embeddinggemma2-audio-tower-onnx | ONNX (FP32/INT8/INT4) | Embedding 512-d y estados 1536-d | 164,5 MB - 2,31 GB | Apache 2.0 | Experimental |
| google/embeddinggemma-2 (upstream) | PyTorch | Embedding y estados intermedios | no disponible | no disponible en la información | Modelo base de referencia |
| Otras exportaciones ONNX de codificadores de audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Todos los artefactos, incluidos FP32, INT8, INT4 y el sidecar de pesos, están marcados como experimentales por el autor; la paridad numérica no garantiza calidad de recuperación.
- El audio se limita a los primeros 30 segundos y se remuestrea a 16 kHz; clips más largos pierden información sin aviso.
- La decodificación y el preprocesado son externos al grafo: hay que replicar exactamente el pipeline (SoundFile, mono float32, recorte, SciPy) para obtener resultados comparables.
- INT4 exige soporte de `com.microsoft::MatMulNBits` en el runtime; no funcionará en todos los backends ONNX.
- La validación se ejecuta en Python y el propio autor indica que no implica paridad en runtime nativo; la comparación Python frente a nativo queda diferida.
- No se documentan sesgos, cobertura idiomática ni comportamiento ante audio ruidoso o de dominios distintos al corpus de validación (percusión de hip-hop).
- La licencia Apache 2.0 del repositorio no aclara las condiciones del modelo base google/embeddinggemma-2, que no se detallan en la información disponible; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bdrgon/embeddinggemma2-audio-tower-onnx
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset de validación: https://huggingface.co/datasets/yojul/one-shot-hip-hop-drums/tree/07be604e729fcf8f7904bca5328d6b09b1ceed7b
- Metadatos de artefactos: artifacts.json (incluido en el repositorio)
