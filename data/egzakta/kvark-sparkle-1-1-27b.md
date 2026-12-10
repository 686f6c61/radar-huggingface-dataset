# Egzakta/Kvark-Sparkle-1.1-27B

## Resumen

Kvark-Sparkle-1.1-27B es un ajuste fino (finetune) del modelo base Kvark-Sparkle-1.0-27B, desarrollado por Egzakta. Está especializado en tareas de document work: búsqueda sobre una base documental, respuesta fundamentada en lo encontrado y declaración explícita de ausencia de información cuando la respuesta no figura en los documentos. La arquitectura subyacente es Qwen3.8-27B, sin modificar, con 27,8 mil millones de parámetros en BF16, 64 capas (48 de atención lineal y 16 de atención completa) y una ventana de contexto nativa de 262.144 tokens.

El modelo incorpora una cabeza MTP (multi-token prediction) y se distribuye en tres formatos: BF16 con cabeza MTP (55,6 GB), FP8 para vLLM (30,9 GB) y GGUF desde BF16 hasta IQ4_XS para llama.cpp (15,3 a 54,7 GB). Su propuesta diferencial es la eficiencia en razonamiento: según el autor, no muestra diferencias significativas frente a Qwen3.8-27B en benchmarks públicos, pero emplea entre un 7 % y un 48 % menos de tokens de razonamiento en la mediana.

