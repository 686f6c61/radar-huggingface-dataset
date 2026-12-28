# ImLinze/Atropos-0.8B

## Resumen

Atropos-0.8B es un modelo ligero de 752 millones de parámetros publicado por el usuario ImLinze bajo licencia Apache 2.0, construido sobre el backbone de Qwen/Qwen3.5-0.8B. No es un modelo generativo al uso: se presenta como un compilador de contexto neuronal con backbone compartido, orientado a tareas de extracción de características (pipeline `feature-extraction`), recuperación, reranking y selección de evidencia compacta sobre documentos largos, repositorios de código y datos estructurados.

Su propuesta diferencial es sustituir el índice léxico externo BM25 por un mecanismo puramente neuronal de recuperación multi-vectorial con salida temprana en la capa 8, complementado con un cross-encoder a profundidad completa en la capa 24 y un decodificador GRU de selección de bloques. Incluye además una política de enrutamiento (`RAW_BYPASS`, `FOCUS_MAP`, `ELEVATE_ONLY`, `SAFE_FOLD`) que degrada a modo sin pérdida cuando la compresión no es segura.

Es relevante ahora porque demuestra que un modelo de menos de 1.000 millones de parámetros puede superar a BM25 en recuperación multi-dominio (77,8 % frente a 61,5 % de R@8 en su conjunto de validación) y mantener precisión de contexto completo con compresiones de hasta 18,1×, lo que permite desplegar recuperación de contexto largo en Apple Silicon y en CPU mediante ONNX o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (24 capas, hidden size 1024) con cabeceras Atropos: salida temprana en capa 8, cross-encoder en capa 24, Candidate Set Attention y decodificador GRU de selección de bloques |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los experimentos cubren entradas de 32K a 96K tokens y documentos de 40K a 310K caracteres) |
| Tipos de cuantizacion | BF16 (PyTorch), MLX 8-bit y 4-bit, ONNX FP16/INT8/INT4, GGUF Q8_0 |
| Idiomas soportados | Inglés, chino y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, MLX, ONNX y GGUF |

## Arquitectura y entrenamiento

Atropos-0.8B reutiliza el backbone de Qwen3.5-0.8B (24 capas, dimensión oculta 1024) y añade tres componentes propios. En la capa 8, una salida temprana calcula representaciones densas y multi-vectoriales a nivel de bloque, combinadas con un canal neuronal de identidad exacta y token-IDF aprendido sobre los embeddings de tokens; esto reemplaza al índice BM25 externo manteniendo sensibilidad a identificadores exactos. En la capa 24, un cross-encoder atiende conjuntamente a la consulta, la evidencia ya elevada y los fragmentos candidatos, con una capa de Candidate Set Attention que modela interacciones entre bloques y un decodificador GRU secuencial que selecciona bloques mínimos no redundantes y decide cuándo parar, expandir o abstenerse.

El tercer componente es una puerta de riesgo calibrada que estima la confianza de cierre y el riesgo de omisión en el pool (AUROC de validación de 0,954) y enruta cada petición al modo de compilación más seguro (`RAW_BYPASS`, `FOCUS_MAP`, `ELEVATE_ONLY` o `SAFE_FOLD`). La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Las cabeceras y pesos de política se distribuyen en todos los formatos (`atropos_heads` y `atropos_policy`) con paridad de selección verificada al 100 % frente a BF16.

## Capacidades

- Recuperación multi-vectorial de bloques a nivel de documento sin índice BM25 externo.
- Reranking listwise y selección de evidencia mínima no redundante mediante decodificador GRU.
- Compilación de contexto con modos adaptativos y puerta de seguridad calibrada (AUROC 0,954).
- Abstención y degradación controlada a modos sin pérdida (`RAW_BYPASS`) ante entradas fuera de dominio.
- Sensibilidad a identificadores exactos (UUID, cadenas de punteros) mediante canal neuronal de token-IDF.
- Extracción de características (pipeline `feature-extraction`), con salida temprana en capa 8 y salida completa en capa 24.
- Soporte de inglés, chino y código.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documenta capacidad de generación libre de texto, visión ni audio.

## Casos de uso

