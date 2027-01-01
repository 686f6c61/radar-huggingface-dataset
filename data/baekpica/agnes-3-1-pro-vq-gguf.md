# Baekpica/Agnes-3.1-Pro-VQ-GGUF

## Resumen
Agnes-3.1-Pro-VQ-GGUF es una conversión cuantizada con técnica de cuantización vectorial (VQ/hVQ) del modelo Agnes-3.1-Pro, publicado por Baekpica sobre el checkpoint oficial de Agnes-AI. Se trata del primer GGUF disponible de Agnes-3.1-Pro, un transformer de más de 190.000 millones de parámetros con arquitectura híbrida: attention lineal y dispersa, mixture-of-experts con 512 expertos enrutados por capa, memoria n-grama (PLE) de 51.200 millones de valores, visión integrada y una ventana de contexto de 1.000.000 de tokens. El modelo es multimodal (entrada de imagen y texto) y soporta inglés, chino y coreano.

La innovación principal de esta conversión es el uso de códigos vectoriales de sign-split (4 pesos que forman un código de 12 bits sobre signos y un libro residual de 64 entradas, con una ganancia F16 cada 128 pesos) codificando los expertos enrutados a 5,625 bits por peso (32,4 bits cada 4 pesos). El objetivo es hacer viable la inferencia de un modelo del orden de 120.000 millones de pesos efectivos en una DGX Spark de 128 GB, aplicando cuantización con feedback de error sobre las estadísticas de entrada de cada experto.

