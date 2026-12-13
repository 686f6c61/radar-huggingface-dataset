# f4roukb/denserepr-code-48M-EN-v1.1-matryoshka

## Resumen

denserepr-code-48M-EN-v1.1-matryoshka es un modelo de embeddings densos especializado en recuperación de código (code retrieval), desarrollado por el usuario f4roukb. Se trata de un fine-tune del modelo base denserepr-code-48M-pretrain-EN-v1, construido sobre la arquitectura ModernBERT y empaquetado con la librería sentence-transformers. Genera vectores de 384 dimensiones, con capacidad Matryoshka que permite truncar a 128 dimensiones para índices tres veces más pequeños, y admite una longitud de contexto de 8.192 tokens.

El modelo resuelve el problema de la búsqueda semántica sobre código fuente: dado un query en lenguaje natural (en inglés), recupera fragmentos de código relevantes, y viceversa. Con 47,6 millones de parámetros, está diseñado para entornos donde el coste computacional y el tamaño del índice importan, como búsqueda en repositorios grandes, asistentes de código o pipelines de RAG sobre bases de código.

Su relevancia actual radica en que, según la model card, alcanza CoIR mean nDCG@10 de 71,45 (384 dimensiones) y 67,89 (128 dimensiones), sin que ningún modelo por debajo de 149M de parámetros lo supere a fecha de diciembre de 2026. Además, en RTEB(Code) obtiene 59,26 a 384 dimensiones, estado del arte por debajo de 300M de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atención con ventana deslizante) |
| Parámetros totales | 47.662.464 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | fp32 (PyTorch, ONNX); bf16 mixto vía OpenVINO en CPUs con AVX-512 BF16 o AMX |
| Idiomas soportados | inglés (texto) y código fuente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32), OpenVINO (fp32) |
| Dimensiones de embedding | 384 (Matryoshka, truncable a 128) |
| Función de similitud | coseno (normalización L2 requerida tras truncar) |
| Librería | sentence-transformers |
| Tamaño del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un transformer encoder que incorpora atención con ventana deslizante. En las capas con esta atención, el coste computacional crece de forma lineal con la longitud de entrada en lugar de cuadrática, lo que permite procesar entradas largas (hasta 8.192 tokens) de forma eficiente. El embedding se extrae del token CLS, y la estructura Matryoshka permite usar los primeros 128 de las 384 dimensiones como representación válida, a costa de una ligera pérdida de calidad.

El fine-tune se realizó sobre el modelo preentrenado denserepr-code-48M-pretrain-EN-v1, usando un conjunto amplio de datasets de código y recuperación: lightonai/cornstack, codefuse-ai/F2LLM-v2, los datasets de CoIR (apps, codefeedback-mt, codefeedback-st, CodeSearchNet, CodeSearchNet-ccr, codetrans-contest, codetrans-dl, cosqa, synthetic-text2sql), mteb/StackOverflowQA, seeklhy/SynSQL-2.5M, microsoft/rStar-Coder, thinkerhui/CoSQA_Plus, deepmind/code_contests, BAAI/TACO y open-r1/codeforces. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican prompts o instrucciones: queries y documentos se codifican de la misma forma.

## Capacidades

- Generación de embeddings densos para recuperación de código y texto en inglés, con vectores de 384 o 128 dimensiones.
- Búsqueda semántica code-to-text y text-to-code: dado un query en lenguaje natural, recupera fragmentos de código relevantes y viceversa.
- Soporte Matryoshka: truncado de embeddings a 128 dimensiones con renormalización L2, reduciendo el índice un 66 %.
- Contexto largo de 8.192 tokens, adecuado para funciones, ficheros o bloques de código extensos.
- Extracción de características (feature-extraction) y similitud de frases (sentence-similarity).
- Despliegue en CPU mediante ONNX Runtime (fp32) y OpenVINO (fp32 o bf16 mixto), además de PyTorch.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.
- Capacidad multilingüe limitada al inglés para el texto de los queries; el código puede estar en cualquier lenguaje de programación.

## Casos de uso

- Búsqueda semántica en repositorios de código: indexar funciones y ficheros como embeddings de 384 dimensiones y recuperar los fragmentos relevantes ante un query en lenguaje natural, gracias al contexto de 8.192 tokens que permite indexar bloques largos sin truncar.
- Asistentes de código con RAG: integrar el modelo en un pipeline de recuperación aumentada para que un LLM reciba los fragmentos de código correctos antes de responder, usando la variante de 128 dimensiones para reducir latencia de búsqueda en índices grandes.
- Detección de código duplicado o clonado: comparar embeddings de funciones para identificar implementaciones equivalentes entre repositorios, aprovechando la similitud coseno sobre vectores normalizados.
- Búsqueda de documentación técnica: indexar documentación y ejemplos de código conjuntamente para que un desarrollador encuentre el snippet adecuado a partir de una descripción funcional.
- Enrutamiento de issues y tickets: clasificar incidencias de soporte comparando su texto con fragmentos de código o documentación existentes, y dirigirlas al módulo o equipo correspondiente.
- Construcción de índices ligeros en producción: usar el prefijo de 128 dimensiones para desplegar búsqueda vectorial en infraestructura con memoria limitada, con una pérdida de nDCG@10 de aproximadamente 3,5 puntos según la model card.
- Filtrado previo en pipelines de generación de código: recuperar candidatos relevantes de una base de código antes de que un modelo generativo produzca la respuesta, reduciendo el contexto enviado al LLM.
- Despliegue en CPU sin GPU: servir el modelo con ONNX Runtime u OpenVINO en entornos x86, con bf16 mixto en CPUs con AVX-512 BF16 o AMX para maximizar throughput.

