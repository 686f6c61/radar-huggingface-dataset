# misterbusy/embeddinggemma-2-ane-coreml

## Resumen

`misterbusy/embeddinggemma-2-ane-coreml` es un bundle precompilado en formato Core ML del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, convertido por el usuario misterbusy para ejecutarse en Apple Silicon usando el Apple Neural Engine (`ComputeUnit.CPU_AND_NE`). El objetivo es ofrecer codificacion de texto de baja latencia sin competir por la GPU Metal, de modo que un LLM local (llama-server, MLX) pueda seguir usando la GPU mientras un proceso auxiliar calcula embeddings.

El paquete incluye dos `mlpackage` en FP16 (`batch=1` y `batch=4`, con `seq_len=128`), una tabla de embeddings de tokens preescalada en FP16, el tokenizer original y checksums SHA-256. El modelo subyacente es un encoder unificado de 768 dimensiones que produce embeddings para texto, codigo, imagen y audio; este bundle solo exporta el backbone de texto.

Su relevancia practica es acotada pero concreta: elimina la necesidad de instalar PyTorch y `coremltools` en el equipo del usuario (la conversion local tarda unos 5 minutos) y permite descargar artefactos listos para ejecutar en unos 15 segundos. La latencia medida en un Apple M5 Max con `seq_len=128` es de 4,38 ms p50 (4,73 ms incluyendo IPC por socket Unix local).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone de texto de `google/embeddinggemma-2`), exportado como Core ML `MLProgram` en FP16, layout channel-first `[batch, 768, 1, 128]` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (secuencia fija de exportacion, `seq_len=128`) |
| Tipos de cuantizacion | FP16 (MLProgram); tabla de embeddings de tokens en FP16 preescalada (`* sqrt(hidden_size)`) |
| Idiomas soportados | multilingue (segun tags del repo y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `mlpackage` (`MLProgram`), `.npy` (tabla de embeddings), `tokenizer.json` |

## Arquitectura y entrenamiento

El bundle contiene el backbone de texto de `google/embeddinggemma-2` (revision upstream `f9972ac22e696a105c482202646979e33e4b5a1e`), extraido de `model.safetensors` (prefijo `language_model.*`) y convertido a paquetes Core ML `MLProgram` en FP16 con layout channel-first. La tabla de embeddings de tokens se preescala en FP32 (`* sqrt(hidden_size)`) y se guarda en FP16 como `eg2_embed_tokens_scaled_f16.npy`, para evitar la sobrecarga de las operaciones `gather` de Core ML en el Neural Engine. El tokenizer es el original sin modificar.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. La unica innovacion tecnica documentada en este bundle es la estrategia de despliegue: colocacion en `ComputeUnit.CPU_AND_NE` con `metal_gpu_touched: false` durante la codificacion, de forma que la GPU Metal queda libre para un LLM local concurrente.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para tareas de recuperacion y similitud semantica.
- Busqueda semantica de codigo (tag `code-search`).
- Similitud entre frases (`sentence-similarity`).
- El modelo base `google/embeddinggemma-2` es un encoder unificado de texto, codigo, imagen y audio; este bundle exporta unicamente el backbone de texto.
- Soporte multilingue (segun tags; no se detalla la lista de idiomas).
- Ejecucion on-device en Apple Silicon sin dependencia de PyTorch.
- No incluye tool calling, modo de razonamiento ni generacion de texto: es un modelo de extraccion de caracteristicas (`feature-extraction`).

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: el bundle codifica consultas y documentos en 4,38 ms p50 con `seq_len=128`, lo que permite indexar y recuperar en tiempo real sin salir del dispositivo.
- RAG auxiliar junto a un LLM local: al ejecutarse en `CPU_AND_NE` con `metal_gpu_touched: false`, el encoder de embeddings no compite con `llama-server` o MLX por la GPU Metal, de modo que ambos procesos pueden correr en paralelo en el mismo Mac.
- Busqueda de codigo en repositorios locales: el tag `code-search` y el soporte de similitud de frases permiten construir un indice de fragmentos de codigo y recuperar funciones relevantes a partir de una descripcion en lenguaje natural.
- Deduplicacion y agrupacion de documentos: calcular embeddings de titulos o resumenes (hasta 128 tokens) para detectar duplicados o clusterizar contenido sin coste de red.
- Filtrado previo en pipelines de atencion al cliente: clasificar rapidamente tickets o mensajes cortos por similitud con plantillas conocidas antes de enviarlos a un modelo generativo, reduciendo el numero de llamadas al LLM.
- Deteccion de similitud en herramientas de notas personales: indexar notas y buscar por significado en una app macOS nativa, aprovechando el empaquetado Core ML y la ausencia de dependencias Python pesadas.
- Procesamiento por lotes pequenos: el paquete `batch=4` (`eg2_text_ane_b4_s128.mlpackage`) permite codificar hasta cuatro secuencias de 128 tokens por invocacion, util para indexacion incremental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unica metrica de rendimiento proporcionada por el autor:

| Metrica | Valor |
|---|---|
| Latencia de codificacion de texto (Apple M5 Max, `seq_len=128`) | 4,38 ms p50 |
| Latencia incluyendo IPC por socket Unix local | 4,73 ms |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el bundle ocupa unos 811 MiB en disco (262 MiB por cada `mlpackage`, 256 MiB la tabla de embeddings, 31 MiB el tokenizer).
- GPU recomendadas: no requiere GPU; el autor indica explicitamente que durante la codificacion no se toca la GPU Metal (`metal_gpu_touched: false`).
- Compatibilidad: Apple Silicon con macOS 15 o superior (requisito de `MLProgram`), con Apple Neural Engine.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon y macOS 15+; no esta pensado para GPU NVIDIA ni para CPU x86.
- Opciones de despliegue: `ane-semantic` (con extra `[ane]`) y `huggingface-hub`; el flujo documentado es `ane-semantic export --prebuilt misterbusy/embeddinggemma-2-ane-coreml` seguido de `ane-semantic probe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder Core ML.
- Latencia y throughput: 4,38 ms p50 por codificacion con `seq_len=128` en Apple M5 Max; no se proporciona throughput para `batch=4`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo base `google/embeddinggemma-2` (Google DeepMind, Apache 2.0) es la alternativa directa en formato safetensors/PyTorch, y este bundle es una reexportacion Core ML del mismo. No se detallan parametros, contexto ni resultados de benchmarks de ninguna de las dos variantes en la informacion disponible.

## Limitaciones y advertencias

- Secuencia fija de 128 tokens: los textos mas largos deben truncarse o dividirse en fragmentos antes de codificar.
- Solo se exporta el backbone de texto; las capacidades multimodales (imagen, audio) del modelo base `google/embeddinggemma-2` no estan incluidas en este bundle.
- Requiere macOS 15 o superior y Apple Silicon; no es portable a otras plataformas.
- El autor advierte explicitamente que el bundle no pretende ser "100% ANE" ni "el primero en ANE"; la colocacion es `CPU_AND_NE`.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-17), por lo que no hay evidencia de uso en produccion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad de los embeddings; al tratarse de un encoder, el riesgo de alucinacion no aplica, pero si la calidad de la recuperacion en dominios especificos.
- Licencia Apache 2.0 con atribucion a Google DeepMind; se incluyen `LICENSE` y `NOTICE` en el bundle. No se indican restricciones adicionales para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/misterbusy/embeddinggemma-2-ane-coreml
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Revision upstream citada: `f9972ac22e696a105c482202646979e33e4b5a1e`
