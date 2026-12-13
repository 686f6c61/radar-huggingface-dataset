# IA0x00/codesage-reranker-minilm-l6-header

## Resumen

CodeSage MiniLM-L6 code reranker (header-augmented) es un cross-encoder de 22,7 millones de parámetros desarrollado por el usuario IA0x00 para la herramienta de búsqueda de código CodeSage. Se trata de un modelo destilado a partir de `cross-encoder/ms-marco-MiniLM-L6-v2`, reentrenado para reordenar fragmentos de código recuperados por un buscador denso, incorporando metadatos de cabecera (ruta de fichero y símbolos) en el texto del documento.

El modelo resuelve el problema del reordenamiento (reranking) en pipelines de búsqueda de código: dado un conjunto de fragmentos candidatos recuperados por un retriever denso como `jinaai/jina-embeddings-v2-base-code`, el cross-encoder asigna una puntuación de relevancia a cada par (consulta, fragmento) para mejorar el orden final. Está empaquetado en formato ONNX (fp32 portable y fp16 optimizado para CUDA) y se distribuye con licencia Apache-2.0.

Su relevancia radica en que ofrece una mejora medible sobre el cross-encoder base en benchmarks de búsqueda de código multilingüe (8 lenguajes) con una latencia de inferencia reducida, en un paquete de solo 0,1 GB que puede ejecutarse en hardware de consumo. Es un componente especializado, no un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (MiniLM-L6, 6 capas) |
| Parametros totales | 22,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento del tokenizador WordPiece) |
| Tipos de cuantizacion | fp32 (ONNX portable), fp16 (ONNX CUDA optimizado); no se documentan otras |
| Idiomas soportados | no disponible (entrenado sobre código en C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` fp32, `model_cuda_fp16.onnx` fp16) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM-L6, con 6 capas transformer y 22,7 M de parámetros, destilado del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`. La destilación se realizó usando como profesor a `Qwen/Qwen3-Reranker-4B`, cuyas puntuaciones se calcularon sobre 198.409 pares duros (consulta, fragmento de código) con negativos difíciles, minados de 16 repositorios públicos con licencias permisivas en 8 lenguajes (C, C++, Go, JavaScript, PHP, Python, Rust, TypeScript). Las consultas combinan consultas reales extraídas de commits de Git con consultas sintéticas generadas por `Qwen/Qwen2.5-Coder-14B-Instruct`.

La innovación principal es la aumentación de cabecera: los documentos se prefijan con `# <file_path>` y líneas de cabecera superpuestas `# <symbol> (<kind>)` cuando el fragmento no comienza ya con la ruta de fichero. Esto proporciona al cross-encoder señales estructurales sobre la ubicación y el tipo de símbolo del fragmento. El modelo se exportó a ONNX con opset 14 (fp32, diferencia máxima de logits frente a PyTorch de 4,77e-06) y una variante fp16 con fusiones del optimizador BERT de ONNX Runtime (`EmbedLayerNormalization`, 6 x `Attention`, `SkipLayerNormalization`, `BiasGelu`), con una correlación de Spearman de 0,999908 y diferencia máxima de 0,0126 frente a fp32.

## Capacidades

- Puntuación de relevancia (reranking) de pares (consulta, fragmento de código) mediante cross-encoder.
- Búsqueda de código en 8 lenguajes: C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript.
- Procesamiento de metadatos de cabecera: ruta de fichero y símbolos con su tipo (función, clase, etc.).
- Soporte de reranking con consulta fusionada (fused-query reranking), activado por defecto en CodeSage.
- Inferencia en CPU (ONNX fp32 portable) y GPU (ONNX fp16 con CUDA Execution Provider).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reordenamiento en buscadores de código internos: integrado como segunda etapa tras un retriever denso, puntúa los 50 mejores fragmentos candidatos y reordena los resultados, mejorando recall@10 y MRR según los deltas medidos.
- Asistencia a desarrolladores en IDE: dado un fragmento de consulta en lenguaje natural, localiza la función o clase relevante en un repositorio multi-lenguaje con contexto de ruta y símbolo.
- Búsqueda sobre repositorios poliglotas: su entrenamiento en 8 lenguajes permite usarlo en monorepos que mezclan TypeScript, Go, Python y Rust sin un modelo por lenguaje.
- Recuperación para agentes de código: sirve como componente de recuperación en pipelines RAG sobre bases de código, alimentando a un LLM generador con fragmentos mejor ordenados.
- Detección de duplicados y fragmentos huérfanos: la tasa de fallo (miss rate) se reduce, lo que ayuda a evitar fragmentos irrelevantes en la ventana de contexto.
- Despliegue en entornos con recursos limitados: el modelo fp16 corre en una GPU de portátil (RTX 4080 Laptop) con latencia media de 8,5 ms para 50 pares, lo que permite usarlo en herramientas de escritorio.
- Evaluación offline de pipelines de búsqueda: al ser determinista y ligero, se puede usar para medir mejoras de recall y MRR en conjuntos de validación propios.

## Benchmarks y rendimiento

Evaluación end-to-end dentro de CodeSage (retriever denso `jinaai/jina-embeddings-v2-base-code`, top-10, ventana de rerank de 50 fragmentos) frente a `cross-encoder/ms-marco-MiniLM-L6-v2`, sobre benchmarks disjuntos por repositorio de 8 lenguajes (160 consultas por split, 8 repositorios por split, mitad consultas de commits de Git y mitad consultas de LLM):

| Split | Delta recall@5 | Delta recall@10 (IC 95%) | Delta MRR (IC 95%) | Delta miss rate |
|---|---:|---:|---:|---:|
| Dev (8 repos, 160 consultas) | +0,0427 | +0,0177 [+0,0031, +0,0354] | +0,0363 [+0,0115, +0,0611] | -0,0125 |
| Holdout sellado (8 repos, 160 consultas) | +0,0187 | +0,0115 [-0,0031, +0,0271] | +0,0320 [+0,0085, +0,0531] | -0,0125 |

Latencia de inferencia en caliente (ONNX Runtime 1.24.4, CUDA EP, RTX 4080 Laptop GPU, 50 pares por consulta, 20 lotes): mediana de 8,503 ms y p95 de 10,012 ms con `model_cuda_fp16.onnx`, frente a 9,289 ms y 10,396 ms de `IA0x00/ms-marco-MiniLM-L6-v2-codesage`.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB para el modelo fp16 en GPU; el fp32 portable ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con soporte de CUDA Execution Provider de ONNX Runtime; el autor reporta mediciones en RTX 4080 Laptop.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU con el grafo fp32 portable.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA EP), integración nativa en CodeSage mediante `.codesage/config.toml`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un cross-encoder ONNX).
- Latencia y throughput: 8,503 ms de mediana y 10,012 ms p95 para 50 pares por consulta en RTX 4080 Laptop GPU; throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| CodeSage MiniLM-L6 (este) | 22,7 M | 512 tokens | ONNX fp32/fp16 | Apache-2.0 | Aumentación de cabecera, destilado de Qwen3-Reranker-4B |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | 22,7 M | 512 tokens | safetensors/PyTorch | Apache-2.0 | Modelo base; sin especialización en código ni cabeceras |
| `IA0x00/ms-marco-MiniLM-L6-v2-codesage` | 22,7 M | 512 tokens | ONNX | no disponible | Variante previa del mismo autor; latencia ligeramente superior (9,289 ms mediana) |
| `Qwen/Qwen3-Reranker-4B` | 4 B | no disponible | safetensors | no disponible | Profesor de la destilación; mucho mayor y más costoso de desplegar |

