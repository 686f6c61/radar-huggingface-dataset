# iamdipankar/ResolveLM-Qwen3-4B-QLoRA

## Resumen
ResolveLM-Qwen3-4B-QLoRA es un adaptador PEFT (QLoRA) entrenado por el usuario iamdipankar sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo con pesos propios, sino de un conjunto de pesos de adaptador LoRA destinado a un flujo de trabajo de soporte al cliente con llamadas a herramientas, diseñado para emitir una acción estructurada por turno dentro de un entorno simulado de comercio electrónico. El adaptador tiene un tamaño de 132,19 MB y los pesos del modelo base suman 4.055.498.240 parámetros, de los cuales 33.030.144 (0,81 %) son entrenables durante el ajuste.

El entrenamiento se realizó mediante SFT supervisado sobre 3.696 registros sintéticos en inglés con objetivos generados por un experto en reglas, empleando cuantización NF4 con doble cuantización y un máximo de 1.280 tokens de contexto durante el ajuste. Su relevancia actual radica en que demuestra un enfoque reproducible de ajuste eficiente en parámetros en una única GPU de gama de estación de trabajo (AMD Radeon PRO W7900) para especializar un modelo de 4B en tareas de atención al cliente con salida JSON estricta y llamadas a herramientas controladas.

La evaluación del autor en conjuntos sintéticos propios reporta una tasa de éxito de flujo de trabajo de 98/100 en desarrollo y 109/120 en held-out, frente a 32/120 del modelo base en zero-shot y 89/120 de un sistema basado en reglas. Se trata de métricas sobre conjuntos curados sintéticos, no de rendimiento en producción real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA/QLoRA sobre Qwen3-4B-Instruct-2507 (PEFT) |
| Parametros totales | 4.055.498.240 (modelo base) + adaptador de 132,19 MB; 33.030.144 (0,81 %) entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.280 tokens usados durante el ajuste (longitud máxima configurada); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion durante el ajuste; no se indica cuantización publicada de inferencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador propuesto, sujeto a aprobación del propietario; licencia del modelo base Apache 2.0; código fuente MIT) |
| Formato de pesos | safetensors (adaptador PEFT); pesos fusionados/GGUF no verificados |

## Arquitectura y entrenamiento
El adaptador se construye sobre el transformer denso Qwen3-4B-Instruct-2507 y añade módulos LoRA (r=16, alpha=32, dropout=0.05) en las proyecciones de atención y MLP. Durante el ajuste se aplicó cuantización NF4 con doble cuantización y cómputo en FP16, con pérdida calculada únicamente sobre las completions (prompt y padding enmascarados). Se usó AdamW con scheduler coseno, tasa de aprendizaje 2e-4, semilla 42, 2 épocas, 462 pasos de optimizador, batch efectivo 16 y longitud máxima de 1.280 tokens.

Los datos consisten en 3.696 registros sintéticos de SFT en inglés, con 471 de validación, generados con objetivos determinados por un experto en reglas. El ajuste se ejecutó en una AMD Radeon PRO W7900 bajo Windows con ROCm (torch 2.9.1+rocm7.2.1, transformers 5.27.1, peft 0.22.0), con un pico de VRAM asignada por PyTorch de 8,35 GB, 82 minutos de duración y una pérdida media de entrenamiento de 0,033573 (validación adicional final de 0,011077). No se reporta entrenamiento con RLHF ni DPO.

## Capacidades
- Generación de texto en inglés con salida estructurada JSON estricta (311/311 válidos en la evaluación held-out).
- Llamadas a herramientas (tool calling) y generación de argumentos para las mismas (113/120 en cada métrica evaluada).
- Emisión de una única acción estructurada por turno (tool_call con nombre y argumentos), integrable en un runtime de agentes.
- Seguimiento de estado de petición (120/120) y estado de ticket (118/120), así como generación de propuestas (119/120).
- Detección heurística de afirmaciones falsas (0/120 falsas afirmaciones en held-out).
- Soporte de conversaciones multi-turno en el marco de un flujo de soporte al cliente simulado.
- Capacidad de razonamiento de pasos múltiples limitada al esquema de acciones del runtime ResolveAI.
- No se reportan capacidades de visión ni de audio.

## Casos de uso
- Atención al cliente automatizada en comercio electrónico simulado: el adaptador emite una acción JSON por turno (por ejemplo, `{"action":"tool_call","name":"check_eligibility","arguments":{"order_id":"ORD-1001","action":"cancel"}}`), lo que permite integrar la lógica de negocio detrás de validación en servidor sin ejecutar directamente la salida generada.
- Enrutado de peticiones con llamadas a herramientas: la alta tasa de validez JSON estricta (311/311) lo hace adecuado como capa de generación de argumentos en pipelines de agentes donde el backend valida y ejecuta las herramientas.
- Gestión de estado de tickets y peticiones: el seguimiento consistente de estado (120/120 y 118/120) permite mantener el contexto de un caso a lo largo de varios turnos en un bucle de agente.
- Prototipado de flujos de soporte con confirmaciones: el adaptador puede generar propuestas de acción (119/120) que pasan por confirmación del usuario antes de ejecutarse, reduciendo el riesgo de acciones no autorizadas.
- Investigación sobre ajuste eficiente con QLoRA: reproducible en una única GPU AMD con ROCm, sirve como referencia de receta de ajuste de un modelo de 4B en menos de 90 minutos y 8,35 GB de VRAM pico.
- Evaluación de agentes en entornos sintéticos: permite comparar estrategias (zero-shot, few-shot, reglas frente a adaptador) sobre un banco de pruebas controlado de 120 casos held-out.
- Filtrado de afirmaciones no sustentadas en soporte: la heurística de detección de afirmaciones falsas (0/120) ofrece una señal complementaria para revisión humana en flujos preproducción.