- Recuperación en repositorios de código: el modelo indexa bloques de código y devuelve fragmentos relevantes sin BM25; en la evaluación de LongBench-v2 alcanza 75,0 % con 4K tokens (11,2× de compresión) frente a 62,5 % de BM25 a 8K, por lo que serviría para alimentar asistentes de código con presupuesto de contexto reducido.
- RAG sobre documentación extensa: con 90,0 % de R@8 y 100,0 % de R@24 en QA multi-documento, se usaría como etapa de recuperación y reranking previa a un LLM generador, recortando el contexto enviado y reduciendo coste por consulta.
- Seguimiento de punteros e identificadores: su canal de identidad exacta le permite resolver cadenas de referencias (IDs, UUID, punteros) con 85,4 % de R@8 frente a 75,0 % de BM25, útil en sistemas de trazabilidad y auditoría documental.
- Compresión de contexto en producción con presupuesto fijo: el modo `AUTO` conserva el 65,0 % de precisión global sin caída frente a contexto completo, adecuado para pipelines donde el contexto del LLM está limitado a 4K o 16K tokens.
- Procesamiento en dispositivo: los pesos MLX 8-bit (800 MB) y 4-bit (424 MB) con latencias de 31,9 ms y 32,0 ms en capa 8 sobre Apple M4 permiten ejecutar la recuperación localmente en portátiles sin GPU dedicada.
- Servicio de recuperación sobre CPU: las variantes ONNX INT8 (1,05 GB) e INT4 (432 MB) permiten desplegar el compilador de contexto con ONNXRuntime en entornos sin acelerador.
- Filtrado y abstención en dominios sensibles: la puerta de riesgo (`SAFE_FOLD`/`RAW_BYPASS`) permite rechazar o no comprimir entradas fuera de dominio, aplicable en entornos regulados donde una omisión silenciosa de información es inaceptable.
- Reranking de candidatos en buscadores internos: el cross-encoder de capa 24 puntúa conjuntamente consulta y fragmentos, integrándose como etapa de reordenación tras una recuperación inicial.

## Benchmarks y rendimiento

Recuperación multi-dominio retenida (5 dominios, n=174, sin BM25 externo):

| Dominio | Atropos R@8 | BM25 R@8 | Atropos R@24 | BM25 R@24 |
|---|---:|---:|---:|---:|
| Code & Engineering | 94,7 % | 54,5 % | 100,0 % | 87,8 % |
| Multi-Document QA | 90,0 % | 90,0 % | 100,0 % | 100,0 % |
| Pointer / Exact-ID Chains | 85,4 % | 75,0 % | 100,0 % | 78,1 % |
| Multi-Hop Reasoning | 70,0 % | 62,1 % | 89,6 % | 84,0 % |
| Long Dialogue | 48,8 % | 41,1 % | 68,8 % | 64,4 % |
| Media global | 77,8 % | 61,5 % | 91,3 % | 82,6 % |

Evaluación estratificada en THUDM/LongBench-v2 (n=40, protocolo oficial 0-shot MCQ):

| Metodo | No dialogo (n=33) | Code Repo (8) | Structured Data (5) | Single-Doc (10) | Multi-Doc (10) | Global (n=40) | Compresion |
|---|---:|---:|---:|---:|---:|---:|---:|
| Full Context (RAW) | 60,6 % | 87,5 % | 40,0 % | 40,0 % | 70,0 % | 65,0 % | 1,0× |
| Atropos v0.2 AUTO | 63,6 % | 87,5 % | 40,0 % | 40,0 % | 80,0 % | 65,0 % | Sin perdida / adaptativa |
| Atropos v0.2 16K | 57,6 % | 87,5 % | 60,0 % | 40,0 % | 50,0 % | 47,5 % | 2,6× |
| Atropos v0.2 4K | 51,5 % | 75,0 % | 40,0 % | 40,0 % | 50,0 % | 42,5 % | 9,4× |
| BM25 16K | 54,5 % | 87,5 % | 20,0 % | 40,0 % | 60,0 % | 50,0 % | 2,5× |
| BM25 8K | 51,5 % | 62,5 % | 20,0 % | 50,0 % | 60,0 % | 47,5 % | 4,8× |

Prueba de estrés NVIDIA RULER (32K-96K):

| Familia de tarea | Atropos 4K (sin BM25) | BM25 | AUTO (32K-96K, n=54) |
|---|---:|---:|---:|
| 4-Hop Variable Tracking (32K-64K) | 70,0 % | 45,0 % | 100,0 % (18/18) |
| Multi-Value Needle (32K-64K) | 100,0 % | 100,0 % | 100,0 % (18/18) |
| Multi-Key UUID (32K-64K) | 62,5 % (32K: 100 %) | 100,0 % | 100,0 % (18/18) |

Rendimiento por formato en Apple M4 (Metal):

