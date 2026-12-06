# LinaTea/Qwen3.5-0.8B-Instruct-Native1M-GGUF

## Resumen

Qwen3.5-0.8B-Instruct-Native1M-GGUF es una conversión al formato GGUF del checkpoint LinaTea/Qwen3.5-0.8B-Instruct-Native1M, un ajuste del modelo instruct oficial Qwen/Qwen3.5-0.8B. El modelo se presenta como una variante con ventana de contexto nativa de 1.048.576 tokens y capacidades multimodales (torre de visión), además de haber sido sometido a cuantización W4A8 con entrenamiento consciente de cuantización (QAT). Lo publica el usuario LinaTea bajo licencia Apache 2.0.

Su relevancia radica en la combinación poco habitual de tres factores en un modelo de menos de mil millones de parámetros: contexto extremo de un millón de tokens sin escalado YaRN incorporado, soporte de entrada de imagen mediante proyector multimodal y pesos cuantizados a 4 bits con activaciones de 8 bits. Esto lo sitúa como candidato para despliegues en hardware muy limitado donde se necesite procesar documentos largos o flujos multimodales.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; muchos datos técnicos (composición del dataset, benchmarks, idiomas) no están publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5), con torre de visión y proyector multimodal; RoPE nativo con rope_theta = 1e7 y partial_rotary_factor = 0.25 |
| Parametros totales | 0,8 mil millones (aproximado, según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings), sin YaRN incorporado |
| Tipos de cuantizacion | F16 y Q4_0 (pesos Q4_0 con activaciones Q8_0 en tiempo de ejecución); checkpoint original W4A8-QAT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, Q4_0) más proyector multimodal GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros en su variante instruct. Sobre esa base, el checkpoint Native1M incorpora una ventana de contexto nativa de 1.048.576 tokens configurada mediante RoPE con rope_theta = 1e7 y partial_rotary_factor = 0.25, sin aplicar escalado YaRN, lo que sugiere un entrenamiento específico para extender el contexto de forma nativa. Adicionalmente incorpora una torre de visión con su proyector multimodal correspondiente, empaquetado en un archivo GGUF separado (mmproj).

El checkpoint se distribuye como W4A8-QAT, es decir, cuantización de pesos a 4 bits con activaciones a 8 bits y entrenamiento consciente de cuantización, lo que busca preservar la calidad tras la compresión. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La conversión a GGUF la realiza el autor LinaTea a partir de su propio checkpoint.

## Capacidades

- Generación de texto e instrucciones en formato chat (modelo instruct).
- Procesamiento de contexto largo: ventana nativa de 1.048.576 tokens.
- Capacidades multimodales: entrada de imágenes mediante torre de visión y proyector (mmproj) en formato GGUF.
- Cuantización W4A8-QAT que permite ejecución con pesos de 4 bits y activaciones de 8 bits.
- Compatibilidad con llama.cpp, incluyendo llama-cli (texto) y llama-mtmd-cli (multimodal).
- Soporte de caché KV cuantizada (q4_0) y flash attention en llama.cpp según los comandos de ejemplo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de código de gran tamaño en una sola pasada sin truncar, útil para resumen y extracción de información.
- Procesamiento de imágenes con descripción textual: mediante el proyector multimodal y llama-mtmd-cli, puede describir imágenes o responder preguntas sobre capturas y diagramas en entornos con recursos limitados.
- Asistente local en hardware de gama baja: con el archivo Q4_0 de aproximadamente 479 MB, es viable ejecutarlo en equipos con poca VRAM o incluso CPU, adecuado para prototipos y demos offline.
- Extracción de información de contratos o informes legales: el contexto largo permite localizar cláusulas y relaciones entre secciones distantes sin técnicas de recuperación externa.
- Procesamiento de logs o trazas de sistema: la ventana de un millón de tokens facilita correlacionar eventos a lo largo de sesiones extensas en tareas de diagnóstico.
- Pruebas de concepto de contexto largo en investigación: sirve como banco de pruebas económico para evaluar degradación de atención en ventanas de un millón de tokens con un modelo pequeño.
- Clasificación y anotación multimodal de bajo coste: combinación de imagen y texto para etiquetado semiautomático en pipelines donde el presupuesto de cómputo es reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_0 ocupa aproximadamente 479 MB de pesos; el F16 unos 1,5 GB; el proyector multimodal F16 unos 198 MB. A ello hay que sumar la caché KV, cuyo tamaño crece linealmente con el contexto y puede dominar el consumo en ventanas de cientos de miles de tokens.
- GPU recomendadas: al ser un modelo de 0,8 mil millones de parámetros, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6-8 GB o más, especialmente con Q4_0 y caché KV cuantizada (q4_0).
- Opciones de despliegue: llama.cpp (llama-cli para texto, llama-mtmd-cli para multimodal) según los comandos de la model card. Otros motores (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible. La model card sugiere parámetros de ejecución (-b 128, -ub 32, -fa on, -ctk q4_0 -ctv q4_0) orientados a reducir memoria, pero no aporta cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Instruct-Native1M-GGUF (este) | ~0,8B | 1.048.576 | Texto + visión | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Texto (instruct) | Apache 2.0 | Hugging Face |
| Alternativas de ~1B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo de 0,8 mil millones de parámetros: su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño; riesgo elevado de alucinación en tareas complejas.
- El contexto de un millón de tokens no garantiza atención efectiva en toda la ventana; es habitual la degradación del rendimiento en posiciones muy lejanas. No se aportan evaluaciones tipo "needle in a haystack".
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que herede del modelo base.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos heredados del modelo base y de sus datos de entrenamiento.
- La cuantización Q4_0 puede introducir pérdida de calidad frente al F16; conviene validar en la tarea concreta.
- El consumo de memoria de la caché KV con contexto de un millón de tokens es muy elevado incluso con cuantización q4_0; en la práctica habrá que limitar el contexto o usar estrategias de ventana.
- No se documentan capacidades de tool calling ni de agente; no asumir su disponibilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste derivado conviene revisar también las condiciones del modelo base Qwen3.5-0.8B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes de calidad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Instruct-Native1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint original (referenciado en la model card): LinaTea/Qwen3.5-0.8B-Instruct-Native1M (no se proporciona URL directa en la información disponible)
- Repositorio de llama.cpp (mencionado para ejecución): no disponible en la información proporcionada
- Paper, blog o demo oficiales: no disponible en la información proporcionada
