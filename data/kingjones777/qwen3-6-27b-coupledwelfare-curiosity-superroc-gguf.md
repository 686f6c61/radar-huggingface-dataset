# kingjones777/Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF

## Resumen

Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF es una cuantización en formato GGUF del modelo base Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity, publicada por el usuario kingjones777. Se trata de una build específica en formato ROCm-FP4 (denominada Q4_0-ROCmFP4-FAST-imatrix) diseñada para ejecutarse en el motor de inferencia local Super Roc sobre hardware Strix Halo (Ryzen AI Max+ 395, gfx1151), con el objetivo de acelerar la inferencia en GPUs integradas AMD con memoria unificada.

El modelo base pertenece a la familia Qwen3.6 con 27.000 millones de parámetros (26.895.998.464 parámetros según los metadatos del Hub), lo que lo sitúa en la categoría de modelos de razonamiento y generación de texto de tamaño medio-grande. La cuantización reduce el peso del repositorio a 15,1 GB, lo que permite cargarlo en configuraciones de memoria unificada de 128 GB y ventanas de contexto de hasta 131.072 tokens según la configuración de ejemplo proporcionada.

Su relevancia radica en que demuestra un flujo de trabajo reproducible para desplegar modelos de 27B en hardware AMD de consumo profesional (Strix Halo) mediante cuantización FP4 específica para ROCm, con métricas de rendimiento publicadas y soporte de tool calling y modo thinking. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.6; no se detalla en la información proporcionada) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo con `--context 131072`) |
| Tipos de cuantizacion | GGUF Q4_0-ROCmFP4-FAST-imatrix (formato ROCm-FP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity en la documentación proporcionada. Los metadatos indican que pertenece a la familia Qwen3.6, con 26.895.998.464 parámetros totales, y que el pipeline es text-generation. No se especifica si emplea atención completa, atención lineal, mezcla de expertos u otra variante, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta ficha concreta es la cuantización ROCm-FP4 desarrollada por el equipo ROCmFPX, que adapta formatos de punto flotante de 4 bits al ecosistema ROCm de AMD. La build emplea una calibración imatrix (importance matrix) para preservar la calidad durante la cuantización. Según la model card, la perplejidad medida sobre un documento técnico en inglés de 11.000 tokens con contexto de 4096 es de 6,47, frente a 6,40 de una cuantización Q4_K_M estándar del mismo modelo, lo que indica una degradación mínima respecto a la referencia. El motor Super Roc, construido sobre llama.cpp/ggml, añade soporte para prompt lookup y decodificación con drafter opcional (desactivado en las mediciones publicadas).

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no confirmados).
- Modo thinking configurable: desactivado por defecto en el comando de ejemplo y activable por petición mediante `chat_template_kwargs.enable_thinking`; la model card menciona etiquetas think para el razonamiento.
- Tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Generación de código: se midió generación de código a 13,8 tok/s de media en dos prompts.
- Razonamiento multi-paso y uso en agentes: soportado por el modo thinking y el tool calling, aunque no hay evaluación específica publicada.
- Procesamiento de contexto largo: hasta 131.072 tokens cargados en el ejemplo de despliegue.
- Caché de prompt: la model card reporta 6961 de 6985 tokens cacheados en el segundo turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles con OpenAI, aunque no se detalla.

## Casos de uso

