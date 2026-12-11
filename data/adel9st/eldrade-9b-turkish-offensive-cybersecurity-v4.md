# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v4

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v4 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st, orientado a tareas de ciberseguridad ofensiva con enfasis en el idioma turco. El modelo parte de una arquitectura transformer densa de aproximadamente 9.400 millones de parametros y hereda las capacidades multimodales (image-text-to-text) y de razonamiento del modelo Qwen3.5 original, sobre las que se ha realizado un entrenamiento adicional especializado en red-team, pentesting y auditoria de codigo.

El modelo se distribuye bajo licencia Apache 2.0 pero con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones adicionales antes de descargar los pesos. Su publicacion es reciente (diciembre de 2026) y su adopcion es todavia muy limitada (39 descargas, 0 likes en el momento de la consulta), por lo que debe considerarse un artefacto experimental mas que un modelo consolidado.

Su relevancia radica en la combinacion poco habitual de tres factores: un tamano de 9B manejable en hardware de gama alta de consumo, especializacion en dominios de seguridad ofensiva y soporte nativo para turco e ingles. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica detallada limita seriamente cualquier evaluacion rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5, tarea image-text-to-text) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en el repositorio; cuantizaciones concretas no detalladas |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 (con acceso restringido/gated en Hugging Face) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer denso de la familia Qwen3.5 con capacidades multimodales (procesa imagen y texto como entrada y genera texto). Las etiquetas del repositorio indican soporte de razonamiento explicito (modo thinking mediante etiquetas think), tool calling y generacion conversacional. El ajuste fino se ha orientado a dominios de ciberseguridad ofensiva y en lengua turca, segun reflejan las etiquetas "turkish-cybersecurity", "red-team", "offensive-security", "pentesting" y "code-audit".

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas propias del fine-tune mas alla de las heredadas del modelo base. El repositorio incluye referencias a "moonbringer" y "eldrade" como identificadores del linaje o proyecto, sin mas detalle tecnico disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y turco.
- Razonamiento explicito mediante modo thinking (etiquetas think).
- Soporte de tool calling / function calling, segun etiquetas del repositorio.
- Capacidades multimodales de entrada: procesamiento de imagen y texto (image-text-to-text).
- Generacion y auditoria de codigo, con enfasis en contextos de seguridad (code-audit).
- Asistencia en tareas de red-team, pentesting y seguridad ofensiva.
- Compatibilidad declarada con endpoints y con despliegue via Ollama (etiqueta "ollama").
- Capacidades multilingues limitadas a ingles y turco.

## Casos de uso

- Auditoria de codigo de seguridad: el modelo puede revisar fragmentos de codigo en busca de vulnerabilidades comunes (inyeccion, desbordamientos, malas practicas criptograficas) y proponer correcciones, aprovechando su especializacion en code-audit.
- Formacion en red-team: uso en entornos controlados de laboratorio para generar escenarios de ataque, explicar tecnicas de pentesting y simular conversaciones de analisis ofensivo en turco e ingles.
- Asistencia a analistas de seguridad en turco: redaccion y traduccion de informes tecnicos de vulnerabilidades, ya que el modelo cubre especificamente el turco, idioma poco representado en modelos especializados en seguridad.
- Generacion de pruebas de concepto (PoC) educativas: creacion de scripts y explicaciones de exploits en entornos de formacion con aislamiento, siempre bajo supervision humana y marcos legales.
- Automatizacion de triaje de hallazgos: integracion via tool calling en pipelines que clasifican alertas de escaneo y generan resumenes tecnicos multi-turno.
- Analisis de capturas o diagramas de red: gracias a su capacidad image-text-to-text, puede interpretar imagenes de topologias o pantallas y comentarlas en contexto de seguridad.
- Despliegue local en laboratorio: al ofrecer pesos GGUF y compatibilidad con Ollama, puede ejecutarse en estaciones de trabajo con GPU de consumo para pruebas sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19-20 GB solo para pesos, mas overhead de contexto (entorno a 22-26 GB en la practica).
- Cuantizacion GGUF: en Q8 ronda los 10 GB; en Q4_K_M aproximadamente 5,5-6 GB, lo que permite ejecucion en GPU de consumo.
- GPU recomendadas: A100 40GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o Q8; RTX 3090/4080 (16-24 GB) para cuantizaciones Q8/Q6.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090 o 4070 Ti Super con cuantizacion Q4/Q5; en GPUs de 8-12 GB solo con cuantizaciones agresivas (Q4 o inferiores) y contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama (por los pesos GGUF y la etiqueta ollama), vLLM y TGI previsiblemente compatibles al derivar de Qwen3.5, aunque no se confirma explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v4 | ~9,4B | no disponible | Ciberseguridad ofensiva, turco/ingles | Apache 2.0 (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Proposito general, multimodal | Apache 2.0 | Hugging Face, abierto |
| Modelos de seguridad ofensiva de 7-8B (genericos) | 7-8B | variable | Red-team / pentesting | variable | variable |
| Modelos multilingues de 9-13B de proposito general | 9-13B | variable | Proposito general | variable | variable |

La comparativa cuantitativa no es posible por la ausencia de benchmarks publicados del modelo Eldrade. Frente al Qwen3.5-9B base, la diferencia principal es la especializacion en seguridad y turco, a costa de un acceso restringido y de un riesgo mayor de comportamiento sesgado hacia lo ofensivo.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni de calidad en tareas de seguridad.
- Riesgo elevado de alucinacion en contenido tecnico de seguridad (CVE, exploits, APIs), agravado por la especializacion y la falta de validacion.
- Sesgo de dominio: el ajuste ofensivo puede producir respuestas que favorezcan tecnicas de ataque sin las salvaguardas adecuadas; requiere uso en entornos controlados y con supervision.
- Idiomas limitados a ingles y turco; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones adicionales del acceso gated deben revisarse antes de desplegar.
- Adopcion muy baja (39 descargas) y sin validacion de la comunidad: no recomendable como dependencia critica en produccion.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones o documentos largos sin verificacion empirica.
- El modelo base Qwen3.5-9B puede tener sus propias limitaciones y sesgos heredados, no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
