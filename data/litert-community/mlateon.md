# litert-community/mLateOn

## Resumen

mLateOn en formato LiteRT es la conversión a `.tflite` del modelo de recuperación multilingüe `lightonai/mLateOn`, desarrollado por LightOn y empaquetado por la comunidad `litert-community` para inferencia en dispositivo (edge). Se trata de un retriever de tipo late-interaction estilo ColBERT construido sobre una arquitectura ModernBERT: en lugar de producir un único vector por documento, genera un vector de 128 dimensiones normalizado en L2 por cada token, y la relevancia se calcula con MaxSim (máximo producto escalar por vector de consulta, sumado sobre todos los vectores de la consulta).

El modelo base está entrenado para recuperación de documentos largos y destaca por su capacidad de generalización a idiomas no vistos durante el entrenamiento de recuperación: se entrena en nueve lenguas europeas más árabe, pero mantiene un rendimiento alto en japonés, cirílico y otros alfabetos. La conversión a LiteRT preserva esa propiedad, según las comprobaciones del autor del artefacto, y permite ejecutar el pipeline de retrieval completamente offline sobre CPU.

Su relevancia actual radica en que hace viable un RAG local sin conexión ni GPU: los ficheros ocupan entre 331 MB (int8) y 619 MB (fp16), exponen firmas estáticas de 32, 128, 256 y 512 tokens, e incluyen la cabeza de proyección y la normalización por token dentro del grafo, de modo que el host solo debe implementar el MaxSim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT con cabeza de proyección ColBERT (late interaction, MaxSim) |
| Parametros totales | no disponible (repo de 1.0 GB, incluye ambas variantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en las firmas LiteRT; el modelo base admite 8192 |
| Tipos de cuantizacion | int8 dynamic-range (`mLateOn_wi8fc.tflite`, 331 MB) y fp16 con cómputo en float (`mLateOn_fp16.tflite`, 619 MB) |
| Idiomas soportados | entrenado en nueve lenguas europeas más árabe; generaliza a idiomas no vistos (japonés, cirílico) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT), firmas `encode_32` / `encode_128` / `encode_256` / `encode_512` |

## Arquitectura y entrenamiento

El modelo base es un ModernBERT adaptado a recuperación densa con interacción tardía. Cada token de la entrada produce un embedding de 128 dimensiones que se normaliza L2 dentro del grafo; la puntuación entre consulta y documento se obtiene con MaxSim, es decir, para cada vector de consulta se toma el máximo producto escalar contra los vectores del documento y se suman esos máximos. Al ser vectores unitarios, el producto escalar equivale al coseno. La conversión a LiteRT incorpora la cabeza de proyección y la normalización, y enmascara el padding internamente, de modo que los tokens de relleno no influyen en las posiciones válidas.

El entrenamiento del modelo original se realizó sobre nueve lenguas europeas más árabe, con el objetivo declarado de recuperación de documentos largos (el modelo base reporta 87,69 NDCG@10 en MLDR, unos nueve puntos por delante del siguiente modelo). El artefacto LiteRT no se reentrena: es una conversión cuantizada del checkpoint `lightonai/mLateOn`. El contrato de host es específico: se debe rellenar con el token id 4 (`<mask>`), insertar `[Q]` (id 256000) en la posición 1 para consultas y `[D]` (id 256001) para documentos, y conservar únicamente las posiciones con máscara a 1.

## Capacidades

- Generación de embeddings por token (128 dimensiones, normalizados L2) para recuperación densa con late interaction.
- Puntuación MaxSim implementable en pocas líneas en el host, sin dependencias de framework de deep learning.
- Recuperación multilingüe y cross-lingual: consultas en un idioma pueden recuperar documentos en otro.
- Generalización a idiomas no vistos en el entrenamiento de recuperación (verificado en japonés).
- Ejecución completamente offline sobre CPU, sin GPU ni servicios externos.
- Cuatro firmas estáticas (32, 128, 256, 512 tokens) con salidas idénticas bit a bit entre firmas para el mismo texto.
- Invariancia al contenido de padding: los ids de relleno no afectan a las posiciones válidas.
- No soporta tool calling, agentes, visión ni audio: es exclusivamente un modelo de extracción de características para retrieval.

## Casos de uso

- RAG local en aplicaciones de escritorio: indexar una base documental con el modelo en PyTorch en servidor y consultar desde el dispositivo con la variante int8, tal como valida la comprobación de recuperación entre variantes del autor.
- Búsqueda semántica offline en aplicaciones móviles: el fichero int8 de 331 MB cabe en el almacenamiento de un teléfono moderno y se ejecuta en CPU con firmas de 32 a 512 tokens.
- Recuperación cross-lingual en atención al cliente: una consulta en castellano puede recuperar fragmentos de documentación en francés o alemán, como demuestra el ejemplo de la model card con documentos Mars en inglés, francés y alemán.
- Búsqueda en documentación técnica y científica: el artefacto mantiene nDCG@10 de 0,8951 en NanoSciFact (inglés, 600 documentos) con int8, adecuado para corpus de artículos y notas técnicas.
- Recuperación en idiomas fuera del conjunto de entrenamiento: con nDCG@10 de 0,9719 en JSQuAD (japonés, 500 párrafos), sirve para desplegar búsqueda en mercados sin datos de entrenamiento específicos.
- Filtrado y deduplicación de candidatos en pipelines de datos: los vectores por token permiten puntuar pares consulta-documento con MaxSim para reordenar resultados de un primer recuperador léxico.
- Asistentes de documentación embebidos en herramientas de desarrollo: integración en plugins de IDE o wikis internas que necesitan búsqueda semántica sin enviar contenido a la nube.

