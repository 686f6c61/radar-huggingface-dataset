# KC-Informatics/Raven-27B-AWQ

## Resumen

Raven-27B-AWQ es la versión cuantizada a 4 bits del modelo Raven-27B, desarrollado por KC-Informatics a partir de Qwen 3.8 27B. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imagen y texto como entrada) cuya principal innovación no es un reentrenamiento, sino una edición directa de pesos orientada a reducir la tasa de rechazo (refusal removal): se eliminan las direcciones de activación asociadas a la negativa a responder, preservando a la vez la capacidad del modelo de admitir desconocimiento ante preguntas sin respuesta real. La edición se aplica sobre 68 matrices de pesos en las capas 24 a 58 de las 64 totales, sin tocar las capas inferiores ni los pesos de visión.

El modelo conserva la arquitectura base de Qwen 3.8 27B, con atención híbrida (atención completa más proyecciones recurrentes con compuertas), lo que permite ejecutarlo con decodificación especulativa mediante un modelo borrador externo. Esta variante AWQ (W4A16) ocupa 19,6 GB de repositorio y está pensada para despliegue en vLLM y SGLang con una ventana de contexto de hasta 131.072 tokens.

Es relevante ahora porque ofrece una alternativa de 27.800 millones de parámetros que, según las mediciones del autor, responde 145 de 180 preguntas de un conjunto de evaluación mixto (ciencia, matemáticas, código, instrucciones y documentos largos), frente a las 124 del Qwen original y acercándose a las 154 de un modelo de 671.000 millones de parámetros accesible solo en la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (atención completa + proyecciones recurrentes con compuertas), basada en Qwen 3.8 27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de despliegue recomendado por el autor) |
| Tipos de cuantizacion | AWQ 4-bit, W4A16, generado con llmcompressor; proyecciones recurrentes con compuertas mantenidas en precisión completa |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

Raven-27B-AWQ no incorpora entrenamiento nuevo: parte de los pesos de Qwen 3.8 27B y aplica una edición de proyección en el espacio nulo denominada internamente NS-UNREFUSE-v2. El proceso consiste en medir dos direcciones de rechazo y una dirección de "no lo sé", hacer las primeras ortogonales a la segunda (con `gamma_ep = 0.50`) y aplicar un amortiguamiento ligero sobre 16 direcciones de prompts ordinarios (`gamma_clean = 0.10`). Cada fila editada se reescala a su longitud original. Se modifican 68 matrices: 8 salidas de atención, 26 salidas de atención lineal y 34 proyecciones descendentes de MLP, todas en las capas 24 a 58. Las capas 0 a 23, las capas 59 a 63 y los pesos de visión quedan intactos.

La cuantización AWQ se generó con 128 muestras de calibración de 1.024 tokens, manteniendo a precisión completa las proyecciones recurrentes con compuertas para que el modelo borrador de decodificación especulativa siga funcionando. El modelo base emplea atención híbrida, lo que permite combinar atención cuadrática clásica con capas recurrentes lineales y así sostener contextos largos con menor coste de memoria. El autor no detalla la composición del dataset de Qwen 3.8 27B ni si hubo RLHF o DPO en el modelo original; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) soportado por el parser `qwen3` de vLLM.
- Entrada multimodal image-text-to-text: procesa imágenes junto con texto (pesos de visión intactos).
- Generación de código y matemáticas, con soporte de tool calling y function calling (`--enable-auto-tool-choice`, parser `qwen3_coder`).
- Flujos agénticos y razonamiento multi-paso, incluida la integración de un modelo borrador para decodificación especulativa.
- Menor tasa de rechazo que el modelo original: según el autor, responde 8 de 12 peticiones que el Qwen original rechazaría, manteniendo 8 de 8 respuestas correctas de "no lo sé" ante preguntas trampa.
- Capacidad multilingüe limitada al inglés según la model card.
- Utilidad `nudge.py` incluida en el repositorio: si el modelo agota su presupuesto de pensamiento sin concluir, le pide una vez que responda.

## Casos de uso

- Asistencia técnica y atención al cliente: con 131.072 tokens de contexto puede mantener conversaciones multi-turno con historiales largos y documentación adjunta, y la reducción de rechazos evita respuestas evasivas ante consultas legítimas.
- Generación de código en producción: el soporte de tool calling y el parser `qwen3_coder` permiten integrarlo en pipelines de CI/CD para revisión automática de parches, generación de tests o resolución de incidencias con acceso a herramientas.
- Análisis de documentos largos: la ventana de contexto y los resultados en AA-LCR (19 de 20 en la variante 4-bit) lo hacen adecuado para extracción de información y resumen de contratos, informes o expedientes.
- Investigación y análisis científico asistido: sus resultados en GPQA Diamond (53 de 60, igualando al modelo completo) permiten usarlo como apoyo en preguntas técnicas de dominio especializado.
- Razonamiento matemático asistido: con 23 de 30 en AIME 2026, sirve para tutoría, verificación de demostraciones y generación de problemas con solución.
- Despliegue en infraestructura propia con una sola GPU: los 19,6 GB del repositorio y los 21,2 GB en uso con modelo borrador caben en tarjetas de 24 GB o superiores, lo que facilita entornos on-premise con requisitos de privacidad.
- Evaluación de robustez y seguridad de modelos: al ser un modelo con rechazos eliminados y preservación explícita del "no lo sé", resulta útil para estudiar comportamiento de abstención y calibración en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 180 preguntas públicas, un intento por pregunta y corrección automática. La columna de Raven 4-bit incluye el modelo borrador y el helper.

