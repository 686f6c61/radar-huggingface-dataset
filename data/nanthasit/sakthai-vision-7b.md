# Nanthasit/sakthai-vision-7b

## Resumen

sakthai-vision-7b es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario Nanthasit, presentado como la rama de visión de la familia SakThai. Aunque la nomenclatura del repositorio indica "7b", el modelo está construido sobre Qwen/Qwen2-VL-2B-Instruct (2.000 millones de parámetros en el backbone) y el total de parámetros registrado en los metadatos del Hub es de 6.738.939.904, es decir, unos 6,74 mil millones, lo que explica la discrepancia entre el nombre comercial y la arquitectura base.

El modelo está especializado en comprensión de capturas de pantalla, documentos, diagramas y anclaje de herramientas (tool grounding), en lugar de generación de descripciones genéricas. Su objetivo es devolver descripciones estructuradas y accionables que puedan alimentar directamente un pipeline agéntico. Soporta inglés, tailandés y chino, se distribuye también en formato GGUF para inferencia en CPU y offline, y se publica bajo licencia Apache 2.0.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos pequeños de visión-lenguaje orientados a automatización de interfaces y parseo de pantallas, con cuantización ligera y despliegue local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en Qwen2-VL (Qwen2-VL-2B-Instruct como checkpoint base) |
| Parametros totales | 6.738.939.904 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (exportación oficial); cuantizaciones concretas no disponibles |
| Idiomas soportados | Inglés (en), tailandés (th), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Transformers (safetensors vía librería transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2-VL-2B-Instruct, un transformer multimodal de Qwen que combina un codificador visual con un decoder de lenguaje y emplea mecanismos de atención para procesar imágenes y texto de forma conjunta. Sobre ese checkpoint se ha realizado un ajuste específico orientado a comprensión de capturas de pantalla, documentos, diagramas y anclaje de herramientas, según indica la model card.

Los datos de entrenamiento declarados son los conjuntos Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-bench-v2. No se especifica el número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo está afinado para devolver descripciones estructuradas y accionables destinadas a pipelines agénticos, y que se ofrece una exportación GGUF pensada para inferencia en CPU y en modo offline. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text) con foco en capturas de pantalla, documentos y diagramas.
- Parseo de capturas de pantalla con salida estructurada (Screenshot Parsing Accuracy de 0,92 en SakThai Bench v2).
- Anclaje de herramientas (tool grounding) para vincular elementos visuales con acciones o funciones (F1 de 0,88).
- Reconocimiento de texto en imágenes (OCR-heavy Accuracy de 0,78).
- Respuesta visual a preguntas (Visual Q&A Accuracy de 0,84).
- Soporte de tool calling / function calling y uso en pipelines agénticos, según la model card.
- Capacidades multilingües en inglés, tailandés y chino.
- Inferencia en CPU y modo offline mediante exportación GGUF.
- No se documentan capacidades de audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Automatización de interfaces y RPA: el modelo puede parsear capturas de pantalla de aplicaciones y devolver descripciones estructuradas de los elementos visibles, lo que permite a un agente identificar botones, campos y menús y ejecutar acciones sobre ellos.
- Anclaje de herramientas en agentes: gracias a su Tool Grounding F1 de 0,88, puede mapear elementos de una interfaz a funciones o herramientas concretas, facilitando la construcción de agentes que operan sobre aplicaciones gráficas.
- Extracción de datos de documentos escaneados: con una precisión OCR-heavy de 0,78, es adecuado para digitalizar formularios, facturas o recibos en inglés, tailandés o chino y convertirlos en texto estructurado.
- Respuesta visual a preguntas en atención al cliente: puede responder preguntas sobre imágenes enviadas por usuarios (capturas de error, productos, documentos) con una precisión de 0,84 en VQA.
- Despliegue en entornos sin GPU: la exportación GGUF y el soporte de inferencia en CPU y offline permiten integrarlo en dispositivos edge, kioscos o entornos air-gapped donde no hay acelerador dedicado.
- Procesamiento de diagramas técnicos: puede describir diagramas y esquemas para generar documentación o alimentar bases de conocimiento internas.
- Verificación visual en pipelines de CI/CD: puede analizar capturas de interfaces tras un despliegue y comprobar que los elementos esperados aparecen en pantalla.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (SakThai Bench v2). Los valores figuran como verificados en la model card, aunque el campo `verified` del model-index del Hub aparece como `false`:

| Metrica | Valor | Dataset |
|---|---|---|
| Screenshot Parsing Accuracy | 0,92 | SakThai Bench v2 |
| Tool Grounding F1 | 0,88 | SakThai Bench v2 |
| OCR-heavy Accuracy | 0,78 | SakThai Bench v2 |
| Visual Q&A Accuracy | 0,84 | SakThai Bench v2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos provienen de un benchmark propio del autor, por lo que no son directamente comparables con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 6,74 mil millones de parámetros, en precisión completa (fp16) se situaría en torno a 13-14 GB, y en cuantizaciones GGUF de 4 bits en torno a 4-5 GB; estas cifras son estimaciones basadas en el tamaño, no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPU de 16 GB o superiores (RTX 4080/4090, A100, H100) en precisión completa, y en GPU consumer de 8 GB con cuantización GGUF.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o más usando GGUF cuantizado.
- Opciones de despliegue: transformers (librería declarada), GGUF para llama.cpp y entornos compatibles con GGUF (Ollama, entre otros). No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-vision-7b | 6,74 mil millones (base Qwen2-VL-2B) | No disponible | SakThai Bench v2: 0,92 / 0,88 / 0,78 / 0,84 | Apache 2.0 | Hugging Face (transformers + GGUF) |
| Qwen2-VL-2B-Instruct | 2 mil millones | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |
| Modelos de la familia SakThai (3b-merged-v3, 1.5b-tools-sft-v3, 0.5b-merged-v8) | 0,5B a 3B | No disponible | BFCL v3 AST: 74,3% / 61,4% / 47,6% | No disponible | Hugging Face |

La comparativa con alternativas externas de la misma categoría (modelos visión-lenguaje pequeños orientados a parseo de pantallas) no está disponible en la información proporcionada. Los modelos de la propia familia SakThai son de texto y tool calling, no multimodales, por lo que la comparación es solo parcial.

## Limitaciones y advertencias

- El nombre "7b" no refleja la arquitectura base real (Qwen2-VL-2B-Instruct); conviene verificar el checkpoint antes de asumir capacidades de un modelo de 7B.
- Los benchmarks proceden de un dataset propio del autor (SakThai Bench v2) y no de evaluaciones estándar externas; el campo `verified` del model-index aparece como `false`, por lo que los resultados deben tomarse con cautela.
- La precisión en tareas con mucho texto en imagen (OCR-heavy) es la más baja del conjunto (0,78), lo que supone un riesgo en digitalización de documentos densos.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar usos con entradas largas.
- Riesgo de alucinación en descripciones visuales no cuantificado; no hay datos publicados sobre sesgos.
- Cobertura lingüística limitada a inglés, tailandés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2-VL-2B-Instruct también es Apache 2.0, por lo que no se identifican restricciones adicionales conocidas.
- El número de descargas (1.463) y de likes (1) es bajo, lo que indica poca validación por parte de la comunidad.
- No se documentan opciones de despliegue en servidores de alto rendimiento (vLLM, TGI) ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-vision-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Colección de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Demo en Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-vision-demo
- Perfil del autor: https://huggingface.co/Nanthasit
