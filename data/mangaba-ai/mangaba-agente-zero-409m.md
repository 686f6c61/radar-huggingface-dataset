# mangaba-ai/Mangaba-Agente-Zero-409M

## Resumen

Mangaba-Agente-Zero-409M es un modelo de lenguaje de 409 millones de parámetros desarrollado por mangaba-ai, especializado en function calling y tool calling en portugués e inglés. Su rasgo diferencial es que se ha entrenado desde cero (pesos aleatorios) sin partir de ningún modelo base de terceros: el linaje arranca en un Mangaba-Agente-Zero-125M entrenado el 20 de diciembre y se amplió a 409M el 22 de diciembre mediante una técnica de clonación de anchura que preserva la función (estilo HyperCloning).

La arquitectura es un decodificador transformer de estilo Qwen3 con 30 capas, dimensión 1.152, 18 cabezas de atención (6 de clave/valor), FFN de 2.560 y una ventana de contexto de 2.048 tokens. El tokenizador es un BPE en bytes propio de 32.768 tokens que reserva tokens únicos para las etiquetas de llamada a herramienta. El interés actual del modelo radica en que demuestra que un agente funcional de tool calling puede entrenarse íntegramente con datos públicos y cómputo modesto (una NVIDIA L40S), con licencia Apache 2.0 y pesos abiertos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer estilo Qwen3 (30 capas, dim. 1.152, 18 cabezas, 6 KV, FFN 2.560) |
| Parametros totales | 409.411.968 (37,7 M en embedding, compartido con la salida) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16/safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de decodificador transformer denso de inspiración Qwen3: 30 capas, dimensión de modelo 1.152, 18 cabezas de atención con 6 cabezas de clave/valor de 64 dimensiones cada una, FFN de 2.560 y contexto de 2.048 tokens. El tokenizador BPE en bytes es propio, con 32.768 tokens, e incluye tokens únicos para las etiquetas de herramienta (`<tools>`, `<tool_call>`, `<tool_response>`). El crecimiento de 125M a 409M se realizó por clonación 2× de la anchura (HyperCloning): duplicación del residual y del embedding, copia de cabezas en bloque y mitades con ruido que se cancela, con una diferencia máxima en los logits de 9e-5 antes de volver a entrenar.

El preentrenamiento del 125M consumió 1,13 mil millones de tokens en 5 h 10 min; el 409M añadió 0,29 mil millones de tokens en 2 h 52 min con la misma mezcla: portugués 45% (GigaVerbo-v2, porción educativa), inglés 25% (FineWeb-Edu), código 15% (CodeParrot) y conversaciones con herramientas 15%. El ajuste supervisado (SFT) se hizo sobre 283.597 conversaciones con herramientas (xLAM/APIGen, Glaive, Hermes y versiones en portugués de function-calling-pt-pt), con 0,17 mil millones de tokens (~2 épocas) en 1 h 40 min, aplicando la pérdida solo en los turnos del asistente. El optimizador fue Muon en las matrices más AdamW en el resto, con un cronograma WSD y enfriamiento 1−√. Todo el entrenamiento se ejecutó en una NVIDIA L40S de 48 GB en bf16.

## Capacidades

- Generación de texto en portugués e inglés, orientada específicamente a la decisión de llamar o no a una herramienta.
- Function calling y tool calling con esquema estilo OpenAI, emitiendo la llamada entre las etiquetas `<tool_call>` y `</tool_call>`.
- Detección de cuándo no se debe llamar a ninguna herramienta y responder en texto (evaluado con el conjunto When2Call).
- Construcción de argumentos JSON a partir de la descripción de la herramienta y la consulta del usuario.
- Integración con el template de chat de `transformers` (`apply_chat_template`) y retorno de resultados mediante mensajes con rol `tool`.
- Razonamiento multi-turno limitado: el formato de conversación con herramientas está soportado, aunque el contexto máximo es de 2.048 tokens.
- Capacidades de conversación libre y conocimiento general muy limitadas por el tamaño y el enfoque del entrenamiento.
- Sin soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat: el modelo decide en una sola pasada si la consulta requiere una herramienta (por ejemplo, consultar el tiempo) o una respuesta textual, con un 97,4% de acierto en decisión según los datos del autor.
- Agentes de automatización de APIs REST en portugués: dado un esquema de función en formato OpenAI, genera el JSON de llamada con nombre y argumentos, adecuado para flujos de bajo coste en los que no se necesita un modelo grande.
- Extracción estructurada de parámetros: convierte consultas en lenguaje natural en objetos JSON tipados (ciudades, fechas, cantidades), útil en pipelines de ingesta o formularios.
- Asistente de atención al cliente con catálogo de herramientas: enruta consultas a funciones de consulta de pedidos, estado de envío o soporte, y responde en texto cuando ninguna aplica.
- Prototipado y docencia de agentes: al ser un modelo pequeño y entrenado desde cero con datos públicos, sirve para experimentar con fine-tuning de tool calling en una sola GPU de consumo.
- Despliegue en el borde o en entornos con recursos limitados: 409M parámetros permiten inferencia en GPUs modestas o incluso CPU, con latencia baja para tareas de clasificación de intención y generación de llamadas.
- Evaluación comparativa de técnicas de crecimiento de modelos: la clonación HyperCloning documentada permite reproducir experimentos de ampliación de anchura con preservación funcional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.855 ejemplos separados antes del entrenamiento (primer turno del asistente, generación gulosa). Una llamada solo cuenta como correcta si el nombre y los argumentos coinciden exactamente con la referencia.