- Asistente de programación local en estaciones de trabajo Strix Halo: el modelo puede generar código y mantener conversaciones multi-turno con contexto de hasta 131.072 tokens, aprovechando la caché de prompt para reducir el coste de los turnos sucesivos en sesiones largas de depuración.
- Agentes autónomos con tool calling: la tasa de acierto de 7/8 en llamadas a herramientas permite construir agentes que consulten APIs, ejecuten comandos o recuperen información externa en entornos locales sin depender de la nube.
- Análisis de documentos técnicos extensos: con 131.072 tokens de contexto y una perplejidad de 6,47 en documentos técnicos en inglés, el modelo es adecuado para resumir, extraer y responder preguntas sobre manuales, especificaciones o codebases completos.
- Razonamiento con modo thinking para tareas matemáticas o de planificación: activando el modo thinking por petición, el modelo puede dedicar tokens adicionales a razonamiento antes de responder, útil en problemas de lógica o diseño de arquitecturas.
- Despliegue en servidor local compatible con OpenAI: el motor Super Roc expone un endpoint HTTP (`superroc serve --host 127.0.0.1 --port 8080`) que puede integrarse en aplicaciones existentes que consuman APIs de chat completions.
- Integración con Lemonade para flujos de trabajo de escritorio: la model card documenta el uso mediante `lemonade pull` y `lemonade chat`, lo que facilita probar el modelo en entornos de desarrollo sin configuración manual de llama.cpp.
- Evaluación comparativa de cuantizaciones: al publicar perplejidad y SHA256 del archivo, el repositorio sirve como referencia reproducible para comparar ROCm-FP4 frente a Q4_K_M en el mismo modelo.

## Benchmarks y rendimiento

La model card proporciona métricas de rendimiento medidas en un Ryzen AI Max+ 395 con 128 GB de memoria y Super Roc 0.20.0, con una petición a la vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 5 |
| Prompt tok/s (p1k) | 534,5 |
| Prompt tok/s (p8k) | 516,5 |
| Generación tok/s (p1k) | 16,11 |
| Generación tok/s (p8k) | 49,06 |
| Generación de código tok/s | 13,8 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheados / tokens de prompt) | 6961 / 6985 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Perplejidad (documento técnico 11K tokens, contexto 4096) | 6,47 (Q4_K_M de referencia: 6,40) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 15.056.229.888 bytes (aproximadamente 14,0 GiB); con overhead de contexto de 131.072 tokens y buffers de KV, se recomienda al menos 20-24 GB de memoria unificada o VRAM.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada es el objetivo principal y el hardware donde se midieron las cifras. No se documentan pruebas en GPUs discretas NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en configuraciones con memoria unificada o VRAM suficiente (por ejemplo, GPUs con 24 GB o más); no se especifican modelos concretos de consumo probados.
- Opciones de despliegue: Super Roc 0.20.0 (motor principal, con soporte de prompt lookup y thinking mode), Lemonade (con `llamacpp.rocm_bin=/opt/superroc/lemonade`), y presumiblemente llama.cpp/ggml por herencia del formato GGUF, aunque no se documenta explícitamente.
- Latencia y throughput estimados: prompt processing de 534,5 tok/s a 1K y 516,5 tok/s a 8K; generación de 16,11 tok/s a 1K y 49,06 tok/s a 8K; generación de código de 13,8 tok/s; tiempo de carga de 5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF | 26,9B | 131.072 tokens | Perplejidad 6,47; 16-49 tok/s en Strix Halo | Apache 2.0 | Hugging Face (522 descargas) |
| Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity (modelo base) | 26,9B | no disponible | no disponible | no disponible | Hugging Face |
| Cuantización Q4_K_M del mismo modelo | 26,9B | no disponible | Perplejidad 6,40 | Apache 2.0 (presumible) | no disponible |

No se dispone de datos suficientes para comparar con modelos de otras familias de tamaño similar (por ejemplo, Llama, Mistral o Gemma de 27B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una cuantización del modelo base, heredará los sesgos de este, que no se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Limitaciones de contexto o idioma: los idiomas soportados no están especificados; las mediciones de perplejidad se realizaron sobre un documento en inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base podría tener condiciones adicionales no reflejadas en esta ficha.
- Caveats para producción: las métricas se midieron con una sola petición concurrente y un drafter desactivado; el throughput en carga concurrente o con decodificación especulativa no está documentado. El hardware objetivo es específico (Strix Halo/gfx1151) y el formato ROCm-FP4 puede no ser portable a otras plataformas sin reconversión. La cuantización Q4_0-ROCmFP4-FAST-imatrix presenta una perplejidad ligeramente superior (6,47 frente a 6,40) a la Q4_K_M de referencia, lo que implica una pequeña pérdida de calidad.
- El repositorio tiene 0 likes y 522 descargas, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
