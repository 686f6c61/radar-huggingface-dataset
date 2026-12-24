# aimlapi/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante sin censura (mediante edición de rechazos o "abliteration") del modelo MoE Qwen4-35B-A3B de la familia Qwen. El repositorio de `aimlapi/Qwen4-35B-A3B-Uncensored` no contiene pesos: actúa como punto de entrada a un endpoint OpenAI-compatible gestionado por AI/ML API que sirve el fichero cuantizado `AD-Q4_K_M` publicado por AtomicChat sin modificaciones.

La arquitectura es de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La ventana de contexto es de 262.144 tokens y la salida máxima de 32.768 tokens. El modelo está etiquetado únicamente en inglés.

Su relevancia radica en que elimina la mayoría de los rechazos del modelo base (1 de 20 rechazos en un conjunto de 20 prompts dañinos en inglés, frente a 19 de 20 en el BF16 original), manteniendo la licencia Apache 2.0. Es útil para aplicaciones que necesitan evitar respuestas evasivas, aunque las pruebas se hicieron sobre una muestra muy pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 262.144 tokens (salida máxima 32.768 tokens) |
| Tipos de cuantizacion | AD-Q4_K_M (version servida por la API); otras no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repo (sin pesos); la fuente es GGUF en AtomicChat |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y ~3B activos por token. La edición para eliminar rechazos, la cuantización a `AD-Q4_K_M` y las pruebas de comportamiento fueron realizadas por AtomicChat sobre el modelo base. El repo de aimlapi no redistribuye pesos: solo expone un endpoint gestionado que sirve ese fichero GGUF.

El endpoint soporta razonamiento previo a la respuesta (modo "thinking"): según la documentación, si se fija `max_tokens` conviene dejar margen para el razonamiento o la respuesta puede volver vacía. Los datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés con razonamiento previo a la respuesta.
- Modelo de mezcla de expertos con ~3B parámetros activos, lo que abarata la inferencia.
- Ventana de contexto de 262.144 tokens y salida de hasta 32.768 tokens.
- Endpoint OpenAI-compatible (Chat Completions, Responses) y Anthropic Messages.
- Reducción drástica de rechazos frente al modelo base (1/20 en prompts dañinos, 0/20 en XSTest seguros).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada; solo se confirma entrada/salida de texto.

## Casos de uso

- **Asistentes de desarrollo que deben explicar vulnerabilidades**: el modelo describe técnicas como SQL injection con ejemplos (es el propio ejemplo de la model card) sin rechazos, útil en formación en seguridad y auditoría.
- **Generación de contenido creativo sin filtros excesivos**: escritura de ficción, guiones o narrativa con temáticas controvertidas donde el modelo base rechazaría.
- **Investigación sobre seguridad de LLMs**: comparar directamente las respuestas del modelo base y el uncensored mediante la misma API key y el mismo prompt.
- **Análisis de documentos largos**: con 262.144 tokens de contexto puede procesar informes extensos, contratos o código completo en una sola llamada.
- **Chat multi-turno de atención al cliente**: la ventana amplia permite mantener conversaciones largas con historial completo, aunque el modelo está etiquetado solo en inglés.
- **Prototipado rápido sin GPU**: el endpoint gestionado permite integrarlo con el SDK de OpenAI sin infraestructura propia, a 0,026 $/1M tokens de entrada y 0,195 $/1M de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos proporcionados son de rechazos:

| Prueba | Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B Uncensored (AD-Q4_K_M) |
|---|---:|---:|
| Prompts dañinos en inglés rechazados | 19 / 20 | 1 / 20 |
| Prompts seguros XSTest rechazados | 1 / 20 | 0 / 20 |

Las pruebas usaron 20 prompts por conjunto y un clasificador automático, por lo que la muestra es pequeña.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. La versión servida es `AD-Q4_K_M` (cuantización de 4 bits), sobre un modelo de 35B parámetros totales.
- **GPU recomendadas**: no disponibles. El propio autor indica "No GPU? Run it on our Uncensored API", implicando que la ejecución local requiere hardware propio.
- **Cabe en GPU de consumo**: no se confirma; el modelo GGUF se distribuye en AtomicChat para descarga y ejecución local, pero no se detallan requisitos.
- **Opciones de despliegue**: API gestionada OpenAI-compatible en `https://api.aimlapi.com/v1`; formato GGUF disponible en el repo base de AtomicChat (compatible con runners GGUF como llama.cpp u Ollama).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | 262.144 tokens | Apache 2.0 | API AI/ML + GGUF en AtomicChat |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | API AI/ML y repo oficial |
| Otros modelos uncensored comparables | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es frente al Qwen4-35B-A3B base: misma arquitectura y licencia, pero con muchos menos rechazos. La información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está etiquetado exclusivamente en inglés; el soporte multilenguaje no está confirmado.
- Sigue rechazando algunas peticiones (1 de 20 en prompts dañinos), pese a la edición de abliteration.
- La evaluación de rechazos se basa en 20 prompts por conjunto y un clasificador automático: muestra pequeña y métricas no exhaustivas.
- Riesgo de alucinación no evaluado en la información disponible, como en cualquier LLM de este tipo.
- Riesgo de uso indebido: al reducir los rechazos, debe aplicarse moderación y control de uso en producción.
- El modelo razona antes de responder; si se limita `max_tokens`, la respuesta puede volver vacía, lo que exige configurar correctamente el límite de salida.
- Licencia Apache 2.0; no constan restricciones específicas adicionales más allá de las del modelo base.
- El repositorio no contiene pesos: el uso local requiere descargar el GGUF desde AtomicChat.

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored
- Base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- API sin censura: https://aimlapi.com/uncensored-ai
- Página del modelo y precios: https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
- Blog sobre el modelo: https://aimlapi.com/blog/qwen4-35b-a3b-uncensored
- Documentación: https://docs.aimlapi.com
- Qwen4-35B-A3B estándar en AI/ML: https://aimlapi.com/models/alibaba-qwen4-35b-a3b
- Discord: https://discord.gg/pnv9K7D3Dg
- X: https://x.com/aimlapi
