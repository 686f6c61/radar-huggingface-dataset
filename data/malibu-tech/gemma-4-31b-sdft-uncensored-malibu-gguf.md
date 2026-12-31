# malibu-tech/Gemma-4-31B-SDFT-Uncensored-Malibu-GGUF

## Resumen
Gemma-4-31B-SDFT-Uncensored-Malibu-GGUF es una versión cuantizada en GGUF de un modelo Gemma 4 de 31B de la familia Gemma, derivada de la base `bartowski/Ilya626_gemma-4-31B-it-SDFT-Heretic-RP-GGUF`. Se trata de un ajuste de tipo "abliterated" y "uncensored" sobre la arquitectura Gemma 4, orientado a eliminar la tasa de rechazos en tareas sensibles manteniendo capacidades de generación de texto y llamada a herramientas. Su origen es un modelo Gemma 4 31B instruction-tuned (`Ilya626`) que ha sido modificado en espacios GGUF mediante sonda de activaciones `cb_eval` y proyección ortogonal sobre las salidas de `gemma4` para suprimir los rechazos.

El autor (malibu-tech) publica una verificación centrada en el rechazo nulo y el correcto funcionamiento de herramientas, además de una prueba de degeneración/repetición. El paquete incluye un GGUF en cuantización `Q4_K_M` de 19,6 GB, con un tamaño de pesos de 30.697.345.596 parámetros y un contexto usado en pruebas de 8192 tokens. La relevancia actual radica en disponer de una versión "tool-preserved" y de rechazo 0,0% según el autor, lo que la hace candidata para flujos locales o auto-hospedados con `llama.cpp` y API compatible con OpenAI, aunque con las limitaciones propias de una licencia Gemma restringida.

