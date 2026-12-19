# ai-babai/Yuanbao-Reranker-0.6B-ONNX

## Resumen

Yuanbao-Reranker-0.6B-ONNX es una conversión a formato ONNX Runtime y cuantización del modelo base Yuanbao-Search/Yuanbao-Reranker-0.6B, un cross-encoder de 0,6 mil millones de parámetros especializado en reranking de pasajes para pipelines de recuperación aumentada por generación (RAG). La conversión y cuantización la firma Maksim Popkov bajo el usuario ai-babai, y se publica con licencia Apache 2.0.

El modelo resuelve la segunda etapa del retrieval: dado un conjunto de candidatos devueltos por un buscador vectorial o léxico, reordena los pasajes por relevancia respecto a una consulta. La variante cuantizada reduce el tamaño del grafo y los pesos de 567,1 MB (Q4F16 de referencia) a 352,5 MB en la build nativa CUDA, con una caída de nDCG@10 de 0,00204 puntos en el conjunto RuBQ, y a 360,0 MB en la build portable para CPU.

Es relevante porque demuestra que la cuantización ternaria (PTQ1_0) aplicada únicamente a la tabla de embeddings, combinada con proyecciones Q4 en las 196 capas lineales, mantiene prácticamente intacta la calidad de ranking con una reducción de VRAM de 1388 MiB a 876 MiB en una RTX 4090. El modelo se distribuye como grafo y pesos ONNX sin tokenizador ni código de inferencia empaquetado, con dos perfiles: `native/` (CUDA con operadores PTQ1_0 empaquetados) y `portable/` (CPU con códigos ternarios en campos de dos bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (modelo base Yuanbao-Reranker-0.6B), 196 proyecciones lineales |
| Parametros totales | 0,6B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite usado en la evaluación RuBQ) |
| Tipos de cuantizacion | Q4 en las 196 proyecciones lineales; tabla de embeddings en PTQ1_0 (ternaria, bloques de 256 con transformada de Hadamard con signo) con 30.000 filas en FP16; perfil de referencia Q4F16 |
| Idiomas soportados | No disponibles (evaluado principalmente en ruso con RuBQ; ejemplo de la model card en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo y pesos), dos perfiles: `native/model.onnx` y `portable/model.onnx` |
| Libreria | onnxruntime |
| Pipeline | text-ranking |
| Tamano del repo | 0,5 GB |
| Perfil CUDA (Q4 + PTQ1_0) | 352,5 MB |
| Perfil CPU (Q4 + PTQ1_0) | 360,0 MB |
| Perfil de referencia Q4F16 | 567,1 MB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 0,6B parámetros derivado de Yuanbao-Search/Yuanbao-Reranker-0.6B, referenciado en el paper arXiv:2611.10405. La model card de esta conversión no detalla la arquitectura interna del modelo base ni los datos de entrenamiento originales (número de tokens, composición del dataset, si hubo RLHF o DPO); esa información corresponde al modelo base y no está disponible en la información proporcionada.

La innovación técnica de esta variante está en la cuantización: solo la tabla de embeddings usa pesos ternarios (PTQ1_0), con 30.000 filas protegidas en FP16 para preservar calidad. Las 196 proyecciones lineales usan Q4. La tabla ternaria emplea una transformada de Hadamard con signo en bloques de 256. El perfil portable almacena los mismos códigos ternarios en campos de dos bits; el perfil nativo usa operadores PTQ1_0 empaquetados que requieren una build específica de ONNX Runtime (commit f10bb94f27, Windows x64, CPython 3.14). Ambos grafos se generaron desde el mismo checkpoint BF16, cambiando únicamente la representación de la tabla de lookup. Los pesos del tokenizador no se incluyen en el repo; el script `run.py` usa la librería `tokenizers` en versión 0.22.2.

## Capacidades