La relevancia actual reside en su orientación a agentes de recuperación aumentada (agentic RAG) y QA documental, con una regla de parada entrenada (`stop_system.txt`) que reduce drásticamente las respuestas inventadas: la tasa de rechazo correcto ante preguntas cuya respuesta no está en los documentos pasa del 36 % al 91,5 % al aplicar dicha regla. La licencia es Apache 2.0 y los idiomas declarados son inglés y serbio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B sin modificar; transformer híbrido con 64 capas (48 de atención lineal, 16 de atención completa) |
| Parametros totales | 27.356.728.560 (27,8B en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; evaluado hasta 64k |
| Tipos de cuantizacion | BF16, FP8, GGUF (desde BF16 hasta IQ4_XS) |
| Idiomas soportados | inglés (en), serbio (sr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

Datos adicionales de arquitectura: atención completa con 24 cabezas de consulta, 4 cabezas clave-valor y dimensión de cabeza 256; tamaño oculto 5.120; vocabulario de 248.320 tokens; caché KV de 64 KiB por token en BF16 y 32 KiB en FP8, almacenada solo en las 16 capas de atención completa. Cabeza MTP de 1 token.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B sin cambios estructurales: un transformer híbrido que combina 48 capas de atención lineal con 16 capas de atención completa, lo que reduce el coste de la caché KV (solo las capas de atención completa la almacenan) y facilita el manejo de contextos largos. La cabeza MTP permite decodificación especulativa con predicción multi-token, orientada a mejorar el throughput en inferencia. El vocabulario es amplio (248.320 tokens), lo que conviene a un modelo con soporte multilingüe limitado pero con tokenizador eficiente.

El entrenamiento consiste en un finetune sobre Kvark-Sparkle-1.0-27B orientado a document work y agentic RAG. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación técnica destacable es la regla de parada entrenada: el modelo aprende a detener la búsqueda tras tres intentos consecutivos sin resultados relevantes y a responder con una línea `Final answer: NOT IN DOCUMENTS`, lo que reduce las alucinaciones en escenarios de QA documental. El autor indica que todos los números de document work de la model card se obtuvieron con esta regla activa.

## Capacidades

- Generación de texto y razonamiento con modo thinking, con un uso de tokens de razonamiento notablemente más bajo que Qwen3.8-27B en la mediana.
- QA documental y agentic RAG: búsqueda iterativa sobre una base documental, síntesis de respuestas fundamentadas y rechazo explícito cuando la respuesta no está en los documentos.
- Razonamiento científico y de conocimiento experto (GPQA Diamond) y matemáticas de competición (AIME 2026, HMMT).
- Generación de código y resolución de problemas de programación (LiveCodeBench).
- Seguimiento de instrucciones estrictas (IFEval) y razonamiento de conocimiento general (MMLU-Pro).
- Razonamiento sobre documentos largos y preguntas multi-salto (FRAMES).
- Capacidades multimodales de entrada: el pipeline declarado es image-text-to-text, aunque la información disponible no detalla el alcance de la comprensión de imágenes.
- Soporte de tool calling y flujos de agente multi-paso, con instrucciones de herramienta en el system prompt.
- Capacidades multilingües limitadas a inglés y serbio según la model card.

## Casos de uso

- QA sobre bases documentales corporativas: el modelo busca en el corpus, responde citando lo encontrado y declina cuando la respuesta no figura en los documentos, gracias a la regla de parada entrenada y a la ventana de 262.144 tokens para ingerir documentación extensa.
- Agentes de atención al cliente con base de conocimiento: integrado en un pipeline RAG, gestiona conversaciones multi-turno y evita inventar respuestas ante consultas fuera del corpus, lo que reduce escalados erróneos.
- Análisis de documentación legal o técnica: con contexto nativo de 262k tokens puede procesar contratos, manuales o expedientes completos y responder preguntas concretas con trazabilidad a la fuente.
- Generación de código en producción: soporta tool calling y obtiene 86,0 en pass@1 de LiveCodeBench, lo que lo hace apto para pipelines de CI/CD con verificación automática y corrección iterativa.
- Asistentes de investigación científica: su rendimiento en GPQA Diamond (88,3) y su bajo consumo de tokens de razonamiento lo hacen adecuado para responder preguntas de nivel experto en dominios como física, química o biología.
- Razonamiento matemático asistido: útil en entornos educativos o de verificación de cálculos, con resultados en AIME 2026 (92,5) y HMMT (88,1) y un uso de tokens de razonamiento inferior al de Qwen3.8-27B.
- Procesamiento de documentos con imágenes: al declarar pipeline image-text-to-text, puede emplearse en la extracción y comprensión de documentos escaneados o con figuras, aunque el alcance multimodal no está detallado en la información disponible.
- Despliegue en infraestructura con presupuesto de memoria ajustado: la variante FP8 (30,9 GB) y los GGUF cuantizados permiten servir el modelo en GPUs de gama alta de consumo o en nodos con VRAM limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Kvark-Sparkle-1.1-27B | Qwen3.8-27B (referencia del autor) |
|---|---|---|---|
| GPQA Diamond | accuracy (4 semillas, thinking on, FP8) | 88,3 | 88,8 |
| LiveCodeBench | pass@1 (150 problemas más recientes) | 86,0 | 82,0 |
| IFEval | prompt-level strict accuracy | 91,1 | 90,8 |
| MMLU-Pro | accuracy (subconjunto de 980 ítems) | 84,0 | 83,6 |
| FRAMES | accuracy (juez LLM) | 69,8 | 70,6 |
| AIME 2026 | accuracy | 92,5 | 95,8 |
| HMMT | accuracy | 88,1 | 86,1 |

Tokens de razonamiento en la mediana (Sparkle 1.1 frente a Qwen3.8-27B): GPQA Diamond 4.471 frente a 7.670; AIME 2026 8.732 frente a 14.822; HMMT 13.540 frente a 21.182; LiveCodeBench 8.607 frente a 15.276; IFEval 646 frente a 695; MMLU-Pro 518 frente a 708; FRAMES 644 frente a 1.228.

Document work en GroundedWork (según el autor): Sparkle 1.0 86,2; Sparkle 1.0 con regla de parada 89,5; Sparkle 1.1 con regla de parada 91,0. Preguntas cuya respuesta no está en los documentos y que el modelo declina correctamente: 36 % (sin regla), 74 % (Sparkle 1.0 con regla) y 91,5 % (Sparkle 1.1 con regla).

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 55,6 GB solo para pesos, más caché KV (64 KiB por token en BF16); FP8 requiere 30,9 GB con caché KV de 32 KiB por token; los GGUF van de 15,3 GB (IQ4_XS) a 54,7 GB (BF16).
- GPU recomendadas: para BF16, una A100 80 GB o H100 80 GB; para FP8 en vLLM, una H100, L40S o A100 80 GB; para GGUF cuantizado, GPUs de consumo de gama alta.
- Cabe en GPU de consumo: sí, en las variantes GGUF de menor tamaño (IQ4_XS de 15,3 GB cabe en tarjetas de 24 GB como la RTX 4090); las variantes BF16 y FP8 no caben en GPUs de consumo estándar.
- Opciones de despliegue: vLLM con la variante FP8, llama.cpp con los GGUF, transformers con los pesos BF16; la compatibilidad con Ollama o TGI no está indicada en la información disponible.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible; la cabeza MTP está orientada a decodificación especulativa y mejora potencial del throughput, y el menor número de tokens de razonamiento reduce el tiempo de respuesta en la mediana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.1-27B | 27,8B | 262.144 tokens | GPQA Diamond 88,3; LiveCodeBench 86,0; IFEval 91,1 | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| Qwen3.8-27B | no disponible en la información | no disponible en la información | GPQA Diamond 88,8; LiveCodeBench 82,0; IFEval 90,8 | no disponible en la información | no disponible en la información |
| Kvark-Sparkle-1.0-27B | 27B (según nombre) | no disponible en la información | GroundedWork 86,2; 89,5 con regla de parada | Apache 2.0 | Hugging Face |
| Kvark-Sparkle-1.5-27B | 27B (según nombre) | no disponible en la información | Elimina la regla `stop_system.txt`; RAG documental balcánico en 6 idiomas; mejor rendimiento en agentes de código | no disponible en la información | Hugging Face |

La comparación con Qwen3.8-27B se basa en los datos de referencia incluidos por el autor en la model card; no se dispone de especificaciones independientes de ese modelo en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Soporte de idiomas limitado a inglés y serbio; el rendimiento en castellano no está documentado.
- La regla de parada (`stop_system.txt`) es necesaria para el comportamiento de rechazo ante respuestas ausentes: sin ella, la tasa de declinación correcta cae al 36 % según el autor. Debe añadirse al final del system prompt, después de las instrucciones de herramientas.
- Riesgo de alucinación en dominios no cubiertos por el corpus documental, especialmente si se omite la regla de parada.
- El contexto nativo es de 262.144 tokens, pero la evaluación solo se realizó hasta 64k; el rendimiento más allá de esa longitud no está validado.
- El alcance de las capacidades multimodales (pipeline image-text-to-text) no está detallado en la información disponible; conviene validarlo antes de usarlo en producción con imágenes.
- Existe una versión posterior (Kvark-Sparkle-1.5-27B) que elimina la regla de parada y amplía el RAG documental balcánico a 6 idiomas; para nuevos proyectos puede ser preferible evaluar esa variante.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.8-27B, cuyas condiciones no están detalladas en la información disponible.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO), lo que limita la evaluación de riesgos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B
- Variante FP8 para vLLM: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B-FP8
- Variante GGUF para llama.cpp: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B-GGUF
- Modelo base (Sparkle 1.0): https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B
- Versión posterior (Sparkle 1.5): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