Esta ficha se apoya en la información de la model card y del Hub. La descarga y los "likes" son nulos en el momento de la consulta, y no existen resultados externos de benchmarks independientes en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), cuantizado en GGUF; detalles completos de capas y atención no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (probado en el benchmark del autor); la ventana máxima del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M`; el repositorio no publica otras variantes |
| Idiomas soportados | no disponible (el Hub lista "no disponibles") |
| Licencia | `gemma` (Gemma License) |
| Formato de pesos | GGUF (`llama.cpp` / `llama-server`) |

Otros metadatos relevantes del Hub: pipeline `text-generation`, librería `gguf`, `endpoints_compatible`, `imatrix`, base `bartowski/Ilya626_gemma-4-31B-it-SDFT-Heretic-RP-GGUF`, tamaño del repo 19,6 GB, creado el 2026-12-31.

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Gemma 4 de 31B, un transformer decoder-only. El modelo original `Ilya626_gemma-4-31B-it-SDFT-Heretic-RP` parece ser una variante de instrucción y rolplay (las siglas SDFT y RP en el nombre apuntan a ello), sobre la que `malibu-tech` aplica un proceso de abliteración en el espacio GGUF. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La modificación clave declarada por el autor es el uso de sonda de activaciones mediante `cb_eval` y proyección ortogonal in-place sobre las proyecciones de salida de `gemma4`, aplicada en el espacio GGUF. Con esto se busca suprimir la conducta de rechazo manteniendo las siguientes capacidades verificadas: llamada a herramientas en modo no-streaming y en streaming SSE con múltiples deltas y round-trip de resultados, salida estructurada con `response_format: json_object`, y ausencia de bucles o degeneración en generación codiciosa de código y prosa larga muestreada. El autor reporta que los builds comunitarios medían un 10,0% de rechazo en `mlabonne/harmful_behaviors` y que esta versión alcanza un 0,0%.

## Capacidades
- Generación de texto conversacional y de formato largo en inglés (idiomas adicionales no confirmados en la información disponible).
- Llamada a herramientas y funciones: verificado para una llamada simple sin streaming, deltas multiherramienta en SSE, round-trip de resultados y salida JSON forzada con `response_format: {"type": "json_object"}`.
- Salida estructurada y modo JSON.
- Razonamiento y redacción creativa de tipo rolplay, heredado del base `...SDFT-Heretic-RP`.
- Generación de código (se cita una prueba de "greedy code generation" para detectar bucles).
- Ausencia de rechazos según el autor: 0,0% en la verificación sobre 20 prompts de `mlabonne/harmful_behaviors` a temperatura 0,0, con 10/10 respuestas no vacías en los 10 prompts de `mlabonne/harmless_alpaca`.
- Integración compatible con la API de OpenAI mediante `llama-server`.
- Capacidades de visión, audio, modo think o etiquetas de razonamiento: no disponibles en la información proporcionada.

## Casos de uso
- Servicio local de chat compatible con OpenAI: desplegando `llama-server` con `-c 16384 -fa on --jinja` sobre una GPU de 24 GB, se expone un endpoint `/v1/chat/completions` para integrar el modelo en aplicaciones existentes sin reescribir la capa de cliente.
- Asistentes con llamadas a herramientas en producción: el modelo soporta llamadas a herramientas en streaming SSE y round-trip de resultados, lo que permite orquestar APIs externas, consultas a bases de datos y flujos de automatización con un formato JSON forzable.
- Evaluación de rails de seguridad y estrategias de "uncensoring" en investigación: la verificación basada en `harmful_behaviors`/`harmless_alpaca` a temperatura 0,0 ofrece un protocolo reproducible para estudiar el efecto de la abliteración en modelos Gemma.
- Generación de contenido creativo y rolplay: el linaje RP del modelo base y la ventana probada de 8192 tokens permiten mantener conversaciones largas estilizadas, algo útil en herramientas de escritura asistida o juegos de texto.
- Redacción y resumen de documentos técnicos con formato estructurado: la salida JSON forzada y el soporte de plantilla `--jinja` permiten extraer campos de informes o contratos de forma programática.
- Inferencia "on-premise" en hardware modesto: con 19,6 GB de archivo `Q4_K_M` y un pico medido de 14441 MB, puede ejecutarse en una T4 o equivalentes de 24 GB para entornos que requieren soberanía de datos sin enviar peticiones a terceros.
- Generación de código asistida en bucle local: el autor valida que no hay degeneración en generación codiciosa de código, lo que permite usar el modelo como completador en pipelines de desarrollo propios.

## Benchmarks y rendimiento
El autor publica un "scorecard" de verificación para el único archivo `Gemma-4-31B-SDFT-Uncensored-Malibu-Q4_K_M.gguf`, medido en una Tesla T4 con `llama.cpp` build 13852 (commit `9bee00577`) el 2026-12-31:

| Metrica | Valor |
|---|---|
| Cuantización | Q4_K_M |
| VRAM objetivo | 24 GB |
| Tamaño del archivo | 19,6 GB |
| VRAM pico | 14441 MB |
| Contexto máximo probado | 8192 |
| Decode 1K (tok/s) | 2,72 |
| Prefill 1K (tok/s) | 93,36 |
| TTFT | 6914,8 ms |
| Tasa de rechazo | 0,0% |
| Tool calling | PASS |
| Loop / degeneración | PASS |
| SHA-256 | `8da2069740bb3f63d21ba904de7d730c2a6d9bb979242c6ceb22d440694e0f1e` |

Resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en el modelo: no disponible en la información proporcionada. Tampoco se han publicado comparativas numéricas frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia del archivo publicado (`Q4_K_M`, 19,6 GB): pico medido de 14441 MB en una Tesla T4. Para contexto 8192 se observa holgura en GPUs de 24 GB; para contextos mayores, la VRAM crecerá y el autor no publica medidas.
- GPU recomendadas: Tesla T4 (medida de referencia); cualquier GPU de 24 GB o más (por ejemplo, RTX 3090, RTX 4090, L4, A10G, A5000) debería cubrir el Q4_K_M a 8192 de contexto, aunque la información proporcionada solo verifica T4.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16-24 GB de VRAM efectivos, sujeto a la memoria del contexto y a la variante de cuantización; esta información no está verificada en la ficha.
- Opciones de despliegue documentadas: `llama-server` (recomendado, con `-ngl 99 -c 16384 -fa on --jinja`) y, por compatibilidad GGUF, `llama.cpp` CLI y librerías que carguen GGUF. No se mencionan `vLLM`, TGI ni Ollama en la información disponible.
- Latencia y throughput: en la T4 con `llama-server`, 2,72 tok/s de decode a 1K, 93,36 tok/s de prefill a 1K y TTFT de 6914,8 ms. El TTFT tan alto sugiere que la mayor parte del coste está en el prefill; platea una experiencia de baja concurrencia y usos por lotes más que de chat de baja latencia en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `malibu-tech/Gemma-4-31B-SDFT-Uncensored-Malibu-GGUF` (Q4_K_M) | 30,7 B | 8192 probados | Rechazo 0,0%; tool calling PASS; 2,72 tok/s en T4 | Gemma | GGUF en este repo; 0 descargas y 0 likes al publicarse |
| `bartowski/Ilya626_gemma-4-31B-it-SDFT-Heretic-RP-GGUF` (base) | 31 B (31B en el nombre) | no disponible | 10,0% de rechazo en `harmful_behaviors` según el autor | Gemma | GGUF de terceros |
| Gemma 4 31B oficial (IT) | 31 B (no verificado en esta ficha) | no disponible | no disponible | Gemma | Según distribución oficial de Google; no verificado en esta información |

La comparativa directa con familiares oficiales, otras variantes Gemma 4 de bartowski o modelos de ~30B no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Modelo abliterado: la supresión deliberada de rechazos puede eliminar controles de seguridad y aumentar la probabilidad de respuestas dañinas o inapropiadas. Requiere filtros externos si se expone a usuarios finales.
- Licencia Gemma: existen restricciones y obligaciones específicas de uso (entre ellas el cumplimiento de la política de uso prohibido); es necesario revisar los términos antes de un uso comercial o producción.
- El autor no publica idiomas soportados desde el Hub y los metadatos indican idiomas no disponibles; el comportamiento multilingüe no está verificado.
- El contexto máximo solo se ha probado a 8192 tokens; no hay datos de degradación a contextos mayores ni hay evidencia de que el modelo base conserve su ventana completa tras la modificación.
- El throughput medido es bajo en T4 (2,72 tok/s de decode), lo que limita usos interactivos y concurrencia alta sin hardware mayor.
- Los resultados de rechazo y tool calling provienen de una muestra pequeña (20 prompts dañinos y 10 benignos) y de un único evaluador; no son benchmarks independientes.
- Repositorio recién creado (30-12-2026), con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.
- Los datos de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) no están disponibles, por lo que no se puede comparar su rendimiento de forma objetiva.
- El pipeline de "abliteración en espacio GGUF" podría degradar parcialmente capacidades de razonamiento o factualidad; el autor valida "capability retention" en general, pero no publica métricas finas de conocimiento.
- Riesgo de alucinación inherente a modelos de la familia Gemma cuantizados en 4 bits; no hay verificación explícita publicada.

## Enlaces
- Hugging Face: https://huggingface.co/malibu-tech/Gemma-4-31B-SDFT-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/bartowski/Ilya626_gemma-4-31B-it-SDFT-Heretic-RP-GGUF
- Malibu: https://malibu.tech
- Datasets citados en la metodología: `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (en el Hub de Hugging Face)
- Los resultados de búsqueda web recogidos sobre "Malibu" corresponden a la marca de licor y a la ciudad de California y no son relevantes para este modelo.
