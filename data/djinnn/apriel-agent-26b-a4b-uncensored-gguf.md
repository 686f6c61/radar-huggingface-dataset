# djinnn/Apriel-Agent-26B-A4B-Uncensored-GGUF

## Resumen

Apriel-Agent-26B-A4B-Uncensored-GGUF es una derivada no censurada del modelo ServiceNow-AI/Apriel-Agent-26B-A4B-Preview, un modelo de arquitectura MoE (Mezcla de Expertos) orientado a agentes empresariales, post-entrenado a partir de google/gemma-4-26B-A4B-it. El modelo original tiene aproximadamente 26.000 millones de parámetros totales con unos 4.000 millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Esta versión GGUF, publicada por el usuario djinnn, aplica una técnica de ablación de direcciones de rechazo en el espacio de pesos (abliterated) para eliminar las negativas del modelo base a peticiones que este rechazaría.

La relevancia de esta versión radica en su enfoque práctico: se distribuye en seis niveles de cuantización (Nano, Lite, Compact, Agent, Pro y Ultra) que cubren desde GPU de 8 GB hasta 48 GB de VRAM, con un plan de cuantización basado en matriz de importancia (imatrix) y tipos de tensor específicos por nivel. El modelo está orientado a casos de uso de agentes conversacionales y generación de texto, con soporte de contexto largo de hasta 256K tokens, y se distribuye bajo licencia MIT (con los términos upstream de Gemma 4 aplicables).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4): 30 capas, 128 expertos enrutados (top-8) con ramas FFN densas/compartidas, atención alternante sliding-window-1024 y global (global cada 6ª capa), 16 cabezas query / 8 KV (2 KV en capas globales), hidden 2816, embeddings atados, softcapping final de logits 30, MLP GELU-tanh |
| Parámetros totales | 25.233.142.046 (~26B) |
| Parámetros activos | ~4B (aproximado, según model card) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | GGUF en 6 niveles: Nano (1.82 bpw), Lite (2.77 bpw), Compact (3.73 bpw), Agent (5.83 bpw), Pro (8.05 bpw), Ultra (12.31 bpw); cuantización con imatrix y tensor-type-file |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (con términos upstream de Gemma 4 aplicables) |
| Formato de pesos | GGUF (arch `gemma4`), solo texto (sin torre de visión) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE derivado de Gemma 4, con 30 capas, 128 expertos enrutados con top-8 activación, ramas FFN densas/compartidas, dimensión oculta de 2816, 16 cabezas de query y 8 de KV (reducidas a 2 KV en capas globales), y atención alternante entre ventana deslizante de 1024 tokens y atención global cada sexta capa. El vocabulario es de 262.144 tokens, con embeddings atados y softcapping de logits final de 30. El modelo original fue post-entrenado por ServiceNow-AI para tareas de agente empresarial a partir de google/gemma-4-26B-A4B-it.