| Formato | Huella | Diferencia salida temprana L8 | Latencia Apple M4 | Runtime |
|---|---:|---:|---:|---|
| PyTorch BF16 | 1,50 GB | referencia (5,0e-5 F32) | No medida | transformers + PyTorch |
| MLX 8-bit | 800 MB | 0,0089 | 31,9 ms (L8) / 94,7 ms (24L) | mlx-lm |
| MLX 4-bit | 424 MB | 0,1043 | 32,0 ms (L8) / 94,9 ms (24L) | mlx-lm |
| ONNX FP16 | 1,51 GB | 0,0045 | No medida | ONNXRuntime |
| ONNX INT8 | 1,05 GB | 0,0084 | No medida | ONNXRuntime |
| ONNX INT4 | 432 MB | 0,0583 | No medida | ONNXRuntime |
| GGUF Q8_0 | 812 MB | Verificado | No medida | llama.cpp |

## Requisitos de hardware

- VRAM estimada: 1,50 GB en BF16; 1,51 GB en ONNX FP16; 1,05 GB en ONNX INT8; 800-812 MB en MLX 8-bit o GGUF Q8_0; 424-432 MB en MLX 4-bit u ONNX INT4.
- GPU recomendadas: no se publican requisitos de GPU de datacenter; los datos disponibles son de Apple M4 con Metal y de ONNXRuntime.
- Cabe en GPU de consumo: sí, con una huella inferior a 1 GB en las cuantizaciones de 8 bits o inferiores, lo que lo sitúa al alcance de prácticamente cualquier GPU consumer actual.
- Opciones de despliegue: `transformers` con PyTorch, `mlx-lm` en Apple Silicon, ONNXRuntime y `llama.cpp` (formato GGUF Q8_0).
- Latencia y throughput: en Apple M4, 31,9 ms para la salida temprana L8 y 94,7 ms para las 24 capas en MLX 8-bit; 32,0 ms y 94,9 ms respectivamente en MLX 4-bit. No se publican medidas de throughput ni latencias para ONNX, GGUF o GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Relevancia recuperacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atropos-0.8B | 752 M | No disponible (evaluado hasta 96K) | R@8 medio 77,8 %; R@24 medio 91,3 % en su set de 5 dominios | Apache 2.0 | Hub, MLX, ONNX, GGUF |
| BM25 (referencia léxica) | No aplica | Sin limite fijo | R@8 medio 61,5 %; R@24 medio 82,6 % en el mismo set | No aplica (algoritmo) | Implementaciones estándar |
| Qwen/Qwen3.5-0.8B | ~0,8 B | No disponible | Depende de embeddings o uso generativo; no publica cifras en la información disponible | Según el modelo base | Hub |
| Otros modelos de recuperación de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento en diálogo largo es el más débil de su evaluación: 48,8 % de R@8 frente a 41,1 % de BM25, y 68,8 % de R@24, por debajo de la media de los otros dominios.
- En Multi-Key UUID a 64K obtiene 62,5 % frente al 100,0 % de BM25; la ventaja sobre BM25 no se sostiene en todos los rangos de longitud para ese tipo de tarea.
- La cuantización 4-bit introduce desviaciones numéricas mayores: 0,1043 en la salida temprana L8 en MLX 4-bit y 0,0583 en ONNX INT4, frente a 5,0e-5 de la referencia F32; conviene validar la paridad de selección antes de usarlas en producción.
- La model card no detalla los datos de entrenamiento, por lo que no es posible evaluar sesgos heredados de Qwen3.5-0.8B ni la cobertura real de dominios fuera de los cinco evaluados.
- El modelo cubre inglés, chino y código; no hay evidencia de rendimiento en castellano.
- No se documenta capacidad generativa ni de tool calling, por lo que no debe usarse como sustituto de un LLM en tareas de razonamiento abierto.
- Las cifras de LongBench-v2 se obtienen sobre una submuestra estratificada de n=40, con celdas de tan solo 5 casos en Structured Data, lo que limita la significación estadística de algunas comparaciones.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales sobre el modelo base Qwen/Qwen3.5-0.8B.
- El número de descargas (4) y likes (0) a fecha de consulta sugiere una validación comunitaria escasa.
- El repo ocupa 7,2 GB al incluir cuatro familias de formatos; el despliegue debe seleccionar únicamente el artefacto necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImLinze/Atropos-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluación LongBench-v2: https://huggingface.co/datasets/THUDM/LongBench-v2
- Tarjeta de benchmarks: https://huggingface.co/ImLinze/Atropos-0.8B/blob/main/atropos_benchmark_card.png
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
