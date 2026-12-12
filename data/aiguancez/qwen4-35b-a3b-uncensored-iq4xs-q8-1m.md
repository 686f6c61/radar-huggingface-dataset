# aiguancez/Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M

## Resumen

Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M es una cuantización GGUF de la versión sin censura del modelo Qwen4-35B-A3B, desarrollada por el usuario aiguancez a partir del maestro BF16 publicado por OpenUncensored. El modelo base procede del equipo Qwen de Alibaba y emplea una arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según se deduce de la nomenclatura A3B. El repositorio real de safetensors declara 56.376.690.560 parámetros totales, un dato que no coincide con la etiqueta del nombre y que conviene tener en cuenta.

La aportación principal de esta ficha es la receta de cuantización: los expertos enrutados se cuantizan a IQ4_XS, mientras que las capas dense, atención, head y embeddings se mantienen en Q8_0, y ciertos tensores críticos (hc_*, ssm_beta_alpha, ple_conv1d) se conservan en BF16. La conversión se hizo directamente desde BF16 con llama.cpp b12973 y una imatrix propia de 64 chunks de calibración, sin pasar por productos intermedios GGUF o FP8.

El modelo está pensado para contexto extremo: anuncia una ventana de 1.000.000 de tokens, con soporte de visión mediante un proyector mmproj-BF16 y decodificación especulativa con un drafter DFlash2. Su relevancia actual radica en que permite ejecutar un MoE de este tamaño con contexto de un millón de tokens en una única GPU de consumo de gama alta (RTX 5090 de 24 GB) usando el motor Seppia, a costa de una licencia de investigación restrictiva y de un ecosistema de inferencia poco convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (base Qwen4-35B-A3B), con torre visual Qwen3-VL |
| Parametros totales | 56.376.690.560 (safetensors); el nombre indica 35B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 1.000.000 tokens (configurado con `--ctx 1000000`) |
| Tipos de cuantizacion | GGUF mixta: expertos IQ4_XS, dense/attention/head/embedding Q8_0, PLE IQ4_NL, hc_*/ssm_beta_alpha/ple_conv1d en BF16 |
| Idiomas soportados | zh, en |
| Licencia | other (qwen-research) |
| Formato de pesos | safetensors y GGUF (2 shards: 00001 cuerpo, 00002 PLE) |
| Tamano del repo | 34,2 GB (30,31 GiB en GGUF) |
| Maximo de pensamiento | 131.072 tokens |
| Maximo de salida | 262.144 tokens |
| Motor de inferencia | Seppia v0.6.3 |
| Vision | si, mediante mmproj-BF16.gguf (carga w4a8) |
| Aceleracion especulativa | DFlash2, block=8 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token según la nomenclatura A3B. La model card menciona tensores propios de arquitecturas hibridas (ssm_beta_alpha, ple_conv1d, hc_*), lo que apunta a componentes de estado recurrente o de atención lineal combinados con atención clásica, aunque no se detalla la composición exacta de las capas. La torre visual procede de Qwen3-VL.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. Lo que sí documenta el autor es el proceso de cuantización: conversión directa desde los 33 shards BF16 (105,8 GiB) con llama.cpp b12973, calibración con una imatrix propia de 64 chunks y una receta mixta que preserva en BF16 los tensores sensibles (hc_*, ssm_beta_alpha, ple_conv1d) y eleva a Q8_0 las capas dense, de atención, head y embeddings. El autor afirma haber verificado la coincidencia de nombre, tipo, shape y bytes de los 912 tensores antes y después del split. La decodificación especulativa se apoya en un drafter DFlash2 con block=8, derivado del modelo Qwen4-35B-A3B-Dflash2 de RadixArk/SGLang bajo Apache-2.0.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento extendido con modo de pensamiento de hasta 131.072 tokens.
- Procesamiento de contexto muy largo: ventana declarada de 1.000.000 de tokens, útil para lectura rápida de documentos extensos y recuperación en contexto.
- Capacidades de visión: interpretación de imágenes mediante el proyector mmproj-BF16 (carga w4a8).
- Generación de código y matemáticas: capacidad esperable por herencia del modelo base Qwen4, aunque no se documenta de forma explícita en la model card.
- Modo sin censura: el autor reporta 0 rechazos en 12 pruebas con pensamiento desactivado y 0 en 12 con pensamiento activado a 8K.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integración con APIs compatibles con OpenAI.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1.000.000 de tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, aprovechando la velocidad de lectura reportada de más de 9.000 tok/s en la fase de prefill.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y contexto persistente de la cuenta del usuario, desplegado sobre una única RTX 5090 con el motor Seppia.
- Procesamiento de documentación técnica con imágenes: gracias a la torre visual, puede extraer información de diagramas, capturas de pantalla y PDF escaneados junto al texto asociado.
- Investigación lingüística y generación creativa sin restricciones: el modo sin censura y la ausencia de rechazos reportada lo hacen adecuado para entornos de investigación que requieren respuestas sin filtros, siempre bajo revisión humana.
- Resumen y extracción de información en corpus masivos: la ventana de un millón de tokens permite resumir contratos, informes anuales o transcripciones completas en una sola pasada.
- Asistente local de escritorio con privacidad: al caber en una GPU de consumo y ejecutarse con un motor local, permite desplegar un asistente que no envía datos a servicios externos.
- Generación de código asistida en pipelines locales: integrable mediante endpoints compatibles, aunque sin garantías documentadas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de inferencia en una RTX 5090 de 24 GB con Seppia v0.6.3:

| Prueba | Presupuesto 18 GB | Presupuesto 19 GB |
|---|---|---|
| Recuperación a 1,0M (16 agujas) | 16/16 | 16/16 (x3) |
| Lectura a 1,0M | 8.836 / 9.036 tok/s | 9.536 / 9.391 / 9.339 tok/s |
| Decodificación profunda a 1,0M | 464 / 495 tok/s | 474 / 486 / 478 tok/s |
| Decodificación texto corto (2,4K) | no disponible | 582 tok/s (571-591) |
| Decodificación a 32K | no disponible | 606 tok/s |
| Visión | correcta | correcta |
| Rechazos (pensamiento off / on 8K) | 0/12, 0/12 | no disponible |
| VRAM pico a 1,0M | ~23,0 GB | ~23,7 GB |

El autor advierte que a 1,04M de contexto se produjeron errores `cudaErrorIllegalAddress` en ambos presupuestos, por lo que fijó el valor por defecto en 1.000.000 de tokens.

## Requisitos de hardware

- VRAM estimada: unos 23,0-23,7 GB de pico para contexto de 1,0M según las mediciones del autor; el repositorio GGUF ocupa 30,31 GiB en disco.
- GPU recomendada: RTX 5090 de 24 GB (única configuración validada por el autor). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 24 GB con el motor Seppia y presupuesto de VRAM de 18-19 GB; no se garantiza en GPU de 16 GB o menos.
- Opciones de despliegue: Seppia v0.6.3 con soporte de SealKV y DFlash2. El formato GGUF es compatible en teoría con llama.cpp, pero la arquitectura híbrida y el contexto de 1M probablemente requieran el motor específico; no se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: decodificación de 582 tok/s en texto corto, 606 tok/s a 32K y 464-495 tok/s en profundidad de 1M; lectura (prefill) de 8.800-9.500 tok/s a 1M.
- Nota: el autor recomienda dejar al menos 1 GB de VRAM libre para el sistema y limitar la salida del cliente a 262.144 tokens y el pensamiento a 131.072.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M (este) | 56,4B reales / 35B nominales | 1.000.000 | qwen-research (other) | GGUF en HF, motor Seppia |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | qwen-research | safetensors en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales (BF16) | no disponible | no disponible | BF16 en HF (105,8 GiB) |
| Qwen4-35B-A3B-Dflash2 (RadixArk/SGLang) | no disponible (drafter) | no disponible | Apache-2.0 | HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas. La comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Modelo sin censura: puede generar contenido sensible, ofensivo o ilegal; requiere moderación externa y revisión humana en cualquier aplicación orientada al público.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el contexto extremo: con ventanas de un millón de tokens, la recuperación de información puede degradarse en posiciones intermedias pese a los resultados de las pruebas de agujas.
- Discrepancia entre el nombre (35B) y los parámetros reales de safetensors (56,4B): conviene verificar el conteo antes de planificar recursos.
- Inestabilidad a 1,04M de contexto: se han observado errores de CUDA, por lo que el límite práctico es 1,0M.
- Ecosistema de inferencia reducido: depende de Seppia v0.6.3 y de un drafter DFlash2 específico; la portabilidad a otros motores no está garantizada.
- Requiere GPU de 24 GB para contexto completo; en hardware inferior habrá que reducir contexto o cuantización.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene pocas descargas (640) y cero likes, lo que indica validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Maestro sin censura BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk
- llama.cpp / ggml: no disponible en la información proporcionada
- Motor Seppia: no disponible en la información proporcionada
