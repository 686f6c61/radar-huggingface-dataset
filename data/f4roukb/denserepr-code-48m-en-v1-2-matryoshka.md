# f4roukb/denserepr-code-48M-EN-v1.2-matryoshka

## Resumen

denserepr-code-48M-EN-v1.2-matryoshka es un modelo de embeddings densos especializado en recuperación de código (code retrieval) y texto técnico en inglés, desarrollado por el usuario f4roukb. Se trata de un fine-tune del checkpoint base f4roukb/denserepr-code-48M-pretrain-EN-v1, construido sobre la arquitectura ModernBERT, que produce vectores de 384 dimensiones con capacidad Matryoshka: es posible truncar la representación a las primeras 128 dimensiones para obtener un índice tres veces más pequeño a costa de una ligera pérdida de calidad. Con 47,66 millones de parámetros, es un modelo deliberadamente pequeño, pensado para desplegarse en CPU o en hardware modesto.

El modelo resuelve el problema de la búsqueda semántica sobre código fuente: dado un enunciado en lenguaje natural ("read a csv file into a list of dicts"), devuelve fragmentos de código relevantes, y viceversa. No requiere prompts ni instrucciones: consultas y documentos se codifican de la misma forma. Su ventana de contexto alcanza los 8.192 tokens, lo que permite indexar funciones o ficheros completos sin truncar agresivamente.

Su relevancia actual radica en la relación calidad/tamaño: según la model card, con 72,59 de nDCG@10 medio en CoIR (a 384 dimensiones) y 60,38 en RTEB(Code), ningún modelo por debajo de 149M de parámetros obtiene mejores resultados en las tareas evaluadas a fecha de diciembre de 2026. Está publicado con licencia Apache 2.0 y exportado a múltiples formatos (safetensors, ONNX, OpenVINO), lo que facilita su integración en pipelines de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con attention de ventana deslizante) |
| Parametros totales | 47.662.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | fp32 (PyTorch, ONNX, OpenVINO); bf16 mixed precision vía OpenVINO en CPUs con AVX-512 BF16 / AMX |
| Idiomas soportados | inglés (texto y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32), OpenVINO (xml + bin) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer que sustituye la attention cuadrática clásica por attention de ventana deslizante calculada bloque a bloque en determinadas capas. Esto hace que, en esas capas, el coste crezca linealmente con la longitud de entrada en lugar de cuadráticamente, lo que mantiene rápidas las entradas largas (hasta 8.192 tokens). La representación se extrae del token CLS y se normaliza L2; la dimensión completa es 384 y las primeras 128 dimensiones forman un prefijo Matryoshka válido que debe renormalizarse tras el truncado.

El fine-tune parte del checkpoint de preentrenamiento denserepr-code-48M-pretrain-EN-v1 y se ha entrenado sobre una mezcla amplia de datasets de recuperación de código y texto técnico: lightonai/cornstack, codefuse-ai/F2LLM-v2, CoIR-Retrieval (apps, codefeedback-mt, codefeedback-st, CodeSearchNet, CodeSearchNet-ccr, codetrans-contest, codetrans-dl, cosqa, synthetic-text2sql), mteb/StackOverflowQA, seeklhy/SynSQL-2.5M, microsoft/rStar-Coder, thinkerhui/CoSQA_Plus, deepmind/code_contests, BAAI/TACO y open-r1/codeforces. La model card no detalla el número de tokens de entrenamiento, la composición exacta de la mezcla ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de embeddings densos para recuperación de código a partir de lenguaje natural (text-to-code) y de código a código (code-to-code).
- Búsqueda semántica sobre bases de código, documentación técnica y preguntas tipo Stack Overflow.
- Text-to-SQL: el dataset synthetic-text2sql en el entrenamiento sugiere capacidad para emparejar preguntas con consultas SQL.
- Representaciones Matryoshka: 384 dimensiones completas o prefijo de 128 dimensiones, con renormalización L2 obligatoria tras el truncado.
- Contexto largo de 8.192 tokens, adecuado para funciones, ficheros y fragmentos de documentación extensos.
- Sin necesidad de prompts ni instrucciones: consultas y documentos se codifican de forma simétrica.
- Exportación a ONNX Runtime y OpenVINO, con paridad numérica verificada frente a PyTorch (coseno 1.0 en fp32; coseno ≥ 0,9999 en bf16).
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo de embeddings, no generativo.
- No soporta visión ni audio.

## Casos de uso

- Búsqueda semántica en repositorios de código: indexar funciones y ficheros con vectores de 128 dimensiones (índice 3× más pequeño) y recuperar fragmentos relevantes a partir de una consulta en lenguaje natural, con el prefijo Matryoshka para reducir coste de almacenamiento y latencia de búsqueda.
- Asistentes de documentación técnica: responder preguntas sobre una API o librería emparejando la pregunta del usuario con fragmentos de documentación y ejemplos de código indexados, aprovechando el contexto de 8.192 tokens para indexar secciones completas.
- Detección de código duplicado o clonado: comparar embeddings de funciones entre repositorios para identificar implementaciones equivalentes, útil en auditorías de licencias y refactorizaciones.
- Recuperación aumentada (RAG) para asistentes de programación: servir como recuperador en un pipeline RAG donde un modelo generativo consume los fragmentos de código recuperados; su tamaño reducido permite ejecutarlo en CPU junto al generador en GPU.
- Búsqueda de preguntas y respuestas técnicas: indexar foros tipo Stack Overflow y recuperar hilos relevantes para un error o mensaje de excepción concreto.
- Emparejamiento texto-SQL: en herramientas de analítica, mapear preguntas de negocio en lenguaje natural a consultas SQL existentes en un catálogo, gracias al entrenamiento con synthetic-text2sql y SynSQL-2.5M.
- Filtrado y triaje en pipelines de CI: clasificar por similitud semántica issues, pull requests o mensajes de error frente a un corpus histórico de incidencias conocidas, con inferencia en CPU vía ONNX u OpenVINO.
- Motores de búsqueda internos para equipos de desarrollo: indexar monorepos completos y ofrecer búsqueda por intención en lugar de por coincidencia exacta de tokens.