## Limitaciones y advertencias

- Modelo especializado en reranking: no genera texto ni responde preguntas; solo puntúa pares (consulta, fragmento).
- Ventana de 512 tokens: fragmentos de código más largos se truncan, lo que puede perder contexto relevante en funciones extensas.
- Entrenado sobre 8 lenguajes concretos (C, C++, Go, JavaScript, PHP, Python, Rust, TypeScript); el rendimiento en otros lenguajes no está documentado.
- El delta de recall@10 en el holdout sellado incluye el cero en su intervalo de confianza ([-0,0031, +0,0271]), por lo que la mejora en esa métrica no es concluyente en ese split.
- Riesgo de sesgo heredado del profesor (`Qwen3-Reranker-4B`) y del corpus de repositorios públicos utilizado; no se documentan análisis de sesgo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en la puntuación de relevancia.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; verificar los checksums publicados antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica ausencia de validación comunitaria.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha actual, lo que conviene tener en cuenta al evaluar su procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IA0x00/codesage-reranker-minilm-l6-header
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Generador de consultas sintéticas: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio CodeSage: https://github.com/iliaal/codesage
- Variante previa del autor: `IA0x00/ms-marco-MiniLM-L6-v2-codesage` (referenciada en la model card; sin URL directa en la información disponible)
- Retriever denso evaluado: `jinaai/jina-embeddings-v2-base-code` (referenciado en la model card; sin URL directa en la información disponible)