- Reranking de pasajes: asigna una puntuación de relevancia a cada par consulta-documento y devuelve las puntuaciones en el orden de entrada.
- Integración en pipelines RAG como etapa de reordenación tras un retrieval inicial (denso o léxico).
- Inferencia en CPU con ONNX Runtime estándar (perfil `portable/`).
- Inferencia en GPU CUDA con el perfil `native/` y la build de ONNX Runtime con operadores PTQ1_0.
- Procesamiento por lotes: la evaluación usa lotes de 8 pares de 128 tokens y lotes de 32 pares en la prueba de throughput.
- Multilingüe: evaluado en ruso (RuBQ) e inglés (SciFact); el conjunto completo de idiomas soportados no está disponible.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reranking en pipelines RAG en producción: tras recuperar N candidatos con un buscador vectorial, el modelo reordena los pasajes por relevancia antes de pasarlos al generador. Su ventana de 512 tokens y su tamaño de 352,5 MB en CUDA permiten ejecutarlo en la misma GPU que el modelo generativo con un consumo de VRAM de 876 MiB.
- Búsqueda documental en CPU sin GPU: el perfil `portable/` de 360,0 MB funciona con ONNX Runtime 1.32.0 estándar, lo que permite desplegar reranking de calidad en servidores sin acelerador.
- Atención al cliente con base de conocimiento: reordenar fragmentos de documentación recuperados para una consulta de usuario antes de construir el prompt de respuesta, con latencia mediana de 10,20 ms por lote de 8 pares de 128 tokens en RTX 4090.
- Búsqueda interna en corpus rusos: el modelo fue evaluado en RuBQ con 3.656 pares y nDCG@10 de 0,83686 en la variante cuantizada, lo que lo hace adecuado para recuperación en ruso.
- Verificación de evidencia en pipelines de QA: usar las puntuaciones del reranker para filtrar pasajes con baja relevancia antes de la generación, reduciendo alucinaciones por contexto irrelevante.
- Evaluación offline de sistemas de recuperación: el modelo permite recalcular métricas de ranking (nDCG@10, MRR@10) sobre conjuntos de validación propios con un coste de cómputo bajo.
- Servicio de ranking por lotes en CUDA: la prueba de throughput procesa todos los pares de RuBQ a lote 32 en 9,34 segundos (variante compacta) frente a 9,62 segundos (Q4F16), con un pico de RAM de proceso de 1.182 MiB frente a 1.057 MiB.

## Benchmarks y rendimiento

Evaluación en RuBQ (3.656 pares, prompt Horizon, límite de 512 tokens, RTX 4090):

| Perfil | MB | ΔVRAM (MiB) | Latencia 8 x 128 (ms) | nDCG@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| Q4F16 (referencia) | 567,06 | 1388 | 10,51 | 0,83890 | 0,82990 |
| q4-ptq1_0-emb (CUDA) | 352,46 | 876 | 10,20 | 0,83686 | 0,82951 |

Datos adicionales de la evaluación:

- Ambos modelos colocaron el mismo documento en primera posición en 144 de 150 consultas rusas.
- Intervalo de confianza del 95% para la diferencia de nDCG@10 entre el modelo compacto y Q4F16: de −1,06 a +0,54 puntos porcentuales.
- Throughput a lote 32: 9,34 s (compacto) frente a 9,62 s (Q4F16).
- Pico de RAM de proceso a lote 32: 1.182 MiB (compacto) frente a 1.057 MiB (Q4F16).
- Comprobación diagnóstica RuBQ / SciFact con 12 consultas y 8 candidatos por conjunto: nDCG@10 de 0,96042 / 0,91938 (nativo) frente a 0,96042 / 0,91638 (Q4F16). Ambos modelos mantuvieron el mismo primer documento en las 24 consultas.
- La latencia se mide como mediana de 30 llamadas en caliente en dos procesos, excluyendo tokenización. ΔVRAM es el máximo de memoria de dispositivo muestreado por encima del fondo en longitudes 32, 128 y 512.

## Requisitos de hardware

