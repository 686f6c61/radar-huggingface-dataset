# immiq/WeMM-Embedding-2B-Orinfer-E8P-Q4A8

## Resumen

WeMM-Embedding-2B-Orinfer-E8P-Q4A8 es una version cuantizada de `tencent/WeMM-Embedding-2B`, un modelo de embedding multimodal desarrollado por Tencent que genera representaciones vectoriales conjuntas de texto, imagenes y documentos visuales. La variante publicada por immiq esta optimizada especificamente para NVIDIA Jetson AGX Orin 64 GB (arquitectura CUDA SM87) mediante el runtime Orinfer v0.5.6, e incluye cuantizacion E8P Q4 con activaciones INT8 y una politica de precision mixta para componentes sensibles.

El modelo parte de un backbone de 24 capas Qwen3.5 GDN + GQA combinado con una torre de vision ViT de 24 capas con MRoPE, con un total de 2.212.746.048 parametros registrados en GPU y un peso desplegado de aproximadamente 1,44 GB (5,204 bits por parametro). Soporta entradas de texto, imagen y multimodales intercaladas a traves de una API compatible con OpenAI (`/v1/embeddings`), con dimensiones nativas de Matryoshka Representation Learning (MRL) de 64, 128, 256, 512, 1024 y 2048.

Su relevancia radica en que permite ejecutar un modelo de embedding multimodal de 2B en hardware de borde (edge) con aceleracion CUDA, algo poco habitual en esta categoria, manteniendo capacidades de recuperacion multimodal, procesamiento de documentos visuales y ejecucion con CUDA Graphs empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto Qwen3.5 GDN + GQA (24 capas) + torre de vision ViT (24 capas) con MRoPE; modelo de embedding multimodal |
| Parametros totales | 2.212.746.048 parametros registrados en GPU |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (capacidad de vision: 8.192 parches; maximo de 128 secuencias empaquetadas por lote) |
| Tipos de cuantizacion | E8P Q4 de dos etapas con coeficientes [4, 1] + activaciones INT8 (Q4A8); W8A8 rotado para torre de vision, K/V de atencion completa y capas de texto sensibles [0, 5, 19, 23]; FP16 para filas de tokens especiales; FP16/FP32 para layer norms, estado recurrente GDN y constantes rotatorias |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 archivos, 1,44 GB / 1,34 GiB) + `cache/model.json`; requiere paquete de ejecucion CUDA SM87 de Orinfer v0.5.6 |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de texto de 24 capas basado en Qwen3.5 con Gated DeltaNet (GDN) y Grouped Query Attention (GQA), junto a una torre de vision ViT de 24 bloques con Rotary Position Embeddings multimodales (MRoPE). El modelo genera embeddings en un espacio compartido para texto, imagenes y documentos visuales, con dimensiones MRL nativas que permiten truncar el vector de salida a 64, 128, 256, 512, 1024 o 2048 sin reentrenamiento.

La cuantizacion aplicada es de dos etapas con residual E8P Q4 (coeficientes [4, 1]), rotacion con bloques firmados de 128 y codificacion beam-8 sobre los pesos BF16 originales (semilla 20261002), emparejada con computo de activaciones INT8 mediante `int8_projection_swiz` y kernels TileLang fusionados para SM87. Los componentes sensibles mantienen una politica de precision mixta validada: las proyecciones densas de texto y `embed_tokens` usan E8P Q4A8 (con `lm_head` eliminado), siete filas de tokens especiales de control/vision se conservan en FP16, y la torre de vision, `out_proj`/`o_proj` rotados, K/V de atencion completa y las capas de texto [0, 5, 19, 23] usan W8A8 rotado. El estado recurrente GDN se mantiene en FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto en chino e ingles con dimensiones MRL seleccionables (64 a 2048).
- Embeddings de imagen y de documentos visuales (paginas de documentos, capturas, etc.).
- Procesamiento de entradas multimodales intercaladas (imagen + texto en una misma peticion).
- API compatible con OpenAI (`/v1/embeddings`) con soporte de parametro `dimensions`.
- Ejecucion con CUDA Graphs empaquetados (`CudaGraphMode::Full`), con hasta 128 secuencias empaquetadas por lote y 8.192 parches de vision.
- Carga en frio nativa hasta estado listo en 0,70 s.
- No soporta generacion de texto ni tool calling: es un modelo de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Recuperacion multimodal en edge: desplegar un indice vectorial de imagenes y texto en un Jetson AGX Orin para busqueda semantica local sin depender de la nube, aprovechando la ventana de 8.192 tokens y los embeddings compartidos.
- Procesamiento de documentos visuales en dispositivos: extraer embeddings de paginas escaneadas o capturas para sistemas de RAG documental en entornos con conectividad limitada o requisitos de privacidad.
- Busqueda en galerias de imagenes: indexar hasta 8.192 parches por imagen y generar embeddings de 1024 o 2048 dimensiones para recuperacion por similitud coseno en aplicaciones de vigilancia, archivo o comercio.
- Deduplicacion y clustering de contenido multimodal: usar dimensiones MRL reducidas (64 o 128) para agrupar documentos e imagenes de forma rapida con menor coste de almacenamiento.
- Sistemas de recomendacion en tiempo real: con latencias de 13 ms para lotes pequenos (Text-1x64) y 266 ms para 64 secuencias de 64 tokens, es viable integrar el modelo en pipelines de recomendacion de baja latencia.
- Filtrado de contenido y moderacion: comparar embeddings de texto e imagen contra un conjunto de referencias etiquetadas para detectar contenido similar en flujos de entrada.
- Clasificacion zero-shot multimodal: construir prototipos textuales de clases y clasificar imagenes o documentos por similitud de embedding sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB, etc.) en la informacion disponible. Si se publican mediciones de latencia y throughput en Jetson AGX Orin 64 GB (MAXN, CUDA SM87) con Orinfer v0.5.6 y `--cuda-graph full`:

