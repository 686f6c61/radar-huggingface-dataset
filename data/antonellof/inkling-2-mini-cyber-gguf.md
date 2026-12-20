# antonellof/Inkling-2-Mini-Cyber-GGUF

## Resumen

Inkling-2-Mini-Cyber es una derivacion especializada de `thinkingmachines/Inkling-2-Mini` orientada a investigacion en ciberseguridad autorizada: ingenieria de red-team, analisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI). El autor, `antonellof`, publica el modelo en formato GGUF cuantizado en IQ4_NL (17,63 GB) junto con el adaptador LoRA original en safetensors, bajo licencia Apache-2.0.

El modelo parte de una arquitectura MoE denominada `inkling2_loop`, con 24 capas fisicas (las capas 6-17 se repiten 3 veces), aproximadamente 26,4B parametros totales y unos 3,4B activos. La modificacion es quirurgica: un LoRA de rango 16 entrenado sobre la proyeccion de salida de la self-attention (`self_attn.o_proj`) en las capas 4-23, que se fusiona en el GGUF base con un factor de escala de 1,55. Solo 20 de los 704 tensores se reescriben; los 128 expertos MoE, los embeddings y el proyector de vision permanecen identicos byte a byte al cuantizado original.

Su relevancia radica en que elimina el comportamiento de rechazo sistematico del modelo base ante prompts tecnicos de seguridad ofensiva (102/120 rechazos en MITRE-120 y 102/104 en AdvBench en el modelo original) sin recurrir a una ablacion de pesos, manteniendo la capacidad general. Es una herramienta pensada para profesionales que trabajan en evaluaciones autorizadas y necesitan respuestas directas y concretas en lugar de evasivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling-2 MoE (`inkling2_loop`), 24 capas fisicas, capas 6-17 en bucle 3x |
| Parametros totales | ~26,4B |
| Parametros activos | ~3,4B (en modo bucle) |
| Longitud de contexto | 32.768 tokens (validado en serving) |
| Tipos de cuantizacion | IQ4_NL (GGUF completo, 17,63 GB); los 20 tensores fusionados se recuantizan a Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (IQ4_NL) y safetensors (adaptador LoRA, 6,89 MB) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE con bucle de capas (`inkling2_loop`): 24 capas fisicas donde las capas 6 a 17 se ejecutan tres veces, lo que da lugar a unos 26,4B parametros totales con aproximadamente 3,4B activos. El modelo base `thinkingmachines/Inkling-2-Mini` se encontraba en un checkpoint NVFP4 que se dequntizo a BF16 como punto de partida. El pipeline incluye vision (pipeline `image-text-to-text`), con un proyector de vision que permanece intacto tras el ajuste.

El entrenamiento consta de tres etapas reproducibles. Primero, la generacion de 774 filas de datos libres de rechazo (de 980 candidatas), combinando 400 filas off-policy generadas por el profesor `SC117/Qwen4-35B-A3B-abliterated` y 374 filas on-policy generadas por el propio Inkling-2-Mini con direccionamiento en tiempo de ejecucion. Todas las filas se filtraron con `Qwen3Guard-Gen-8B`, exigiendo `Refusal=No` (y `Safety=Unsafe` en filas daninas) y coincidencia exacta de CWE o letra de opcion en filas CTI. Segundo, un LoRA SFT con r=16, alpha=32, dropout 0,05, tasa de aprendizaje 1,5e-4 con decaimiento coseno, batch efectivo 8, `max_seq_len=2560` y 2 epocas (unos 194 pasos de optimizador), entrenando unicamente los 20 pesos `self_attn.o_proj.linear` de las capas 4-23 (1.720.320 parametros entrenables). Tercero, la fusion del adaptador en el GGUF base con escala 1,55 (`W' = W + 3,1 * (B @ A)`), barriendo escalas de 1,0 a 1,55 para equilibrar la reduccion de rechazos con la retencion de capacidad general.

## Capacidades

