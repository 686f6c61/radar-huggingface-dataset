# Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-EXP

## Resumen

Qwen4-35B-A3B-DSH-Agent-LoRA-EXP es un adaptador LoRA experimental de 4 bits (QLoRA) entrenado sobre el checkpoint pre-cuantizado `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, que a su vez deriva de un modelo Qwen4 de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario Ding1k en Hugging Face y no es un modelo completo, sino un conjunto de pesos PEFT (`adapter_model.safetensors` y `adapter_config.json`) que debe cargarse junto al modelo base.

El adaptador está orientado a comportamiento de agente de largo horizonte y a llamadas a herramientas en formato DSH (DeepSeek Harness), con énfasis en selección de funciones, generación de argumentos y manejo de conjuntos de herramientas con plugins dinámicos. Su relevancia radica en que demuestra un ajuste de bajo coste (1 hora y 40 minutos en una única GPU RTX PRO 6000 Blackwell de 96 GB, con un coste real de 41,12 CNY) que alcanza un 99,7 % de emisión de llamada a herramienta y un 87,3 % de coincidencia exacta de nombre y argumentos sobre 300 muestras de validación.

El repositorio ocupa 0,1 GB, tiene 38 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0. No se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer híbrido: capas de atención completa y capas de atención lineal GatedDeltaNet, más expertos compartidos y expertos enrutados |
| Parametros totales | 35B (según el nombre del modelo base, Qwen4-35B-A3B) |
| Parametros activos | ~3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | 8192 tokens (longitud de secuencia usada en entrenamiento y en el ejemplo de carga) |
| Tipos de cuantizacion | Base pre-cuantizado en 4 bits: expertos enrutados en NF4, tabla n-gram PLE en FP8, resto de pesos en BF16; el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere el checkpoint base de Unsloth para cargarse |
| Libreria | peft |
| Modelo base | unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit |
| Rango LoRA | 16 (alpha 32, dropout 0) |
| Modulos objetivo | Atención completa: q_proj, k_proj, v_proj, o_proj; GatedDeltaNet: in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj; experto compartido: gate_proj, up_proj, down_proj |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con dos tipos de capa de atención: capas de atención completa clásica y capas de atención lineal GatedDeltaNet. El adaptador LoRA ataca tanto las proyecciones de atención completa como las proyecciones específicas de GatedDeltaNet y las del experto compartido, lo que indica que el ajuste afecta a mecanismos de recuperación de contexto de largo alcance además de la atención estándar. El checkpoint base emplea una cuantización mixta: NF4 para los expertos enrutados, FP8 para la tabla n-gram PLE y BF16 para el resto.

El entrenamiento es un SFT con QLoRA de 4 bits usando TRL `SFTTrainer`, PEFT y Unsloth, con rango 16, alpha 32, longitud de secuencia 8192, batch efectivo de ~16 (micro batch 2 × grad_accum 8), una época y 959 pasos de optimizador. La tasa de aprendizaje tiene pico de 1e-4 con decaimiento coseno, 30 pasos de warmup y un LR final registrado de 7,147e-09. Se usó bf16, gradient checkpointing, AdamW y muestreo `group_by_length`. La pérdida media de entrenamiento fue 0,2923, la última registrada en el paso 955 fue 0,2513 y la norma de gradiente final fue 0,1262. El entrenamiento duró 6008,4 segundos (1 h 40 min 8 s) sobre una RTX PRO 6000 Blackwell de 96 GB, con un coste real de 41,12 CNY. El autor señala fluctuaciones periódicas de la pérdida debidas a la agrupación por longitud de secuencia, sin NaN ni explosión de gradientes.

El conjunto de datos tiene 15.341 ejemplos (14.681 con campo `tools` de nivel superior y 660 sin él), unos 21,03 millones de tokens en total, longitud media de 1370,9 y máxima de 8191. Solo se calcula la pérdida sobre tokens del asistente: aproximadamente 5,66 millones (26,9 %), excluyendo prefijos de usuario, herramienta y sistema, e incluyendo razonamiento del asistente, llamadas a herramienta y token de fin. La composición es: 12.800 ejemplos externos de agente y tool calling (ToolACE 4.800, xLAM 4.000, Glaive 2.671, Hermes 1.329), 1.541 trayectorias locales de agente de largo horizonte en DSH, 700 de chat casual (4,6 %) y 300 de razonamiento general (2,0 %). Los datos no se filtraron por contenido explícito y el conjunto bruto no se publica.

Una innovación destacable es la generalización de nombres de herramienta: las herramientas estándar de DSH mantienen nombres fijos, mientras que las herramientas de plugins de terceros se renombran por muestra a `plugin_tool_01..N` de forma consistente en definiciones, `tool_calls` y contenido; 1.387 de las 15.341 filas contienen `plugin_tool_NN`, con 33 nombres distintos generados. Las muestras locales de DSH se replicaron con variantes de añadir y quitar plugins (3 copias de las originales y 2 de las multiturno recuperadas): las copias adicionales eliminan entre el 10 % y el 25 % de herramientas de plugin no usadas, inyectan 1-3 herramientas distractoras del pool de xLAM/ToolACE y barajan el orden. Solo se abstraen los nombres; las descripciones y esquemas no se modifican.

## Capacidades

- Generación de texto y razonamiento general, con una pequeña proporción de datos de razonamiento (2,0 %) y chat casual (4,6 %) en el ajuste.
- Llamada a herramientas y function calling en formato DSH: el adaptador emite llamadas a herramienta con nombre de función y argumentos estructurados.
- Comportamiento de agente de largo horizonte, entrenado con 1.541 trayectorias locales de DSH.
- Manejo de conjuntos de herramientas con plugins dinámicos: generaliza a nombres de plugin abstractos (`plugin_tool_NN`) y a listas de herramientas con distractores y orden barajado.
- Herramientas estándar de DSH cubiertas en el entrenamiento: `bash`, `pwsh`, `read`, `write`, `edit`, `apply_patch`, `glob`, `grep`, `job_*`, `schedule_*`, `skill`, herramientas de objetivo, subagentes y workflow, `todo_write`, `web_search`/`web_fetch`, `cordis_inspect`, `present`, `document_*` y `plugin_manager`.
- Capacidades multilingües: no disponible (los metadatos no declaran idiomas).
- Modo de razonamiento: el cálculo de pérdida incluye el razonamiento del asistente, pero la model card no detalla un modo de pensamiento explícito ni etiquetas think.
- Visión y audio: no disponible.

## Casos de uso

- Agente de automatización de desarrollo con herramientas de shell y ficheros: el adaptador está entrenado específicamente con `bash`, `pwsh`, `read`, `write`, `edit`, `apply_patch`, `glob` y `grep`, por lo que puede encadenar lecturas, ediciones y parcheos dentro de un bucle de agente en un entorno tipo DSH.
- Orquestación de plugins y herramientas de terceros: gracias al renombrado a `plugin_tool_NN` y a las variantes con plugins eliminados y distractores, el adaptador mantiene la selección de herramienta cuando el catálogo cambia entre sesiones.
- Búsqueda y recuperación web dentro de un flujo de agente: dispone de `web_search` y `web_fetch` entre las herramientas estándar, lo que permite construir agentes de investigación con llamadas encadenadas.
- Gestión de tareas y planificación multi-paso: las herramientas `todo_write`, de objetivos, de subagentes y de workflow permiten descomponer tareas y registrar progreso en agentes de largo horizonte.
- Generación de documentación y presentaciones: las herramientas `document_*` y `present` habilitan flujos de creación de documentos y material de presentación desde el propio agente.
- Integración en pipelines con function calling: con un 99,3 % de nombre de función correcto y un 87,3 % de coincidencia exacta en la evaluación de validación, es adecuado para enrutar peticiones a APIs con esquemas bien definidos, siempre que se toleren normalizaciones de formato en los argumentos.
- Experimentación de bajo coste en ajuste de agentes: el repositorio documenta configuración completa, coste y curva de pérdida, lo que lo convierte en referencia reproducible para QLoRA sobre MoE de 35B en una sola GPU de 96 GB.

## Benchmarks y rendimiento

Evaluación de validación sobre 300 muestras de Glaive-5k excluidas del conjunto de entrenamiento (emparejadas por huella de conversación), prefijo de tool calling de un solo turno, temperatura 0, servidas con el motor Strata q4_lite y el adaptador cargado:

| Metrica | Resultado |
|---|---|
| Muestras | 300 |
| Emite una llamada a herramienta | 99,7 % (299/300) |
| Nombre de función correcto | 99,3 % (298/300) |
| Coincidencia completa (nombre + argumentos exactos) | 87,3 % (262/300) |

El autor indica que la mayoría de fallos de argumentos son normalizaciones benignas (por ejemplo, `"15th of March"` a `"2023-03-15"`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 0,1 GB, pero la inferencia exige cargar el modelo base `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit` con `load_in_4bit=True`.
- VRAM estimada: no disponible de forma explícita en la información proporcionada; el entrenamiento se realizó en una única RTX PRO 6000 Blackwell de 96 GB con longitud de secuencia 8192, gradient checkpointing y QLoRA de 4 bits.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (usada en entrenamiento); para inferencia en 4 bits se necesita una GPU con VRAM suficiente para el checkpoint pre-cuantizado, dato no confirmado en la model card.
- Cabe en GPU de consumo: no disponible; no se documenta ningún despliegue en GPU consumer.
- Opciones de despliegue: carga mediante `unsloth.FastLanguageModel` y `peft.PeftModel`; el autor indica que entrenamiento y carga usan Unsloth `FastLanguageModel` con `unsloth`, `transformers 5.27`, `peft` y `torch 2.12`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación de validación se ejecutó con el motor Strata q4_lite, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de contexto estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DSH-Agent-LoRA-EXP | 35B totales / ~3B activos (base) | 8192 | Apache 2.0 | Adaptador LoRA en Hugging Face, requiere base de Unsloth |
| unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit | 35B totales / ~3B activos | no disponible | no disponible | Checkpoint base pre-cuantizado en Hugging Face |
| Otros adaptadores de tool calling sobre Qwen4 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador experimental, no un modelo completo: no funciona sin el checkpoint base exacto `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`. El autor advierte de que otros formatos de cuantización o variantes abliteradas o ajustadas no están garantizadas.
- El nombre incluye la etiqueta "EXP" y el autor lo describe como un ajuste personal de bajo coste; no hay garantía de robustez en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; la evaluación se limita a 300 muestras de tool calling de un solo turno.
- Los argumentos de las llamadas a herramienta no son exactos en un 12,7 % de los casos de validación, aunque el autor los atribuye mayoritariamente a normalizaciones de formato.
- La evaluación se hizo con temperatura 0 y un único prefijo de un solo turno; no hay datos sobre conversaciones multiturno, contextos cercanos a 8192 tokens ni sobre latencia.
- El conjunto de entrenamiento no se filtró por contenido explícito y los datos brutos no se publican, lo que limita la auditoría del ajuste.
- No se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- La licencia Apache 2.0 cubre el adaptador, pero las condiciones del modelo base y de los datasets de entrenamiento (ToolACE, xLAM, Glaive, Hermes) deben verificarse por separado antes de un uso comercial.
- El adaptador está especializado en el formato DSH y en su catálogo de herramientas; fuera de ese ecosistema el rendimiento de tool calling no está documentado.
- Los datos de la model card se truncan en la sección de carga y uso, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-EXP
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- README en chino referenciado en la model card: README_CN.md (ruta relativa dentro del repositorio)
- Curva de pérdida: loss_curve.png y loss_curve.csv (rutas relativas dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios adicionales) en la información disponible.