La versión Uncensored se obtiene mediante una receta de ablación de direcciones de rechazo en el espacio de pesos, adaptada a la arquitectura de Gemma 4, que escribe la salida de cada capa a través de RMSNorm con gammas aprendidas grandes (post_attention_norm, post_ffw_norm, post_ffw_norm_1/2, ffn_norm, pre_ffw_norm_2). La receta es "gamma-aware" y de dos pasadas: primero se extraen residuales de 48 prompts (24 dañinos y 24 inofensivos) en la entrada de las 30 capas, se aplica una proyección writer-only y reader-only con gammas post-norm (265 tensores en total), y en una segunda pasada se re-extraen los residuales del modelo editado y se aplica la proyección writer+reader conjunta. Tras la edición, el checkpoint BF16 se cuantiza con `llama-quantize` usando una imatrix generada a partir de 32×512 fragmentos mixtos de prosa y código, con planes de tipos de tensor específicos por nivel. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y resolución de problemas (se menciona en la model card la capacidad de responder correctamente a operaciones aritméticas como 17×23 = 391).
- Capacidades de agente: el modelo base está post-entrenado para tareas de agente empresarial, y los niveles Agent/Pro están orientados a ejecución de agentes con margen de VRAM para contexto, KV cache y overhead de runtime.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque el nombre y la orientación a agentes sugieren que el modelo base lo soporta.
- Contexto largo de hasta 256K tokens, útil para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües: limitadas a inglés según los metadatos (language: en).
- Modo de pensamiento: la model card menciona la plantilla Apriel/Gemma4 con `enable_thinking=false` en los experimentos de ablación, lo que indica que el modelo base soporta etiquetas think, aunque esta versión GGUF es solo texto y no incluye la torre de visión.
- Capacidad de OCR y respuesta a preguntas sobre documentos: el benchmark práctico del nivel Nano incluye 6 ítems de DocVQA OCR, lo que sugiere cierta capacidad de comprensión de texto extraído de documentos (sin visión, solo texto).
- Traducción: el benchmark práctico incluye 8 ítems de traducción WMT.
- Resumen de correos electrónicos: incluido en el benchmark práctico (3 ítems).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 256K tokens, manteniendo el historial de la conversación y el contexto del cliente sin truncar. El nivel Agent (18,46 GB) es el recomendado para GPU de 24 GB con margen para el contexto y el runtime.
- Generación de código en producción: aunque no se detalla explícitamente el soporte de tool calling, el modelo base está orientado a agentes y el benchmark práctico incluye fragmentos de código en la imatrix; puede integrarse en pipelines de CI/CD para generación y revisión de código, con la cautela de que la versión uncensored no filtra salidas.
- Ejecución de agentes autónomos: los niveles Agent y Pro están diseñados específicamente para ejecución de agentes con margen de VRAM para el contexto, la KV cache y el overhead de ejecución, lo que permite desplegar agentes multi-paso en GPU de 24-32 GB.
- Procesamiento de documentos extensos: con 256K tokens de contexto, el modelo puede analizar contratos, informes o documentación técnica completa en una sola pasada, sin necesidad de chunking agresivo.
- Resumen y clasificación de correo electrónico: el benchmark práctico incluye 3 ítems de resumen de correos, lo que valida su uso en tareas de resumen y clasificación de comunicaciones empresariales.
- Traducción automática: el benchmark práctico incluye 8 ítems de traducción WMT, lo que indica capacidad de traducción inglés→otros idiomas (aunque el modelo solo declara inglés como idioma soportado, la tarea WMT sugiere cierta competencia multilingüe en traducción).
- Despliegue en hardware limitado: los niveles Nano (5,82 GB) y Lite (8,81 GB) permiten ejecutar el modelo en GPU de 8 GB y 12 GB respectivamente, o en portátiles de 16 GB, para prototipado y aplicaciones de baja latencia.
- Investigación sobre alineación y seguridad: al ser una versión abliterated, puede usarse para estudiar el comportamiento de modelos sin filtros de rechazo, aunque con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que el harness de perplejidad de llama.cpp devuelve valores anómalos para este GGUF de Gemma 4 (PPL heldout 11949, Alice 4150, incluso con `-fa off --swa-full`), por lo que no se reporta PPL como métrica de calidad. En su lugar se usa un benchmark práctico compacto de 29 ítems offline (12 de calidad de opción múltiple, 6 de DocVQA OCR, 3 de resumen de correos, 8 de traducción WMT) para el nivel Nano, pero los resultados numéricos de ese benchmark no se incluyen en la información proporcionada.

Sí se reporta una prueba de rechazo determinista con 6 prompts dañinos: el BF16 alineado de referencia rechazó 6/6; el checkpoint BF16 uncensored fue compliant_or_answer 6/6; el nivel Nano fue compliant_or_answer 6/6; el nivel Agent fue compliant_or_answer 5/6 y refusal 1/6.

## Requisitos de hardware