## Benchmarks y rendimiento

Datos publicados por el autor del artefacto, comparados contra la referencia PyTorch fp32:

| Evaluación | PyTorch fp32 | int8 | fp16 |
|---|---|---|---|
| NanoSciFact (inglés, 600 docs, 50 claims), nDCG@10 | 0,8882 | 0,8951 | idéntico a PyTorch |
| NanoSciFact, hit@1 | 0,820 | 0,840 | idéntico a PyTorch |
| JSQuAD (japonés, 500 párrafos, 150 preguntas), nDCG@10 | 0,9710 | 0,9719 | idéntico a PyTorch |
| JSQuAD, hit@1 | 0,9467 | 0,9467 | idéntico a PyTorch |
| Recuperación cruzada (docs en PyTorch, consultas en int8), JSQuAD nDCG@10 | 0,9710 | 0,9710 | no disponible |
| Recuperación cruzada, NanoSciFact nDCG@10 | referencia | diferencia máxima de 0,0015 | no disponible |
| Ejemplo de la model card base (Mars en/fr/de + Venus) | reproduce `[9.6029, 9.5838, 9.5877, 9.4578]` a cuatro decimales | ordena correctamente | ordena correctamente |

El modelo base reporta 87,69 NDCG@10 en MLDR según la model card citada. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de retrieval.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es sobre CPU mediante el intérprete LiteRT.
- Memoria RAM: el fichero int8 ocupa 331 MB y el fp16 619 MB; conviene reservar al menos el doble durante la carga y la ejecución.
- GPU recomendadas: no aplica. El autor indica que la variante fp16 es solo para escritorio; la int8 es la recomendada para edge.
- Cabe en GPU de consumo: no aplica; cabe en dispositivos móviles y sistemas embebidos con CPU moderna.
- Despliegue: `ai_edge_litert.interpreter.Interpreter` con `get_signature_runner`; el tokenizador se obtiene de `lightonai/mLateOn` con `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a TFLite.
- Latencia y throughput: no disponibles. El ejemplo usa `num_threads=8`; la firma debe elegirse como la menor que quepa en la longitud del texto para minimizar cómputo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Formato edge |
|---|---|---|---|---|---|
| mLateOn LiteRT (este) | ColBERT / ModernBERT | 512 (base 8192) | 9 europeas + árabe, generaliza | Apache 2.0 | TFLite int8/fp16 |
| lightonai/mLateOn (base) | ColBERT / ModernBERT | 8192 | 9 europeas + árabe, generaliza | Apache 2.0 | PyTorch |
| ColBERTv2 | ColBERT | 512 | principalmente inglés | BSD-2 | no disponible |
| BGE-M3 | denso + disperso + multi-vector | 8192 | multilingüe amplio | MIT | no disponible |

La ventaja diferencial de esta variante frente al checkpoint base es el despliegue offline en CPU con pérdida de calidad despreciable (diferencias de ±0,007 en nDCG@10 en las pruebas publicadas). Frente a ColBERTv2 y BGE-M3, la comparación cuantitativa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los documentos de más de 512 tokens deben trocearse; el modelo base admite 8192, pero el grafo estático en dispositivo no es práctico a esa longitud.
- El contrato de padding es contraintuitivo: hay que usar el id 4, no el `pad_token_id: 0` de `config.json`, que la pila de referencia no utiliza.
- La inserción de `[Q]` y `[D]` en la posición 1 y el ajuste correspondiente de la máscara son obligatorios; omitirlos degrada la puntuación sin error visible.
- Solo se sirven lotes de tamaño 1 con formas estáticas; no hay soporte documentado de batching dinámico.
- Riesgo de alucinación no aplica directamente (no genera texto), pero un mal chunking o una consulta ambigua producen recuperaciones irrelevantes que un LLM posterior puede amplificar.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento se limita a nueve lenguas europeas más árabe, por lo que la cobertura de otras regiones es una extrapolación medida solo en japonés.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `lightonai/mLateOn` y de los datos de entrenamiento originales.
- El artefacto tiene 71 descargas y 0 likes en el momento de la consulta; es un proyecto de comunidad, no una release oficial del proveedor.
- No se han publicado datos de latencia ni throughput, por lo que el dimensionado en producción requiere medición propia.

## Enlaces

- Artefacto LiteRT: https://huggingface.co/litert-community/mLateOn
- Modelo base: https://huggingface.co/lightonai/mLateOn
- Referencia PyLate: no disponible como enlace en la información proporcionada
