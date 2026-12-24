# DylanCouzon/stella-en-400M-v5-doc-onnx

## Resumen

Stella 400M ONNX es una exportación en formato ONNX del modelo de embeddings `NovaSearch/stella_en_400M_v5`, publicada por DylanCouzon como parte de la familia Constella (repositorio original de Qdrant). Se trata de un codificador de documentos en inglés para recuperación asimétrica dual-encoder: genera vectores densos de 1.024 dimensiones a partir de pasajes de texto plano, con pooling y normalización incluidos en el propio grafo ONNX, de modo que se puede construir un índice vectorial sin PyTorch.

La relevancia de esta variante es operativa: los documentos se embeben una sola vez con este modelo y la colección resultante puede consultarse con tres codificadores de consulta distintos (Zero, Nano y Stella) que se intercambian en caliente sin re-embeder documentos ni reconstruir el índice. El modelo base tiene 400 millones de parámetros, ventana de 512 tokens y licencia MIT, y su exportación ONNX mantiene una similitud coseno mínima de 0,99999988 frente a la referencia en PyTorch sobre 259 pasajes de prueba.

El repositorio ocupa 1,7 GB y se distribuye a través de FastEmbed (>=0.10.0) de Qdrant, con tags de FastEmbed, ONNX y recuperación. La última actualización del repositorio es del 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (dual-encoder asimétrico; pooling y normalización incluidos en el export ONNX) |
| Parametros totales | 400M (según `NovaSearch/stella_en_400M_v5`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | ONNX (export cuantizado respecto al checkpoint base; no se detallan variantes de precisión en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (con pooling y normalización integrados) |

## Arquitectura y entrenamiento

Se trata de un codificador tipo transformer de 400 millones de parámetros heredado de `NovaSearch/stella_en_400M_v5`, un modelo de embeddings textuales en inglés. El export ONNX está pensado como codificador de documentos de un sistema dual-encoder asimétrico: los documentos se codifican con este modelo y las consultas se codifican con codificadores separados (Zero, Nano o Stella) cuyas representaciones viven en el mismo espacio de 1.024 dimensiones, vivo que permite intercambiar el codificador de consulta sin tocar el índice.

El export integra en el grafo ONNX el pooling y la normalización, de forma que las salidas son directamente comparables por producto escalar (equivalente a similitud coseno). No se proporcionan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF/DPO) ni innovaciones concretas de entrenamiento, más allá de la exposición previa del modelo Stella a los datasets ArguAna, FiQA y FEVER, que el autor documenta como caveat de evaluación.

## Capacidades

- Generación de embeddings densos de documentos en inglés (feature-extraction).
- Recuperación asimétrica: documentos codificados con este modelo y consultas codificadas con Zero, Nano o Stella, compartiendo un espacio vectorial de 1.024 dimensiones.
- Inclusión de pooling y normalización en el export ONNX, lo que permite comparar por producto escalar sin capas adicionales.
- Compatible con FastEmbed (`>=0.10.0`) de Qdrant, sin carga de código remoto personalizado desde el Hub.
- Diseñado para indexación de pasajes de hasta 512 tokens; los documentos más largos deben dividirse en pasajes antes de la indexación.
- No soporta visión, audio, tool calling ni generación de texto: es exclusivamente un modelo de embeddings.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Búsqueda semántica sobre base documental de producto: se indexan pasajes de manuales o artículos de ayuda con este ONNX una sola vez y las consultas de usuario se codifican con Zero o Nano según el presupuesto de latencia, sin re-embeder nada al cambiar de codificador de consulta.
- Atención al cliente y bases de conocimiento: consultas cortas del tipo "olvidé mi contraseña" recuperan el pasaje correcto apuntando a un índice de 1.024 dimensiones con `query_embed` del codificador de consulta elegido; los 512 tokens permiten chunks de FAQ completos.
- Búsqueda híbrida en Qdrant: combinación de este índice denso con un índice disperso BM25 mediante distribution-based score fusion (DBSF), escenario para el que el autor publica una mejora media en BEIR-15 de 51,10 frente a 50,81 del sistema denso solo.
- Despliegue en entornos sin PyTorch: al exportarse a ONNX con pooling y normalización, se puede construir el índice en infraestructura ligera (contenedores, servicios CPU) usando exclusivamente FastEmbed u ONNX Runtime.
- Recuperación en servicios CPU con objetivos de coste: el autor reporta 605–653 consultas por segundo en una instancia CPU de 8 vCPU a 0,395 USD/hora con los codificadores de consulta Zero y Nano, con coste estimado de 0,17–0,18 USD por millón de consultas.
- RAG en pipelines de datos en producción: usar este modelo como paso de indexación reutilizable y decidir el codificador de consulta por ruta (Zero para latencia mínima, Nano para búsqueda contextual en CPU, Stella para máxima relevancia) según el tipo de petición.
- Migración de un índice existente de Stella a un servicio más ligero: los documentos no se re-embeben porque Zero y Nano producen consultas en el mismo espacio que este codificador de documentos.

## Benchmarks y rendimiento

Los datos publicados corresponden a la familia Constella y comparan los tres codificadores de consulta sobre el índice de documentos generado por este modelo. BEIR-15 es la media de 15 datasets BEIR en escala 0–100; la codificación se midió con cuatro hilos CPU en un Apple M5 Pro, 100 consultas de 5–12 palabras (un diferencial de codificación de consulta, no de documentos).

| Codificador de consulta | BEIR-15 nDCG@10 | Mediana de codificación (ms) | Pico de consultas/s (NQ) | Coste computo por millón de consultas |
|---|---:|---:|---:|---:|
| Zero | 45,72 | 0,044 | 653 | 0,17 USD |
| Nano | 50,81 | 2,25 | 605 | 0,18 USD |
| Stella | 56,14 | 31,6 | 22 | 4,91 USD |

Sistemas de recuperación y baselines publicados sobre BEIR-15:

| Sistema | nDCG@10 medio (0–100) |
|---|---:|
| BM25 | 40,06 |
| Zero | 45,72 |
| Zero + BM25 | 49,33 |
| Nano | 50,81 |
| Nano + BM25 | 51,10 |
| BGE-small-en-v1.5 (índice propio) | 51,71 |
| Stella | 56,14 |

Adicionalmente, el autor publica una comparación registrada en la que Nano supera a BGE-small por 1,76 puntos en cuatro datasets sin exposición previa de Stella y por 2,74 en seis; BGE-small obtuvo una puntuación superior en el conjunto BEIR-15 completo. En Natural Questions, Zero gestionó aproximadamente un 8 % más de consultas por segundo que Nano midiendo codificación y búsqueda conjuntas.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un dato de VRAM; el modelo base es de 400M parámetros y el export ONNX está diseñado para ejecutarse en CPU. En precisión FP32 rondaría los 1,6 GB de pesos; con ONNX el consumo depende de la precisión del export, no detallada.
- GPU recomendadas: no se especifican. El autor valida y mide en CPU (Apple M5 Pro con cuatro hilos y servidor de 8 vCPU); el modelo no requiere GPU.
- ¿Cabe en GPU de consumo?: previsiblemente sí, pero no hay confirmación explícita en la información disponible.
- Opciones de despliegue: FastEmbed `>=0.10.0` (ruta documentada sin código remoto personalizado), ONNX Runtime, búsqueda sobre Qdrant con 1.024 dimensiones y métrica coseno, y despliegue de servicio de consultas con Zero y Nano.
- Latencia y throughput: mediana de codificación de consulta de 0,044 ms (Zero), 2,25 ms (Nano) y 31,6 ms (Stella) en Apple M5 Pro con cuatro hilos; pico de 653 / 605 consultas por segundo (Zero / Nano) en una instancia de 8 vCPU con Qdrant Edge.
- Nota: el throughput de indexación de documentos no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BEIR-15 nDCG@10 | Licencia | Distribución |
|---|---:|---:|---:|---|---|
| DylanCouzon/stella-en-400M-v5-doc-onnx (7 este) | 400M | 512 | Aporta el índice; 45,72–56,14 según codificador de consulta | MIT | ONNX vía FastEmbed |
| NovaSearch/stella_en_400M_v5 (original) | 400M | 512 | 56,14 | MIT | safetensors y código remoto de Sentence Transformers, con prompt `s2p_query` |
| Qdrant/constella-zero | No disponible | No disponible | 45,72 | No disponible | No disponible |
| Qdrant/constella-nano | No disponible | No disponible | 50,81 | No disponible | No disponible |
| BGE-small-en-v1.5 | No disponible | No disponible | 51,71 (índice propio) | No disponible | No disponible |

La diferencia clave frente a `NovaSearch/stella_en_400M_v5` es que el original requiere cargar código Python remoto de Sentence Transformers y añadir el prompt `s2p_query` en las consultas, mientras que esta exportación ONNX se ejecuta sin código remoto y se integra con FastEmbed, a costa de depender de los codificadores de consulta de la familia Constella para el máximo rendimiento.

## Limitaciones y advertencias

- Solo inglés: el modelo no cubre otros idiomas.
- Ventana de 512 tokens: los documentos largos deben dividirse en pasajes antes de la indexación, con el coste de gestión de metadatos que ello implica.
- Para la mejor recuperación con el propio Stella es necesario el checkpoint original con su prompt `s2p_query`; esta exportación está pensada para trabajar con codificadores de consulta Zero o Nano, que puntúan por debajo de Stella en BEIR-15.
- Exposición previa a benchmarks: Stella declara exposición previa a ArguAna, FiQA y FEVER y el desarrollo de Constella usó dos foros de CQADupStack, por lo que las métricas BEIR-15 no deben interpretarse como una evaluación completamente ciega.
- BGE-small-en-v1.5 obtuvo mejor puntuación media en BEIR-15 que los codificadores de consulta Zero y Nano; las ventajas de Constella se concentran en despliegue y coste, no en un techo de calidad superior.
- El benchmark de consultas por segundo es exploratorio, con configuración de búsqueda distinta para cada codificador y por tanto puntuaciones de relevancia no idénticas; la comparación de velocidad y relevancia debe tratarse con cautela.
- La búsqueda híbrida publicada requiere un índice disperso adicional y fusión DBSF en Qdrant.
- Para usar el checkpoint original con Sentence Transformers hay que habilitar `trust_remote_code` y revisar el código remoto antes; la ruta FastEmbed evita esa carga.
- Alucinaciones: al ser un modelo de embeddings no genera texto, pero los errores de recuperación (pasajes irrelevantes) se trasladan a los sistemas RAG que lo consumen.
- En la información disponible no aparecen otros sesgos documentados (género, raza, dominios) ni advertencias de licencia adicionales a la MIT, que permite uso comercial, modificación y redistribución manteniendo el aviso de copyright.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DylanCouzon/stella-en-400M-v5-doc-onnx
- Modelo base: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Codificador de consulta Zero: https://huggingface.co/Qdrant/constella-zero
- Codificador de consulta Nano: https://huggingface.co/Qdrant/constella-nano
- Cabecera de la familia Constella: https://huggingface.co/Qdrant/constella-zero/resolve/main/assets/banner.png
- Biblioteca FastEmbed: https://github.com/qdrant/fastembed
- Evidencia de evaluación (BEIR-15, método y resultados por dataset): https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md
- Benchmark exploratorio: https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/PAPER.md
- Documentación de fusión DBSF en Qdrant: https://qdrant.tech/documentation/concepts/hybrid-queries/#distribution-based-score-fusion-dbsf