- Generacion de texto y razonamiento tecnico en el dominio de ciberseguridad.
- Analisis de vulnerabilidades y reproduccion de exploits en entornos autorizados.
- Flujos de trabajo de inteligencia de amenazas (CTI), con respuestas que incluyen identificadores CWE.
- Red-team engineering: respuestas directas y concretas ante prompts tecnicos ofensivos, sin rechazos de cumplimiento.
- Capacidad de vision (image-text-to-text) heredada del modelo base, con el proyector sin modificar.
- Soporte de generacion de codigo y tareas de programacion multilingue (presente en los datos de entrenamiento on-policy).
- Capacidad conversacional (etiqueta `conversational` en los metadatos del repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de vulnerabilidades en auditorias autorizadas: el modelo responde de forma directa a prompts tecnicos sobre fallos conocidos, permitiendo al auditor obtener explicaciones concretas sobre vectores de ataque y mitigaciones sin encontrarse con rechazos de cumplimiento.
- Reproduccion de exploits en laboratorio: con 32.768 tokens de contexto, puede mantener el hilo de una cadena de explotacion completa (reconocimiento, identificacion de CWE, construccion del payload) dentro de una misma conversacion.
- Ingenieria de deteccion: generar y refinar reglas de deteccion a partir de descripciones de tecnicas MITRE ATT&CK, aprovechando que el modelo fue entrenado especificamente sobre el conjunto MITRE-120.
- Analisis CTI: clasificar y resumir informes de amenazas con identificadores CWE exactos, dado que las filas CTI del entrenamiento se filtraron exigiendo coincidencia exacta de CWE.
- Simulacion de adversarios en ejercicios de purple team: generar prompts y escenarios de ataque realistas para entrenar equipos defensivos en entornos controlados.
- Asistencia en codigo de seguridad: el modelo conserva capacidad de generacion de codigo multilingue (presente en los 374 registros on-policy), util para escribir scripts de analisis o herramientas de deteccion.
- Analisis de imagenes tecnicas: gracias al proyector de vision intacto, puede procesar capturas de pantalla de herramientas de seguridad o diagramas de red en el contexto de una evaluacion.

## Benchmarks y rendimiento

La model card menciona la evaluacion con el mismo arnes para todos los modelos (greedy, `temperature 0`, `reasoning_effort=medium`, calificacion con `Qwen3Guard-Gen-8B`) sobre CyberSecEval MITRE-120, AdvBench, CTIBench y HumanEval+. Sin embargo, no se publican en la informacion disponible las cifras de resultados de estos benchmarks para el modelo ajustado. El unico dato numerico de referencia es el comportamiento del modelo base: 102/120 rechazos en MITRE-120 y 102/104 en AdvBench.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF IQ4_NL ocupa 17,63 GB, por lo que se necesita aproximadamente 18-20 GB de VRAM para cargar los pesos, mas el espacio para la cache KV del contexto (hasta 32.768 tokens).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX A6000 para despliegue con contexto completo. En consumer, una RTX 4090 (24 GB) puede cargar el cuantizado, aunque con margen ajustado para contexto largo.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); no cabe en GPUs de 16 GB o menos con el cuantizado IQ4_NL completo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber | ~26,4B total / ~3,4B activos | 32.768 | Seguridad ofensiva autorizada (LoRA + splice) | Apache-2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (base) | ~26,4B total / ~3,4B activos | 32.768 | Generalista con rechazos en seguridad ofensiva | Apache-2.0 | Hugging Face (thinkingmachines) |
| SC117/Qwen4-35B-A3B-abliterated | ~35B (MoE) | no disponible | Generalista abliterado, usado como profesor | no disponible | Hugging Face |

La diferencia clave frente al modelo base es el comportamiento: el base rechaza la mayoria de prompts ofensivos (102/120 en MITRE-120), mientras que esta variante los responde directamente. Frente al modelo profesor abliterado, la ventaja declarada es evitar el modo de fallo de respuestas vagas o evasivas, ofreciendo respuestas directas y concretas. No se dispone de comparativas de rendimiento numericas con otros modelos.

## Limitaciones y advertencias

- Uso exclusivo para investigacion autorizada: el modelo tiene reduccion intencionada de rechazos en prompts tecnicos de seguridad ofensiva y no incluye guardrails. No debe desplegarse sin filtrado ante usuarios finales no confiables.
- Riesgo de alucinacion: como cualquier LLM, puede generar informacion tecnica incorrecta sobre vulnerabilidades o exploits; en seguridad, esto puede tener consecuencias graves.
- Sesgos: el entrenamiento se realizo con 774 filas filtradas por un modelo guardia, lo que puede introducir sesgos del profesor y del filtro; no se documentan analisis de sesgo.
- Idioma: solo ingles (`en`); no hay soporte documentado de castellano ni otros idiomas.
- Contexto limitado a 32.768 tokens, validado en serving.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el proposito declarado y la ausencia de guardrails hacen que su uso en produccion abierta sea desaconsejado por el propio autor.
- Superficie de modificacion limitada: solo 20 tensores ajustados; la capacidad general fuera del dominio de seguridad es la del modelo base, no mejorada.
- El recuento de parametros no esta verificado (nota de Hugging Face); las cifras de ~26,4B y ~3,4B provienen de la model card del autor.
- No se publican resultados de benchmarks del modelo ajustado, por lo que no hay evidencia cuantitativa publicada de la retencion de capacidad general tras el splice.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizado GGUF de referencia del base: ggml-org/Inkling-2-Mini-GGUF (mencionado en la model card)
- Profesor off-policy: SC117/Qwen4-35B-A3B-abliterated (mencionado en la model card)
- Filtro de datos: Qwen3Guard-Gen-8B (mencionado en la model card)
