# bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Q8_XL-GGUF es una cuantización en formato GGUF de 8 bits del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (con las capas de rechazo neutralizadas) del modelo MoE Qwen4-35B-A3B de Qwen. Lo publica el usuario bspar en Hugging Face y está pensado para su uso con llama.cpp y runtimes compatibles con GGUF, incluyendo la parte de visión mediante un proyector multimodal separado.

El modelo base es un Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), lo que lo hace adecuado para despliegues con requisitos de memoria relativamente contenidos por token generado. Esta cuantización Q8_XL sigue el esquema UD-Q8_K_XL de Unsloth: los expertos enrutados y la cabeza de salida se cuantizan a Q8_0, mientras que atención, experto compartido, indexador, proyecciones de hyper-connection, bloque draft, embeddings, tabla engram y proyector de visión permanecen en BF16.

La relevancia de esta ficha radica en que el autor incluye una evaluación rigurosa que compara la cuantización de 8 bits frente a los pesos BF16 sin cuantizar, con más de 2.000 muestras por ejecución en tareas como MMLU-Pro, BFCL, IFEval, MuSR, InfiniteBench y BigCodeBench, concluyendo que la pérdida de calidad es indistinguible del ruido de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con experto compartido, indexador, hyper-connection y bloque draft |
| Parametros totales | 56.376.690.560 (según metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 para expertos enrutados y cabeza de salida; BF16 para atención, experto compartido, indexador, hyper-connection, bloque draft, embeddings, tabla engram y proyector de visión |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos ficheros de 41,0 GB cada uno) más proyector multimodal `mmproj-BF16.gguf` de 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Los componentes identificados en la información disponible incluyen un experto compartido, un indexador, proyecciones de hyper-connection, un bloque draft (para decodificación especulativa) y una tabla engram de n-gramas almacenada en BF16. La variante "abliterated" procede de orcarouter y consiste en la neutralización de las direcciones de rechazo del modelo original Qwen4-35B-A3B de Qwen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original utilizó RLHF o DPO. La cuantización se realizó con llama.cpp v1.1.1 mediante `convert_hf_to_gguf.py` y `llama-quantize`, partiendo de los safetensors BF16 del modelo abliterated. El autor indica que no se aplicó matriz de importancia ni recuantización, y que ningún tensor se almacena por debajo de 8 bits. El esquema Q8_XL sigue el layout UD-Q8_K_XL de Unsloth.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos y conocimiento multidisciplinar (evaluado en MMLU-Pro).
- Llamada a funciones y herramientas (evaluado en BFCL, incluyendo categorías múltiple, paralela, paralela-múltiple y sus variantes live, además de irrelevancia).
- Seguimiento de instrucciones verificables (evaluado en IFEval).
- Razonamiento sobre narrativas largas (evaluado en MuSR).
- Comprensión de contextos extensos: preguntas de opción múltiple sobre novelas completas y depuración de código en bases de código grandes (InfiniteBench longbook choice y code debug).
- Generación de código Python que pasa pruebas unitarias (evaluado en BigCodeBench).
- Capacidades de visión: el pipeline es image-text-to-text y se incluye un proyector multimodal BF16 (`mmproj-BF16.gguf`).
- Modo "abliterated": el modelo base tiene neutralizadas las capas de rechazo, lo que afecta a su comportamiento ante solicitudes que el modelo original rechazaría.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a través de APIs compatibles con OpenAI.

## Casos de uso

- Asistente conversacional multilingüe (inglés y chino): el modelo puede gestionar diálogos multi-turno en ambos idiomas, con la ventaja de que solo activa unos 3.000 millones de parámetros por token, reduciendo el coste computacional frente a modelos densos de tamaño comparable.
- Automatización de llamadas a herramientas en agentes: el rendimiento en BFCL (alrededor del 78-79,5 % en las evaluaciones del autor) lo hace adecuado para pipelines de agentes que necesitan invocar funciones de forma fiable, incluyendo llamadas paralelas.
- Generación y depuración de código en producción: con un 59 % en BigCodeBench y un 86-87 % en detección de bugs en código extenso (InfiniteBench code debug), puede integrarse en revisiones automáticas de código o en asistentes de programación con contexto de repositorio grande.
- Análisis de documentos largos: las puntuaciones en InfiniteBench longbook choice (83-87 %) indican que puede responder preguntas sobre textos extensos, útil para resúmenes de contratos, informes o literatura técnica.
- Procesamiento de imágenes con texto asociado: gracias al proyector multimodal incluido, puede emplearse en tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados, con la salvedad de que no se detallan las capacidades de visión concretas.
- Investigación en alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, útil para analizar sesgos, robustez o efectos de la neutralización de direcciones de rechazo.
- Despliegue local en entornos con memoria limitada: al ser GGUF y estar cuantizado a 8 bits, puede ejecutarse con llama.cpp en estaciones de trabajo con suficiente RAM o VRAM, sin necesidad de infraestructura de servidor dedicada.

## Benchmarks y rendimiento

El autor publica resultados propios comparando el modelo BF16 sin cuantizar (referencia), dos builds de cuantización (Q8_0 y Q8_XL) y un build MLX de 43 GB de orcarouter. Las métricas son porcentaje de acierto, con 2.191 muestras por ejecución. La última columna es la semianchura de muestreo del 95 % para BF16, de modo que diferencias menores no son interpretables en una sola ejecución.

