# AstoriasAI/Inkling-2-Small-Hybrid-MXFP4

## Resumen

Inkling-2-Small-Hybrid-MXFP4 es una cuantización a MXFP4 híbrido del modelo Inkling-2-Small de Thinking Machines, realizada por AstoriasAI directamente desde el checkpoint oficial en MXFP8. Se trata de un modelo de mezcla de expertos (MoE) de 594.000 millones de parámetros totales con 17.000 millones activos, 384 expertos enrutados (top-8) y 48 capas, que combina atención local con ventana deslizante de 1024 tokens y capas globales, además de una torre de visión de 23 capas.

La cuantización reduce el tamaño del checkpoint de 622,83 GB a 378,22 GB (unos 245 GB de HBM ahorrados), manteniendo BF16 en atención, partes densas, embeddings, LM head y la torre de visión, mientras que los expertos MoE enrutados de las capas 0-39 se cuantizan a OCP MXFP4 (bloque de 32) y los de las capas 40-47 permanecen en MXFP8 para estabilidad de salida. Incluye además un drafter especulativo DSpark de 5 capas en BF16 para decodificación especulativa sin pérdida.

Es relevante porque permite desplegar un modelo multimodal de gran escala en hardware AMD Instinct MI355X con SGLang, con verificación en silicio de la capa 0 frente a un oráculo FP64 (coseno 0,9999917). No se dispone de información sobre licencia ni idiomas soportados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida con atención local SWA-1024 y global, GQA 48Q/8KV, head_dim 128, torre de visión de 23 capas |
| Parametros totales | 594B |
| Parametros activos | 17B |
| Longitud de contexto | No disponible (ventana local SWA de 1024 tokens; contexto global no especificado) |
| Tipos de cuantizacion | MXFP4 (expertos capas 0-39), MXFP8 (expertos capas 40-47), BF16 (atención, densas, embeddings, LM head, ViT, drafter DSpark) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (48 shards + mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 48 capas: 40 capas de atención local con ventana deslizante de 1024 tokens y 8 capas globales en las posiciones [5, 11, 17, 23, 29, 35, 41, 47]. Usa GQA con 48 cabezas de consulta y 8 de clave/valor, head_dim de 128, d_rel de 16, sconv_kernel_size de 4 y Block Attention Residuals cada 6 capas. La capa MoE tiene 384 expertos enrutados con top-8, hidden_size de 4608, intermediate_size de 2304 y SwiGLU con gate 4.0 y up 25.0. Incluye una torre de visión de 23 capas con 40x40 píxeles por token y un drafter especulativo DSpark de 5 capas (block_size 8, markov_rank 256) empaquetado en BF16.

La cuantización se realizó directamente desde el checkpoint MXFP8 oficial, evitando la doble cuantización de bloque 16 a bloque 32. Los expertos de las capas 0-39 usan OCP MXFP4 (e2m1 + e8m0, bloque 32) con búsqueda de escalas MSE-óptima, lo que reduce el RMSE un 3,21% frente a RTN. La paridad de reconstrucción offline sobre 80 tensores MoE (L0-39) da mean_rel_l2 de 0,117595 y mean_cosine_sim de 0,993154. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 23 capas.
- Soporte de tool calling / function calling mediante el parser inkling2.
- Soporte de agentes y razonamiento multi-paso con parser de razonamiento inkling (etiquetas think).
- Decodificación especulativa con el drafter DSpark incluido (block_size 8).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento configurable mediante reasoning parser.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos, productos) gracias a la torre de visión y a su pipeline image-text-to-text, integrándose en un backend SGLang con parser de tool calling para consultar sistemas internos.
- Generación de código en producción: con soporte de tool calling y parser inkling2, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores con razonamiento multi-paso.
- Agentes autónomos con razonamiento extendido: el parser de razonamiento inkling permite separar el modo de pensamiento de la respuesta final, útil en agentes que planifican y ejecutan herramientas en varios pasos.
- Asistente de análisis de documentos técnicos: la combinación de contexto local de 1024 tokens con capas globales permite procesar documentos largos con imágenes y tablas, extrayendo información estructurada.
- Despliegue en clúster AMD MI355X: con SGLang, tp-size 8 y ep-size 8, el modelo está verificado en silicio MI355X (gfx950) con AITER FlyDSL, lo que lo hace adecuado para entornos de inferencia de alta concurrencia sobre ROCm.
- Inferencia especulativa de baja latencia: el drafter DSpark incluido permite decodificación especulativa sin pérdida, reduciendo la latencia en cargas interactivas donde el tiempo de respuesta es crítico.
- Evaluación de cuantización en investigación: la paridad de reconstrucción documentada (mean_cosine_sim 0,993154) lo convierte en un caso de estudio para investigar el impacto de MXFP4 en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 378,22 GB (352,25 GiB) en disco; en inferencia con SGLang se recomienda mem-fraction-static de 0,88 sobre 8 GPUs MI355X, lo que implica un despliegue de aproximadamente 8 x 192 GB de HBM.
- GPU recomendadas: AMD Instinct MI355X (gfx950) con ROCm; verificado en silicio con AITER FlyDSL.
- GPU consumer: no cabe en GPUs consumer (RTX 4090, etc.) por el tamaño del checkpoint y los 594B parámetros totales.
- Opciones de despliegue: SGLang con tp-size 8, ep-size 8, kv-cache-dtype fp8_e4m3, page-size 128, speculative-algorithm DSPARK, enable-multimodal. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda ROCM_QUICK_REDUCE_QUANTIZATION=NONE en ROCm/MI355X para evitar degradación de precisión en all-reduce cuantizado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo para producción.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de alucinación.
- La cuantización MXFP4 en capas 0-39 introduce una pérdida de reconstrucción documentada (mean_rel_l2 0,117595, mean_cosine_sim 0,993154); aunque las capas 40-47 se mantienen en MXFP8 para estabilidad, el impacto en tareas de razonamiento fino no está medido.
- Requiere hardware de gama alta (8 x MI355X) y configuración ROCm específica; no es desplegable en GPUs consumer.
- El aviso del autor sobre ROCM_QUICK_REDUCE_QUANTIZATION=NONE es obligatorio en ROCm/MI355X para evitar degradación de precisión.
- No se dispone de información sobre sesgos conocidos ni sobre limitaciones de contexto global más allá de la ventana local de 1024 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/AstoriasAI/Inkling-2-Small-Hybrid-MXFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