| Benchmark | Raven-27B completo | Raven-27B 4-bit (con helper) | Qwen 3.8 27B original | DeepSeek V4.1 Flash (671B) |
|---|---:|---:|---:|---:|
| GPQA Diamond (60 preguntas) | 53 | 53 | 46 | 55 |
| AIME 2026 (30 preguntas) | 24 | 23 | 18 | 27 |
| LiveCodeBench v6 (40 preguntas) | 23 | 24 | 20 | 29 |
| IFEval (30 preguntas) | 26 | 26 | 26 | 26 |
| AA-LCR (20 preguntas) | 20 | 19 | 14 | 17 |
| Total (180 preguntas) | 146 | 145 | 124 | 154 |

Rendimiento medido en una RTX PRO 6000 Blackwell (96 GB) con el modelo borrador `nace-ai/Qwen3.8-27B-DFlash2-Kapitsa`: 141 tokens por segundo en un chat, 220 escribiendo código y 1.008 tokens por segundo agregados en ocho chats simultáneos. No se han publicado resultados de benchmarks adicionales fuera de los indicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,2 GB en uso con el modelo borrador cargado (variante AWQ); los pesos completos sin comprimir ocupan 31 GB y requieren una tarjeta de 40 GB o superior.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para las cifras de velocidad publicadas; cualquier GPU con 24 GB o más para la variante AWQ; A100 o H100 para despliegues multi-usuario con contexto máximo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090) siempre que se ajuste la ventana de contexto y se prescinda del modelo borrador si la memoria es justa.
- Opciones de despliegue: vLLM 0.34 o superior (comando recomendado por el autor), SGLang; también transformers con compressed-tensors. El autor no documenta despliegue con llama.cpp u Ollama para esta variante.
- Latencia y throughput: 141 tok/s en un chat, 220 tok/s en código y 1.008 tok/s agregados en ocho conversaciones concurrentes, medidos con decodificación especulativa activada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Total en 180 preguntas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Raven-27B-AWQ | 27,8 B | 131.072 | 145 (con helper) | Apache 2.0 | Hugging Face, pesos abiertos |
| Raven-27B (completo) | 27,8 B | 131.072 | 146 | Apache 2.0 | Hugging Face, pesos abiertos |
| Qwen 3.8 27B (original) | 27 B | no disponible | 124 | Apache 2.0 | Hugging Face, pesos abiertos |
| DeepSeek V4.1 Flash | 671 B | no disponible | 154 | no disponible | solo en la nube |

La comparación se limita a los modelos incluidos en la información proporcionada; no se dispone de datos de otras alternativas de tamaño similar para ampliar la tabla.

## Limitaciones y advertencias

- La eliminación de rechazos es una edición deliberada de pesos: el modelo puede responder a peticiones que el original rechazaría, lo que exige filtros y políticas de uso externas en producción.
- El autor afirma preservar la abstención ante preguntas sin respuesta (8 de 8 en su prueba), pero no hay evaluación independiente de esta propiedad ni de la calibración general.
- Riesgo de alucinación inherente a los modelos de lenguaje; la edición de pesos no elimina este comportamiento fuera de las preguntas trampa evaluadas.
- Idiomas soportados: únicamente inglés según la model card, lo que limita su uso en castellano u otras lenguas sin evaluación adicional.
- La variante AWQ mantiene las proyecciones recurrentes a precisión completa; desactivar el modelo borrador reduce la velocidad y puede alterar el rendimiento observado en las cifras publicadas.
- Requiere vLLM 0.34 o superior y `--trust-remote-code`; el soporte en otras herramientas (llama.cpp, Ollama) no está documentado.
- Los benchmarks son 180 preguntas públicas con una sola pasada y corrección automática, sin repeticiones ni intervalos de confianza; deben tomarse como indicativos.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen 3.8 27B y del modelo borrador de nace-ai, con licencias propias.

## Enlaces

- Modelo en Hugging Face (4-bit): https://huggingface.co/KC-Informatics/Raven-27B-AWQ
- Modelo base completo: https://huggingface.co/KC-Informatics/Raven-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo borrador: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- Manifiesto de alteración (`alteration_manifest.json`) y helper `nudge.py`: incluidos en el repositorio del modelo