| Carga de trabajo | Latencia | Throughput |
|---|---:|---:|
| Text-16x512 | 516,60 ms | 15.033 tok/s |
| Text-64x64 | 266,78 ms | 14.596 tok/s |
| Text-1x8000 | 571,42 ms | 13.792 tok/s |
| Text-1x2048 | 145,18 ms | 13.990 tok/s |
| Text-1x512 | 44,32 ms | 11.552 tok/s |
| Text-1x256 | 24,35 ms | 10.513 tok/s |
| Text-1x64 | 13,03 ms | 4.912 tok/s |
| Img-8x448 | 265,34 ms | 30,1 img/s |
| Img-1x1024 | 224,64 ms | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,44 GB de pesos en GPU (1,34 GiB) mas overhead de activaciones y estado recurrente GDN en FP32; el modelo esta disenado para Jetson AGX Orin 64 GB, por lo que el margen de memoria es amplio.
- GPU recomendadas: NVIDIA Jetson AGX Orin 64 GB (CUDA SM87) es el unico objetivo validado. No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el paquete de ejecucion esta compilado exclusivamente para SM87 (arquitectura Ampere de Jetson), por lo que no funcionara en GPUs consumer con otras capacidades de computo sin recompilacion.
- Opciones de despliegue: Orinfer v0.5.6 (CLI Rust aarch64) con `orinfer serve` o `orinfer pull`; el paquete de ejecucion CUDA SM87 (cubins, bindings y codigo fuente) se distribuye por separado desde GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ver tabla de benchmarks; carga en frio hasta listo en 0,70 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-2B-Orinfer-E8P-Q4A8 | 2,21B (5,204 bits/param en GPU) | 8.192 tokens / 8.192 parches | Texto + imagen + multimodal | Apache 2.0 | Hugging Face + ModelScope, runtime Orinfer SM87 |
| tencent/WeMM-Embedding-2B (base) | No disponible en la informacion | No disponible | Texto + imagen + multimodal | Apache 2.0 (segun modelo derivado) | Hugging Face |
| Otros modelos de embedding multimodal de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante cuantizada: la cuantizacion E8P Q4A8 y la precision mixta pueden introducir degradacion en la calidad de los embeddings frente al modelo BF16 original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Dependencia fuerte de hardware: solo funciona en CUDA SM87 (Jetson AGX Orin) con el paquete de ejecucion especifico de Orinfer v0.5.6; no es portable a otras GPU sin recompilacion.
- Solo soporta chino e ingles; el rendimiento en otros idiomas no esta documentado.
- No es un modelo generativo: no puede usarse para chat, razonamiento generativo ni tool calling; su unica funcion es extraer embeddings.
- El descriptor `cache/model.json` fija los layouts fisicos de los tensores y el digest del paquete de ejecucion (`f4c7908c9b9c4edf118a0730eeda27f992203e4fee16fbccad0fa4dc73dc8d3e`); usar un paquete incompatible provocara fallos de validacion.
- Riesgo de sesgo y alucinacion en recuperacion: como todo modelo de embedding, puede producir similitudes erroneas en dominios fuera de su distribucion de entrenamiento; no se han publicado analisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime Orinfer deben verificarse por separado en cuanto a sus terminos.
- El repositorio tiene un numero muy bajo de descargas (38) y likes (0), lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/WeMM-Embedding-2B-Orinfer-E8P-Q4A8
- ModelScope: https://modelscope.cn/models/iammiq/WeMM-Embedding-2B-Orinfer-E8P-Q4A8
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Orinfer v0.5.6 (release): https://github.com/iMMIQ/orinfer/releases/tag/v0.5.6
- Repositorio Orinfer: https://github.com/iMMIQ/orinfer
- README en chino: https://huggingface.co/immiq/WeMM-Embedding-2B-Orinfer-E8P-Q4A8/blob/main/README_zh.md
- Model card upstream: https://huggingface.co/immiq/WeMM-Embedding-2B-Orinfer-E8P-Q4A8/blob/main/UPSTREAM_README.md