## Benchmarks y rendimiento

| Benchmark | Dimensiones | Resultado |
|---|---|---|
| CoIR (media nDCG@10) | 384 | 72,59 |
| CoIR (media nDCG@10) | 128 | 69,82 |
| RTEB(Code), 7 tareas públicas | 384 | 60,38 |
| RTEB(Code), 7 tareas públicas | 128 | 57,04 |

Según la model card, el resultado de CoIR a 384 dimensiones no es superado por ningún modelo de menos de 149M de parámetros a fecha de 2026-12-08 (el siguiente más pequeño con mejor puntuación es LateOn-Code, con 149M). En RTEB(Code), ambos resultados son estado del arte por debajo de 300M de parámetros a fecha de 2026-12-04 (el siguiente con mejor puntuación es embeddinggemma-300m, con 308M). No se han publicado en la información disponible resultados desglosados por tarea ni comparaciones numéricas adicionales.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 47,66M de parámetros; en fp32 ocupa aproximadamente 190 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso 4 GB de VRAM) y en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) acelera el proceso, pero el diseño está optimizado para CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, con un consumo de memoria mínimo.
- Despliegue: sentence-transformers (PyTorch), ONNX Runtime (onnx/model.onnx, fp32, probado con onnxruntime 1.31.1 en CPU), OpenVINO (openvino/openvino_model.xml + .bin, probado con openvino 2026.5.0 en CPU) y text-embeddings-inference.
- Latencia y throughput: la model card no publica cifras absolutas. Recomienda embeber un texto por llamada para evitar padding y, si se agrupa en lotes, agrupar textos de longitud similar, ya que los tokens de padding cuestan lo mismo que los reales. En CPUs con AVX-512 BF16 o AMX, OpenVINO con hint bf16 fue la opción más rápida en sus pruebas frente a ONNX Runtime y PyTorch, manteniendo coseno ≥ 0,9999 con los embeddings fp32. El prefijo de 128 dimensiones no acelera la codificación (mismo forward pass), pero reduce el índice y acelera la búsqueda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CoIR nDCG@10 | Licencia | Formatos |
|---|---|---|---|---|---|
| denserepr-code-48M-EN-v1.2-matryoshka | 47,66M | 8.192 | 72,59 (384d) / 69,82 (128d) | Apache 2.0 | safetensors, ONNX, OpenVINO |
| LateOn-Code | 149M | no disponible | superior a 72,59 según model card | no disponible | no disponible |
| embeddinggemma-300m | 308M | no disponible | no disponible (mejor en RTEB(Code) que este modelo) | no disponible | no disponible |

La model card cita LateOn-Code (149M) y embeddinggemma-300m (308M) como los modelos más pequeños que superan a este en CoIR y RTEB(Code) respectivamente. No se dispone de sus especificaciones completas (contexto, licencia, formatos) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: tanto las consultas en lenguaje natural como el texto indexado deben estar en inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Es un modelo de embeddings, no generativo: no produce texto, código ni respuestas; únicamente vectores para similitud y recuperación.
- Riesgo de falsos positivos semánticos: como todo modelo denso, puede recuperar código sintácticamente distinto pero superficialmente similar; conviene combinarlo con filtros léxicos o reranking en producción.
- El truncado Matryoshka exige renormalización L2; si se compara con similitud coseno el efecto se mitiga, pero usar producto escalar sin renormalizar produce resultados incorrectos.
- Diferencia sutil pero importante en la tokenización: hay que aplicar `.strip()` al texto antes de tokenizar para replicar el comportamiento de sentence-transformers; sin ello, los embeddings difieren y la model card reporta desviaciones de hasta 0,3 nDCG@10 en sus pruebas.
- El padding cuesta lo mismo que los tokens reales: lotes con longitudes muy dispares degradan el throughput.
- El modelo es muy reciente (publicado en diciembre de 2026) y tiene un volumen de descargas muy bajo (5 descargas, 0 likes en el momento de la consulta), por lo que la validación por parte de la comunidad es todavía escasa.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo con garantías legales estrictas.
- No se han publicado análisis de sesgos ni evaluaciones de robustez frente a código malicioso u ofuscado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1.2-matryoshka
- Modelo base (preentrenamiento): https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Dataset lightonai/cornstack: https://huggingface.co/datasets/lightonai/cornstack
- Dataset codefuse-ai/F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Colección CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
- Dataset mteb/StackOverflowQA: https://huggingface.co/datasets/mteb/StackOverflowQA
- Dataset seeklhy/SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Dataset microsoft/rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset thinkerhui/CoSQA_Plus: https://huggingface.co/datasets/thinkerhui/CoSQA_Plus
- Dataset deepmind/code_contests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset BAAI/TACO: https://huggingface.co/datasets/BAAI/TACO
- Dataset open-r1/codeforces: https://huggingface.co/datasets/open-r1/codeforces
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web proporcionada.
