# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.7e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.7e es una cuantización mixta de precisión ultrabaja (objetivo de 2,7 bits por peso, prefijo oQ2.7e) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario AbusedCookies para Apple Silicon mediante la librería MLX. Se trata de un modelo denso de 52 capas con un codificador de percepción visual ("Glimmer 1.5") y plantilla de chat propia, orientado a tareas de imagen-texto a texto y conversación.

La particularidad de esta build es doble: por un lado, la cuantización agresiva en MLX con precisión mixta (matrices individuales con formatos distintos) que reduce el peso total a 15,51 GB (14,44 GiB); por otro, la aplicación de un adaptador rank-one "abliterado" que modifica el comportamiento de rechazo del modelo base, eliminando o reduciendo negativas ante peticiones. El modelo base queda referenciado como `meta-models/Muse-Glimmer-1.5-30B` y la licencia declarada es Apache 2.0.

Es relevante ahora porque permite ejecutar un modelo de 30B con capacidad visual en hardware Apple Silicon de gama alta (validado en un M5 Max con 128 GB), a costa de una pérdida de precisión y fiabilidad que el propio autor advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepción visual (Glimmer 1.5) |
| Parametros totales | 30B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixed-precision, objetivo oQ2.7e (≈2,7 bits/peso), group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso de Meta) |
| Formato de pesos | MLX safetensors (15,51 GB / 14,44 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas de Meta con un codificador de percepción visual denominado Glimmer 1.5 y una plantilla de chat que soporta niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`) y un modo `direct_answer` que prefija el canal de respuesta sin razonamiento separado. Esta build no incluye el drafter especulativo independiente.

El proceso de construcción parte del checkpoint BF16 original de Meta (revisión `4bc2b4050e`). Sobre él se fusionó un adaptador rank-one revisado de Atomic Chat a escala 1.1, usando la fila residual 32, aplicado a 52 matrices de salida de atención, 52 proyecciones down del feed-forward y el embedding de tokens; la torre de visión y la cabeza de lenguaje separada quedaron excluidas de la edición. Los cambios se calcularon en FP32, se redondearon a BF16 y después se aplicó la cuantización mejorada de oMLX (revisión `ac72c2f80a`), con 128 secuencias de calibración de 512 tokens, group size 64 y un proxy de 4 bits para la pasada de calibración de Muse. Se registraron estadísticas de importancia para 416 proyecciones; una usó el redondeo por defecto sin estadísticas de entrada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el codificador de percepción Glimmer 1.5.
- Modos de razonamiento configurables por petición (`reasoning_effort`: low, medium, high, xhigh) y modo de respuesta directa (`direct_answer: true` o `enable_thinking: false`).
- Soporte de tool calling y function calling (el autor recomienda usar un nivel de esfuerzo nativo para llamadas a herramientas).
- Capacidad de razonamiento multi-paso y uso como agente (con las advertencias de fiabilidad de esta cuantización).
- Capacidades multilingües: no confirmadas en la información disponible.
- Comportamiento "abliterado": el adaptador modifica la conducta de rechazo del modelo base.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint cabe en 15,51 GB de memoria unificada, por lo que puede cargarse en un Mac de gama alta (validado en M5 Max de 128 GB) y usarse como asistente personal sin conexión a servicios en la nube.
- Análisis de imágenes en local: al conservar el codificador visual Glimmer 1.5, permite describir, resumir o extraer información de imágenes en un flujo de trabajo privado, aunque la visión no fue evaluada en esta build.
- Prototipado de agentes con tool calling: la plantilla soporta llamadas a herramientas con niveles de esfuerzo nativos; útil para experimentar con agentes multi-paso en entornos de desarrollo, siempre con aprobación humana antes de acciones consecuentes.
- Investigación sobre cuantización de baja precisión: el paquete incluye informe de calibración (`oq_imatrix_report.json`), detalles de build y checksums, lo que lo convierte en material de estudio para comparar oQ2.7e frente a oQ4e en tareas de razonamiento y seguimiento de instrucciones.
- Evaluación de modificaciones "abliteradas": útil para estudiar el efecto de adaptadores rank-one sobre tasas de rechazo, sesgos y errores confiados en modelos de 30B.
- Generación de texto con control de esfuerzo de razonamiento: el parámetro `reasoning_effort` permite ajustar latencia y profundidad según la tarea (por ejemplo, `low` para respuestas rápidas y `high`/`xhigh` para problemas complejos).
- Chat multimodal de uso personal con contexto corto: el autor recomienda empezar con contexto corto y bajo esfuerzo de razonamiento, adecuado para consultas puntuales sobre imágenes y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta dos pruebas de humo en oMLX sobre Apple M5 Max con 128 GB: generación greedy con esfuerzo bajo que devolvió 391 para 17 × 23 y "Madrid" para la capital de España. Visión, uso de herramientas, contextos largos y tasas de rechazo no fueron evaluados, y los números de evaluación de los autores originales no son transferibles a esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada: 15,51 GB (14,44 GiB) solo de pesos; hay que añadir memoria para el runtime, la caché de contexto y las entradas de imagen.
- Hardware validado: Apple M5 Max con 128 GB de memoria unificada, cargado en oMLX.
- Compatibilidad: exclusivamente Apple Silicon (librería MLX); no es un checkpoint GGUF ni safetensors estándar para GPUs NVIDIA/AMD.
- GPU consumer: no aplica en el sentido habitual; requiere un Mac con chip de la serie M y memoria unificada suficiente (orientativamente 32 GB o más para contexto e imágenes, aunque no se especifica un mínimo oficial).
- Opciones de despliegue: oMLX (recomendado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor sugiere usar esfuerzo de razonamiento bajo y contexto corto para reducir coste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.7e (este) | 30B denso | No disponible | MLX safetensors (2,7 bits) | Apache 2.0 | Abliterado, solo Apple Silicon |
| Muse-Glimmer-1.5-30B (base, Meta) | 30B denso | No disponible | BF16 | Apache 2.0 | Sin modificación de rechazo; referencia de calidad |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Atomic Chat) | 30B denso | No disponible | GGUF | Apache 2.0 | Adaptador rank-one origen; formato GGUF para llama.cpp |
| Versión oQ4e del mismo paquete | 30B denso | No disponible | MLX safetensors (4 bits) | Apache 2.0 | Recomendada por el autor para comparar precisión |

## Limitaciones y advertencias

- La cuantización de muy baja precisión (oQ2.7e) puede degradar la precisión y la capacidad de seguir instrucciones; el autor recomienda comparar con oQ4e antes de confiar en esta versión.
- El adaptador "abliterado" puede reducir rechazos, aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- La sección 1.8 de la política de uso de Meta prohíbe la eliminación intencionada de medidas de seguridad; esta modificación cambia específicamente el comportamiento de rechazo, por lo que debe revisarse antes de usar o redistribuir.
- No hay benchmarks de visión, tool calling, contextos largos ni tasas de rechazo para esta build; solo dos pruebas de humo de texto.
- El modo `direct_answer` puede reducir la precisión en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- Exclusivo para Apple Silicon vía MLX; no es portable a GPUs NVIDIA/AMD sin reconversión.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Requiere aprobación humana antes de que un agente ejecute acciones consecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.7e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador origen (Atomic Chat, GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Plantilla original: `templates/original.jinja` (en el repositorio)
- Informe de calibración: `oq_imatrix_report.json` (en el repositorio)
- Detalles de build: `build.json` (en el repositorio)
- Checksums: `SHA256SUMS` (en el repositorio)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio)
- Política de uso: `USAGE_POLICY.md` (en el repositorio)
