# muyleanging/Smriti-Memory-Khmer

## Resumen

Smriti-Memory-Khmer (ស្មារតី) es un modelo de embeddings semánticos en formato ONNX desarrollado por el usuario muyleanging, diseñado específicamente para dar memoria a largo plazo y recuperación de conocimiento (lore) a personajes no jugables (NPC) en videojuegos en idioma jemer. No es un modelo generativo: es un extractor de características que transforma texto de entrada en vectores densos de 128 dimensiones, normalizados en L2, pensados para similitud coseno mediante producto escalar. Su función es servir de motor de recuperación en pipelines RAG ligeros que se ejecutan íntegramente en el dispositivo del jugador, sin conexión a servidores externos.

El modelo se presenta como el complemento de recuperación de memoria del modelo Citta-NPC-Khmer del mismo autor, formando un tándem de generación más recuperación para NPC conversacionales. Su propuesta de valor es extrema: 569 KB de tamaño, latencia declarada de 0,05 ms por consulta en CPU con ONNX Runtime y una ventana de entrada fija de 64 identificadores de carácter. Esto lo sitúa en la categoría de modelos embebidos para dispositivos con recursos muy limitados, donde el coste computacional y el espacio en disco son restricciones de primer orden.

La relevancia actual del modelo radica en su enfoque de nicho: embeddings multilingües jemer-inglés para un dominio muy concreto (memoria de NPC y acertijos o misiones) con un rendimiento de recuperación reportado del 100 % en Recall@1 sobre un conjunto de evaluación reservado. No obstante, la información pública disponible es escasa y el repositorio no contiene pesos en formato safetensors ni GGUF, sino únicamente un artefacto ONNX de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings en formato ONNX; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 64 tokens (identificadores de carácter, `input_ids` de forma `[batch, 64]`) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | jemer (km) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (artefacto único; tamano del repositorio 0.0 GB, modelo de 569 KB) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo más allá de su naturaleza de extractor de características y su empaquetado en ONNX. El modelo opera sobre `input_ids` de forma `[batch, 64]`, generados a partir de un `vocab.json` que mapea caracteres a identificadores, y produce una salida `embedding` de forma `[batch, 128]` normalizada en L2. Esta configuración implica una tokenización a nivel de carácter con una ventana fija de 64 posiciones, lo que limita la longitud efectiva del texto de entrada y condiciona el diseño del pipeline de recuperación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones arquitectónicas como atención lineal o decodificación especulativa. El autor reporta una métrica de evaluación sobre un conjunto reservado de lore y memoria: Recall@1 del 100,0 % y MRR de 1,000, lo que sugiere un conjunto de evaluación de tamaño reducido o muy alineado con la distribución de entrenamiento. Cualquier interpretación de estas cifras debe hacerse con cautela ante la ausencia de detalles metodológicos.

## Capacidades

- Generación de embeddings semánticos de 128 dimensiones, normalizados en L2, aptos para similitud coseno mediante producto escalar.
- Recuperación de memoria a largo plazo para NPC: indexación y búsqueda de recuerdos, diálogos previos y entradas de lore.
- Coincidencia semántica de acertijos y misiones (riddle/quest matching) en jemer e inglés.
- Procesamiento de entrada a nivel de carácter con ventana fija de 64 identificadores.
- Ejecución en dispositivo (on-device) mediante ONNX Runtime en CPU, sin dependencia de GPU ni de servicios externos.
- Búsqueda semántica multilingüe limitada a los pares jemer-inglés.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo de extracción de características, no generativo.
- No dispone de capacidades de visión, audio ni generación de texto.

## Casos de uso

