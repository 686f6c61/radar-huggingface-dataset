# ambitionmagician/drbrentallenjensen-aquarium-fishkeeping

## Resumen

`drbrentallenjensen-aquarium-fishkeeping` es un modelo especializado en acuariofilia y mantenimiento de peces de agua dulce, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado por el usuario `ambitionmagician`. Se trata de un ajuste fino mediante LoRA sobre `HuggingFaceTB/SmolLM2-1.7B` (1.711.376.384 parámetros), con el adaptador fusionado y cuantizado a GGUF Q4_K_M para su ejecución completamente offline en hardware convencional.

El modelo cubre un dominio deliberadamente restringido: ciclado de acuarios, lectura de parámetros químicos (amonio, nitrito, nitrato), selección de especies y densidad de población, filtración, iluminación, plantas, alimentación, diagnóstico de síntomas como boqueo en superficie, aletas plegadas o manchas blancas, cuarentena y cambios de agua. No está pensado como asistente generalista, sino como una herramienta local de consulta temática.

Su relevancia es metodológica más que de rendimiento bruto: documenta de forma explícita el conjunto de entrenamiento (2.349 pares, 54 rechazados en control de calidad), la configuración del ajuste (LoRA r16/alpha32, 500 pasos) y una evaluación sellada antes del entrenamiento, con una mejora medible de token-F1 de 0,2374 a 0,3543. Es, además, un ejemplo muy claro de cómo un modelo de 1,7B cuantizado a Q4 puede ejecutarse en un Jetson Orin Nano o un portátil sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B, no disponible el detalle interno de capas y cabezas en la información proporcionada) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la secuencia usada en entrenamiento fue de 256 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada, 1.055.608.896 bytes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `drbrentallenjensen-aquarium-fishkeeping-Q4_K_M.gguf`), ejecutable en llama.cpp y Ollama |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B |
| Relación con el modelo base | Cuantizado de un ajuste LoRA fusionado |
| Librería | gguf |
| Pipeline | text-generation |
| Tamaño del repositorio | 1,1 GB |
| Formato de prompt | `### Instruction:` / `### Response:` |
| Fecha de publicación | 29 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de 1,7B parámetros. Sobre esa base se entrenó un adaptador LoRA con rango 16 y alpha 32 aplicado a las proyecciones `q` y `v`, con longitud de secuencia 256, acumulación de gradiente 16, tasa de aprendizaje 1,5e-4 con decaimiento coseno y 500 pasos, ejecutado en una Jetson Orin Nano y finalizado el 29 de diciembre de 2026. Tras el ajuste, el adaptador se fusionó en los pesos base y el resultado se convirtió a GGUF Q4_K_M.

Los datos de entrenamiento consisten en 2.149 filas de entrenamiento y 100 de validación, extraídas de un conjunto de 2.349 pares tras descartar 54 en control de calidad. No se indica en la información disponible el número de tokens totales, la composición detallada del dataset ni el uso de técnicas de RLHF o DPO. La validación se realizó mediante un examen sellado de 100 ítems, cuyo hash se registró antes del entrenamiento: la token-F1 pasó de 0,2374 en el modelo base a 0,3543 en el modelo ajustado (delta +0,1169, umbral exigido delta >= +0,05), con NLL forzado por profesor mejorando de 1,9732 a 1,6443. La evaluación empleó formato de entrenamiento exacto, decodificación greedy y un máximo de 96 tokens nuevos.

## Capacidades

- Generación de texto conversacional y de consulta técnica en inglés sobre acuariofilia.
- Razonamiento básico sobre química del agua: interpretación conjunta de amonio, nitrito y nitrato para diagnosticar si un ciclo está inmaduro o estancado.
- Recomendación de población y compatibilidad de especies considerando tamaño adulto y temperamento.
- Diagnóstico orientativo de síntomas (boqueo en superficie, aletas plegadas, puntos blancos, agua turbia) descartando causas antes de proponer tratamientos.
- Guía de alimentación y ayunos para evitar contaminación del agua.
- Planificación de filtración, flujo, iluminación y plantas según el tipo de peces mantenidos.
- Protocolos de cuarentena y cambios de agua.
- Ejecución offline en llama.cpp/Ollama sin conexión a red ni cuentas de servicio.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No soporta: visión, audio, tool calling, function calling, agents ni modo razonamiento (`thinking`), según la información disponible.

## Casos de uso

