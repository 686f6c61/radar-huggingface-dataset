# elliottdury/Swen-1-0.8B

## Resumen

Swen 1 (0.8B) es un modelo de chat en sueco de 0,8 mil millones de parámetros derivado de Qwen/Qwen3.5-0.8B-Base mediante ajuste fino continuado. Lo publica el usuario de Hugging Face elliottdury y está orientado a generación de texto conversacional en sueco (código de idioma `sv`).

El modelo se construyó en dos fases: primero se continuó el preentrenamiento con 518 millones de tokens de texto sueco (80 % páginas web de FineWeb-2 `swe_Latn`, 15 % Wikipedia sueca de FineWiki y 5 % frases de noticias suecas), y después se realizó una pasada de ajuste conversacional sobre el conjunto `elliottdury/smaprat-25k`, compuesto por 25.000 conversaciones escritas directamente en sueco, más 16 conversaciones redactadas a mano sobre la identidad del modelo.

Su relevancia es acotada pero clara: demuestra un flujo de especialización lingüística de bajo coste (3 horas en una única H100) para un modelo pequeño, con resultados medibles en perplejidad sobre texto sueco retenido, y ofrece una distribución en GGUF de 8 bits (812 MB) lista para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B-Base; detalles internos no disponibles) |
| Parametros totales | 0,8B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q8_0 (8 bits); safetensors en precisión original no especificada |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | No disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y conserva su arquitectura transformer, con una particularidad: todos los pesos excepto la parte de visión fueron entrenados durante la fase de adaptación al sueco. Esa fase usó 518 millones de tokens con secuencias de 2.048 tokens y una tasa de aprendizaje de 5e-5, y requirió 3 horas en una sola GPU H100. La composición del corpus fue 80 % FineWeb-2 (`swe_Latn`), 15 % FineWiki y 5 % frases de noticias suecas.

La fase de chat consistió en una única pasada sobre `elliottdury/smaprat-25k` (25.000 conversaciones en sueco) más 16 conversaciones escritas a mano sobre la identidad del modelo. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación por preferencias. El modelo no fue entrenado para razonar: la plantilla de chat siempre inserta un bloque de pensamiento vacío, lo que equivale a mantener desactivadas las etiquetas think, y debe invocarse con `enable_thinking=False` y detenerse en `<|im_end|>` o `<|endoftext|>`.

## Capacidades

- Generación de texto conversacional en sueco, con estilo natural y directo.
- Redacción de textos cortos: mensajes, correos electrónicos, reescrituras y resúmenes.
- Consejos cotidianos y conversación multi-turno básica mediante plantilla de chat.
- Reconocimiento de su propia naturaleza: el modelo afirma ser una IA y declara no tener acceso al clima ni a internet.
- Capacidad de visión: no disponible en la práctica; la parte de visión del modelo base no fue entrenada en la fase sueca y no se documenta su uso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no fue entrenado para pensar.
- Capacidades multilingües: limitadas al sueco; no se documenta rendimiento en otros idiomas.
- Modo de pensamiento (etiquetas think): desactivado por diseño y por plantilla.

## Casos de uso

- Redacción de correos y mensajes en sueco: el modelo está ajustado específicamente para textos cortos y naturales en sueco, por lo que puede generar borradores de correos, respuestas a mensajes o notas breves con un tono directo, sin necesidad de prompts complejos.
- Reescritura y simplificación de textos: útil para reformular párrafos en sueco más claro o más conciso, una tarea para la que el ajuste conversacional sobre 25.000 diálogos en sueco resulta adecuado.
- Resúmenes de documentos breves: puede condensar artículos cortos o hilos de conversación en sueco en unas pocas frases, aunque sin garantía de fidelidad factual.
- Asistente conversacional local en sueco: al distribuirse como GGUF q8_0 de 812 MB y funcionar en Ollama sin configuración adicional, es viable como chatbot de escritorio o integrado en aplicaciones locales para usuarios suecohablantes.
- Prototipado de aplicaciones de chat en sueco: gracias a su tamaño reducido y a la compatibilidad con endpoints, sirve para validar pipelines de generación de texto en sueco antes de escalar a modelos mayores.
- Generación de texto de relleno o variantes en sueco: para tareas de aumento de datos o generación de ejemplos sintéticos de conversación en sueco, siempre que no se requiera precisión factual.
- Educación lingüística y práctica de conversación: puede mantener diálogos sencillos en sueco para práctica de idioma, con la advertencia de que no debe usarse como fuente de datos.

## Benchmarks y rendimiento

El autor publica dos métricas sobre texto sueco retenido: error (menor es mejor) en web y Wikipedia, y una prueba de completar huecos eligiendo la palabra correcta entre 8 opciones.

| Modelo | Error web | Error Wikipedia | Palabra correcta |
|---|---|---|---|
| Qwen3.5-0.8B-Base | 3,11 | 2,61 | 80 % |
| Qwen3.5-4B | 2,48 | 1,99 | 90 % |
| Tras el entrenamiento en sueco | 2,24 | 1,94 | 96 % |
| Swen 1 (tras entrenamiento de chat) | 2,56 | 2,21 | 93 % |

El propio autor advierte de que la prueba de completar huecos favorece a Swen: las frases de evaluación se excluyeron del entrenamiento, pero muchas proceden de los mismos periódicos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor no publica cifras. El GGUF q8_0 del modelo de texto ocupa 812 MB en disco, por lo que la inferencia en 8 bits debería caber holgadamente en GPUs de consumo, aunque no se confirma con mediciones.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una H100, pero no se documentan requisitos de inferencia.
- GPU de consumo: previsiblemente compatible con GPUs de consumo actuales dado el tamaño del GGUF, sin datos confirmados.
- Opciones de despliegue: llama.cpp y Ollama (el autor proporciona un `Modelfile` de ejemplo); también safetensors para otros runners, aunque no se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sueco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swen 1 (0.8B) | 0,8B | No disponible | Error web 2,56; Wikipedia 2,21; palabra correcta 93 % | No disponible | Hugging Face (safetensors, GGUF) |
| Qwen3.5-0.8B-Base | 0,8B | No disponible | Error web 3,11; Wikipedia 2,61; palabra correcta 80 % | No disponible | Hugging Face |
| Qwen3.5-4B | 4B | No disponible | Error web 2,48; Wikipedia 1,99; palabra correcta 90 % | No disponible | Hugging Face |

No se dispone de comparativas con otros modelos especializados en sueco en la información proporcionada.

## Limitaciones y advertencias

- Precisión factual muy baja: el autor documenta errores en años, nombres y explicaciones (por ejemplo, sitúa el nacimiento de Astrid Lindgren en 1928 en lugar de 1907). No debe usarse para hechos, salud, derecho ni finanzas.
- Riesgo de alucinación elevado en preguntas de conocimiento general.
- Algunas respuestas son demasiado cortas, según el propio autor.
- Cobertura lingüística limitada al sueco; no se documenta rendimiento en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribución.
- El modelo no fue entrenado para razonar; el modo de pensamiento debe desactivarse explícitamente (`enable_thinking=False`) y la plantilla de chat de este repositorio ya lo hace.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La prueba de completar huecos puede estar sesgada por solapamiento de fuentes periodísticas entre entrenamiento y evaluación.
- El modelo tiene 0 descargas y 0 me gusta en Hugging Face, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elliottdury/Swen-1-0.8B
- Conjunto de datos de chat: https://huggingface.co/datasets/elliottdury/smaprat-25k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