## Benchmarks y rendimiento

| Benchmark | Dimensión | Resultado | Referencia |
|---|---|---|---|
| CoIR mean nDCG@10 | 384 | 71,45 | Mejor resultado por debajo de 149M de parámetros (a 2026-12-02) |
| CoIR mean nDCG@10 | 128 | 67,89 | — |
| RTEB(Code), 7 tareas públicas | 384 | 59,26 | Estado del arte por debajo de 300M de parámetros (a 2026-12-04) |
| RTEB(Code), 7 tareas públicas | 128 | 54,63 | — |

La model card no publica resultados desglosados por tarea ni comparativas numéricas directas con modelos concretos más allá de las referencias de tamaño (LateOn-Code, 149M, y embeddinggemma-300m, 308M).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (47,6M de parámetros, aproximadamente 190 MB de pesos más activaciones); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo no requiere A100 ni H100. Una RTX 4090 o RTX 3060 es más que suficiente.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (onnx/model.onnx, fp32, probado con onnxruntime 1.31.1), OpenVINO (openvino/openvino_model.xml, fp32 o bf16 mixto, probado con openvino 2026.5.0), text-embeddings-inference (etiqueta text-embeddings-inference) y endpoints compatibles.
- Latencia y throughput: la model card no publica cifras concretas. Recomienda embeber un texto por llamada para evitar padding y, si se agrupa en lotes, agrupar textos de longitud similar. En CPUs con AVX-512 BF16 o AMX, OpenVINO con hint bf16 fue la opción más rápida en sus pruebas frente a ONNX Runtime y PyTorch, con embeddings a coseno ≥ 0,9999 respecto a fp32. El truncado a 128 dimensiones no acelera la codificación (mismo forward pass), pero reduce el índice y acelera la búsqueda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CoIR nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| denserepr-code-48M-EN-v1.1-matryoshka | 47,6M | 8.192 | 71,45 (384d) / 67,89 (128d) | Apache 2.0 | Hugging Face |
| LateOn-Code | 149M | no disponible | superior a 71,45 según la model card | no disponible | no disponible |
| embeddinggemma-300m | 308M | no disponible | superior a 59,26 en RTEB(Code) según la model card | no disponible | no disponible |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; al entrenarse sobre datasets de código y foros técnicos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero puede producir recuperaciones irrelevantes o falsos positivos en queries ambiguos.
- Limitación de idioma: los queries en lenguaje natural solo están soportados en inglés; el rendimiento en otros idiomas no está garantizado.
- El truncado Matryoshka a 128 dimensiones implica una pérdida de calidad de aproximadamente 3,5 puntos de nDCG@10 en CoIR; requiere renormalización L2 tras el truncado o comparación por similitud coseno.
- En el despliegue ONNX es imprescindible aplicar `.strip()` al texto antes de tokenizar, como hace sentence-transformers; de lo contrario, los embeddings difieren del modelo PyTorch y las puntuaciones de recuperación pueden desviarse hasta 0,3 nDCG@10.
- Para obtener embeddings idénticos a los de PyTorch con OpenVINO hay que fijar `INFERENCE_PRECISION_HINT` a `f32`; sin hint, OpenVINO puede seleccionar bf16 en CPUs compatibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento subyacentes (CoIR, StackOverflowQA, code_contests, etc.) si se redistribuye el modelo.
- No soporta tool calling, agentes, visión ni audio; su uso está acotado a generación de embeddings y similitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1.1-matryoshka
- Modelo base (preentrenado): https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Dataset lightonai/cornstack: https://huggingface.co/datasets/lightonai/cornstack
- Dataset codefuse-ai/F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Datasets CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
- Dataset mteb/StackOverflowQA: https://huggingface.co/datasets/mteb/StackOverflowQA
- Dataset seeklhy/SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Dataset microsoft/rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset thinkerhui/CoSQA_Plus: https://huggingface.co/datasets/thinkerhui/CoSQA_Plus
- Dataset deepmind/code_contests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset BAAI/TACO: https://huggingface.co/datasets/BAAI/TACO
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