- VRAM estimada en CUDA: 876 MiB de memoria de dispositivo por encima del fondo para el perfil `q4-ptq1_0-emb`; 1388 MiB para el perfil Q4F16 de referencia.
- GPU recomendada en la evaluación: RTX 4090 (todos los datos de rendimiento se midieron en ella).
- Cabe en GPU de consumo: sí, con 876 MiB de VRAM adicional el perfil compacto cabe en cualquier GPU con al menos 1 GB libre.
- CPU: el perfil `portable/` de 360,0 MB funciona con ONNX Runtime 1.32.0 estándar; la model card solo verificó que la inferencia funciona en CPU, sin datos de latencia.
- Despliegue: ONNX Runtime. El perfil CUDA requiere la build f10bb94f27 (Windows x64, CPython 3.14, artefacto de CI con DLL de ORT sin firmar); la build estándar 1.32.0 no incluye los operadores PTQ1_0 empaquetados.
- Dependencias del script de ejemplo: `huggingface_hub`, `onnxruntime==1.32.0`, `numpy`, `tokenizers==0.22.2`.
- Latencia: 10,20 ms por lote de 8 pares de 128 tokens en RTX 4090 (perfil compacto).
- Throughput: 9,34 s para todos los pares de RuBQ a lote 32 en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 RuBQ | Licencia | Formato |
|---|---|---|---|---|---|
| Yuanbao-Reranker-0.6B-ONNX (Q4 + PTQ1_0) | 0,6B | 512 tokens | 0,83686 | Apache 2.0 | ONNX (352,5 MB CUDA / 360,0 MB CPU) |
| Yuanbao-Reranker-0.6B-ONNX (Q4F16) | 0,6B | 512 tokens | 0,83890 | Apache 2.0 | ONNX (567,1 MB) |
| Yuanbao-Reranker-0.6B (base, BF16) | 0,6B | no disponible | no disponible | Apache 2.0 | safetensors (no disponible en la información) |
| Yuanbao-Reranker-0.6B-GGUF | 0,6B | no disponible | no disponible | Apache 2.0 | GGUF (referenciado en la model card) |

La model card menciona una variante GGUF del mismo modelo base y una colección "Russian RAG on ONNX" con Giga Embeddings, pero no se proporcionan resultados de benchmarks de esas variantes en la información disponible. No se dispone de datos de otros rerankers comparables (por ejemplo, de otros tamaños o familias) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la etiqueta `experimental` aparece en los tags del repositorio.
- No es un modelo generativo: solo produce puntuaciones de relevancia por par consulta-documento; las puntuaciones no están calibradas y solo son comparables dentro de una misma consulta.
- Candidatos cercanos pueden intercambiar posiciones: la model card advierte que documentos con puntuaciones próximas pueden alternar su orden.
- El perfil CUDA requiere una build no estándar de ONNX Runtime (commit f10bb94f27, Windows x64, CPython 3.14) distribuida como artefacto de CI con DLL sin firmar; la build estándar 1.32.0 no soporta los operadores PTQ1_0 empaquetados.
- El perfil CPU no tiene datos de latencia ni de calidad de ranking publicados; solo se verificó que la inferencia funciona.
- No se incluye tokenizador en el repositorio; el script de ejemplo depende de `tokenizers==0.22.2`.
- Idiomas soportados no documentados: la evaluación se centra en ruso (RuBQ) con una comprobación en inglés (SciFact); el rendimiento en otros idiomas es desconocido.
- La evaluación de calidad se realizó con un prompt específico ("Horizon prompt") y un límite de 512 tokens; cambiar el prompt o la longitud puede alterar los resultados.
- La selección de la variante compacta se hizo tras inspeccionar una variante más pequeña en el mismo conjunto de 30.000 filas protegidas, lo que introduce un posible sesgo de selección en la evaluación.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y las notas de terceros (LICENSE, NOTICE, THIRD_PARTY_NOTICES.md).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Variante GGUF: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF
- Colección Russian RAG on ONNX: https://huggingface.co/collections/ai-babai/russian-rag-on-onnx-giga-embeddings-and-yuanbao-reranker-6b1d555f7c5d0864f8d27dc2
- Paper: https://arxiv.org/abs/2611.10405
- Dataset RuBQ (MTEB): https://huggingface.co/datasets/mteb/RuBQReranking
- Build de ONNX Runtime con operadores PTQ1_0: https://github.com/microsoft/onnxruntime/commit/f10bb94f27576067e79483470d63ffd8eaabc1df
- Artefacto CI Windows CUDA: https://github.com/microsoft/onnxruntime/actions/runs/48862631119
- Perfil nativo CUDA: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX/tree/main/native
- Perfil portable CPU: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX/tree/main/portable
- Sumas SHA-256: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX/blob/main/SHA256SUMS
- Metadatos del modelo: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX/blob/main/model-info.json