**Estado: diseño publicado, conversión en curso.** La model card avisa explícitamente de que las métricas de calidad (error por capa, KL global, acuerdo top-1) y los hashes de los ficheros se añadirán al terminar la conversión. El motor de inferencia objetivo (ds4-dfm-rs) todavía no lee esta publicación, por lo que no está lista para uso en producción ni para benchmarks verificables.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con attention lineal (regla delta con puerta) y attention dispersa; Mixture-of-Experts; looped depth; memoria n-grama (PLE); visión |
| Parametros totales | ~198,13B en el checkpoint original (139 shards, 1.819 tensores); 120,8B pesos distintos de expertos tras deduplicar capas looped; 5.553.848.035 parámetros de pesos completos en metadatos Hub del GGUF (rebaja tras cuantización) |
| Parametros activos | No disponible (top-10 sobre 512 expertos enrutados, más 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens (YaRN, factor 4 sobre 262.144) |
| Tipos de cuantizacion | hVQ (vector quantization sign-split): ~5,625 bits por peso efectivo en expertos enrutados; codebook de magnitudes de 12 bits, 4 bits de signo y libro residual de 64 entradas (6 bits); ganancia F16 cada 128 pesos; FP8 para la tabla PLE; etiquetas de librería GGUF y GPTQ/error-feedback |
| Idiomas soportados | inglés, chino, coreano (la model card cita también árabe en las etiquetas del autor: `ar`, aunque el campo `language` del Hub solo declara en/zh/ko) |
| Licencia | Servicio bajo licencia `other` con nombre `qwen-community-license-1.0` |
| Formato de pesos | GGUF; pesos originales en safetensors (modelo base) |

## Arquitectura y entrenamiento
El decoder de texto tiene 56 capas, dimensión oculta 2.560 y cuatro flujos residuales tipo hyper-connections de 10.240 de ancho. La attention se organiza en grupos de cuatro capas: tres capas de attention lineal con regla delta con puerta (estado de tamaño constante) y una capa de attention dispersa con un indexador que selecciona 2.048 tokens por query; en total, 42 capas lineales y 14 dispersas. El bloque MoE usa 512 expertos enrutados por capa (intermediate 640) con top-10 enrutamiento y un experto compartido por capa, lo que da 56 × 512 × 4.915.200 = 140,9B pesos en registros y 48 × 512 × 4.915.200 = 120,8B distintos tras el looped depth. La memoria n-grama (PLE) es una tabla de 320.001.536 filas × 160 (51,2B valores), leída por 16 cabezas hash de bigramas/trigramas por token en el bloque 1; según la model card, la tabla coincide byte a byte (SHA-256) con la de Qwen3.8-Flash-Next. La torre de visión tiene 27 capas, oculto 1.152, patch 16, merger a 2.560 (0,45B). El modelo declara un único nivel MTP en configuración, pero el checkpoint no incluye pesos de drafter.

Un detalle técnico clave de esta conversión es que el looped depth de Agnes 3.1 Pro es una repetición literal: los bloques 24–31 (24 tensores por bloque, 62 GB) son idénticos byte a byte a los bloques 20–23. La conversión almacena 48 conjuntos de expertos para 56 capas; cada pasada mantiene su propio estado recurrente y filas KV, pero comparte pesos. El cuantizador aplica error feedback a través de las estadísticas de entrada de cada experto (recursión al estilo GPTQ sobre un código vectorial) con 2,04M tokens de calibración pasados por el modelo original, y suma los segundos momentos de capas repetidas sobre sus tres pasadas. No se documentan en la información disponible datos sobre volumen de tokens de preentrenamiento, composición del corpus ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto conversacional y multimodal (image-text-to-text).
- Razonamiento de largo alcance con ventana de 1.000.000 tokens, soportada por attention dispersa con indexador y attention lineal con estado constante.
- Memoria n-grama (PLE) sobre SSD: 16 cabezas hash de bigramas/trigramas por token, con tabla FP8 opcional.
- Soporte de visión: torre de 27 capas, patch 16, merger a 2.560, para tareas de imagen y texto combinados.
- Multilingüe en inglés, chino y coreano (las etiquetas del autor mencionan además árabe).
- Inferencia optimizada para hardware DGX Spark (GB10) mediante offload de la tabla PLE a SSD, con formato sidecar compatible con el lector de Qwen3.8-Flash-Next.
- Etiquetas de model card y Hub que declaran endpoints compatibles y pipeline conversacional, pero no se documentan en la información disponible capacidades explícitas de tool calling, function calling o agentes multi-paso del modelo base.
- No se documentan fast-thinking, think mode, audio ni decodificación especulativa (la configuración declara una capa MTP, pero el checkpoint no trae pesos de drafter).

## Casos de uso
- Atención al cliente automatizada en varios idiomas: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a sus 1M tokens de contexto, cubriendo clientes en inglés, chino y coreano sin segmentar la conversación.
- Análisis de documentos largos con imágenes: por la combinación de ventana de 1M tokens y torre de visión, un caso realista es revisar expedientes, contratos o informes con figuras y tablas adjuntas en una sola pasada.
- Búsqueda y recuperación sobre corpus corporativo: la memoria n-grama PLE con 16 cabezas hash por token permite modelar dependencias locales de forma barata sobre la tabla en SSD, útil para indexado y consulta sobre documentación interna.
- Despliegue en entornos de borde de gran capacidad: con 128 GB disponibles (DGX Spark), la cuantización VQ de 5,625 bits por peso permite servir el modelo sin depender de clústeres multi-GPU, ideal para I+D on-premise.
- Evaluación de pipelines MoE de alta eficiencia: investigadores pueden usar las capas lineales (42 de 56) y la attention dispersa (2.048 tokens por query) para estudiar el equilibrio calidad/coste de arquitecturas híbridas de contexto largo.
- Extracción de información estructurada en flujos multiidioma: el modelo puede procesar capturas de pantalla y documentos mixtos en en/zh/ko y devolver texto estructurado para ingestión en bases de datos.
- Prototipado de sistemas de visión y lenguaje en laboratorio: la versión FP8 de la tabla PLE y el lector SSD permiten comparar frente a referencia completa sin cargar todos los pesos en memoria RAM.
- Análisis de sesiones de código o logs muy extensos: con 1M de contexto se puede cargar un volcado completo de trazas y registrar correlaciones sin truncado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones (error por capa, KL global y acuerdo top-1 frente al modelo original, hashes de ficheros) se añadirán cuando termine la conversión; a fecha de la información suministrada, la conversión sigue en curso y el motor ds4-dfm-rs no lee todavía esta publicación.

## Requisitos de hardware
- Tamaño del repositorio: 59,4 GB (GGUF generado); el checkpoint original ocupa 139 shards y pesa 198,13B parámetros, con 120,8B pesos distintos de expertos tras deduplicar.
- VRAM estimada: no disponible de forma explícita, pero el diseño apunta a una DGX Spark con 128 GB de memoria unificada, con la tabla PLE (51,2B valores) en SSD y expertos enrutados a 5,625 bits por peso.
- GPU recomendadas: NVIDIA DGX Spark (GB10) como plataforma objetivo; no se documentan recomendaciones para A100, H100 ni RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No disponible. El modelo, por tamaño de pesos cuantizados, no está pensado para GPUs de consumo individuales.
- Opciones de despliegue: motor ds4-dfm-rs sobre DGX Spark (no lee aún esta publicación); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información suministrada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes-3.1-Pro-VQ-GGUF (este) | ~198B en checkpoint; 5,55B en metadatos GGUF; 120,8B expertos distintos | 1.000.000 tokens | qwen-community-license-1.0 | Conversión en curso en Hugging Face |
| Agnes-AI/Agnes-3.1-Pro (base) | ~198,13B | 1.000.000 tokens | qwen-community-license-1.0 | Publicado (139 shards, revisión fijada) |
| Qwen/Qwen3.8-Flash-Next (referencia de la tabla PLE) | No disponible | No disponible | No disponible | Publicado; comparte la tabla PLE y el lector SSD |
| Qwen/Qwen3.8-Flash-Next-FP8 | No disponible | No disponible | No disponible | Publicado; tabla PLE oficial en FP8 que esta publicación incluye |

Las comparativas de rendimiento (KL, top-1, benchmarks) no están disponibles porque la conversión sigue en curso.

## Limitaciones y advertencias
- Estado experimental: diseño publicado y conversión en curso; el motor de inferencia objetivo (ds4-dfm-rs) todavía no lee esta publicación, por lo que no es apta para producción.
- Calidad de cuantización no verificada: la model card indica que las métricas (error por capa, KL global, acuerdo top-1) se añadirán al terminar la conversión; no puede confirmarse el impacto real de los 5,625 bits por peso.
- Repositorio con 0 descargas y 0 likes en el Hub en la fecha de creación, lo que indica que no ha sido validada por la comunidad.
- Licencia `other` (qwen-community-license-1.0): hay que revisar los términos completos antes de uso comercial.
- La licencia y parte de la arquitectura (tabla PLE, hash multipliers y formato sidecar) derivan de Qwen3.8-Flash-Next; hay que respetar las condiciones de ambas fuentes.
- Idiomas declarados: inglés, chino y coreano; aunque las etiquetas del autor mencionan árabe, el campo `language` oficial del Hub no lo incluye, por lo que su soporte no está garantizado.
- La deduplicación de capas looped (bloques 24–31 iguales a 20–23) implica que las pasadas repetidas comparten pesos; hay que verificar que el runtime aplique correctamente estado recurrente y KV por pasada.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de seguridad, sesgo o alucinación en la información suministrada.
- No se documentan capacidades de tool calling, function calling ni agentes, aunque las etiquetas del Hub indiquen endpoints compatibles.
- La model card original está en inglés; no se aporta una versión en castellano autorizada.

## Enlaces
- Hugging Face: https://huggingface.co/Baekpica/Agnes-3.1-Pro-VQ-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Revisión fijada del modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro/tree/dee00f89ec797912d6edc350e737b75887aa23d1
- Licencia: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro/blob/dee00f89ec797912d6edc350e737b75887aa23d1/LICENSE
- Motor de inferencia ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Conversión previa del mismo autor: https://huggingface.co/Baekpica/Hy4.1-flash-VQ-GGUF
- Referencia PLE: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Referencia PLE en FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Apoyo al autor: https://www.buymeacoffee.com/baekpica · https://github.com/sponsors/Baekpica
- Papers citados por los tags del Hub (arxiv): 2210.17323, 2402.15319, 2503.08668, 2401.06118, 2209.05433
