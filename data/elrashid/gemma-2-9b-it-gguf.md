# elrashid/gemma-2-9b-it-GGUF

## Resumen

`elrashid/gemma-2-9b-it-GGUF` es una republicación cuantizada del modelo `google/gemma-2-9b-it`, la variante de 9.241.705.984 parámetros (aproximadamente 9,2 mil millones) de la familia Gemma 2 de Google DeepMind, publicada originalmente en junio de 2024. El autor de esta ficha, elrashid, no entrena ni modifica los pesos: se limita a convertir el checkpoint original a formato GGUF y a generar cinco variantes de cuantización para su uso con llama.cpp y derivados. El modelo base es un transformer decoder-only denso, ajustado por instrucciones (IT), con una ventana de contexto de 8.192 tokens en su configuración canónica.

La relevancia de esta republicación es puramente práctica: permite ejecutar un modelo de 9B con calidad conversacional en hardware de consumo mediante cuantizaciones de 4 y 3 bits, sin depender de GPUs de datacenter. Los ficheros se generaron con llama-cpp-python 0.3.38 sobre el commit `f5e6915c28f10330885fcb9243a93ae98d3115ab` de llama.cpp, y se ofrecen en F16, Q8_0, Q4_K_M, Q3_K_M y Q2_K. El repositorio ocupa 42,6 GB en total y acumula 1.344 descargas.

Conviene subrayar que esta ficha describe una cuantización, no un modelo nuevo: todas las capacidades, sesgos y limitaciones provienen de `google/gemma-2-9b-it`. La licencia aplicable es la Gemma License, heredada del modelo fuente, con sus condiciones de uso comercial y restricciones de redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Gemma 2), ajustado por instrucciones |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (configuración canónica del modelo base) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base declara multilingue, sin listado cerrado en esta ficha) |
| Licencia | Gemma License (heredada de `google/gemma-2-9b-it`) |
| Formato de pesos | GGUF (un fichero por cuantización) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 9B, un transformer decoder-only denso con normalización RMSNorm, activación GeGLU, atención con RoPE y atención local/global alternada según el diseño de la familia Gemma 2 (las capas alternan ventanas de atención locales y completas para reducir coste de contexto). El ajuste por instrucciones (IT) se realizó sobre el checkpoint preentrenado mediante supervisión y preferencias, según la documentación de Google. Los detalles exactos de composición del dataset, número de tokens de entrenamiento y uso de RLHF/DPO no se recogen en la información proporcionada para esta ficha.

Esta republicación no introduce ninguna innovación arquitectónica: es una conversión mecánica a GGUF. El pipeline declarado es conversión del checkpoint fuente a `F16.gguf` y, a partir de ese fichero, cuantización con los ajustes por defecto del cuantizador de llama.cpp para producir Q8_0, Q4_K_M, Q3_K_M y Q2_K. No hay destilación, pruning ni calibración adicional documentada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas del modelo base.
- Razonamiento de propósito general y respuesta a instrucciones.
- Generación y explicación de código en lenguajes habituales.
- Resolución de problemas matemáticos de nivel escolar y universitario básico.
- Soporte de tool calling / function calling: no documentado en la información proporcionada para esta cuantización.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modelo base no está optimizado para flujos agénticos largos.
- Capacidades multilingües: el modelo base declara soporte multilingüe, pero el listado concreto de idiomas no está disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en esta variante.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (aproximadamente 5,5 GB) el modelo cabe en una GPU de consumo de 8 GB o en CPU con 16 GB de RAM, permitiendo un chatbot privado sin conexión a Internet.
- Generación de código en entornos sin red: integrable en editores o scripts mediante llama-cpp-python, adecuado para autocompletado y explicación de fragmentos en proyectos con requisitos de confidencialidad.
- Prototipado rápido de aplicaciones NLP: la cuantización Q8_0 ofrece una degradación mínima respecto a F16 y permite validar pipelines antes de migrar a infraestructura con GPU.
- Procesamiento por lotes de documentos en CPU: con Q4_K_M o Q3_K_M se pueden resumir y clasificar textos en servidores sin GPU, aceptando menor throughput a cambio de coste cero de acelerador.
- Educación y experimentación: útil para docentes y estudiantes que quieran estudiar el comportamiento de un modelo de 9B cuantizado sin depender de APIs comerciales.
- Evaluación comparativa de cuantizaciones: los cinco ficheros permiten medir empíricamente la pérdida de calidad entre F16, Q8_0, Q4_K_M, Q3_K_M y Q2_K sobre el mismo prompt set.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad por nivel de cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - F16: aproximadamente 18,5 GB.
  - Q8_0: aproximadamente 10 GB.
  - Q4_K_M: aproximadamente 5,5-6 GB.
  - Q3_K_M: aproximadamente 4,5 GB.
  - Q2_K: aproximadamente 3,5 GB.
- GPU recomendadas: A100 40 GB o H100 para F16 con contexto completo; RTX 4090 (24 GB) para F16 o Q8_0; RTX 4080/4070 Ti (16 GB) para Q8_0; RTX 4060 Ti 16 GB, RTX 3060 12 GB o RTX 4070 para Q4_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en 8 GB y Q2_K en 6 GB, con contexto reducido.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama (importando el GGUF), LM Studio, text-generation-webui. vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones; requerirían convertir a safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-GGUF (esta ficha) | 9,24 B | 8.192 | Gemma License | GGUF | Cuantización comunitaria del base de Google |
| google/gemma-2-9b-it | 9,24 B | 8.192 | Gemma License | safetensors | Modelo fuente oficial, requiere GPU de 24 GB o más en F16 |
| Mistral 7B Instruct (cuantizado GGUF) | 7,24 B | 32.768 | Apache 2.0 | GGUF | Alternativa con licencia más permisiva y mayor contexto |
| Llama 3.1 8B Instruct (cuantizado GGUF) | 8,03 B | 131.072 | Llama 3.1 Community License | GGUF | Mayor contexto y ecosistema de herramientas más amplio |

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Gemma 2, documentados por Google en su model card original; esta cuantización no los mitiga.
- Riesgo de alucinación: presente como en cualquier LLM de 9B; aumenta en cuantizaciones agresivas (Q3_K_M y Q2_K), donde la perplejidad se degrada de forma notable.
- Limitaciones de contexto: 8.192 tokens es una ventana modesta frente a modelos actuales de 32K o 128K; no apto para análisis de documentos muy largos en una sola pasada.
- Limitaciones de idioma: el listado concreto de idiomas no está disponible en la información proporcionada; el rendimiento en castellano no está verificado para esta cuantización.
- Restricciones de licencia: la Gemma License impone condiciones de uso comercial, obligaciones de atribución y restricciones de redistribución; debe revisarse antes de desplegar en producción.
- Caveat de producción: el autor no garantiza paridad con el modelo original; las cuantizaciones Q3_K_M y Q2_K pueden producir degradación perceptible en tareas de razonamiento y código.
- Fecha de creación del repositorio: 2026-12-05, dato que conviene verificar antes de asumir compatibilidad con versiones recientes de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Documentación de Gemma 2 (Google): https://ai.google.dev/gemma/docs/gemma-2
- Paper de Gemma 2: https://arxiv.org/abs/2408.00118
