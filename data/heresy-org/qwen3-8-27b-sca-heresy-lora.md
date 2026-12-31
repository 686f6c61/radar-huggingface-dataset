# heresy-org/Qwen3.8-27B-SCA-heresy-LoRA

## Resumen

`heresy-org/Qwen3.8-27B-SCA-heresy-LoRA` es un adaptador LoRA que elimina los mecanismos de rechazo de `Qwen/Qwen3.8-27B`, un modelo denso de 27 000 millones de parámetros con codificador de visión desarrollado por el equipo de Qwen. El adaptador se genera con Heretic v2.2.0.dev0 mediante Sparse Column Abliteration (SCA), una técnica que selecciona columnas concretas de los pesos en lugar de aplicar una abliteración global, lo que reduce el daño a las capacidades originales medido como divergencia KL.

El repositorio incluye el LoRA en formato GGUF, que se aplica sobre el modelo base censurado con el argumento `--lora LoRA.gguf` en la interfaz de línea de comandos o mediante la entrada `lora = LoRA.gguf` en el preset del modelo. La relevancia de esta variante reside en que quien necesite el modelo sin rechazos puede aplicarla sobre los pesos originales en lugar de buscar una versión ya fusionada, manteniendo la configuración de cuantización que prefiera.

El modelo base es relevante por sus 262 144 tokens de contexto nativo, extensibles hasta 1 000 000, su arquitectura híbrida con Gated DeltaNet y su soporte nativo de imagen y vídeo. El adaptador mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3.8-27B (transformer híbrido: Gated DeltaNet + Gated Attention con FFN, más codificador de visión) |
| Parametros totales | 27B (modelo base); parámetros del adaptador: no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantizacion | GGUF del adaptador incluido; cuantizaciones del base: no disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (adaptador LoRA) |

Parámetros SCA del adaptador:

| Parametro | Valor |
|---|---|
| policy | benign-aware |
| window_lo | 0.38 |
| window_hi | 1.00 |
| fraction | 0.0103 |
| alpha | 21.26 |
| window_start | 24 |
| window_end | 64 |
| column_budget | 15551 |
| columns_selected | 10297 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo generado con Heretic v2.2.0.dev0, entrenado con la política `benign-aware` de Sparse Column Abliteration. El proceso selecciona 10 297 columnas (de un presupuesto de 15 551) dentro de las capas 24 a 64, con una fracción de 0,0103 y `alpha` 21,26, en la ventana de proyección 0,38–1,00. El modelo base sobre el que se aplica es un transformer causal con codificador de visión de 27B parámetros, dimensión oculta 5120, 248 320 tokens de embedding (con padding) y 64 capas con disposición 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). Gated DeltaNet emplea 48 cabezas lineales para V y 16 para QK con dimensión 128; Gated Attention usa 24 cabezas de Q y 4 de KV con dimensión 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia 17 408. El base fue entrenado en fases de preentrenamiento y postentrenamiento e incluye Multi-Token Prediction (MTP) entrenado en varios pasos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en el modelo base, con control flexible de razonamiento: el modo thinking está activado por defecto y puede desactivarse por petición, ajustarse con `reasoning_effort` y conservarse en el historial mediante `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (pipeline `image-text-to-text`), incluidos diagramas técnicos, documentos y vídeos de hasta una hora.
- Tareas de código, trabajo profesional, investigación y tareas agénticas de largo horizonte.
- Razonamiento multi-paso y ejecución de agentes con planificación autónoma y manejo de retroalimentación del entorno.
- Compatibilidad con el adaptador LoRA aplicado sobre el modelo base censurado, tanto en Transformers como en formato GGUF.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed en el modelo base.
- Soporte de function calling / tool calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo base soporta conversaciones multi-turno con hasta 262 144 tokens de contexto nativo (extensible a 1 000 000), lo que permite mantener historiales largos y documentos de referencia en la misma ventana; el adaptador elimina los rechazos en dominios sensibles.
- Análisis de documentos y diagramas técnicos: el codificador de visión del base procesa documentos e infografía, y el control de `reasoning_effort` permite ajustar la profundidad de análisis según la complejidad del documento.
- Agentes autónomos de largo horizonte: la planificación autónoma y el procesamiento de retroalimentación del entorno del base son adecuados para tareas que requieren decenas de pasos; el adaptador evita interrupciones por rechazos en dominios que el modelo original declinaría.
- Revisión y generación de código: el base se entrena para tareas de código; aplicar el LoRA permite abordar tareas de seguridad ofensiva o análisis de vulnerabilidades que el modelo original rechazaría.
- Investigación sobre seguridad de modelos: el par base/adaptador permite estudiar el efecto de la abliteración sobre capacidades residuales con una métrica cuantitativa (KL divergence de 0,0461 frente al base).
- Procesamiento de vídeo de larga duración: el soporte nativo de vídeo del base combinado con el contexto extendido permite analizar vídeos de hasta una hora sin troceado manual.
- Despliegue en infraestructura propia: al ser un LoRA en GGUF aplicable sobre el modelo base, se puede servir sobre pesos cuantizados con llama.cpp o vLLM sin requerir una versión fusionada específica.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Rechazos | 2/101 | 101/101 |
| Divergencia KL | 0,0461 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible. La tabla de benchmarks del modelo base aparece truncada en la model card proporcionada y no puede reproducirse de forma fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base tiene 27B parámetros; el tamaño de repo del adaptador es de 0,0 GB y no permite inferir la huella del modelo completo.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: el base declara compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. El adaptador LoRA incluye GGUF, aplicable con `--lora LoRA.gguf` en CLI o `lora = LoRA.gguf` en el preset del modelo (compatible con llama.cpp; Ollama y TGI no se mencionan).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-SCA-heresy-LoRA | LoRA sobre 27B denso | 262 144 (ext. 1 000 000) | 2/101 | apache-2.0 | safetensors, GGUF |
| Qwen3.8-27B (original) | 27B denso | 262 144 (ext. 1 000 000) | 101/101 | apache-2.0 | safetensors |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables mencionados en la model card (Qwen3.6-27B y Qwen3.7-Plus) aparecen en la tabla de benchmarks del base, que está truncada; no se dispone de cifras para comparar.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo del modelo base, pero introduce una divergencia KL de 0,0461 respecto al original, lo que implica un deterioro medible, aunque pequeño, de las capacidades originales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fiabilidad factual del adaptador; debe asumirse un riesgo similar o ligeramente superior al del base.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- Uso en producción: el adaptador debe aplicarse sobre el modelo base censurado; no se distribuye como modelo fusionado. El recuento de parámetros del adaptador no está verificado y el tamaño de repo (0,0 GB) no permite inferir la huella real.
- La etiqueta `endpoints_compatible` indica compatibilidad con endpoints gestionados, pero el adaptador no se ha validado en ese entorno según la información disponible.
- El modelo base declara un servicio alojado en Qwen Cloud con 1M de contexto; las características de ese servicio pueden diferir del despliegue local.

## Enlaces

- Modelo: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto Heretic: https://heretic-project.org
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Qwen Cloud: https://www.qwencloud.com
