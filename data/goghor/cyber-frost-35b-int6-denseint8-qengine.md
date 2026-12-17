# Goghor/Cyber-Frost-35B-INT6-DenseINT8-QEngine

## Resumen

Cyber-Frost-35B-INT6-DenseINT8-QEngine es un checkpoint cuantizado en INT6 de Cyber-Frost-35B, un fine-tune orientado a ciberseguridad derivado de Qwen/Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun el nombre del modelo base). El autor del fine-tune original es Blackfrost-AI, y esta conversion a QEngine la publica el usuario Goghor. El modelo combina una modificacion de pesos de dominio nativo en BF16 (DWM) con un proceso denominado Zero-Gemini xhigh Cyber-Heal.

La relevancia de esta publicacion es fundamentalmente de infraestructura: el checkpoint solo funciona sobre QEngine, un motor de inferencia alternativo a los habituales (llama.cpp, vLLM, TGI), y el autor reporta metricas de rendimiento muy altas en un sistema de consumo (Ryzen 9 5950X, 64 GB DDR4-3200 y 2x RTX 3090 a 285 W), con velocidades de decodificacion de entre 456 y 1057 tokens por segundo segun el tipo de salida y prefill de ~9.500-9.600 tokens por segundo con prompts de 16K y 32K.

El repo pesa 94,4 GB en formato safetensors, lo que refleja el esquema de cuantizacion mixta INT6 con capas densas en INT8. La licencia declarada es Apache 2.0. No hay informacion publicada sobre idiomas soportados ni sobre el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (el autor reporta prefill con prompts de 16K y 32K) |
| Tipos de cuantizacion | INT6 con capas densas en INT8 (DenseINT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato QEngine) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 35B parametros totales y 3B activos por token. Sobre esa base, Blackfrost-AI aplica un fine-tune de dominio en ciberseguridad mediante dos tecnicas denominadas "Native BF16 Domain Weight Modified (DWM)" y "Zero-Gemini xhigh Cyber-Heal"; la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La publicacion de Goghor es una conversion del fine-tune a un esquema de cuantizacion INT6 con capas densas en INT8, empaquetada para el motor QEngine. No se documenta el metodo de cuantizacion (calibracion, granularidad por canal o por grupo) ni el proceso de conversion. El autor reporta una divergencia KL (KLD) media de 0,0559 y una tasa de acuerdo top-1 del 90,83 % frente a la referencia, lo que cuantifica la perdida de fidelidad introducida por la cuantizacion.

## Capacidades

- Generacion de texto en modo prosa, codigo, JSON y salida estructurada (el autor reporta velocidades diferenciadas para cada modo).
- Razonamiento con modo "thinking" desactivable (las mediciones se realizan con thinking off, lo que implica que el modelo soporta un modo de razonamiento activable).
- Especializacion declarada en ciberseguridad, heredada del fine-tune Cyber-Frost-35B.
- Salida estructurada y JSON, util para pipelines que requieren respuestas parseables.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de vulnerabilidades y triaje de alertas de seguridad: el fine-tune de dominio en ciberseguridad permite clasificar y priorizar hallazgos de escaneo, y el modo JSON facilita integrar la salida en un SIEM o en un pipeline de ticketing.
- Generacion de reglas de deteccion (Sigma, YARA, Suricata): el modelo puede redactar reglas a partir de descripciones de amenazas, aprovechando el modo estructurado para mantener el formato esperado por las herramientas de deteccion.
- Asistente de respuesta a incidentes: con prompts de hasta 32K tokens (segun los datos de prefill del autor) puede procesar logs extensos y resumir cronologias de ataque en un unico contexto.
- Revision de codigo orientada a seguridad: el modo Code del modelo (939,4 t/s en el hardware de referencia) permite analizar repositorios y senalar patrones inseguros en pipelines de CI/CD.
- Extraccion estructurada de indicadores de compromiso (IOC): el modo JSON (685,1 t/s) hace viable procesar grandes volumenes de texto no estructurado y devolver entidades normalizadas.
- Despliegue en estaciones de trabajo con GPU de consumo: al ejecutarse sobre QEngine con 2x RTX 3090 y 64 GB de RAM del sistema, es adecuado para entornos on-premise donde no se permite enviar datos de seguridad a la nube.
- Evaluacion comparativa de cuantizacion: la metrica KLD de 0,0559 y el 90,83 % de acuerdo top-1 permiten usar este checkpoint como referencia para medir el impacto de INT6 frente a BF16 en tareas de dominio.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un sistema Ryzen 9 5950X, 64 GB DDR4-3200 CL16 y 2x RTX 3090 a 285 W, con decodificacion greedy y thinking desactivado:

| Metrica | Valor |
|---|---:|
| Decode estructurado (t/s) | 1057,7 |
| Decode prosa (t/s) | 456,8 |
| Decode codigo (t/s) | 939,4 |
| Decode JSON (t/s) | 685,1 |
| Prefill 16K (t/s) | 9513,9 |
| Prefill 32K (t/s) | 9639,6 |
| KLD media | 0,0559 |
| Acuerdo top-1 | 90,83 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 94,4 GB en safetensors, pero el autor no detalla el reparto entre VRAM y RAM del sistema; las mediciones se hicieron con 2x RTX 3090 (48 GB de VRAM en total) y 64 GB de RAM, lo que sugiere descarga parcial de capas a memoria del sistema.
- GPU recomendadas: el autor valida 2x RTX 3090 a 285 W. No hay datos para A100, H100 u otras GPU de datacenter.
- GPU de consumo: si, cabe en un sistema con 2x RTX 3090 y 64 GB de RAM del sistema; no hay datos para una sola GPU de consumo.
- Opciones de despliegue: exclusivamente QEngine (https://github.com/bpx03/QEngine). El autor indica explicitamente que "runs only on QEngine"; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 456,8 t/s (prosa) a 1057,7 t/s (estructurado); prefill de ~9.500-9.600 t/s con prompts de 16K y 32K en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-INT6-DenseINT8-QEngine | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Solo QEngine | Hugging Face (19 descargas) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nombre) | no disponible | no disponible en la informacion | Estandar (no especificado) | Hugging Face |
| Cyber-Frost-35B (original) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible en la informacion | Estandar (BF16) | Hugging Face (Blackfrost-AI) |

Los tres comparten la misma base arquitectonica; la diferencia principal es el fine-tune de ciberseguridad (Cyber-Frost-35B) y la cuantizacion INT6 empaquetada para QEngine (esta version). No se dispone de datos de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Dependencia total de QEngine: el checkpoint no carga en vLLM, llama.cpp, Ollama, TGI ni transformers estandar, lo que limita su portabilidad y su integracion en infraestructura existente.
- Perdida de fidelidad por cuantizacion: KLD media de 0,0559 y 90,83 % de acuerdo top-1 implican que aproximadamente 1 de cada 10 tokens de mayor probabilidad difiere respecto a la referencia; en tareas sensibles de seguridad conviene validar las salidas.
- Recuento de parametros no verificado: el tamano de 35B/3B proviene del nombre del modelo y no de un recuento oficial; no deben inferirse requisitos de VRAM a partir de el.
- Modelo de dominio muy especifico: el fine-tune en ciberseguridad puede degradar el rendimiento en tareas generales respecto al Qwen4-35B-A3B original; no hay benchmarks que lo confirmen.
- Idiomas no documentados: no se especifica que idiomas soporta ni su calidad fuera del ingles.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de robustez frente a prompts adversarios; en un dominio como ciberseguridad, las alucinaciones en reglas de deteccion o CVE pueden tener consecuencias operativas.
- Licencia Apache 2.0 declarada en el repo, pero no se especifican las condiciones del fine-tune original ni del modelo base; conviene verificar los terminos de Qwen4-35B-A3B antes de uso comercial.
- Adopcion muy baja: 19 descargas y 0 likes en el momento de la consulta, sin pipeline definido ni documentacion de evaluacion, lo que indica que no es un checkpoint ampliamente validado.
- La fecha de creacion del repo (2026-12-14) y la ausencia de informacion sobre el modelo base Qwen4-35B-A3B impiden verificar la procedencia exacta de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Goghor/Cyber-Frost-35B-INT6-DenseINT8-QEngine
- Modelo original: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QEngine: https://github.com/bpx03/QEngine
