# BuboAI/granite4-1b-lora-en-tools-v3

## Resumen

`granite4-1b-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base `ibm-granite/granite-4.0-1b` de IBM. El adaptador se ha entrenado específicamente para reforzar el uso de herramientas mediante JSON Schema al estilo OpenAI, la integración con Home Assistant (esquema `hyb5`), la generación de citas RAG mediante el marcador `# KNOWLEDGE` y la concisión propia de modo voz, todo ello en inglés nativo.

Con un rango de adaptación `r=32`, escala 1.0 y `use_rslora=False`, el adaptador ocupa 81,3 MB repartidos en 560 tensores a lo largo de 40 capas. Se distribuye en formatos compatibles con MLX (Apple Silicon), CoreML con ejecución en la Neural Engine y PEFT de Hugging Face, lo que permite intercambiarlo en tiempo de ejecución sin duplicar los pesos del modelo base.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino ligero y portable sobre un modelo de 1.000 millones de parámetros con licencia Apache 2.0, orientado a despliegues locales en dispositivos Apple donde la huella de memoria y la latencia importan. La evaluación final reportada por el autor es una pérdida de validación de 0,4487 en el paso 180, con 5 de 5 pruebas de humo superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base `ibm-granite/granite-4.0-1b`) |
| Parametros totales | 81,3 MB en FP16 (560 tensores, 40 capas); el modelo base no se especifica en la información disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en FP16; el modelo base admite cuantizaciones no detalladas) |
| Idiomas soportados | Inglés (`en` en las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX `adapters.safetensors` + `adapter_config.json`), CoreML (`lora_pack` ANE IOSurface), PEFT (`lora_adapter/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango `r=32`, factor de escala 1,0 y `use_rslora=False`, aplicado sobre el modelo base `ibm-granite/granite-4.0-1b`. Según la model card, el ajuste se realizó sobre el conjunto `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro objetivos concretos: invocación de herramientas mediante esquemas JSON de estilo OpenAI, integración con Home Assistant bajo el esquema `hyb5`, citas de recuperación aumentada con el marcador `# KNOWLEDGE` y respuestas breves propias de modo voz, además de fluidez en inglés nativo.

El autor reporta una mejor pérdida de evaluación de 0,4487 en el paso 180 y una prueba de humo posterior al entrenamiento con 5 de 5 sondas superadas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con refuerzo de fluidez nativa.
- Invocación de herramientas y function calling mediante esquemas JSON al estilo OpenAI.
- Integración con Home Assistant bajo el esquema `hyb5`.
- Generación de citas para recuperación aumentada mediante el marcador `# KNOWLEDGE`.
- Respuestas concisas orientadas a modo voz.
- Ejecución portable en MLX (Apple Silicon), CoreML en la Neural Engine y PEFT.
- Intercambio en tiempo de ejecución del adaptador sin recargar los pesos base.
- Capacidad de razonamiento multietapa: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Asistente de domótica con Home Assistant: el adaptador está ajustado al esquema `hyb5`, de modo que el modelo puede traducir peticiones en lenguaje natural a llamadas de servicio estructuradas sobre entidades del hogar, reduciendo errores de formato en la invocación.
- Agente conversacional con function calling: al emitir JSON conforme a esquemas de estilo OpenAI, puede integrarse en pipelines de agentes que encadenan varias herramientas en un solo turno.
- Respuestas con citas en sistemas RAG: el marcador `# KNOWLEDGE` permite que el modelo señale explícitamente el fragmento recuperado que respalda cada afirmación, lo que facilita la trazabilidad en asistentes documentales.
- Interfaz de voz en dispositivos locales: la concisión promovida por el entrenamiento de modo voz reduce la latencia percibida al convertir texto a voz en un iPhone, iPad o Mac con Apple Silicon.
- Despliegue en aplicaciones nativas de Apple: los formatos MLX y CoreML con ejecución en la Neural Engine permiten embeber el modelo en apps Swift sin depender de servidores externos.
- Prototipado rápido de asistentes de bajo coste: con 81,3 MB de adaptador en FP16, es viable mantener varias especializaciones del mismo modelo base e intercambiarlas según la tarea en tiempo de ejecución.
- Evaluación comparativa de ajuste fino ligero: sirve como referencia reproducible de un flujo LoRA sobre un modelo de 1.000 millones de parámetros con licencia Apache 2.0 y métricas de validación publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos reportados por el autor son la pérdida de validación (0,4487 en el paso 180) y la prueba de humo posterior al entrenamiento (5 de 5 sondas superadas).

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 81,3 MB en FP16; el requisito dominante es la memoria del modelo base `granite-4.0-1b`, no cuantificada en la información disponible.
- GPU recomendadas: no disponible; el artefacto está orientado explícitamente a Apple Silicon (MLX y CoreML ANE).
- Ejecución en GPU de consumo: previsiblemente viable en equipos Apple con chip M1 o superior por el tamaño del modelo base, aunque no se publican cifras de memoria ni latencia.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` ANE IOSurface) y PEFT de Hugging Face mediante la subcarpeta `lora_adapter/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `BuboAI/granite4-1b-lora-en-tools-v3` | Adaptador LoRA de 81,3 MB sobre base de 1.000 M | no disponible | Apache 2.0 | Hugging Face (MLX, CoreML, PEFT) | Ajuste específico para herramientas, Home Assistant y RAG |
| `ibm-granite/granite-4.0-1b` | 1.000 M (según el identificador) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin el ajuste de herramientas ni el marcador `# KNOWLEDGE` |
| Alternativas de 1.000 M con soporte de herramientas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Idioma: el adaptador está orientado al inglés (`en`); su comportamiento en castellano u otros idiomas no está documentado y puede degradarse.
- El artefacto es un adaptador LoRA: no funciona de forma autónoma y exige cargar el modelo base `ibm-granite/granite-4.0-1b` con la integración adecuada (MLX, CoreML o PEFT).
- Riesgo de alucinación: el marcador `# KNOWLEDGE` y los esquemas JSON reducen, pero no eliminan, la posibilidad de invocar herramientas con argumentos incorrectos o de citar fragmentos no pertinentes.
- No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas generales no es verificable a partir de los datos del autor.
- La evaluación reportada se limita a pérdida de validación y 5 sondas de humo, lo que constituye una validación muy reducida para uso en producción.
- Longitud de contexto y cuantizaciones del modelo base no están especificadas en la información disponible.
- Licencia: el adaptador se publica bajo Apache 2.0, pero conviene verificar las condiciones del modelo base `ibm-granite/granite-4.0-1b` antes de un despliegue comercial.
- El repositorio registra 0 descargas y 0 valoraciones, lo que indica una ausencia de validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/granite4-1b-lora-en-tools-v3
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Conjunto de datos citado en la model card (`BuboAI/bubo-vlm-sft-v3`): no se proporciona enlace en la información disponible.
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
