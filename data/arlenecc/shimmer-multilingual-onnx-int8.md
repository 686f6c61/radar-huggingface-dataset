# arlenecc/shimmer-multilingual-onnx-int8

## Resumen

`arlenecc/shimmer-multilingual-onnx-int8` es una conversión a ONNX Runtime con cuantización int8 de un modelo de embeddings estáticos dispersos denominado `shimmer-multilingual`, basado en la librería `model2vec` (clase `SparseStaticModel`). A diferencia de los modelos de embeddings densos habituales, Shimmer no genera vectores densos normalizados, sino vectores dispersos asimétricos: las consultas y los documentos se codifican con modos distintos (`mode=0` para consulta, `mode=1` para documento) y se puntúan mediante producto escalar disperso, sin normalización L2 ni similitud coseno.

El paquete es autocontenido: incluye el grafo ONNX (`model.onnx`, opset 18, IR 9), el tokenizador original (`tokenizer.json`), la configuración original (`config.json`), un informe de cuantización (`quantization.json`), el script de conversión, un ejemplo de inferencia en Python y una integración completa en Swift (`ShimmerSparseEmbedding.swift`). El modelo pesa aproximadamente 31,4 MB, lo que lo hace apto para despliegue en dispositivos con recursos muy limitados.

Su relevancia radica en que permite ejecutar recuperación de información multilingüe (chino, inglés, japonés, tailandés, francés con acentos, cirílico) con un coste computacional mínimo, sin GPU y con un único fichero ONNX, lo que simplifica la integración en aplicaciones móviles o entornos embebidos mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos dispersos (model2vec `SparseStaticModel`), exportado a grafo ONNX (opset 18, IR 9) |
| Parametros totales | No disponible (modelo de embeddings estáticos; el fichero pesa ~31,4 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo generativo; procesa tokens de entrada sin ventana de contexto definida) |
| Tipos de cuantizacion | int8 simétrico por fila (`row_scale = max(abs(row)) / 127`, `zero_point = 0`); `diag_i8` comparte la escala de fila |
| Idiomas soportados | Multilingüe: validado con muestras en chino, inglés, japonés, tailandés, francés con acentos y cirílico |
| Licencia | No disponible |
| Formato de pesos | ONNX (`model.onnx`), tokenizador `tokenizer.json`, configuración `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un modelo de embeddings estáticos dispersos de `model2vec`, no un transformer. Cada token tiene asociado un vector disperso codificado en formato CSR (compressed sparse row) con `code[id][col]`, más un vector diagonal `diagonal[id]` para consultas. La inferencia no ejecuta capas de atención ni de feed-forward: consiste en operaciones de acumulación sobre las filas CSR correspondientes a los tokens de entrada.

El algoritmo de codificación, según la model card, es el siguiente. Para consultas (`mode=0`), el peso de cada token es `sqrt(count) * diagonal[id] ^ norm_coefficient`, con `norm_coefficient=1.5`. Para documentos (`mode=1`), se acumula `count * code[id][col]` sobre las filas CSR de los tokens y se aplica `weight = sum(col) ^ 0.7 * max(length, 1) ^ -0.4`, emitiendo `(1 + k1) / (1 + k1 / weight)` con `k1=0.2`; el valor emitido es el peso de columna saturado, no multiplicado de nuevo por `sum(col)`. Los parámetros `k1`, `norm_coefficient`, `length_exponent` y `pool_exponent=0.7` están fijados dentro del grafo `model.onnx`, por lo que modificar `config.json` no altera la inferencia.

La cuantización int8 se aplica a `embeddings.data` con escala simétrica por fila; `indptr`, `indices` y `row_scale` se almacenan como inicializadores ONNX. El error medido del codebook es: error absoluto máximo en datos `0.0097073`, error relativo L2 en datos `0.0042991` y error absoluto máximo en la diagonal `3.58e-7`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generación de embeddings dispersos asimétricos para consultas y documentos, con modos diferenciados (`mode=0` y `mode=1`).
- Recuperación de información mediante producto escalar disperso (no coseno, no L2).
- Soporte multilingüe validado en chino, inglés, japonés, tailandés, francés con acentos y cirílico.
- Tokenización con `tokenizer.json` original de Hugging Face, incluyendo tokens añadidos y caracteres CJK.
- Ejecución autocontenida en ONNX Runtime sin dependencias del framework original.
- Integración nativa en Swift mediante `ShimmerSparseEmbedding.swift` (tokenizador + sesión ORT).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el modelo cabe en ~31,4 MB y se ejecuta con ONNX Runtime en iOS o Android mediante la integración Swift incluida, permitiendo indexar y consultar documentos localmente sin conexión ni GPU.
- Recuperación de información multilingüe en corpus mixtos: al soportar chino, inglés, japonés, tailandés y cirílico, es adecuado para motores de búsqueda que cruzan idiomas en un mismo índice disperso, puntuando con producto escalar.
- Filtrado y deduplicación de documentos a gran escala: los vectores dispersos permiten almacenar solo índices y valores no nulos (`indices`, `values`), reduciendo el espacio frente a embeddings densos y acelerando la comparación por producto escalar.
- Reranking ligero en pipelines de RAG: tras una recuperación inicial con BM25 o un índice denso, Shimmer puede puntuar pares consulta-documento con latencia mínima al no requerir GPU, sirviendo como etapa de refinamiento.
- Búsqueda en dispositivos embebidos o edge computing: el grafo ONNX único y la cuantización int8 permiten desplegar el modelo en Raspberry Pi o dispositivos con CPU limitada donde un transformer de embeddings sería inviable.
- Integración en aplicaciones Swift nativas: el paquete incluye `ShimmerSparseEmbedding.swift` y `example_swift.swift`, con verificación de que los IDs de token coinciden con la implementación Python en 8/8 muestras multilingües y que la puntuación Swift (`2.9418268`) coincide con la de Python (`2.941827`).
- Indexación de documentación técnica interna: con un tamaño de 31,4 MB y sin necesidad de normalización, se puede mantener un índice disperso actualizado incrementalmente en servidores de recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. La model card sí incluye métricas de validación de la conversión ONNX frente al modelo original:

| Metrica | Resultado |
|---|---|
| Error absoluto maximo en `encode_query` | 1.19e-7 |
| Coseno minimo en `encode_query` | 1.000000 |
| Error relativo de self-dot en `encode_query` | 0 |
| Error absoluto maximo en `encode_document` | 0.0268199 |
| Coseno minimo en `encode_document` | 0.999966 |
| Error relativo maximo de self-dot en `encode_document` | 0.000629159 |
| Acuerdo Top-1 en recuperacion | 6/6 |
| Error relativo maximo de dot-score en recuperacion | 0.00146623 |
| Error absoluto maximo del codebook (datos) | 0.0097073 |
| Error relativo L2 del codebook (datos) | 0.0042991 |
| Error absoluto maximo del codebook (diagonal) | 3.58e-7 |
| Coincidencia de IDs de token en Swift | 8/8 muestras multilingues |
| Puntuacion Swift vs Python (par consulta-documento) | 2.9418268 vs 2.941827 |

Las pruebas se realizaron con Python 3.13, numpy 2.5.5, onnx 1.23.2, onnxruntime 1.31.0, safetensors 0.8.0 y `model2vec[sparse]` 0.13.0, sobre 12 muestras (6 pares consulta-documento) en chino, inglés, japonés y tailandés.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el modelo pesa ~31,4 MB en int8 y puede ejecutarse íntegramente en memoria RAM.
- GPU recomendadas: no requiere GPU; ONNX Runtime puede ejecutarse en CPU. En caso de usar GPU, cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) serviría, pero no aporta ventaja significativa dado el tamaño del modelo.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (móviles, Raspberry Pi, CPUs de servidor).
- Opciones de despliegue: ONNX Runtime (Python y Swift vía `onnxruntime-swift-package-manager` con `OnnxRuntimeBindings`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de embeddings estáticos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, los modelos de la familia `model2vec` (embeddings estáticos destilados de sentence transformers) serían los comparables naturales, pero no se aportan cifras de parámetros, contexto, rendimiento ni licencia de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shimmer-multilingual-onnx-int8 | No disponible (~31,4 MB en int8) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas model2vec | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Los vectores son dispersos y asimétricos: usar `mode=0` para consultas y `mode=1` para documentos; no aplicar normalización L2 ni similitud coseno, sino producto escalar disperso.
- Los parámetros `k1`, `norm_coefficient`, `length_exponent` y `pool_exponent` están fijados dentro de `model.onnx`; modificar `config.json` no cambia la inferencia.
- La cuantización int8 introduce errores medibles: error absoluto máximo de 0.0268199 en `encode_document` y error relativo de dot-score de hasta 0.00146623 en recuperación. En 2 muestras cortas, dos códigos pequeños se redondean a cero bajo int8, alterando el número de valores no nulos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creó y actualizó el 2026-12-18; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- No se dispone de información sobre sesgos, riesgos de alucinación (no aplica al no ser generativo), límites de longitud de entrada ni cobertura lingüística más allá de las muestras validadas.
- El tamaño del repositorio figura como 0.0 GB en los metadatos de Hugging Face, aunque la model card indica ~31,4 MB para `model.onnx`; conviene verificar el contenido real del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/shimmer-multilingual-onnx-int8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