| Tarea | n | BF16 | BF16 seed 2 | Q8_0 | Q8_XL | MLX 43 GB | +/- |
|---|---|---|---|---|---|---|---|
| MMLU-Pro | 500 | 84,2 | 83,8 | 84,2 | 83,6 | 83,6 | 3,2 |
| BFCL | 400 | 78,0 | 79,0 | 77,8 | 79,5 | 79,5 | 4,1 |
| IFEval | 541 | 92,1 | 91,3 | 92,6 | 92,1 | 93,2 | 2,3 |
| MuSR | 250 | 73,2 | 71,2 | 71,2 | 72,4 | 74,4 | 5,5 |
| Longbook choice | 100 | 84,0 | 86,0 | 87,0 | 83,0 | 84,0 | 7,2 |
| Code debug | 100 | 86,0 | 87,0 | 86,0 | 87,0 | 87,0 | 6,8 |
| BigCodeBench | 300 | 59,0 | 59,7 | 59,7 | 59,7 | 62,3 | 5,6 |

El autor concluye que todas las puntuaciones de las cuantizaciones se mantienen dentro de 3 puntos de la referencia y dentro de la semianchura de muestreo. También señala que la segunda semilla de BF16 varía hasta 2 puntos por sí sola (MuSR, longbook choice), lo que establece el suelo de ruido. La información sobre el análisis de flips a nivel de muestra (prueba de McNemar) está parcialmente truncada en el material proporcionado, pero los datos disponibles para MMLU-Pro, BFCL e IFEval no muestran diferencias estadísticamente significativas frente a BF16.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 82,9 GB en total (dos ficheros GGUF de 41,0 GB más el proyector de 0,9 GB). Dado que los tensores cuantizados son Q8_0 y el resto BF16, se necesita al menos el tamaño del modelo en memoria más la caché KV; el autor usó int8 KV cache y BF16 activations en sus pruebas.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del modelo (más de 80 GB de pesos), se requerirían GPUs con al menos 80 GB de VRAM (A100 80GB, H100) o configuraciones multi-GPU, o bien ejecución en CPU con RAM abundante.
- Cabe en consumer GPU: no, con el layout completo de 82,9 GB no cabe en GPUs de consumo (RTX 4090 con 24 GB, etc.) salvo que se use una cuantización más agresiva no incluida en este repositorio.
- Opciones de despliegue: llama.cpp (el autor usó llama.cpp v1.1.1 para la conversión y cuantización), motores compatibles con GGUF y APIs compatibles con OpenAI. El autor menciona oMLX Splash engine para sus pruebas. No se confirma soporte de vLLM, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles. El autor indica que usó un límite de salida de 16.000 tokens y muestreo por defecto del servidor, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated Q8_XL (este) | 56,4 B totales, ~3 B activos | No disponible | MMLU-Pro 83,6; BFCL 79,5; IFEval 92,1; BigCodeBench 59,7 | Apache 2.0 | Hugging Face (bspar) |
| Qwen4-35B-A3B-abliterated Q8_0 (hermano) | 56,4 B totales, ~3 B activos | No disponible | MMLU-Pro 84,2; BFCL 77,8; IFEval 92,6; BigCodeBench 59,7 | Apache 2.0 | Hugging Face (bspar) |
| Qwen4-35B-A3B-abliterated MLX 43 GB (orcarouter) | 56,4 B totales, ~3 B activos | No disponible | MMLU-Pro 83,6; BFCL 79,5; IFEval 93,2; BigCodeBench 62,3 | Apache 2.0 | Hugging Face (orcarouter) |
| Qwen4-35B-A3B (original, BF16) | 56,4 B totales, ~3 B activos | No disponible | MMLU-Pro 84,2; BFCL 78,0; IFEval 92,1; BigCodeBench 59,0 | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a las variantes del mismo modelo base presentes en la información proporcionada. No se dispone de datos de modelos alternativos de otros fabricantes con los que comparar.

## Limitaciones y advertencias

- El modelo es una variante "abliterated": se han neutralizado las capas de rechazo. Esto puede provocar que genere contenido que el modelo original rechazaría, con implicaciones de seguridad y cumplimiento que deben evaluarse antes de usarlo en producción.
- Idiomas soportados limitados a inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no está documentada en la información disponible; no se puede garantizar el comportamiento en ventanas muy largas más allá de lo evaluado (InfiniteBench con novelas y bases de código).
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual ni de tasas de alucinación; como en cualquier LLM, existe riesgo en dominios especializados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B-abliterated, cuyos términos de uso upstream también aplican según el autor.
- El tamaño del repositorio (82,9 GB) y la necesidad de cargar dos ficheros GGUF más el proyector multimodal complican el despliegue en entornos con memoria limitada.
- La evaluación del autor se realizó con un conjunto de muestras relativamente pequeño en algunas tareas (100 muestras en InfiniteBench), con semianchuras de muestreo de hasta 7,2 puntos, lo que limita la precisión de las conclusiones en esas tareas.
- No se dispone de información sobre sesgos conocidos del modelo, datos de entrenamiento ni procesos de alineación (RLHF/DPO) del modelo original.
- La cuantización Q8_XL no almacena ningún tensor por debajo de 8 bits, pero los expertos enrutados y la cabeza de salida están en Q8_0, lo que introduce una cuantización con pérdida en esos componentes; el autor afirma que el efecto es indistinguible del ruido, pero no hay verificación independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF
- Build hermano Q8_0: https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Inspect (framework de evaluación): https://inspect.aisi.org.uk/
- llama.cpp (herramienta de conversión y cuantización): no se proporciona URL en la información disponible.
