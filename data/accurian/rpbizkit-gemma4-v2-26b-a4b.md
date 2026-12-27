# Accurian/RPBizkit-Gemma4-v2-26B-A4B

## Resumen
RPBizkit-Gemma4-v2-26B-A4B es un reempaquetado del modelo RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B en formato `.basalt`, preparado por Accurian para su uso con el motor de inferencia Basalt. Se trata de un fine-tuning orientado a roleplay basado en la familia Gemma 4 de Google, con un tamaño que el nombre identifica como 26B de parámetros totales y A4B como 4B de parámetros activos, lo que sugiere una arquitectura Mixture of Experts (MoE). El autor original del merge y del fine-tuning es RicardoEstep; Accurian solo ha convertido los pesos y ha integrado el drafter de decodificación especulativa.

La relevancia de esta versión radica en esa integración del drafter (`google/gemma-4-26B-A4B-it-assistant`), que permite decodificación especulativa nativa dentro de Basalt y acelera la generación. El repo ocupa 18,4 GB y está etiquetado como `not-for-all-audiences` por su enfoque en roleplay sin filtros. No obstante, la información pública disponible es muy limitada: no hay model card detallada, no se publican benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del sufijo A4B; no confirmada en la model card) |
| Parametros totales | 26B (segun el nombre del modelo; no confirmado) |
| Parametros activos | 4B (segun el sufijo A4B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato .basalt; el repositorio pesa 18,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (convertido desde safetensors) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por el nombre del modelo (`26B-A4B`) y la referencia a "Google's Gemma4 drafter", cabe inferir que deriva de un modelo Gemma 4 con arquitectura MoE de aproximadamente 26B de parámetros totales y 4B activos, pero no hay documentación pública que lo confirme. El drafter integrado (`google/gemma-4-26B-A4B-it-assistant`) sugiere que el modelo original es de tipo instruct/chat y que admite decodificación especulativa.

Tampoco se detallan datos de entrenamiento: número de tokens, composición del dataset, si hubo RLHF/DPO o técnicas de alineamiento. Lo único documentado es que RicardoEstep realizó un merge/fine-tuning orientado a roleplay y que Accurian convirtió los pesos de safetensors a .basalt con el drafter embebido. No se indica si el proceso de merge involucró técnicas concretas (SLERP, TIES, DARE, etc.).

## Capacidades
- Generación de texto en modo chat/roleplay, presumiblemente con estilos conversacionales sin censura (etiqueta `not-for-all-audiences`).
- Decodificación especulativa habilitada mediante el drafter de Gemma 4 embebido en el formato `.basalt`.
- Compatibilidad con el motor de inferencia Basalt (librería `basalt` declarada en el repositorio).
- Soporte de tool calling: no disponible / no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking): no documentadas para este reempaquetado; el modelo base Gemma 4 podría tenerlas, pero no se especifica.

## Casos de uso
- Personajes conversacionales y roleplay interactivo: el modelo está específicamente ajustado para este escenario (etiqueta `roleplay`), y su formato `.basalt` con drafter integrado reduce latencia en sesiones largas de chat.
- Prototipado de chatbots con personajes: útil para desarrolladores que quieran montar demos de chat con personalidades sin sesgos de seguridad, siempre que asuman las advertencias de contenido (`not-for-all-audiences`).
- Evaluación de decodificación especulativa: el drafter de Gemma 4 embebido convierte este modelo en un banco de pruebas práctico para medir aceleración de inferencia en Basalt frente a decodificación estándar.
- Investigación en fine-tuning de modelos MoE: al estar publicada la relación con RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B, sirve de comparativa entre formato safetensors original y formato `.basalt` optimizado.
- Integración en motores de inferencia locales en formato Basalt: útil si el equipo ya está usando ese runtime y necesita un modelo de chat/roleplay de ~26B con 4B activos, que por tamaño encaja en GPUs de 24-48 GB según cuantización.
- Generación de narrativa creativa asistida: el ajuste de roleplay suele transferir a escritura de ficción y diálogo, aunque no hay benchmarks que lo respalden.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 18,4 GB en el formato `.basalt` publicado (probablemente FP8 o BF16 parcial). Para inferencia FP16 se estimaría ~52 GB para 26B totales; en cuantizaciones de 8 bits ~26 GB y en 4 bits ~13-14 GB. No hay ficha oficial que confirme cuantizaciones soportadas.
- GPU recomendadas: en BF16, GPU de 80 GB (A100/H100) o combinaciones multi-GPU; en 8 bits, GPU de 40-48 GB (A6000, L40S); en 4 bits, RTX 4090/5090 de 24 GB o incluso GPUs de 16 GB con cuantización agresiva.
- Cabe en GPU consumer si se cuantiza a 4 bits (RTX 4090, 5090). En el formato `.basalt` de 18,4 GB encajaría en GPUs de 24 GB con overhead de contexto moderado.
- Opciones de despliegue: Basalt (motor nativo del formato); dado que solo se publica en `.basalt`, otras herramientas (vLLM, llama.cpp, Ollama, TGI) requerirían reconversión y no tienen soporte documentado.
- Latencia y throughput: no disponibles. El drafter integrado está pensado para mejorar throughput mediante decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Accurian/RPBizkit-Gemma4-v2-26B-A4B | 26B (inferido) | 4B (inferido) | no disponible | Apache 2.0 | .basalt | Repack con drafter Gemma 4 |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | 26B (inferido) | 4B (inferido) | no disponible | no disponible | safetensors | Origen del repack |
| google/gemma-4-26B-A4B-it-assistant | 26B (inferido) | 4B (inferido) | no disponible | ver licencia Gemma | safetensors | Drafter oficial de Google |
| Otros Gemma 4 26B-A4B finetunes de roleplay | no disponible | no disponible | no disponible | variable | variable | No se ha identificado ninguno adicional en la información disponible |

## Limitaciones y advertencias
- Modelo etiquetado `not-for-all-audiences`: puede generar contenido sexual, violento o sensible; no es adecuado para despliegues dirigidos al público general sin moderación adicional.
- No hay model card detallada ni benchmarks: no se puede evaluar objetivamente su calidad frente a otros modelos de la misma categoría.
- Riesgo de alucinación no caracterizado (no hay evals publicadas).
- Tamaño real y arquitectura inferidos del nombre: no hay confirmación explícita de parámetros totales, activos ni de contexto.
- Idiomas no especificados; probablemente herede los de Gemma 4, pero no hay confirmación.
- Formato propietario `.basalt`: fuera de Basalt, el modelo no se puede cargar directamente en herramientas estándar. La portabilidad a GGUF/vLLM quedará limitada hasta que exista conversión.
- Atribución de licencia: el repo declara Apache 2.0, pero al derivar de Gemma 4 (licencia Gemma) conviene revisar la compatibilidad real de términos antes de uso comercial.
- El autor del repack (Accurian) se desvincula del uso: "I am not responsible for the use of this model".
- Sin descargas ni likes: el modelo es nuevo (creado el 2026-12-20) y no ha sido validado por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Accurian/RPBizkit-Gemma4-v2-26B-A4B
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Drafter de Google Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Motor Basalt: no disponible (no se aporta enlace en la información)
