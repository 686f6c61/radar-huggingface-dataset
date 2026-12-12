# elcodabra/seklu-reranker-bge-m3-coreml

## Resumen

seklu-reranker-bge-m3-coreml es una conversión a Core ML del cross-encoder BAAI/bge-reranker-v2-m3, publicada por el usuario elcodabra. Su función no es generar texto, sino reordenar documentos candidatos en función de su relevancia respecto a una consulta: recibe pares consulta-pasaje y devuelve una puntuación de relevancia por par. Está pensado como el paso opcional de "búsqueda exhaustiva" de Seklu / Finder+ en macOS, donde reordena los 20 archivos más próximos a una consulta leyendo el contenido de cada uno.

El modelo es un Transformer encoder de tipo cross-encoder con pesos cuantizados a int8 y cómputo en fp16, empaquetado como `Reranker.mlmodelc` con una ventana fija de 8 pares de 256 tokens. No incluye tokenizador en formato Hugging Face, sino un vocabulario XLM-R SentencePiece exportado como `vocab.tsv`. El repositorio ocupa 0,9 GB y la licencia es Apache-2.0, heredada del modelo original.

Su relevancia es acotada pero clara: demuestra una vía práctica para llevar un reranker multilingüe a la GPU de Apple silicon con latencia de 0,19 s por lote de 8 pares y una degradación numérica pequeña frente a PyTorch (0,13 en los logits). Es una pieza de infraestructura de búsqueda local, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (base: BAAI/bge-reranker-v2-m3, familia XLM-R) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por par; 8 pares por inferencia (forma fija 8x256) |
| Tipos de cuantizacion | int8 en pesos, fp16 en computo |
| Idiomas soportados | en, ru, es (segun la model card; el vocabulario XLM-R cubre mas, sin garantia) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mlmodelc` (Core ML compilado); vocabulario en `vocab.tsv`; distribucion en ZIP de 520.748.750 bytes |

## Arquitectura y entrenamiento

El modelo subyacente, BAAI/bge-reranker-v2-m3, es un cross-encoder basado en la familia XLM-R que puntua la relevancia conjunta de una consulta y un pasaje. Esta versión no reentrena ni modifica los pesos: los convierte a Core ML con cuantización int8 y cómputo fp16. La entrada son dos tensores int32 de forma 8x256, `input_ids` y `attention_mask`, con el formato `<s> query </s></s> passage </s>` y relleno con id 1; la salida es un tensor `score` con 8 logits, donde un valor mayor indica mayor relevancia.

La conversión fija la forma del grafo a exactamente 8 pares de 256 tokens, lo que condiciona el uso: no admite lotes ni longitudes distintas sin recompilar. El autor documenta que el modelo debe ejecutarse en CPU + GPU, porque en el Neural Engine parte del grafo no compila y cada carga tarda entre 40 y 100 s. La fidelidad numérica verificada es de 0,03 de diferencia en los logits frente a la ejecución en Core ML de Python y de 0,13 frente a PyTorch. No se documentan datos de entrenamiento propios, ni fases de RLHF/DPO, ni innovaciones de decodificación; es una conversión de formato.

## Capacidades

- Puntuación de relevancia consulta-pasaje (text classification en formato cross-encoder).
- Reordenación (reranking) de un conjunto de hasta 8 documentos por inferencia.
- Procesamiento multilingüe limitado a los idiomas declarados en la model card: inglés, ruso y español.
- Ejecución local en macOS 15 o superior sobre GPU de Apple silicon, sin servicios externos.
- Integración en pipelines de búsqueda como segunda fase tras un recuperador vectorial (el autor lo usa sobre las salidas de e5 v3).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión ni audio.

## Casos de uso

- Búsqueda de archivos en el escritorio de macOS: reordenar los 20 documentos más próximos a una consulta leyendo su contenido, que es exactamente el escenario para el que se publicó y donde el autor mide hit@1 de 20 a 25 sobre 44 consultas privadas.
- Segunda fase de un pipeline RAG local: recuperar candidatos con un modelo de embeddings y usar este reranker para reordenar los 8 mejores antes de pasarlos a un LLM, con la ventaja de que todo queda en el dispositivo.
- Búsqueda multilingüe en inglés, ruso y español: útil en bases documentales mixtas donde la consulta y el pasaje pueden estar en idiomas distintos, siempre dentro de los tres idiomas declarados.
- Filtrado de resultados en herramientas de notas o gestores documentales: descartar pasajes irrelevantes antes de mostrarlos al usuario, aprovechando la puntuación escalar por par.
- Prototipado de sistemas de recuperación en Apple silicon: sirve para validar la calidad de un reranker en local antes de invertir en infraestructura GPU, con 0,19 s por lote de 8 pares.
- Evaluación comparativa de recuperadores: al ser una conversión fiel del original (0,13 de desviación frente a PyTorch), permite medir en Mac la mejora de reordenar frente a no reordenar sin depender de un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí aporta una evaluación propia sobre un conjunto privado de 44 consultas de búsqueda de archivos sobre documentos personales reales, reordenando el top 20 del modelo e5 v3:

| Metrica | Antes del reranker | Despues del reranker |
|---|---|---|
| hit@1 | 20 | 25 |
| hit@10 | 39 | 42 |
| MRR | 0,64 | 0,71 |

Además, se documenta una latencia de 0,19 s por lote de 8 pares en GPU de Apple silicon y una fidelidad numérica de 0,03 frente a Core ML en Python y 0,13 frente a PyTorch.

## Requisitos de hardware

- Entorno obligatorio: macOS 15 o superior y Apple silicon; el modelo no está pensado para otras plataformas.
- Ejecución en CPU + GPU del SoC; el Neural Engine no es viable porque parte del grafo no compila y la carga tarda 40-100 s.
- VRAM: no disponible de forma explícita; el ZIP pesa 520.748.750 bytes y los pesos son int8, por lo que la huella en memoria es del orden de cientos de MB, pero no se publica una cifra concreta.
- GPU recomendadas: cualquier chip de la familia Apple M con GPU integrada; no aplica a A100, H100 ni RTX 4090 porque el formato Core ML no es portable a CUDA.
- No cabe en GPU de consumo tipo NVIDIA por incompatibilidad de formato, no por tamaño.
- Opciones de despliegue: Core ML en aplicaciones macOS (integración nativa con Swift/Objective-C); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,19 s por 8 pares en GPU de Apple silicon; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| seklu-reranker-bge-m3-coreml | no disponible | 256 tokens por par, 8 pares fijos | Core ML int8 | Apache-2.0 | Solo macOS 15+ y Apple silicon |
| BAAI/bge-reranker-v2-m3 | no disponible | 8192 tokens (modelo original) | safetensors | Apache-2.0 | Modelo de referencia; requiere PyTorch o un runtime compatible |
| BAAI/bge-reranker-v2-m3 (via ONNX/llama.cpp) | no disponible | variable | ONNX/GGUF | Apache-2.0 | Alternativa portable a otras plataformas, no verificada en esta busqueda |

La comparación con el original es la más relevante: esta conversión sacrifica longitud de contexto (de 8192 a 256 tokens por par), flexibilidad de lote (fijo a 8) y portabilidad, a cambio de latencia baja y ejecución local en Mac. No se dispone de datos de benchmarks públicos para comparar calidad con otras alternativas.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 256 tokens por par, frente a los 8192 del modelo original; los pasajes largos se truncan y pueden perder la información relevante.
- Forma de entrada fija: exactamente 8 pares por inferencia; no admite lotes de otro tamaño ni secuencias de otra longitud sin recompilar el modelo.
- Solo tres idiomas declarados (inglés, ruso y español); el rendimiento fuera de ellos no está garantizado aunque el vocabulario XLM-R sea más amplio.
- Plataforma cerrada: requiere macOS 15+ y Apple silicon; no es desplegable en Linux, Windows ni GPU NVIDIA.
- El Neural Engine no es usable: intentar ejecutarlo allí provoca fallos de compilación y cargas de 40-100 s.
- Degradación numérica respecto a PyTorch de 0,13 en los logits, aceptable para reordenar pero no despreciable en aplicaciones sensibles.
- La evaluación publicada es muy pequeña (44 consultas privadas) y no replicable; no hay benchmarks públicos que respalden la calidad.
- Riesgo de sesgo y alucinación heredado del modelo base, no evaluado en esta conversión.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original y de los datos con los que se entrenó.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elcodabra/seklu-reranker-bge-m3-coreml
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- Repositorio de BGE (BAAI): https://github.com/FlagOpen/FlagEmbedding
