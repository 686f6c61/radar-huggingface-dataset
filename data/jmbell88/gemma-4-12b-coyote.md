# jmbell88/Gemma-4-12B-Coyote

## Resumen

Gemma-4-12B-Coyote es una versión cuantizada a NVFP4 del modelo google/gemma-4-12B-it, publicado por el usuario jmbell88. No se trata de un modelo nuevo ni de un reentrenamiento: el modelo, sus datos de entrenamiento y sus capacidades son de Google DeepMind, y lo único que cambia es el formato de los pesos, adaptado específicamente al motor de inferencia Coyote que integra la aplicación de escritorio Mimir.

La relevancia de esta ficha es limitada para el ecosistema open source general, porque los pesos están construidos exclusivamente para Coyote y el propio autor advierte que otros motores (llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama, LM Studio) fallarán al cargarlos o producirán salidas incorrectas. Es, por tanto, un artefacto de distribución de un producto cerrado más que una pieza reutilizable por la comunidad.

El repositorio ocupa 8,85 GB, de los cuales 8,82 GB corresponden a model.safetensors, con 7.757.234.224 parámetros reales según los metadatos de safetensors. La arquitectura declarada en config.json es gemma4_unified (Gemma4UnifiedForConditionalGeneration), con 48 capas de decodificador y un tamaño oculto de 3840.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (Gemma4UnifiedForConditionalGeneration), transformer con 48 capas de decodificador y hidden size 3840 |
| Parametros totales | 7.757.234.224 (según safetensors); el nombre comercial del modelo base es "12B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; el autor reporta mediciones de memoria a 16k de contexto (--ctx 16384) |
| Tipos de cuantizacion | NVFP4 con GPTQ (elementos FP4 E2M1 empaquetados dos por byte, una escala FP8 E4M3 por grupo de 16 valores, una escala global FP32 por tensor); embeddings, normas, q_norm/k_norm, layer_scalar y proyecciones de visión y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la página de licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (model.safetensors, 8,82 GB), layout propietario de Coyote |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 48 capas con tamaño oculto 3840, según el config.json citado en la model card. La arquitectura se identifica como gemma4_unified, lo que sugiere un modelo multimodal unificado que procesa texto, imágenes y audio; la model card confirma que las entradas de imagen y audio están soportadas en el catálogo de Mimir, y que el embedder de visión (vision_embedder) y las proyecciones de embedding de visión y audio se mantienen en BF16 tras la cuantización.

El proceso de cuantización aplicado es GPTQ calibrado (no round-to-nearest), con búsqueda de escalas de tamaño 4 y sin rotación. Las capas lineales del decodificador y la cabeza de salida (lm_head) se almacenan en NVFP4, mientras que los embeddings de tokens, las normas, q_norm/k_norm, layer_scalar y los componentes multimodales permanecen en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles pertenecen a la model card original de Google, no a esta derivada.

## Capacidades

- Generación de texto y conversación: al ser una cuantización del modelo instruction-tuned google/gemma-4-12B-it, hereda sus capacidades conversacionales, aunque la model card no las detalla.
- Procesamiento de imágenes: la model card indica que las entradas de imagen están soportadas en el catálogo de Mimir.
- Procesamiento de audio: la model card indica que las entradas de audio están soportadas en el catálogo de Mimir.
- Razonamiento, código y matemáticas: no disponible de forma explícita en la información proporcionada; se presupone lo que ofrezca el modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente de escritorio integrado en Mimir: el escenario principal y prácticamente único previsto por el autor. El usuario selecciona el modelo en el catálogo de Mimir y la aplicación descarga los pesos y los ejecuta con Coyote, sin intervención adicional.
- Conversación multimodal local con imágenes: gracias al embedder de visión conservado en BF16, el modelo puede procesar entradas de imagen dentro de la aplicación Mimir, útil para consultas sobre capturas o documentos escaneados en local.
- Transcripción y análisis de audio local: la model card indica soporte de audio, lo que permitiría flujos de dictado o análisis de audio dentro de Mimir sin enviar datos a la nube.
- Despliegue en estaciones de trabajo con RTX 50: al requerir una GPU NVIDIA de la serie 50 y unos 11,5-13,5 GiB de VRAM, encaja en equipos de sobremesa con una RTX 5090 para uso personal o profesional de un solo usuario.
- Evaluación de cuantización NVFP4: investigadores interesados en medir la degradación de calidad de NVFP4 frente a BF16 en tareas concretas pueden usar este build como referencia, siempre que dispongan de Coyote.
- Prototipado cerrado dentro de Mimir: equipos que ya usan la aplicación pueden aprovechar el modelo para tareas de asistencia sin construir su propio pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay cifras de benchmark para este build y advierte que NVFP4 es un formato de 4 bits con pérdida, por lo que deben medirse diferencias frente al original en la tarea concreta antes de confiar en él.

## Requisitos de hardware

- VRAM estimada: unos 13,5 GiB con Coyote a 16k de contexto con pool de prefix cache activado; unos 11,5 GiB con el pool desactivado. Cifras medidas por el autor con Coyote 1.6.0 en una RTX 5090 de 32 GiB.
- GPU recomendadas: NVIDIA RTX serie 50 exclusivamente; Coyote solo funciona en la serie 50. El autor cita la RTX 5090 como referencia.
- Cabe en GPU de consumo: sí, en tarjetas RTX 50 con al menos ~12-14 GiB libres para contexto moderado; una tarjeta con menos memoria libre obtiene un pool más pequeño.
- Opciones de despliegue: únicamente el motor Coyote dentro de la aplicación Mimir. No es compatible con llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama ni LM Studio según el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Coyote (este) | 7.757.234.224 reales | no disponible (medido a 16k) | NVFP4 GPTQ, solo Coyote | apache-2.0 | Hugging Face, 216 descargas |
| google/gemma-4-12B-it | no disponible en la información | no disponible | BF16 original | apache-2.0 | Hugging Face (oficial) |
| Otras cuantizaciones de Gemma 4 | no disponible | no disponible | GGUF, AWQ, GPTQ estándar (no confirmado) | apache-2.0 | no disponible |

La comparación relevante es contra el modelo base original, que es la alternativa recomendada por el propio autor para cualquier motor distinto de Coyote. No se dispone de datos de benchmarks que permitan comparar calidad entre ambos.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo funcionan con Coyote; otros motores fallarán al cargarlos o darán salidas incorrectas, y el autor no ofrece soporte para ellos.
- Hardware restringido: requiere una GPU NVIDIA RTX serie 50; no se puede ejecutar en generaciones anteriores ni en hardware AMD o Apple.
- Cuantización con pérdida: NVFP4 es un formato de 4 bits; se esperan diferencias de calidad frente al original y deben medirse en la tarea concreta.
- Sin benchmarks: no hay cifras publicadas de MMLU, HumanEval, GSM8K ni similares para este build.
- Idiomas no declarados: la model card no especifica la cobertura lingüística.
- Sesgos y alucinaciones: no se documentan en esta ficha; deben consultarse en la model card original de google/gemma-4-12B-it.
- Licencia: apache-2.0 según los metadatos, con enlace a la página de licencia de Gemma 4; conviene revisar los términos de uso y las limitaciones declaradas por Google antes de un uso comercial.
- Trazabilidad: el autor es un usuario individual (jmbell88), no Google; la reproducibilidad del proceso de cuantización depende de hf_quant_config.json (producer: coyote 0.1.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmbell88/Gemma-4-12B-Coyote
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
