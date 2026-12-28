# bRadfordd/qwen4-35b-a3b-p100

## Resumen

`bRadfordd/qwen4-35b-a3b-p100` es una cuantización GGUF del modelo Qwen4-35B-A3B (arquitectura MoE) publicada por el usuario bRadfordd, orientada a ejecutar un modelo de 56.376.690.560 parámetros totales en GPUs antiguas de arquitectura Pascal, en concreto la Tesla P100 de 16 GB (SM 6.0). El artefacto principal del repositorio es `qwen4-35b-a3b-ple-q2_0.gguf`, de 26,28 GB, generado con imatrix y pensado para llama.cpp con offload parcial de expertos MoE a RAM del host.

El interés del repositorio no está en el modelo base, sino en la receta de servicio: la model card documenta mediciones reales sobre una única P100 con 62 GiB de RAM de host, alcanzando 32K de contexto en la versión 0.1 y hasta 245.760 tokens (240K) en experimentos posteriores v0.2/v0.2.1/v0.2.2 con otros artefactos locales (Q2_K de tres shards y UD-Q4_K_XL de Unsloth). Es, por tanto, una ficha de referencia para despliegue de bajo VRAM más que un modelo nuevo.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El repositorio tiene 1.633 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, según el modelo base Qwen/Qwen4-35B-A3B; número exacto de capas y expertos no disponible en la información proporcionada |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B, es decir, ~35B totales y ~3B activos |
| Parametros activos | ~3B (según la nomenclatura A3B del nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 32K en el perfil v0.1 documentado; 245.760 tokens (240K) medidos en el perfil v0.2 con KV en q8_0 y 19 de 40 capas MoE en CPU |
| Tipos de cuantizacion | Q2_0 con imatrix (artefacto alojado, 26,28 GB); en experimentos v0.2 se usaron Q2_K de tres shards y UD-Q4_K_XL de Unsloth (33,75 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con aproximadamente 35B de parámetros totales y ~3B activos por token. La model card del repositorio no describe el proceso de entrenamiento del modelo base: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla la arquitectura interna (número de capas, dimensión oculta, número de expertos por capa), salvo la referencia indirecta a "40 layers" de expertos MoE en las mediciones de offload.

La innovación técnica documentada es de despliegue, no de entrenamiento: el autor combina cuantización Q2_0/Q2_K con imatrix, offload parcial de capas de expertos MoE a RAM del host (19 de 40 en v0.2 con Q2_K; 32 de 40 en v0.2.2 con UD-Q4_K_XL), caché KV en q8_0 residente en GPU y decodificación especulativa con un draft MTP Q4_0 en los experimentos v0.2. También documenta un vector de control de rechazo (`-0.15`, capas 10–30) que en v0.2.1 se retiró porque degradaba el razonamiento en tareas de agente de código.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento ("thinking mode") configurable por esfuerzo (low/medium/high).
- Razonamiento de múltiples pasos y trazas de razonamiento largas: se documenta una traza de 4.154 tokens en esfuerzo alto resolviendo un problema de reparación de intervalos.
- Generación y edición de código en tareas de agente, con verificación mediante tests ejecutables.
- Tool calling / function calling: la model card describe llamadas reales a herramientas de edición y a bash en sesiones de agente de código (OMP 19.4.8).
- Capacidad de agente multi-turno con contexto muy largo: sesión de agente de código que alcanzó 104.850 tokens sin truncamiento en v0.2.
- Recuperación de información en contexto largo: prueba de recuperación de tres hechos exactos con un prompt de 75.336 tokens, superada.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Agente de código local en hardware antiguo: el modelo puede ejecutar ciclos de edición, ejecución de tests y corrección sobre una única Tesla P100 de 16 GB, usando el offload de expertos MoE a RAM del host para caber en VRAM. Es adecuado porque la model card demuestra ciclos completos con tool calling real y tests ejecutables.
- Asistente de programación con contexto muy largo: con 240K tokens de ventana y KV en q8_0, permite cargar repositorios completos o historiales extensos de conversación sin truncar, algo útil para agentes que necesitan recordar decisiones previas.
- Servicio de chat conversacional autoalojado en infraestructura heredada: para organizaciones con GPUs Pascal (P100, P40) que no pueden migrar a Ampere/Hopper, el GGUF Q2_0 con imatrix permite servir un MoE de ~35B con 32K de contexto y ~34 tok/s de decodificación.
- Procesamiento de documentos largos en inglés: la ventana de 240K tokens y la prueba de recuperación de hechos exactos lo hacen apto para extracción de información sobre contratos, informes o bases de código extensas, siempre con validación posterior.
- Evaluación e investigación de cuantizaciones extremas: el repositorio documenta resultados negativos (KV offload a host con `-nkvo` a ~5 tok/s, vector de control que degrada el razonamiento), lo que lo convierte en material de referencia para estudiar el impacto de Q2 frente a Q4 en modelos MoE.
- Prototipado de pipelines de agentes con presupuesto de VRAM reducido: útil para equipos que quieren validar arquitecturas de agente (herramientas, memoria externa, tests como guardrail) antes de escalar a GPUs mayores.
- Inferencia por lotes en inglés con requisitos de licencia permisiva: Apache 2.0 permite uso comercial del modelo base y de la cuantización, con la cautela de que la cuantización Q2 degrada la calidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye mediciones de rendimiento de inferencia y pruebas cualitativas de agente:

| Medición | Configuración | Valor |
|---|---|---|
| Decodificación (v0.2, Q2_K, 9 ensayos) | P100 16 GB, 19/40 capas MoE en CPU, 240K ctx | 33,80 tok/s media, 34,39 mediana, 1,09 desviación |
| Preprocesado de prompt (v0.2) | Prompts de 436 / 1.589 / 6.197 tokens | 257,13 / 314,78 / 377,93 tok/s |
| VRAM tras calentamiento (v0.2) | KV q8_0 en GPU | 15.892 MiB usados / 378 MiB libres |
| Decodificación (v0.2.2, UD-Q4_K_XL) | P100 16 GB, 32/40 capas MoE en CPU, 240K ctx | 22–24 tok/s |
| Prefill (v0.2.2) | UD-Q4_K_XL | ~150 tok/s |
| VRAM (v0.2.2) | KV q8_0 en GPU | 14.143 MiB usados / 2.127 MiB libres |
| KV offload a host (`-nkvo`) | Probado y descartado | ~5 tok/s |
| Recuperación en contexto largo | Prompt de 75.336 tokens, tres hechos | 3/3 recuperados |
| Sesión de agente de código | OMP 19.4.8, v0.2 | 104.850 tokens sin truncamiento |
| Tarea de código con tests | v0.2.2, reparación de intervalos | 4/4 tests pasados, 263 s con prefill en frío |

## Requisitos de hardware

- VRAM mínima para el GGUF Q2_0 alojado (26,28 GB): no cabe completo en 16 GB; requiere offload de expertos MoE a RAM del host. La model card reporta 15,6 GiB de VRAM en uso con 32K de contexto en el perfil v0.1.
- VRAM para 240K de contexto: 15.892 MiB (v0.2 con Q2_K) y 14.143 MiB (v0.2.2 con UD-Q4_K_XL), ambos sobre P100 de 16 GB.
- RAM de host: 62 GiB documentados en el host de pruebas; necesaria para alojar las capas MoE descargadas a CPU y el propio archivo GGUF.
- GPU recomendadas: Tesla P100 16 GB (SM 6.0) es el objetivo declarado; GPUs Ampere/Ada (RTX 3090, RTX 4090, A100, H100) pueden ejecutar el mismo GGUF con menos offload y mayor throughput, aunque no hay mediciones publicadas en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más con offload parcial a RAM; en GPUs de 24 GB (RTX 3090/4090) el margen para contexto largo es mayor, pero no hay datos medidos.
- Opciones de despliegue: llama.cpp (librería declarada), con servidor compatible con endpoints; los experimentos v0.2 usaron un build upstream de llama.cpp con draft MTP Q4_0 para decodificación especulativa. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 33,80 tok/s de decodificación (Q2_K, v0.2), 22–24 tok/s (UD-Q4_K_XL, v0.2.2), prefill de 150–378 tok/s según configuración y longitud de prompt. La corrección v0.2.1 no se volvió a medir en throughput.

## Comparativa con modelos similares

No hay benchmarks publicados que permitan comparar rendimiento con alternativas. Comparativa estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bRadfordd/qwen4-35b-a3b-p100 (esta ficha) | ~35B totales / ~3B activos (MoE), 56,37B según metadatos del Hub | 32K (v0.1); 240K medidos (v0.2) | Apache 2.0 | GGUF en Hugging Face, 1.633 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B totales / ~3B activos | No disponible en la información proporcionada | Apache 2.0 (heredada) | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-Q2_K (ggml-org, usado en v0.2) | ~35B totales / ~3B activos | 240K en la configuración medida | Apache 2.0 | GGUF de tres shards, no alojado en este repo |
| Qwen4-35B-A3B UD-Q4_K_XL (Unsloth, usado en v0.2.2) | ~35B totales / ~3B activos | 240K en la configuración medida | Apache 2.0 | GGUF de dos shards, 33,75 GiB |

## Limitaciones y advertencias

- La cuantización Q2_0/Q2_K degrada la calidad frente al modelo base; el propio autor advierte de que no es una afirmación de "frontier model" y que los resultados de una cuantización no se transfieren ciegamente a otra.
- En v0.2 se detectó que el vector de control de rechazo (`-0.15`, capas 10–30) provocaba planes interminables y fallos al llamar a herramientas correctivas; se retiró en v0.2.1. Cualquier reproducción debe evitar ese vector.
- El modelo Q2_K original mostró bucles de prosa de planificación en tareas largas (~122K tokens), lo que motivó el cambio a UD-Q4_K_XL en v0.2.2.
- El offload de KV a RAM del host (`-nkvo`) reduce el throughput a ~5 tok/s y se descartó.
- El presupuesto de tokens de salida es independiente del contexto: el esfuerzo de razonamiento alto puede consumir el límite de salida (8.192 tokens en la configuración antigua) y no devolver texto final.
- El idioma soportado es únicamente inglés; no hay evidencia de calidad en castellano.
- Riesgo de alucinación no cuantificado; la model card recomienda usar tests ejecutables y feedback de herramientas como guardrail en tareas de código.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización no incluyen garantías; los sesgos del modelo base no están documentados en la información disponible.
- Las mediciones v0.2/v0.2.1/v0.2.2 corresponden a artefactos locales distintos del GGUF alojado en el repositorio (v0.1), que no fue modificado ni re-medido.
- El repositorio tiene 1 like y 1.633 descargas: es un artefacto de comunidad, no una publicación oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bRadfordd/qwen4-35b-a3b-p100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release v0.2 (mediciones de 240K de contexto): https://github.com/doteyeso-ops/qwen4-p100/releases/tag/v0.2
- Release v0.2.1 (corrección de razonamiento, retirada del vector de control): https://github.com/doteyeso-ops/qwen4-p100/releases/tag/v0.2.1
- Release v0.2.2 (actualización a UD-Q4_K_XL): https://github.com/doteyeso-ops/qwen4-p100/releases/tag/v0.2.2