- Memoria de NPC en videojuegos: el motor del juego embebe la consulta del jugador y recupera los recuerdos relevantes del personaje mediante similitud coseno sobre los vectores de 128 dimensiones, manteniendo coherencia narrativa entre sesiones sin conexión.
- Recuperación de lore en jemer: un NPC puede responder citando fragmentos de la historia del mundo almacenados en una base vectorial, con latencia inferior al milisegundo por consulta según el autor.
- Coincidencia de acertijos y misiones: el sistema compara la formulación del jugador con las variantes canónicas de cada acertijo y selecciona la coincidencia más próxima, útil en juegos de aventura y rol.
- Asistentes conversacionales offline en jemer: integración en aplicaciones móviles o de escritorio que necesitan búsqueda semántica local sin enviar datos a la nube, gracias a los 569 KB del artefacto.
- Sistemas RAG de bajo consumo: uso como recuperador en pipelines donde el presupuesto de memoria y cómputo es mínimo, por ejemplo en dispositivos embebidos o navegadores.
- Prototipado rápido de motores de memoria para agentes: al ser un modelo ONNX pequeño, se puede desplegar en entornos de desarrollo sin infraestructura de GPU para validar arquitecturas de memoria antes de escalar.
- Filtrado y deduplicación semántica de textos cortos en jemer: agrupación de entradas de diario o registros de diálogo por similitud vectorial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Recall@1 (recuperación de lore/memoria) | 100,0 % | Conjunto reservado (held-out) del autor |
| MRR | 1,000 | Conjunto reservado (held-out) del autor |
| Latencia en CPU (ONNX Runtime) | 0,05 ms por consulta | No especificado |
| Tamano del modelo | 569 KB | No aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB u otros) en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente según la latencia declarada de 0,05 ms por consulta.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto; el modelo cabe holgadamente en cualquier dispositivo, incluidos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (CPU), con posibles integraciones en motores de juego y aplicaciones nativas; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 0,05 ms por consulta en CPU según el autor; el throughput no se especifica, pero con esa latencia se pueden procesar del orden de decenas de miles de consultas por segundo en un solo hilo, sujeto a la implementación concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Formato |
|---|---|---|---|---|---|
| Smriti-Memory-Khmer | no disponible | 64 caracteres | 128 | Apache 2.0 | ONNX |
| Modelos de embeddings multilingües de uso general (p. ej. familia multilingual-e5, paraphrase-multilingual) | cientos de millones | 512 tokens | 384-1024 | MIT / Apache 2.0 | safetensors, ONNX |
| Embeddings específicos de dominio para juegos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con modelos de embeddings multilingües de propósito general es desfavorable en cobertura y longitud de contexto, pero favorable en tamaño (569 KB frente a cientos de megabytes) y en latencia en CPU. No se dispone de información sobre alternativas específicas para jemer o para memoria de NPC con las que contrastar el rendimiento reportado.

## Limitaciones y advertencias

- Ventana de entrada muy corta: 64 identificadores de carácter limitan la longitud del texto que puede embeber, lo que puede truncar consultas o recuerdos largos y degradar la recuperación.
- Tokenización a nivel de carácter: no se documenta el vocabulario ni el manejo de texto fuera del vocabulario, lo que introduce incertidumbre sobre el comportamiento con texto real.
- Métricas no verificadas: el Recall@1 del 100 % y el MRR de 1,000 proceden del autor y probablemente se calculan sobre un conjunto de evaluación pequeño o muy alineado con el dominio; no deben extrapolarse a otros corpus.
- Cobertura lingüística limitada a jemer e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de sesgo y alucinación en el sistema completo: aunque el modelo no genera texto, la recuperación de memorias irrelevantes puede inducir respuestas incorrectas en el modelo generativo que lo acompaña.
- Sin garantías de producción: el repositorio no incluye documentación sobre el proceso de entrenamiento, la composición de datos ni evaluaciones independientes; el uso en producción requiere validación propia.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Fecha de creación futura en los metadatos del repositorio (2026-12-11), lo que puede indicar un artefacto de prueba o un error de registro; conviene verificar la integridad del modelo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Smriti-Memory-Khmer
- Modelo generativo complementario (Citta-NPC-Khmer): https://huggingface.co/muyleanging/Citta-NPC-Khmer