- Ciclado de acuarios nuevos: consultar la interpretación de una batería de tests (por ejemplo, amonio 0,5 ppm, nitrito 0, nitrato 10 ppm) para decidir si el ciclo está inmaduro o detenido y qué acción tomar antes de añadir población.
- Diagnóstico inicial de enfermedad en peces: describir síntomas como puntos blancos en un solo individuo o boqueo generalizado para obtener un orden de comprobaciones (parámetros, oxigenación, sobrepoblación) antes de medicar.
- Planificación de población en acuarios pequeños: obtener recomendaciones de número de tetras neón en un acuario de 20 galones largos y especies compatibles, teniendo en cuenta tamaño adulto y comportamiento de cardumen.
- Resolución de problemas recurrentes de calidad del agua como el agua verde persistente, identificando posibles aportes de nutrientes y carga orgánica.
- Configuración de sistemas de filtración e iluminación: ajustar flujo y fotoperiodo a las necesidades de plantas y peces concretos.
- Mantenimiento preventivo y cuarentena: definir rutinas de cambios de agua, frecuencia y volumen, y protocolos de cuarentena para individuos nuevos.
- Uso educativo y divulgativo en contextos sin conexión (talleres, centros de interpretación) gracias a la ejecución offline con Q4_K_M en hardware modesto.
- Como segunda opinión rápida en una tienda especializada o en un hogar: consulta local antes de recurrir a un veterinario o a un cuidador experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta la evaluación interna sellada descrita a continuación.

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Token-F1 en examen sellado (100 ítems) | 0,2374 | 0,3543 | +0,1169 |
| NLL forzado por profesor | 1,9732 | 1,6443 | -0,3289 |

Método: formato de entrenamiento exacto, decodificación greedy, máximo 96 tokens nuevos, puntuación fuera del dispositivo. El delta del examen sellado prueba aprendizaje en la distribución mantenida y no dominio exhaustivo de todas las especies y sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2-1,5 GB con la cuantización Q4_K_M de 1,06 GB, más la memoria de contexto KV cache según la ventana que configure el runner.
- Cabe ampliamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090, e incluso en GPUs de portátil con 4 GB de VRAM.
- Entrenamiento: realizado en una Jetson Orin Nano, lo que indica viabilidad en hardware embebido con VRAM unificada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-aquarium-fishkeeping`), llama.cpp y cualquier runner compatible con GGUF; etiqueta `endpoints_compatible`.
- Sin necesidad de conexión a red ni cuentas de servicio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Al tratarse de un modelo de 1,7B cuantizado a Q4_K_M, puede ejecutarse por CPU con hilos paralelos en portátiles y equipos sin GPU dedicada.

## Comparativa con modelos similares

No disponemos de datos de modelos comparables del mismo dominio (especialistas ajustados de acuariofilia en GGUF) publicados en la información proporcionada; se ofrecen alternativas del mismo rango de parámetros como referencia.

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| drbrentallenjensen-aquarium-fishkeeping | 1,71B | No disponible | Apache-2.0 | GGUF Q4_K_M | Ajuste LoRA de dominio sobre SmolLM2-1.7B, solo inglés, offline |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,71B | No disponible en la información | Apache-2.0 | Safetensors / GGUF (disponible en el Hub) | Generalista, mismo esqueleto pero sin especialización en acuariofilia |
| Llama 3.2 1B Instruct | No disponible en la información | No disponible en la información | No disponible en la información | GGUF, safetensors | Comparación solo de rango de tamaño; no especializado en acuariofilia |

Los datos comparativos de contexto y benchmarks de los modelos alternativos no están disponibles en la información manejada; no se ofrecen cifras para no inventar valores.

## Limitaciones y advertencias

- Con 1,7B parámetros puede responder con fluidez y equivocarse: el propio autor lo advierte como "segunda opinión".
- No es un veterinario ni sustituye a un kit de test: las dosis de medicamentos deben verificarse con la etiqueta del producto y el volumen real del acuario.
- Riesgo de alucinación sobre especies concretas, parámetros específicos o tratamientos no cubiertos en el conjunto de entrenamiento (2.149 filas de ajuste).
- Solo inglés: no disponible soporte multilingüe ni castellano.
- Contexto limitado: el entrenamiento se realizó con secuencia 256, y no se declara en la información una ventana de contexto superior.
- Enfoque de dominio único: no apto para tareas generales, código, matemáticas ni razonamiento fuera de acuariofilia.
- Uso comercial permitido bajo Apache-2.0, siempre que se cumplan las condiciones de la licencia (conservación de avisos y atribución).
- El delta del examen sellado prueba aprendizaje en la distribución mantenida, no dominio de todas las especies o sistemas; el autor recomienda comprobar el agua antes de actuar.
- Si un pez requiere un acuario de mayor volumen del disponible, ninguna respuesta del modelo hace amable el acuario pequeño: hay que realojarlo.
- Descargas y likes: 0 en el momento de la información consultada, por lo que no existe todavía validación comunitaria externa del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-aquarium-fishkeeping
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-aquarium-fishkeeping
- Página del autor (Radical Blueprinting Research) en Gumroad: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Otros enlaces (paper, blog técnico, demo interactiva): no disponibles en la información proporcionada.
