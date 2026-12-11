# ConjunctionCreature/pplx-decider-v1.3-GGUF

## Resumen

pplx-decider-v1.3-GGUF es la conversión no oficial al formato GGUF del modelo `perplexity-ai/pplx-decider-v1.3`, publicada por el usuario ConjunctionCreature. No se trata de un modelo generativo al uso: es un modelo de decisión que responde a preguntas estructuradas sobre un texto (y opcionalmente sobre imágenes) emitiendo respuestas de tipo `noul`, `choice`, `score` y `locate`, a través de una cabeza de decisión en lugar de generar texto libre. El modelo base lo desarrolla Perplexity AI y esta conversión se distribuye con licencia Apache 2.0.

El modelo cuenta con aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors del modelo base) y el repositorio GGUF ocupa 30,7 GB. La conversión cuantiza las capas del transformer a 8 bits (Q8_0) y mantiene la capa de salida en 16 bits (BF16). Incluye además un fichero de proyección multimodal (`mmproj`, 0,93 GB) para el procesamiento de imágenes.

La relevancia de esta ficha radica en su naturaleza atípica: no funciona con llama.cpp estándar, sino que requiere el runtime `gufo` y una extensión específica (`pplx-decider-gufo-extension`). El modelo lee el texto en ambas direcciones y emite decisiones, lo que lo aleja del paradigma de los LLM conversacionales convencionales y lo orienta a tareas de clasificación y verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de decisión (modelo de clasificación/decisiones, lectura bidireccional); detalles internos no disponibles |
| Parámetros totales | 26.895.998.464 (modelo base, safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (capas) + BF16 (capa de salida); fichero multimodal mmproj en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (29,8 GB el modelo + 0,93 GB el mmproj) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un transformer con una cabeza de decisión que responde a cuatro tipos de consulta: `noul` (sí/no), `choice` (elección entre opciones), `score` (puntuación) y `locate` (localización de fragmentos). El modelo lee el texto en ambas direcciones (bidireccional), lo que lo diferencia de los transformers causales de generación de texto. Incluye capacidad multimodal mediante un proyector de visión (`mmproj`).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó desde la revisión `1e8da83870a39a7213293b152d895c69ca8182e1` del repositorio de Perplexity, con las capas en 8 bits y la salida en 16 bits. El autor indica que la conversión se hizo con ayuda de agentes de IA. Las preguntas de tipo `locate` requieren además la carpeta `locate-span` del repositorio original de Perplexity, que no se copia en este repo y se descarga mediante `gufo model install`.

## Capacidades

- Respuesta a preguntas de decisión sobre un texto: `noul` (sí/no), `choice` (selección entre alternativas), `score` (puntuación numérica) y `locate` (localización de fragmentos).
- Procesamiento multimodal: puede responder preguntas sobre imágenes mediante el fichero `mmproj` (flag `--mmproj`).
- Lectura bidireccional del texto de entrada.
- Emisión de decisiones y rechazos (refusals) a través de una cabeza de decisión, sin generación de texto libre.
- Modo de operación aislado (`--decider-mode isolated`) en el servidor `gufo`.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags).
- No soporta tool calling ni razonamiento multi-paso en el sentido de los LLM generativos; su función es la clasificación y decisión.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Moderación y verificación de contenido: usar las preguntas `noul` para determinar si un texto cumple una política concreta, aprovechando la cabeza de decisión para obtener respuestas binarias consistentes.
- Enrutamiento de consultas: emplear `choice` para clasificar una consulta entrante en una de varias categorías predefinidas dentro de un pipeline de atención al cliente.
- Puntuación de relevancia: usar `score` para asignar una puntuación numérica a documentos respecto a una consulta, útil en sistemas de recuperación (RAG) para reordenar resultados.
- Extracción de fragmentos: emplear `locate` para localizar el span exacto de un texto que responde a una pregunta, útil en tareas de extracción de información estructurada.
- Verificación multimodal: con el fichero `mmproj`, comprobar si una imagen cumple una condición descrita en texto (por ejemplo, validación de contenido visual en flujos de revisión).
- Control de calidad en pipelines de datos: aplicar decisiones automáticas sobre lotes de textos para filtrar, etiquetar o clasificar muestras antes de entrenar otros modelos.
- Asistentes conversacionales con lógica de decisión: integrar el modelo en un backend que necesite decisiones deterministas sobre el estado de una conversación, dado su tag `conversational`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que las respuestas se comprobaron contra el código propio de Perplexity en las peticiones de prueba de la extensión: las respuestas y los rechazos coinciden, y algunos números difieren en centésimas. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF del modelo pesa 29,8 GB (Q8_0), por lo que se necesita al menos esa cantidad de memoria, más el mmproj de 0,93 GB si se usa visión. En total, del orden de 31 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs de 48 GB en adelante. Una RTX 4090 de 24 GB no es suficiente para cargar el modelo completo en Q8_0.
- No cabe en GPUs de consumo convencionales (24 GB o menos) con esta cuantización; no se ofrecen cuantizaciones menores en este repositorio.
- Opciones de despliegue: exclusivamente el runtime `gufo` con la extensión `pplx-decider-gufo-extension`. llama.cpp estándar no puede ejecutar estos ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con cabeza de clasificación y lectura bidireccional). El propio autor menciona un modelo hermano de menor tamaño, `ConjunctionCreature/pplx-decider-flash-v1.3-GGUF`, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Perplexity AI.
- No funciona con llama.cpp estándar; requiere `gufo` y una extensión específica, lo que limita la portabilidad y el ecosistema de herramientas disponibles.
- Solo soporta inglés.
- El modelo no genera texto libre; no es adecuado para tareas de generación, resumen o conversación abierta.
- Las preguntas de tipo `locate` dependen de la carpeta `locate-span` del repositorio original, descargada en una revisión fija; un cambio en esa revisión podría romper la compatibilidad.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero la model card de Perplexity (que sigue aplicando) incluye sus propios límites, no reproducidos aquí.
- Licencia Apache 2.0 permite uso comercial, pero el fichero `NOTICE` recoge el aviso de Perplexity y las modificaciones realizadas; conviene revisarlo antes de redistribuir.
- Las diferencias numéricas de centésimas respecto al modelo original pueden ser relevantes en aplicaciones que dependan de umbrales de puntuación precisos.
- Sin datos publicados de benchmarks, no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ConjunctionCreature/pplx-decider-v1.3-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Runtime gufo: https://github.com/gufo-org/gufo
- Extensión pplx-decider para gufo: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension
- Notas de fidelidad de la extensión: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/docs/fidelity.md
- Modelo hermano (flash): https://huggingface.co/ConjunctionCreature/pplx-decider-flash-v1.3-GGUF
- Carpeta locate-span del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3/tree/1e8da83870a39a7213293b152d895c69ca8182e1/locate-span
- Licencia del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3/blob/1e8da83870a39a7213293b152d895c69ca8182e1/LICENSE
