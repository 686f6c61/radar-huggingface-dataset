# chandranarvind/qwen3-1.7b-call-analyst

## Resumen
Qwen3-1.7B call analyst es un adaptador LoRA sobre el modelo base Qwen3-1.7B desarrollado por el usuario chandranarvind. Su funcion es leer la transcripcion de una llamada de atencion al cliente y devolver, en una sola pasada, ocho campos analiticos en formato JSON: intencion, sentimiento al inicio y al final, si el caso se resolvio y cuatro comprobaciones de calidad (saludo, verificacion de identidad, empatia y aviso de cumplimiento normativo).

El entrenamiento se realizo mediante destilacion en caja negra: 1.400 llamadas sinteticas etiquetadas con Claude Haiku 5.5 y ajuste supervisado con QLoRA usando Unsloth. La accuracy media sobre los ocho campos pasa de 0,40 (modelo sin entrenar) a 0,90 tras el ajuste, con un tiempo de 0,82 segundos por llamada en una GPU T4 y un 100 % de salidas JSON validas.

Es relevante porque demuestra que una tarea de analitica conversacional con campos de juicio y clases desbalanceadas se puede resolver con un modelo de 1.700 millones de parametros en hardware modesto, lo que permite desplegar en local un analizador de llamadas privado y rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste mediante adaptador LoRA |
| Parametros totales | 1.700 millones en el modelo base (el adaptador LoRA usa rank 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento |
| Tipos de cuantizacion | 4-bit (carga en 4-bit durante el entrenamiento con QLoRA) |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | unsloth/Qwen3-1.7B |
| Tamano del repositorio | 0,1 GB aprox. |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre el transformer decoder-only Qwen3 de 1,7 mil millones de parametros. El ajuste se realizo con QLoRA mediante Unsloth: rank 16, alpha 16, dropout 0, modulos objetivo todas las proyecciones de atencion y MLP (q, k, v, o, gate, up, down), 2 epocas, learning rate 2e-4 con 10 pasos de warmup, tamano de batch efectivo de 8 (2 por dispositivo x 4 de acumulacion de gradientes), longitud maxima de secuencia 2.048 y funcion de perdida calculada solo sobre la respuesta del asistente. El entrenamiento completo duro 27 minutos en una unica GPU T4.

Los datos son 1.400 llamadas sinteticas de soporte (alrededor de 515 palabras cada una) generadas a partir de una rejilla de escenarios que combina intencion, estado de animo del cliente, resultado y comportamiento del agente, y etiquetadas por Claude Haiku 5.5 mediante destilacion en caja negra. No se aplico RLHF ni DPO. Como innovacion a destacar, el autor comprobo que la destilacion de una justificacion previa a las etiquetas empeora el resultado en 1,7B (0,88 frente a 0,90) y casi triplica el tiempo por llamada, y que ampliar a Qwen3-4B no aporta mejora significativa (0,89 frente a 0,90) a cambio de duplicar la latencia.

## Capacidades
- Generacion de texto estructurado: devuelve un objeto JSON con las ocho claves solicitadas en una sola pasada.
- Clasificacion de intencion en 10 categorias: billing_dispute, cancel_service, refund_request, technical_issue, plan_upgrade, address_change, payment_failed, delivery_status, account_locked y general_inquiry.
- Analisis de sentimiento al inicio y al final de la llamada (positive, neutral, negative).
- Deteccion de resolucion del incidente (resolved, booleano).
- Comprobaciones QA automaticas: greeting, verification, empathy y compliance_disclosure (booleanos).
- Soporte de tool calling / function calling: no disponible de forma especifica; la salida estructurada se obtiene por prompt y plantilla de chat.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste esta disenado para una unica pasada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: el modelo recomienda ejecutarse con las etiquetas think desactivadas (enable_thinking=False) y decodificacion greedy.

## Casos de uso
- Etiquetado masivo de transcripciones de call center: el modelo procesa cada llamada en 0,82 s en T4 y devuelve los ocho campos en JSON, util para enrutar llamadas, construir informes agregados y auditar agentes.
- Control de calidad de agentes humanos: las claves booleans greeting, verification, empathy y compliance_disclosure permiten generar informes automaticos de adherencia a guiones y detectar incumplimientos de divulgacion.
- Analisis de sentimiento en atencion al cliente: comparar sentiment_start y sentiment_end permite identificar interacciones que empeoran durante la llamada y priorizar revision manual.
- Deteccion de intencion para enrutado post-llamada: clasificar las 10 categorias de intent permitiria redirigir tickets o alimentar dashboards operativos.
- Prototipado de analitica conversacional interna: el adaptador sirve como referencia reproducible (entrenamiento en 27 min en T4) para construir un analizador de produccion sin depender de APIs externas.
- Medicion de resolucion de casos: el campo resolved puede combinarse con datos de CRM para evaluar el impacto real de los agentes.
- Retroalimentacion de equipos de formacion: las etiquetas de empatia, verificacion y divulgacion sirven para generar informes individuales por agente.

## Benchmarks y rendimiento
Resultados sobre 100 llamadas de test reservadas y adjudicadas. El conjunto se estratifico por intencion previa a la adjudicacion, y las etiquetas gold se construyeron con las etiquetas de Claude Haiku 5.5, las intenciones del escenario y el arbitraje de Claude Sonnet 5.5 en cada desacuerdo.

| Modelo | Media de 8 campos | Intent | Intent macro-F1 | Verification | Empathy | Compliance | s/llamada (T4) |
|---|---|---|---|---|---|---|---|
| Qwen3-1.7B, sin entrenar | 0,40 | 0,61 | 0,595 | 0,47 | 0,44 | 0,12 | 0,91 |
| Este modelo (solo etiquetas) | 0,90 | 0,89 | 0,87 | 0,82 | 0,92 | 0,89 | 0,82 |
| 1.7B entrenado con justificacion y etiquetas | 0,88 | 0,84 | 0,779 | 0,77 | 0,90 | 0,87 | 2,22 |
| Qwen3-4B, misma receta | 0,89 | 0,90 | 0,878 | 0,79 | 0,87 | 0,90 | 1,69 |

Otros campos de este modelo: sentiment_start 0,86, sentiment_end 0,91, resolved 0,94, greeting 0,98; JSON valido 100 %.

## Requisitos de hardware
- VRAM estimada: el adaptador se carga en 4-bit sobre Qwen3-1.7B; el repositorio ocupa 0,1 GB, aunque el modelo base requiere memoria adicional. La carga de 4 bits esta pensada para GPU de gama media; con cuantizacion GGUF puede ejecutarse en CPU o GPUs lentas, aunque no se detallan cifras.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en una unica NVIDIA T4 con 0,82 s por llamada.
- GPU de consumo: cabe en consumer GPU como RTX 3060 o superiores; no disponible la cifra exacta de VRAM por cuantizacion.
- Opciones de despliegue: stacks basados en Unsloth/PEFT para cargar el adaptador; tambien es posible convertir el modelo a otros formatos (vLLM, llama.cpp, Ollama) si se fusiona el adaptador con el base, aunque el autor no documenta estos flujos.
- Latencia y throughput: 0,82 s por llamada en T4 con cuantizacion 4-bit; el tiempo total incluye la generacion completa del JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy media (8 campos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandranarvind/qwen3-1.7b-call-analyst | 1,7B (LoRA) | 2.048 | 0,90 | apache-2.0 | Hugging Face |
| Qwen3-1.7B sin entrenar | 1,7B | no disponible | 0,40 | apache-2.0 | Hugging Face |
| Qwen3-4B, misma receta | 4B | mismo pipeline | 0,89 | apache-2.0 | no disponible publicamente |
| 1.7B con justificacion + etiquetas | 1,7B (LoRA) | 2.048 | 0,88 | apache-2.0 | no disponible publicamente |

## Limitaciones y advertencias
- Sesgos y dominio: entrenado y evaluado sobre llamadas sinteticas generadas por Claude Haiku; las llamadas reales incluyen solapamiento de voces, errores de ASR y esperas largas, por lo que la accuracy en transcripciones reales sera inferior.
- Verificacion de identidad es el campo mas dificil, con 0,82 de accuracy.
- Alucinacion: aunque el 100 % de salidas son JSON validos, los valores booleanos o de intencion pueden ser incorrectos en casos ambiguos; se recomienda validar con transcripciones propias antes de produccion.
- Idioma: solo ingles; cualquier transcripcion en otro idioma queda fuera del alcance del ajuste.
- Contexto: las secuencias de entrenamiento se limitaron a 2.048 tokens, por lo que transcripciones mas largas pueden requerir truncado o particionado.
- Licencia: apache-2.0, lo que permite uso comercial, pero el modelo no ha sido validado por el autor en produccion.
- El modelo requiere la plantilla de chat con las etiquetas think desactivadas y decodificacion greedy para reproducir los resultados publicados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/chandranarvind/qwen3-1.7b-call-analyst
- Dataset de entrenamiento y test: https://huggingface.co/datasets/chandranarvind/synthetic-support-calls
- Repositorio con codigo, pipeline de datos y harness de evaluacion: https://github.com/chandranarvind/call-analytics-slm
- Modelo con la misma receta en otra tarea: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
