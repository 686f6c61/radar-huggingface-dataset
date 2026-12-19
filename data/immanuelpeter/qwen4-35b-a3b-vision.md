# immanuelpeter/Qwen4-35B-A3B-Vision

## Resumen

Qwen4-35B-A3B-Vision es un repositorio derivado del modelo Qwen/Qwen4-35B-A3B que empaqueta exclusivamente el componente de vision (Tower y merger aprendido) del modelo original, extrayendolo de los shards 11, 31, 32 y 33 del checkpoint padre. Lo publica el usuario immanuelpeter bajo licencia Apache 2.0 y esta pensado para extraccion de caracteristicas de imagen (pipeline `image-feature-extraction`) usando la libreria Transformers.

El repositorio contiene 333 tensores en formato safetensors con un total de 446.571.248 parametros y un tamano de 0,9 GB. No es un modelo generativo completo: es el encoder visual del modelo multimodal Qwen4-35B-A3B, con una torre de 27 capas, 1152 dimensiones ocultas, 16 cabezas de atencion y patch size 16, mas un merger que proyecta las caracteristicas a la anchura del modelo de lenguaje (2048).

Su relevancia practica es acotada: sirve para reutilizar el encoder visual de Qwen4-35B-A3B de forma aislada en pipelines de vision (extraccion de embeddings de imagen, clasificacion, recuperacion multimodal) sin cargar el modelo completo. La validacion reportada por el autor confirma paridad bit a bit con el checkpoint padre en CPU y en BF16 sobre NVIDIA H100 NVL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Tower de 27 capas, 1152 hidden, 16 heads, 4304 intermediate, patch size 16) + merger aprendido |
| Parametros totales | 446.571.248 (333 tensores) |
| Parametros activos | no disponible (no es MoE el componente empaquetado) |
| Longitud de contexto | no disponible (modelo de vision; a 448 px produce 784 tokens de Tower y 196 tokens fusionados) |
| Tipos de cuantizacion | no disponible (pesos en BF16 originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El componente empaquetado es la torre visual de Qwen4-35B-A3B: un Vision Transformer de 27 capas con 1152 dimensiones ocultas, 16 cabezas de atencion, 4304 de dimension intermedia y patch size 16. La compresion de tokens se realiza mediante agrupacion espacial 2x2. El merger aprendido esta implementado dentro de `Qwen3_5VisionModel` y consiste en `LayerNorm(1152)`, `Linear(4608, 4608)`, activacion GELU y `Linear(4608, 2048)`, por lo que el repositorio no necesita un fichero Projector separado.

La salida `last_hidden_state` contiene los tokens crudos de la Tower y `pooler_output` las caracteristicas fusionadas a la anchura del modelo de lenguaje. A 448 pixeles, el ejemplo del autor reporta Tower `(1, 784, 1152)`, fusionado `(1, 196, 4608)` y proyectado `(1, 196, 2048)`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el modelo se obtiene por extraccion directa de los pesos originales de Qwen4-35B-A3B, sin reentrenamiento.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales a partir de imagenes, tanto tokens crudos de la torre como caracteristicas fusionadas y proyectadas.
- Procesamiento de imagen con preprocesado Qwen incluido (`preprocessor_config.json`).
- Compresion espacial de tokens 2x2, reduciendo el numero de tokens de 784 a 196 a 448 px.
- Integracion con Transformers mediante `Qwen3_5VisionConfig` y pipeline `image-feature-extraction`.
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje ni multilingues: solo el encoder visual.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Extraccion de embeddings de imagen para busqueda y recuperacion multimodal: usar `pooler_output` (196 x 2048 a 448 px) como vector de representacion para indexar imagenes y hacer retrieval por similitud coseno.
- Clasificacion de imagenes por transferencia: congelar el encoder y entrenar una cabeza lineal o MLP sobre las caracteristicas fusionadas para tareas de clasificacion con pocos datos.
- Deteccion de duplicados y near-duplicates visuales: comparar embeddings de imagenes en pipelines de moderacion de contenido o deduplicacion de catalogos.
- Analisis de similitud entre imagenes en productos de comercio electronico: agrupar variantes de producto o detectar imagenes inconsistentes en fichas.
- Integracion en pipelines de vision por computador en produccion: servir el encoder aislado en un microservicio con vLLM o TGI para no cargar el modelo multimodal completo.
- Investigacion en representaciones visuales: usar el encoder como backbone congelado para experimentos de probing o evaluacion de representaciones.
- Reconstruccion de un pipeline multimodal propio: combinar este encoder con un LLM externo de anchura 2048 para construir un modelo vision-lenguaje a medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de paridad: el script de comprobacion compara los 333 tensores con el checkpoint padre usando `torch.equal`, y las salidas de Tower y fusionadas coinciden bit a bit en CPU y en BF16 sobre NVIDIA H100 NVL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 para los pesos (446,5 M de parametros), mas memoria de activaciones segun resolucion y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor valido en NVIDIA H100 NVL en BF16.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con holgura.
- Opciones de despliegue: Transformers con `Qwen3_5VisionConfig`; compatible con endpoints; no se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI para este componente aislado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Vision | 446,5 M (solo encoder visual) | no disponible | Vision encoder (extraccion) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (padre) | 35B totales, A3B activos (MoE) | no disponible | Multimodal MoE | Apache 2.0 | Hugging Face |
| SigLIP / CLIP (encoders visuales) | 86 M - 1 B | no disponible | Vision encoder | MIT / Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni multimodal completo: solo extrae caracteristicas visuales; no genera texto ni responde preguntas sobre imagenes.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos del dataset de entrenamiento original de Qwen4-35B-A3B, no documentado aqui.
- No se documentan idiomas soportados ni limitaciones de contexto; al ser un modelo de vision, el contexto depende de la resolucion de entrada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo padre Qwen4-35B-A3B.
- Depende de la implementacion nativa `Qwen3_5VisionModel` de Transformers; la compatibilidad con versiones antiguas de Transformers no esta garantizada.
- El repositorio es una extraccion de pesos sin reentrenamiento; cualquier mejora o ajuste debe hacerse sobre el modelo padre o mediante fine-tuning posterior.
- Descargas y likes muy bajos (71 descargas, 0 likes): no hay evidencia de adopcion en produccion ni soporte comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/Qwen4-35B-A3B-Vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/qwen3_5.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/qwen3_5.py
- Ejemplo de inferencia: https://huggingface.co/immanuelpeter/Qwen4-35B-A3B-Vision/blob/main/examples/inference.py
