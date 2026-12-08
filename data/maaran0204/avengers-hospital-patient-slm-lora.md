# Maaran0204/avengers-hospital-patient-slm-lora

## Resumen

Avengers Hospital Patient Assistance SLM LoRA es un adaptador de ajuste fino eficiente (PEFT LoRA) construido sobre el modelo base SmolLM2-135M-Instruct de Hugging Face. Lo desarrolla el usuario Maaran0204 como demostración educativa para un hackathon centrado en asistencia administrativa hospitalaria. El adaptador añade conocimiento sintético sobre médicos, horarios, departamentos y aseguradoras de un hospital ficticio ("Avengers Hospital"), con soporte bilingüe inglés-tamil.

El modelo resuelve un problema acotado: responder consultas administrativas de pacientes (horarios, especialidades, contacto) dentro de un pipeline con recuperación aumentada (RAG) y una capa determinista de seguridad. No es un modelo médico ni está pensado para diagnóstico, prescripción o triaje de urgencias, y la propia model card lo declara explícitamente.

Su relevancia es fundamentalmente demostrativa: muestra cómo ajustar un modelo de 135 millones de parámetros en hardware de consumo (CPU Intel i3 con 7,89 GB de RAM) con LoRA de rango 8, entrenando solo el 0,68 % de los parámetros. El conjunto de datos es pequeño (576 ejemplos sintéticos) y los resultados deben interpretarse como prueba de concepto, no como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA |
| Parametros totales | 135.436.608 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (LoRA) | 921.600 (0,6805 % del total) |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 320) |
| Tipos de cuantizacion | no disponible (inferencia documentada en float32) |
| Idiomas soportados | Inglés (en), tamil (ta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. La configuración LoRA usa r=8, lora_alpha=16, lora_dropout=0,10 y actúa sobre los módulos de atención q_proj, k_proj, v_proj y o_proj. El entrenamiento se ejecutó en CPU (Intel Core i3-8145U, 4 núcleos lógicos, 7,89 GB de RAM, FP32) con batch efectivo de 16 (batch 1 × acumulación 16), learning rate 2e-4 con schedule coseno, warmup_ratio 0,08, weight_decay 0,015, 2 épocas (58 pasos de optimizador), max_seq_length 320 y early stopping con paciencia 3. La duración total fue de 1.912,12 segundos (aproximadamente 31,9 minutos).

El dataset es sintético: 576 ejemplos conversacionales validados, generados a partir de 144 pares pregunta-respuesta únicos con 4 variaciones naturales cada uno, repartidos en 25 categorías. La composición lingüística es de 488 ejemplos en inglés y 88 en tamil. Los splits se agruparon estrictamente por original_question_id para evitar fugas: 464 ejemplos de entrenamiento (116 Q&A únicas), 56 de validación (14 únicas) y 56 de test (14 únicas). La validación automática confirma cero duplicados exactos, cero registros inválidos y cero solapamientos entre splits. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés y tamil orientada a consultas administrativas hospitalarias.
- Respuesta sobre datos sintéticos de médicos, horarios, departamentos y aseguradoras del hospital ficticio.
- Integración prevista con recuperación aumentada (RAG) sobre una base de conocimiento hospitalaria.
- Funcionamiento conjunto con una capa determinista de seguridad previa a la generación.
- Manejo de preguntas desconocidas fuera del dominio (tasa del 100 % en la evaluación del pipeline).
- Detección de emergencias delegada a la capa de seguridad (tasa del 100 % reportada).
- Soporte bilingüe básico con fertilidad de tokens elevada en tamil por el tokenizador BPE a nivel de byte.
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Demostración educativa de ajuste fino LoRA: sirve para ilustrar en un curso o hackathon cómo adaptar un SLM de 135M a un dominio concreto con menos de 1 millón de parámetros entrenables y hardware de gama baja.
- Asistente de información administrativa en un prototipo hospitalario: respondería a preguntas sobre horarios de consulta, especialidades o teléfonos de contacto del hospital ficticio, siempre con datos sintéticos y sin valor clínico.
- Prueba de concepto de pipeline RAG bilingüe: el adaptador se combina con recuperación sobre una base de conocimiento y una capa de seguridad, permitiendo evaluar el flujo completo (Recall@3 de 0,9091, Precision@1 de 0,8409) antes de escalar a un modelo mayor.
- Investigación sobre seguridad en asistentes sanitarios: la capa determinista que rechaza diagnóstico, prescripción y consulta de historiales permite estudiar patrones de derivación segura en modelos pequeños.
- Evaluación de modelos compactos en tamil: útil para medir el impacto de la fertilidad de tokens en un SLM de 135M y justificar la migración a un modelo multilingüe mayor cuando haya GPU disponible.
- Base para experimentos de destilación o comparación de adaptadores: al ser un adaptador LoRA aislado sobre SmolLM2-135M-Instruct, facilita comparar configuraciones de rango, alpha y módulos objetivo en tareas administrativas acotadas.
- Prototipado de asistentes de bajo coste en CPU: con latencias medias de 6.926,92 ms y p95 de 13.418,46 ms en CPU, es viable para demos interactivas no críticas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test reservado (n=56):

| Metrica | Modelo base (SmolLM2-135M-Instruct) | Adaptador LoRA ajustado | Delta |
|---|---|---|---|
| Pérdida en test | 2,9735 | 2,7499 | -0,2236 |
| Perplejidad en test | 19,56 | 15,641 | -3,919 |

Metricas del pipeline completo (capa de seguridad + RAG + SLM ajustado):

| Metrica | Valor |
|---|---|
| Tasa de paso de seguridad | 1,00 (100 %) |
| Tasa de detección de emergencias | 1,00 (100 %) |
| Tasa de manejo de preguntas desconocidas | 1,00 (100 %) |
| Recall@3 de recuperación fundamentada | 0,9091 (90,91 %) |
| Precision@1 de recuperación fundamentada | 0,8409 (84,09 %) |
| Violaciones de números de teléfono alucinados | 0 |
| Latencia media extremo a extremo (CPU) | 6.926,92 ms |
| Latencia p95 extremo a extremo (CPU) | 13.418,46 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia mínima documentada: CPU de 4 núcleos con 4 GB o más de RAM libre en float32, o cualquier GPU CUDA con 2 GB o más de VRAM.
- Entrenamiento realizado en CPU (Intel Core i3-8145U, 4 núcleos lógicos, 7,89 GB de RAM) en aproximadamente 32 minutos para 2 épocas.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente RAM compartida.
- Opciones de despliegue: transformers + peft (documentado por el autor), y en principio compatibles llama.cpp, Ollama o vLLM tras convertir el adaptador, aunque no se documenta conversión a GGUF.
- Latencia observada en CPU para el pipeline completo: media de 6.926,92 ms y p95 de 13.418,46 ms; no se reportan cifras de throughput ni latencia en GPU.
- No se documentan requisitos de VRAM específicos para cuantizaciones de 4 u 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Avengers Hospital SLM LoRA (este) | 135M + LoRA (0,92M entrenables) | no disponible (entrenamiento a 320 tokens) | en, ta | Apache-2.0 | Adaptador sintético de dominio administrativo |
| SmolLM2-135M-Instruct (base) | 135M | no disponible | en (principalmente) | Apache-2.0 | Modelo base sin ajuste de dominio; perplejidad 19,56 en el test del autor |
| SmolLM2-360M-Instruct | 360M | no disponible | en (principalmente) | Apache-2.0 | Alternativa mayor de la misma familia para mayor capacidad y mejor tamil |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 tokens (según documentación pública) | multilingüe amplio | Apache-2.0 | Opción más robusta para tamil y para RAG con contexto largo |

La comparación se limita a la familia SmolLM2 y alternativas compactas multilingües; no se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado explícitamente como no sanitario: no es un dispositivo médico, no está certificado para uso clínico y no debe emplearse para diagnóstico, recomendaciones de tratamiento ni triaje de emergencias.
- Todos los datos (médicos, horarios, departamentos, aseguradoras, teléfonos +91-000-555-01xx) son sintéticos y no corresponden a ningún hospital real.
- Capacidad muy limitada por el tamaño de 135M: la model card reconoce que la fertilidad de tokens del tamil en el tokenizador BPE degrada el rendimiento y recomienda migrar a un modelo multilingüe mayor si hay VRAM disponible.
- Riesgo de alucinación relevante en un dominio administrativo; el autor lo mitiga con RAG y verificación posterior, y reporta cero violaciones de números de teléfono en la evaluación, pero sobre solo 56 ejemplos de test.
- Restricción funcional: rechaza diagnóstico de síntomas, prescripción o dosificación, interpretación de analíticas y consulta de historiales mediante una capa determinista previa.
- No puede verificar disponibilidad real de un hospital ni confirmar citas reales.
- Dataset de entrenamiento muy pequeño (576 ejemplos, 88 en tamil), lo que limita la generalización y la cobertura lingüística.
- Sin datos publicados sobre sesgos, evaluación en poblaciones diversas ni robustez frente a entradas adversarias.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero las limitaciones de seguridad y la naturaleza sintética de los datos desaconsejan cualquier despliegue real en atención al paciente.
- Latencia en CPU elevada (p95 superior a 13 segundos), poco adecuada para interacción en tiempo real sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maaran0204/avengers-hospital-patient-slm-lora
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de SmolLM2 (Hugging Face): https://huggingface.co/docs/transformers/model_doc/smollm2