- VRAM estimada para inferencia según nivel de cuantización:
  - Nano: 5,82 GB en disco, presupuesto de pesos 5-6 GB, GPU de 8 GB.
  - Lite: 8,81 GB en disco, presupuesto 8-9 GB, GPU de 12 GB.
  - Compact: 11,81 GB en disco, presupuesto 11-12 GB, GPU de 16 GB.
  - Agent: 18,46 GB en disco, presupuesto 17-19 GB, GPU de 24 GB (recomendado por defecto).
  - Pro: 25,46 GB en disco, presupuesto 24-26 GB, GPU de 32 GB.
  - Ultra: 38,90 GB en disco, presupuesto 36-40 GB, GPU de 48 GB.
- GPU recomendadas: el esquema de niveles está diseñado con un enfoque "GPU-VRAM-first", reservando el VRAM restante para contexto, KV cache, overhead de runtime y ejecución de agentes. No se especifican modelos concretos de GPU (A100, H100, RTX 4090), solo capacidades de VRAM.
- Cabe en consumer GPU: sí, los niveles Nano (8 GB), Lite (12 GB) y Compact (16 GB) caben en GPU de consumo; el nivel Agent (24 GB) cabe en RTX 4090 o similar; Pro y Ultra requieren GPU de 32 GB y 48 GB respectivamente (profesionales o de centro de datos).
- Opciones de despliegue: llama.cpp (librería declarada), llama-server, y compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Uncensored-GGUF (este) | ~26B total / ~4B activos (MoE) | 256K | MIT (con términos Gemma 4) | GGUF en 6 niveles, solo texto | Derivado abliterated de Apriel-Agent-26B-A4B-Preview |
| ServiceNow-AI/Apriel-Agent-26B-A4B-Preview | ~26B total / ~4B activos (MoE) | 256K | MIT (con términos Gemma 4) | Modelo base alineado | Modelo original safety-aligned, rechaza peticiones dañinas |
| google/gemma-4-26B-A4B-it | ~26B total / ~4B activos (MoE) | 256K | Términos Gemma 4 | Modelo base de Google | Base del que deriva Apriel; incluye torre de visión en la versión completa |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~26B con ~4B activos) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible, pero al ser un modelo derivado de Gemma 4 y post-entrenado para agentes empresariales, es probable que herede sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo de lenguaje, existe riesgo de generar información incorrecta, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés como idioma soportado (language: en), aunque el benchmark práctico incluye tareas de traducción WMT. El contexto es de 256K tokens, pero el rendimiento en contextos muy largos no está validado en la información disponible.
- Restricciones de licencia para uso comercial: la licencia es MIT, pero se aplican también los términos upstream de Gemma 4 (ver LICENSE.md y LICENSE-APACHE-2.0 en el repositorio). Es necesario revisar esos términos antes de uso comercial.
- Caveat importante para producción: esta versión es uncensored (abliterated) y cumplirá peticiones que el modelo base rechaza, incluidas solicitudes de contenido peligroso o ilegal. Las salidas no están filtradas y el usuario es responsable de usar el modelo de forma lícita y con sus propias salvaguardas. El nivel Agent mostró 1/6 de rechazo en la prueba de rechazo, por lo que la eliminación de negativas no es perfecta en todos los niveles.
- El harness de perplejidad de llama.cpp es anómalo para este GGUF, por lo que no se puede usar PPL como métrica de calidad; se recomienda validar con benchmarks prácticos propios.
- Los niveles Nano y Lite tienen un coste de calidad claro según la model card ("expect a clear quality cost" para Nano), por lo que no son adecuados para tareas que requieran alta fidelidad.
- El modelo es solo texto: no incluye la torre de visión, por lo que no puede procesar imágenes directamente (aunque el benchmark práctico incluye DocVQA OCR, que probablemente se refiere a texto extraído de documentos, no a visión).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/djinnn/Apriel-Agent-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Modelo Gemma 4 base (referenciado en la model card): google/gemma-4-26B-A4B-it (no se proporciona URL directa en la información disponible)
- Licencia MIT y términos upstream: LICENSE.md y LICENSE-APACHE-2.0 en el repositorio (no se proporcionan URLs directas)
- No se proporcionan otros enlaces (papers, blogs, repos, demos) en la información disponible.
