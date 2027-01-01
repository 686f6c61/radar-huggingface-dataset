# EthicalSecurity-Agency-ceo/Qwen3-4B-2507-Instruct-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3-4B-2507-Instruct-Uncensored-HauhauCS-Aggressive es una versión sin censura ("uncensored") del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por la cuenta EthicalSecurity-Agency-ceo con el ajuste denominado HauhauCS. Se distribuye únicamente en formato GGUF y conserva la arquitectura y los datos del modelo original, con la eliminación de los rechazos (refusals) como único cambio declarado. Siguiendo la nomenclatura del autor, es la variante "Aggressive", que aplica un desactivado de rechazos más intenso que la variante "Balanced" del mismo autor.

El modelo base es un transformer denso de aproximadamente 4.022 millones de parámetros con una ventana de contexto de 262K tokens. Es relevante porque el Qwen3-4B-Instruct-2507 original es un modelo pequeño de la familia Qwen3 diseñado para ejecución local, y esta variante permite desplegarlo en equipos de consumo mediante llama.cpp, Ollama, LM Studio o koboldcpp sin las restricciones de contenido que impone el modelo original.

Dado que es una modificación comunitaria de un modelo pequeño (4B) con licencia Apache 2.0, la ficha se centra en sus especificaciones reales, sus capacidades heredadas del modelo base y las advertencias de producción derivadas de su condición de modelo sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens (según model card) |
| Tipos de cuantizacion | FP16, Q8_0, Q6_K, Q4_K_M (todos en GGUF) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamaños de archivo publicados en la model card: FP16 7,5 GB; Q8_0 4,0 GB; Q6_K 3,1 GB; Q4_K_M 2,4 GB. El tamaño total del repositorio en el Hub es de 18,1 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de tipo transformer denso del modelo base Qwen/Qwen3-4B-Instruct-2507. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; en la model card, el autor declara explícitamente que no ha modificado los datos ni las capacidades del original ("No changes to datasets or capabilities"). Tampoco se detalla la técnica de *fine-tuning* o ablación empleada para aplicar el desalineado ("uncensoring").

Como innovaciones técnicas, el modelo conserva los modos de inferencia del Qwen3 original, incluido el modo *thinking* (razonamiento) que genera contenido entre etiquetas think antes de la respuesta, y la opción de desactivarlo añadiendo `/no_think` al final del prompt. La inferencia requiere el flag `--jinja` en llama.cpp para aplicar correctamente la plantilla de chat.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento en modo *thinking* (etiquetas think) y modo directo (`/no_think`).
- Generación de código y resolución de problemas matemáticos heredada del modelo base.
- Conversación multi-turno con ventana de contexto muy amplia (262K tokens).
- Capacidad de mantener el modo conversacional sin rechazos (uncensored), según el autor.
- Compatible con endpoints de texto y ejecución local en múltiples runtimes GGUF.
- No se dispone de información sobre *tool calling*, capacidades de agente, visión o audio en la documentación publicada (no disponible).

## Casos de uso

- Ejecución local en portátiles y equipos de consumo: con la cuantización Q4_K_M (2,4 GB) el modelo cabe en laptops con 4–8 GB de RAM o VRAM, permitiendo generación conversacional sin conexión a internet y con contexto amplio.
- Investigación sobre alineación y sesgo: útil para estudiar diferencias de comportamiento entre un modelo alineado y su versión sin filtros, analizando casos de rechazo que desaparecen en la variante Aggressive.
- Análisis de contenido sensible en entornos controlados: redacción y revisión de guiones, textos o documentos que implican temas que el modelo base rechaza, siempre en un contexto auditado.
- Generación de código en desarrollo local: el modelo hereda las capacidades de codificación del Qwen3-4B-Instruct-2507 y puede integrarse en editores mediante llama.cpp o Ollama para autocompletado y refactorización sin dependencia de API externa.
- Aplicaciones multilingües inglés-chino: transcripción, traducción y resúmenes de conversaciones bilingües gracias a su soporte de ambos idiomas y su contexto de 262K tokens.
- Prototipado rápido de chatbots de propósito vertical: con las recomendaciones de temperatura del autor (venue:**t** `0.6–0.7`, top_p `0.95` u `0.8`), se puede desplegar en Ollama o LM Studio en minutos para pruebas de UX antes de migrar a un modelo mayor.
- Evaluación de seguridad de código y prompts: la ausencia de rechazos la convierte en candidata para pruebas de "red teaming" local sobre prompts maliciosos, aunque se recomienda en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~4–5 GB para Q8_0, ~3,5 GB para Q6_K y ~2,8–3,5 GB para Q4_K_M en FP16-like overhead. El FP16 completo (7,5 GB) necesita ~8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 8GB, RTX 4060 Ti, RTX 4090) ejecuta Q4_K_M o Q8_0 sin problemas; en datacenter, A100/H100 son sobredimensionadas para un 4B.
- Compatible con GPU de consumo: sí, cualquier tarjeta de 8 GB o superior, y en CPU con 8–16 GB de RAM. También en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (flag `--jinja`), Ollama, LM Studio, Jan, koboldcpp y cualquier runtime que soporte GGUF. Para servidores con paralelización, vLLM o TGI solo si se dispone de la versión Safetensors de la familia Qwen3 (este repo no incluye Safetensors).
- Latencia y throughput estimados: no disponibles en la información publicada. En GPUs de consumo la inferencia en Q4_K_M suele ser viable en tiempo real, pero no se han proporcionado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Instruct-Uncensored-HauhauCS-Aggressive | 4B denso | 262K | Igual al base según autor, sin datos publicados | Apache 2.0 | GGUF (Hub) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B denso | 262K | No disponible en esta ficha | Apache 2.0 | Safetensors/GGUF (Hub) |
| Versión "Balanced" del mismo autor | 4B denso | 262K | No disponible | Apache 2.0 | GGUF mencionado en la card |

No se dispone de datos de benchmarks ni de comparativas con otros modelos 4B (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: elimina los rechazos, lo que implica ausencia de filtros en temas sensibles. No debe desplegarse en producción orientada al público general sin una capa de moderación externa.
- Riesgo de alucinación: al ser un 4B, hereda limitaciones de tamaño y precisión del modelo base; la model card no documenta mejoras ni regresiones.
- Idiomas limitados: inglés y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al ser una obra derivada comunitaria, el usuario debe verificar las obligaciones de atribución y el estado del modelo base.
- Los benchmarks del modelo base y de esta variante no se han publicado; la afirmación de "100% de las capacidades originales" es una declaración del autor sin validación independiente en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso o validación por la comunidad.
- Para producción: requiere flag `--jinja` y gestión manual de las etiquetas think; no se recomienda en entornos donde se exija contenido filtrado o cumplimiento regulatorio sin auditoría adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3-4B-2507-Instruct-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Servidor Discord del autor: https://discord.gg/SZ5vacTXYf
