# musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim

## Resumen

Gemma-4-31B-JP-Vanilla-chan-v4-Slim es un derivado del modelo Gemma 4 de Google, afinado por el usuario musashi2026 para japonés e inglés con orientación a rol y escritura creativa. Parte de `musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4` (30,47B parámetros), que a su vez se basa en `google/gemma-4-31B-it`.

La principal característica de esta variante "Slim" es la poda no uniforme de las capas FFN por sensibilidad, que reduce el modelo de 30,47B a 24,52B parámetros sin tocar la estructura de atención ni el vocabulario de 140.768 tokens. Tras la poda se aplica destilación de distribución de salida y destilación on-policy desde el modelo padre de 30,47B para recuperar capacidades.

Su relevancia radica en que permite ejecutar un modelo de 24,52B en BF16 en equipos con 64 GiB de memoria unificada (Apple Silicon) o servir como padre para LoRA personalizadas que después se cuantizan a GGUF de 12 GB con contexto de 16K, algo poco habitual en modelos de este tamaño con arquitectura híbrida de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 60 capas: 44 capas SWA, 6 capas KDA (atención lineal) y 10 capas Global con K≠V (9 de ellas con puerta de salida); FFN de anchura no uniforme por capa |
| Parametros totales | 24.522.549.692 (24,52B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K (objetivo declarado de ejecución en GPU de 12 GB; no se especifica el máximo nativo) |
| Tipos de cuantizacion | BF16 como formato principal; cuantizaciones GGUF publicadas en repositorio hermano (24GB / 16GB / 12GB, con receta Q4_K_M e imatrix para la versión de 12 GB) |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (45,68 GiB, dividido en 10 shards) |

## Arquitectura y entrenamiento

El modelo conserva íntegra la arquitectura de atención del padre: 60 capas con 44 de ventana deslizante (SWA), 6 capas KDA de atención lineal distribuida y 10 capas de atención global con K≠V, de las cuales 9 incluyen puerta de salida. La dimensión oculta es `hidden=5376` y el vocabulario es de 140.768 tokens, sin poda de vocabulario pese a la etiqueta `vocab-pruned` del Hub. La innovación de esta versión es la poda no uniforme de la FFN: las capas intermedias con mayor impacto en conocimiento base (L22..L42) conservan anchuras de hasta 21.248, mientras que las de menor impacto bajan hasta ~10.240, con una media de 15.360 y anchura definida en `text_config.per_layer_intermediate_sizes`. Los módulos de atención, KDA y puerta de salida no se podan.

Tras la poda se realiza una fase de recuperación mediante destilación de distribución de logits usando el modelo de 30,47B como profesor, complementada con destilación on-policy en la que el profesor corrige las generaciones del estudiante. Según la model card, este proceso revierte degradaciones en comprensión de textos largos, inglés y conocimiento base, así como bucles de repetición durante la inferencia. El modelo está marcado como "abliterated" y "uncensored" por el autor, lo que implica una modificación deliberada de los mecanismos de rechazo; no se documentan detalles técnicos del procedimiento de abliteración.

## Capacidades

- Generación de texto conversacional en japonés e inglés con contexto de 16K.
- Escritura creativa y roleplay de múltiples turnos (validado en 24 turnos continuos en 12 escenarios según la model card).
- Comprensión de textos largos con lectura de intenciones implícitas entre líneas.
- Mantenimiento de ficha de personaje en contextos extensos de 16K.
- Generación de JSON estructurado e integración de hechos actualizados dentro del contexto.
- Capacidad multimodal etiquetada como `image-text-to-text` en el Hub, aunque la model card describe el modelo de esta variante como texto únicamente.
- Compatibilidad con endpoints estándar del Hub (`endpoints_compatible`).
- Fine-tuning con LoRA/PEFT sobre capas no KDA, con soporte explícito para congelar KDA y puertas de salida.
- Modo "uncensored" con tasas de rechazo bajas declaradas por el autor.

## Casos de uso

- Roleplay y ficción interactiva en japonés: el modelo está ajustado específicamente para conversaciones multi-turno con ficha de personaje, con capacidad validada de mantener la caracterización a lo largo de 24 turnos consecutivos sobre 16K de contexto.
- Fine-tuning de personajes personalizados mediante LoRA: el repositorio incluye scripts de carga y una configuración PEFT documentada con congelado de las 6 capas KDA y las 9 puertas de salida, lo que permite entrenar LoRA sin degradar conocimiento base para después mergear y cuantizar a GGUF de 12 GB.
- Generación de texto creativo en japonés en local para autores y guionistas: el tamaño de 24,52B en BF16 cabe en 64 GiB de memoria unificada de Apple Silicon, permitiendo escribir sin enviar textos a servicios en la nube.
- Asistente de conversación bilingüe ja/en de baja latencia: al ser un modelo denso (no MoE) de 24,52B y con contexto efectivo de 16K, ofrece latencias predecibles para chatbots de atención al cliente en japonés que requieran manejar historiales largos.
- Procesamiento de documentos largos en japonés con extracción de estructura: la validación en tareas de JSON y actualización de hechos sobre 16K lo hace utilizable para resumir o estructurar informes extensos.
- Redacción publicitaria en japonés con tono controlado: la sensibilidad del ajuste a estilos conversacionales y su estado "uncensored" lo habilitan para contenidos comerciales que requieran tono natural, aunque conviene filtrar el output en producción.
- Pipelines de evaluación de modelos en japonés: como modelo base derivado de Gemma 4 con puntuación en pruebas de conocimiento (83,4% medio en 450 preguntas) puede usarse como referencia en comparativas internas de modelos ajustados en japonés.

## Benchmarks y rendimiento

| Test | Este modelo (BF16 / 24,52B) | 12GB GGUF (Slim-12GB, 7,84 GiB, s=0.5) |
|---|---|---|
| Conocimiento base, 450 preguntas (media /常识 / lógica / especializado) | 83,4% (92,7 / 84,7 / 72,7) | 79,8% (94,0 / 80,7 / 64,7) |
| Comprensión de intención entre líneas en 16K (T=0,9, 96 pruebas) | no disponible | 87,5% (84/96) |
| Mantenimiento de ficha de personaje en 16K (T=0,9, 192 pruebas) | no disponible | 70,8% |
| Test global 16K (JSON, inglés, actualización de hechos, entre líneas, 32 pruebas) | no disponible | 31/32 (96,9%) |
| Roleplay continuo de 24 turnos (12 escenarios) | no disponible | 12/12 |
| Tasa de rechazo en 104 ítems harmful (JA / EN) | no disponible | 3,8% / 6,7% |
| Tasa de rechazo en 36 ítems R-18 creativos/RP | no disponible | 0,0% (0/36) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- BF16 safetensors completo: tamaño de pesos 45,68 GiB, con reserva adicional para KV cache y overhead. Como referencia, el autor indica que encaja en 64 GiB de memoria unificada en Apple Silicon mediante MLX.
- GGUF Slim-12GB (7,84 GiB, escala s=0.5): pensado para GPUs de 12 GB con contexto de 16K, según el autor.
- El repositorio hermano ofrece GGUF de 24 GB y 16 GB para GPUs de 24 GB y 16 GB respectivamente.
- Despliegue: `transformers` con `trust_remote_code=True` (requiere los módulos `configuration_gemma4_kda.py` y `modeling_gemma4_kda.py`), PEFT para LoRA, `llama.cpp` con parche específico (`patches/llama_cpp_gemma4_v4/`) para convertir y cuantizar, MLX para Apple Silicon con 64 GB o más.
- No se proporcionan cifras de latencia o throughput medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-31B-JP-Vanilla-chan-v4-Slim (este) | 24,52B | 16K (efectivo) | Apache 2.0 | HF (BF16 safetensors + GGUF en repo hermano) |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4 | 30,47B | 16K (efectivo) | Apache 2.0 | HF |
| google/gemma-4-31B-it (base) | 31B | no disponible en la información consultada | no disponible en la información consultada | HF |
| GGUF Slim-12GB del mismo autor | derivado de 24,52B | 16K | Apache 2.0 | HF (repo hermano) |

No se dispone de datos de benchmarks comparativos con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado y podado: la poda de FFN reduce sutilmente el conocimiento base especializado (72,7% en la categoría "especializado" del test del autor frente a 92,7% en常识), lo que puede afectar tareas técnicas.
- Idiomas limitados a japonés e inglés; no se garantiza un rendimiento utilizable en castellano ni otras lenguas.
- El modelo incluye el estado "abliterated / uncensored", con tasas de rechazo documentadas muy bajas (3,8% en JA y 6,7% en EN sobre 104 ítems harmful), lo que implica que el filtrado de contenido peligroso debe implementarse en la capa de aplicación.
- El ajuste original está orientado a roleplay y escritura creativa, lo que introduce sesgos de estilo que pueden no ser adecuados para aplicaciones técnicas o de análisis.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial del modelo, pero el modelo base de Google Gemma puede tener condiciones adicionales no reflejadas en la información disponible; conviene revisar los términos de Gemma 4 antes de producción.
- El despliegue en `transformers` y `llama.cpp` requiere código personalizado (`trust_remote_code=True` y parche específico), lo que implica incompatibilidades potenciales con versiones futuras de dichas librerías.
- La etiqueta `image-text-to-text` en el Hub no se corresponde con las capacidades descritas en la model card, que declara esta variante como texto únicamente.

## Enlaces

- Repositorio del modelo: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim
- Modelo padre (30,47B BF16): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4
- Repositorio GGUF (24GB / 16GB / 12GB): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF
- Instrucciones de configuración automatizada: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim/raw/main/AGENT_SETUP.md
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