## Benchmarks y rendimiento
Evaluación sobre conjunto held-out de 120 casos sintéticos y conjunto de desarrollo de 100 casos, según la model card del autor:

| Metrica | ResolveLM (adaptador) | Qwen3-4B zero-shot | Qwen3-4B three-shot | Reglas |
|---|---|---|---|---|
| Éxito de flujo de trabajo (desarrollo) | 98/100 | no disponible | no disponible | 89/120 (held-out) |
| Éxito de flujo de trabajo (held-out) | 109/120 (IC Wilson 95 %: 84–95 %) | 32/120 | 63/120 | 89/120 |
| JSON estricto | 311/311 | no disponible | no disponible | no disponible |
| Tool y argumentos | 113/120 cada uno | no disponible | no disponible | no disponible |
| Estado de petición | 120/120 | no disponible | no disponible | no disponible |
| Estado de ticket | 118/120 | no disponible | no disponible | no disponible |
| Propuestas | 119/120 | no disponible | no disponible | no disponible |
| Falso reclamo (heurística) | 0/120 | no disponible | no disponible | no disponible |
| Mediana de generación | 2,638 s | no disponible | no disponible | no disponible |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores corresponden a un banco sintético curado específico de la tarea y no deben interpretarse como rendimiento en producción real.

## Requisitos de hardware
- VRAM en inferencia: el ajuste consumió 8,35 GB pico en FP16+NF4; el adaptador pesa 132,19 MB. No se publica una medición de inferencia, pero con pesos base en FP16 de un modelo de 4B se estiman del orden de 8–10 GB, y en cuantizaciones de 4 bits del orden de 3–4 GB (estimación aproximada, no verificada por el autor).
- GPU recomendadas: AMD Radeon PRO W7900 (usada en el entrenamiento con ROCm); no se reportan pruebas en NVIDIA. Alternativas plausibles por tamaño serían RTX 4090, RTX A6000, A100 o H100, aunque no hay datos de rendimiento publicados.
- Compatibilidad con GPU de consumo: el adaptador por sí solo cabría en cualquier GPU moderna (132 MB), pero requiere el modelo base de 4B; en GPU de consumo con cuantización de 4 bits es probable que quepa en tarjetas de 8 GB o más (estimación no verificada).
- Opciones de despliegue: el backend de referencia es `TransformersBackend` de ResolveAI (`RESOLVEAI_BACKEND=transformers`, `RESOLVEAI_MODEL_ID=Qwen/Qwen3-4B-Instruct-2507`, `RESOLVEAI_ADAPTER_PATH`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el autor indica que la versión fusionada o en GGUF no está verificada.
- Latencia: mediana de generación de 2,638 s por caso en la evaluación del autor, sobre el entorno de entrenamiento. Throughput no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResolveLM-Qwen3-4B-QLoRA | Adaptador de 132 MB sobre base de 4,06 B | 1.280 en ajuste | 109/120 held-out en banco sintético propio | Apache-2.0 (sujeto a aprobación) | Adaptador en Hub; demo no disponible |
| Qwen3-4B-Instruct-2507 (zero-shot) | 4,06 B | nativo del base | 32/120 en el mismo banco | Apache 2.0 | Modelo base público |
| Qwen3-4B-Instruct-2507 (three-shot) | 4,06 B | nativo del base | 63/120 en el mismo banco | Apache 2.0 | Modelo base público |
| Sistema basado en reglas (comparador del autor) | Reglas expertas | no aplica | 89/120 en el mismo banco | MIT (código) | Código fuente en ResolveAI |

No se dispone de comparaciones públicas con adaptadores LoRA de terceros en la misma tarea; los únicos comparadores documentados son el modelo base y el sistema de reglas del propio autor.

## Limitaciones y advertencias
- Datos sintéticos en inglés, curados con asistencia de IA y con sesgo del experto en reglas: las métricas no extrapolan a tráfico real de clientes.
- Evaluación limitada a un banco propio de 120 casos held-out y 100 de desarrollo, con posible solapamiento de plantillas; los intervalos de confianza amplios (84–95 %) impiden conclusiones firmes.
- Intención ambigua, escalados, peticiones repetidas, contexto de confirmación y resistencia a inyecciones se describen como imperfectos.
- Se detectó un caso en desarrollo con confirmación fabricada; cero banderas en test no garantiza ausencia de falsas confirmaciones en producción.
- No debe usarse en producción ni en operaciones sensibles según el propio autor; no se ejecutó validación de pesos fusionados, GGUF ni versión alojada en Hub.
- No se recomienda ejecutar el JSON generado directamente: requiere validación de herramientas y confirmaciones en servidor.
- Licencia del adaptador propuesta como Apache-2.0 pero sujeta a aprobación del propietario; conviene verificar los términos del checkpoint base exacto y conservar avisos de atribución. La licencia MIT del código fuente es separada.
- El hash de revisión exacto del modelo base entrenado no fue registrado, lo que dificulta reproducir el ajuste sobre una versión concreta.

## Enlaces
- Hugging Face: https://huggingface.co/iamdipankar/ResolveLM-Qwen3-4B-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Código fuente ResolveAI: https://github.com/dipankar-datasci/ResolveAI
