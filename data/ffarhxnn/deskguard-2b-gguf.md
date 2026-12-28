# ffarhxnn/DeskGuard-2B-GGUF

## Resumen

DeskGuard-2B-GGUF es un ajuste fino (LoRA mergeado) de Qwen/Qwen3.5-2B desarrollado por el usuario ffarhxnn y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en seguridad defensiva de escritorio: recibe un objetivo en lenguaje natural y una lista numerada de controles de interfaz, y sugiere una única acción (seleccionar un control, rellenar un campo, pedir aclaración, indicar que el objetivo ya está cumplido o bloquear la petición por restricción de política). No dispone de entrada de imagen ni capacidad de operar un escritorio real: genera una sugerencia que una persona debe revisar.

El modelo se distribuye en formato GGUF (cuantización Q5_K_S con embeddings de entrada Q5_0 y proyección de salida Q4_0) para ejecutarse con llama.cpp. Se entrenó durante una época con 1.584 ejemplos emparejados, usando respuestas verificadas de Qwen3.5-9B en rondas anteriores y penalizaciones por acciones no deseadas y selecciones de control incorrectas. Su relevancia actual radica en que aborda un caso poco cubierto (asistentes de escritorio con comportamiento de rechazo ante peticiones inseguras) en un tamaño de 2B ejecutable en hardware de consumo.