| Base de prueba | Ejemplos | JSON válido | Decisión correcta | Nombre correcto | Llamada idéntica |
|---|---:|---:|---:|---:|---:|
| xLAM (inglés) | 325 | 99,7% | 99,7% | 96,9% | 73,5% |
| xLAM traducido (portugués) | 321 | 99,4% | 99,7% | 95,3% | 73,8% |
| Glaive | 175 | 100% | 93,7% | 94,6% | 89,2% |
| ToolACE (inglés) | 201 | 88,2% | 92,5% | 65,7% | 43,0% |
| ToolACE (portugués) | 201 | 87,1% | 91,5% | 62,8% | 39,5% |
| When2Call (EN y PT) | 568 | — | 100% | — | — |
| **General** | **1.855** | **94,9%** | **97,4%** | **84,0%** | **62,0%** |

Frente al Mangaba-Agente-Zero-125M en los mismos ejemplos: decisión +0,4 puntos, nombre +1,0 y llamada idéntica +1,4; JSON válido −0,2. El autor atribuye el escaso margen a que el 409M solo leyó 0,29 mil millones de tokens nuevos frente a los 1,13 mil millones del 125M. La pérdida de validación bajó en todas las fuentes (portugués 2,854 → 2,806; ajuste agéntico 0,677 → 0,598). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,8 GB en bf16 para los pesos (409M × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 0,4-0,5 GB y en 4 bits unos 0,25-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L40S de 48 GB, pero la inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo y también en CPU, dado el tamaño reducido y el contexto de 2.048 tokens.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub; no se documentan pesos GGUF oficiales, aunque la arquitectura Qwen3 permite conversión a llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agente-Zero-409M | 409M | 2.048 | Tool calling pt/en, entrenado desde cero | Apache 2.0 | Hugging Face |
| Mangaba-Agente-Zero-125M | 125M | No disponible | Tool calling pt/en, entrenado desde cero | Apache 2.0 | Hugging Face |
| Qwen3 (variantes pequeñas) | 0,6B-1,7B | Hasta 32.768 | Modelo generalista multilingüe | Apache 2.0 (según variante) | Hugging Face |
| SmolLM2-360M | 360M | 8.192 | Modelo generalista inglés | Apache 2.0 | Hugging Face |

El modelo se distingue de los generalistas pequeños por su especialización en tool calling y su soporte nativo de portugués, a costa de un contexto más corto y de capacidades conversacionales y de conocimiento general muy limitadas. Frente a su predecesor de 125M, mejora ligeramente en precisión de llamadas pero con un coste de cómputo mayor.

## Limitaciones y advertencias

- Modelo de 409M diseñado para decidir y construir llamadas a herramientas; la conversación libre y el conocimiento general son débiles.
- Los nombres propios en portugués (ciudades, personas) a veces salen intercambiados en los argumentos de la llamada.
- Riesgo de alucinación en argumentos: el 62,0% de llamadas idénticas en la evaluación general indica que en un 38% de casos el nombre o los argumentos no coinciden exactamente con la referencia.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Rendimiento desigual entre conjuntos: en ToolACE el nombre correcto baja al 62,8-65,7% y la llamada idéntica al 39,5-43,0%, muy por debajo de xLAM o Glaive.
- Solo portugués e inglés; no hay soporte documentado para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni filtros de seguridad documentados.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- No se documentan pesos cuantizados oficiales ni guías de despliegue en producción más allá del ejemplo con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-409M
- Modelo predecesor: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-125M
- Colección de modelos base desde cero: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Artículo del 409M: https://www.mangaba.ia.br/artigos/agente-409m-crescido-em-uma-noite
- Artículo del 125M: https://www.mangaba.ia.br/artigos/agente-do-zero-em-uma-noite
