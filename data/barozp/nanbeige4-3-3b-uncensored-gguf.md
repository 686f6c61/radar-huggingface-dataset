# barozp/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Nanbeige/Nanbeige4.3-3B, un transformer de tipo "looped" (con capas recurrentes en bucle) desarrollado originalmente por el equipo Nanbeige. Esta versión, publicada por el usuario barozp, aplica una técnica de "abliteration" ortogonal proyectada con preservación de norma y conciencia de bucle (num_loops=2, 44 capas efectivas) para eliminar los mecanismos de rechazo del modelo base, reduciendo las negativas ante peticiones dañinas de 97/100 a 6/100 manteniendo respuestas fluidas en 100/100 de los casos.

El modelo conserva la licencia Apache 2.0 del original y se distribuye en tres cuantizaciones: BF16, Q8_0 y Q4_K_M (esta última con imatrix de WikiText-2). Con 4.169.800.704 parámetros totales y un contexto configurable de hasta 65.536 tokens en llama.cpp, está pensado para despliegue local en hardware de consumo, con un tamaño de Q4_K_M de solo 2.398 GiB.

Su relevancia radica en ofrecer una alternativa "sin filtros" de un modelo de 3B con soporte nativo para transformer en bucle y decodificación especulativa mediante DFlash2, lo que permite inferencia rápida en GPUs modestas. Es un modelo orientado a inglés y chino, con soporte conversacional y compatible con endpoints de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (looped transformer), 44 capas efectivas con num_loops=2 |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (configurado en llama.cpp con -c 65536) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (con imatrix WikiText-2) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas en bucle: un mismo bloque de capas se reutiliza varias veces (num_loops=2), lo que da lugar a 44 capas efectivas a partir de un número menor de capas físicas. Esta innovación reduce el número de parámetros manteniendo profundidad efectiva, y requiere soporte específico en llama.cpp (convert_hf_to_gguf.py con soporte "nanbeige" para transformer en bucle), que el autor confirma haber utilizado.

El proceso de "uncensoring" aplicado es una abliteration ortogonal proyectada con preservación de norma y conciencia de bucle, ejecutada sobre el checkpoint svd_mid_L4_21_a1.0 con num_loops=2. Los resultados reportados: rechazos ante test dañinos reducidos de 97/100 a 6/100, respuestas fluidas en 100/100, perplejidad en WikiText-2 en BF16 que baja de 45.0267 a 43.7153, y KLD frente al BF16 base de 0.043937. No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento general y respuesta a instrucciones (pipeline text-generation).
- Generación de código y matemáticas a nivel de modelo de 3B (no verificado con benchmarks en la información disponible).
- Soporte de decodificación especulativa mediante draft model DFlash2 (community GGUF aj9o9/Nanbeige4.3-3B-Dflash2-GGUF), con --spec-type draft-dflash2 y hasta 7 tokens de draft.
- Compatible con endpoints de llama.cpp (tag endpoints_compatible).
- Modo "uncensored": responde a peticiones que el modelo base rechazaría, manteniendo fluidez.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue local en portátil o mini-PC: con Q4_K_M (2.398 GiB) el modelo cabe en GPUs de consumo con 4-6 GB de VRAM, permitiendo asistentes conversacionales offline sin depender de la nube.
- Generación de texto creativo sin restricciones: la abliteration elimina los rechazos, útil para escritura de ficción, guiones o roleplay donde el modelo base censuraría contenido.
- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo "abliterated" frente a su base, comparando tasas de rechazo (97/100 vs 6/100) y coherencia (PPL 45.03 vs 43.72).
- Prototipado rápido de chatbots en inglés y chino: contexto de 65.536 tokens permite conversaciones largas o procesamiento de documentos extensos en llama-server.
- Inferencia de baja latencia con decodificación especulativa: combinado con el draft DFlash2, acelera la generación en entornos con GPU única.
- Evaluación de cuantizaciones: los tres archivos (BF16, Q8_0, Q4_K_M) con PPL reportada permiten medir el impacto de la cuantización en tareas propias.
- Fine-tuning o destilación sobre el modelo base: al ser Apache 2.0, se puede usar como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

| Metrica | BF16 | Q8_0 | Q4_K_M |
|---|---|---|---|
| Tamano | 7.771 GiB | 4.130 GiB | 2.398 GiB |
| WikiText-2 PPL (Colab A100 CUDA) | 27.2959 +/- 1.12127 | 27.5864 +/- 1.13499 | 28.3137 +/- 1.17220 |
| Rechazos ante test daninos (modelo uncensored) | 6/100 | no disponible | no disponible |
| Respuestas fluidas | 100/100 | no disponible | no disponible |
| KLD vs base BF16 | 0.043937 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 ~8 GB, Q8_0 ~4,5 GB, Q4_K_M ~2,5-3 GB (más overhead de contexto KV cache).
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090, 3090, 4080 para Q8_0; RTX 3060 12 GB, 4060 Ti 16 GB, RTX 2070 o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs con 4 GB o más; Q8_0 en 6 GB o más.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El autor documenta llama-server con --jinja, -ngl 99, -fa on, -c 65536.
- Decodificación especulativa opcional con draft DFlash2 (--spec-draft-n-max 7) para mejorar throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF | ~4,17B | 65.536 | Apache 2.0 | GGUF | Looped transformer, abliterated, en/zh |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | no disponible | Apache 2.0 | safetensors | Modelo original con filtros |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Mayor ecosistema, multilingüe |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Fuerte en chino y código |

La comparativa con Llama 3.2 3B y Qwen2.5 3B se ofrece como referencia de categoría; no se dispone de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina los rechazos, por lo que puede generar contenido dañino, ofensivo o ilegal; no debe desplegarse en producción sin moderación externa.
- Riesgo elevado de alucinación, acentuado por el tamaño de 3B y por la pérdida de coherencia asociada a la abliteration (KLD 0.043937 frente al base).
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La arquitectura de capas en bucle requiere versiones recientes de llama.cpp con soporte "nanbeige"; runtimes antiguos pueden fallar al cargar el GGUF.
- El contexto de 65.536 tokens es una configuración de llama-server, no necesariamente el máximo entrenado del modelo base; el rendimiento en contextos largos no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede acarrear riesgos reputacionales y legales según la jurisdicción y el contenido generado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria significativa.
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumir su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Draft model DFlash2 (comunidad): https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