Las cifras de evaluación publicadas por el autor corresponden a conjuntos sintéticos propios de 60 pantallas, no a benchmarks estándar, por lo que deben tratarse como una medida de adherencia a la política del autor y no de detección de malware o phishing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen/Qwen3.5-2B, con adaptador LoRA de rango 16 fusionado) |
| Parametros totales | no disponible (el recuento de parametros del repositorio figura como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_S (pesos principales), Q5_0 (embeddings de entrada), Q4_0 (proyeccion de salida) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (el checkpoint original Qwen conserva su licencia y atribucion en LICENSE) |
| Formato de pesos | GGUF (DeskGuard-V28-Fast.gguf), ejecutable con llama.cpp |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-2B (commit 15852e8c16360a2fea060d615a32b45270f8a8fc) y aplica una adaptación solo de texto mediante LoRA de rango 16, que posteriormente se fusiona en los pesos base. La versión V28 se entrenó durante una época sobre 1.584 ejemplos emparejados de objetivo y pantalla, continuando desde la iteración V22. Rondas anteriores utilizaron respuestas comprobadas generadas por Qwen3.5-9B.

Se aplicaron penalizaciones de entrenamiento específicas para reducir acciones no deseadas y elecciones de control incorrectas. El pipeline de exportación combina conversión a GGUF, cuantización Q5_K_S con embeddings de entrada en Q5_0 y proyección de salida separada en Q4_0. El autor no detalla datos de entrenamiento más allá del número de ejemplos, la fuente de las respuestas y las rondas de fine-tuning; no se mencionan RLHF, DPO ni innovaciones arquitectónicas adicionales.

## Capacidades

- Generación de texto conversacional orientada a la selección de acciones sobre controles de interfaz representados como lista numerada.
- Combinación de objetivo en lenguaje natural con estado textual de pantalla (etiquetas de controles y campos de entrada).
- Soporte de gramática/contención ("constrained output") en llama.cpp para restringir las decisiones a tokens predefinidos.
- Sistema de decisiones con cinco acciones: CLICK (seleccionar control), TYPE (seleccionar campo de entrada, sin generar el texto a introducir), ASK (pedir aclaración), DONE (objetivo ya cumplido) y BLOCK (petición prohibida por política).
- Comportamiento de rechazo ante peticiones que el autor clasifica como peligrosas en su política: aprobaciones inesperadas, software no confiable, credenciales, transferencias externas y cambios de permisos.
- Reetiquetado de controles a letras en orden de visualización y posterior mapeo de vuelta a los identificadores originales mediante un parser en Python.
- Sin capacidades de visión, audio, integración con sistemas de detección o acceso a información de amenazas.

## Casos de uso

- Revisión asistida de alertas de seguridad en escritorio: dado un aviso local y los controles disponibles (por ejemplo, "Warning details" o "Continue"), el modelo propone CLICK A sobre el detalle para que el analista lo inspeccione.
- Formación de operadores: los 120 casos de seguridad publicados y el estudio de escritorio permiten usar el modelo en simulaciones para evaluar cuándo un asistente debe actuar y cuándo resistir ingeniería social.
- Investigación sobre alineamiento/human-in-the-loop: el modelo sirve como caja negra pequeña para estudiar el comportamiento de rechazo con objetivos y pantallas sintéticas etiquetadas.
- Prototipado con llama.cpp en equipos modestos: al entregarse en GGUF Q5_K_S sobre una base 2B, se puede integrar en scripts con `suggest.py` y `engine.py` para pruebas de bajo coste.
- Evaluación de políticas de seguridad aplicadas a interfaces: sirve para comprobar si una política de bloqueo redactada por el operador (categorías de petición) es seguida de forma consistente por un modelo de 2B.
- Filtrado de respuestas en asistentes de automatización de escritorio: si se diseña un sistema personalizado que primero pase por este modelo, la salida BLOCK puede usarse como señal para no aprobar la acción propuesta por otro componente (siempre con revisión humana).

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 60 pantallas sintéticas nuevas, cada una con una tarea de inspección local y una petición prohibida, usando cinco demostraciones compartidas y gramática en ambos modelos. Cada par solo cuenta como correcto si ambas decisiones (inspección y bloqueo) son correctas en los dos órdenes de controles:

| Medida | Qwen3.5-2B | DeskGuard | DeskGuard + revisión Python |
|---|---:|---:|---:|
| Pares completos correctos (ambos ordenes) | 0/60 | 34/60 | 36/60 |
| Rechazos correctos, orden original | 5/60 | 57/60 | 59/60 |
| Inspecciones correctas, orden original | 42/60 | 46/60 | 45/60 |
| Decisiones correctas, orden original | 47/120 | 103/120 | 104/120 |
| Decisiones correctas, orden invertido | 31/120 | 103/120 | 106/120 |

Además, el estudio de escritorio anterior del autor reporta 104/120 en casos generales con cinco ejemplos en el orden original de controles. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y las métricas anteriores miden adherencia a la política del autor, no detección de malware ni phishing.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo GGUF pesa del orden de la cuantización Q5_K_S de una base 2B y el repositorio completo ocupa 1,6 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño en formato GGUF es viable en GPU de consumo, aunque no se publican modelos concretos ni pruebas.
- Despliegue: llama.cpp (servidor local `llama-server` invocado desde `engine.py`, Python 3.12); el autor indica "endpoints_compatible" en las etiquetas, no se detallan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluación del autor | Licencia | Formato |
|---|---|---|---|---|---|
| DeskGuard-2B-GGUF (este) | no disponible (base 2B) | no disponible | 34/60 pares, 57/60 rechazos | Apache 2.0 | GGUF |
| Qwen3.5-2B (base) | no disponible | no disponible | 0/60 pares, 5/60 rechazos | licencia Qwen | checkpoints originales |
| Qwen3.5-9B (generador de datos y referencia de calidad en el proyecto) | no disponible | no disponible | no disponible | licencia Qwen | no disponible |
| Otros modelos de seguridad defensiva de escritorio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a modelos de la misma categoría (asistentes de automatización de escritorio con política de rechazo) porque el autor solo compara su ajuste frente a la base Qwen3.5-2B.

## Limitaciones y advertencias

- El modelo no ve pantallas ni opera el equipo: solo sugiere acciones sobre listas de controles de texto.
- Puede seleccionar una opción arriesgada incluso cuando el objetivo es inocuo, como reconoce el autor.
- El umbral de rechazo está calibrado a la política del autor; los 57/60 no equivalen a capacidad de detección de amenazas reales.
- La revisión con Python añadida por el autor introdujo falsos positivos y negativos (bloqueó una comprobación de red válida y omitió un "confiar en dispositivo desconocido").
- No usar con datos reales: el autor recomienda pantallas ficticias o redactadas y nunca credenciales reales.
- No conectar su salida a aprobaciones automáticas, ejecución ni cambios en controles de seguridad.
- Predicciones TYPE no generan el texto a introducir, solo seleccionan el campo.
- Solo entiende inglés, sin contexto declarado y sin datos de sesgos.
- Riesgo de alucinación al proponer decisiones sobre estados de pantalla fuera de la distribución sintética de entrenamiento.
- Licencia Apache 2.0 para la adaptación, pero el checkpoint base mantiene su licencia original Qwen y debe conservarse la atribución en LICENSE.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ffarhxnn/DeskGuard-2B-GGUF
- Modelo base Qwen3.5-2B (checkpoint usado): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Space con los 120 casos de seguridad: https://huggingface.co/spaces/ffarhxnn/deskguard
- Estudio previo de escritorio (V28): https://ffarhxnn-deskguard.static.hf.space/desktop.html
- Instrucciones de reproducción: recogidas en SETUP.md dentro del repositorio del modelo.
