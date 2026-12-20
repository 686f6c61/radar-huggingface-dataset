# Jinx437/qwen35-4b-text2sql-sft-grpo-gguf

## Resumen

`Jinx437/qwen35-4b-text2sql-sft-grpo-gguf` es una exportación en formato GGUF (cuantización `Q4_K_M`, 2,82 GB) de un modelo Qwen3.5-4B ajustado específicamente para la tarea de text-to-SQL sobre SQLite. El autor, Jinx437, parte de `Qwen/Qwen3.5-4B` y aplica un pipeline de dos fases: primero un ajuste supervisado (SFT) con LoRA y después un refinamiento con GRPO (Group Relative Policy Optimization), también con LoRA, antes de fusionar los adaptadores y cuantizar con Unsloth.

El modelo resuelve un problema muy concreto: convertir preguntas en lenguaje natural en consultas SQL válidas y ejecutables contra bases de datos SQLite. Según la evaluación del autor sobre 250 consultas retenidas, el ajuste eleva la precisión de ejecución del 0,0 % del modelo base (que no respeta el formato de SQL puro en zero-shot) al 82,8 % tras SFT + GRPO, con un 99,6 % de SQL sintácticamente válido.

Su relevancia práctica está en que ofrece una alternativa ligera y ejecutable en local (Ollama, LM Studio, `llama.cpp`) para integrar generación de SQL en aplicaciones sin depender de APIs externas. El modelo es solo texto: la exportación GGUF omitió el proyector de visión del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no disponible el detalle exacto de capas y atención |
| Parametros totales | 4.326.350.848 (~4,33 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen/Qwen3.5-4B`, un transformer de aproximadamente 4,33 mil millones de parámetros. El autor lo ajusta mediante un pipeline de dos etapas documentado en la model card: una primera fase de SFT con LoRA sobre datos de text-to-SQL para SQLite, seguida de una fase de GRPO con LoRA para refinar la calidad de las consultas generadas. Los adaptadores se fusionan en el modelo base y el resultado se cuantiza a `Q4_K_M` con Unsloth.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO mencionado. Tampoco se especifica el mecanismo de atención ni si el modelo base incorpora innovaciones como atención lineal o decodificación especulativa. Durante la exportación a GGUF, Unsloth omitió el proyector de visión (error `KeyError: 'image_mean'`), de modo que esta versión es estrictamente de texto.

## Capacidades

- Generación de consultas SQL para SQLite a partir de lenguaje natural, con alta adherencia al formato SQL puro (99,6 % de SQL válido en la evaluación del autor).
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Inferencia local en `llama.cpp`, Ollama y LM Studio gracias al formato GGUF.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Sin capacidades de visión ni audio en esta exportación (proyector omitido).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de consulta sobre bases de datos SQLite embebidas: el modelo traduce preguntas de usuario a SQL ejecutable, adecuado para aplicaciones de escritorio, móviles o herramientas internas que usan SQLite como almacén local.
- Generación de SQL en pipelines de análisis de datos: integrado vía `llama.cpp` u Ollama, permite automatizar la creación de consultas en cuadernos o scripts sin enviar esquemas a servicios externos.
- Herramientas de BI y dashboards ligeros: el modelo puede convertir filtros en lenguaje natural en consultas SQL para paneles que operan sobre SQLite, con la ventaja de ejecutarse en local y sin coste por token.
- Educación y formación en SQL: al generar SQL válido en el 99,6 % de los casos evaluados, sirve como asistente para mostrar consultas de ejemplo a partir de preguntas de alumnos.
- Prototipado rápido de interfaces conversacionales sobre datos: permite construir demos de "pregunta en español, respuesta desde la base de datos" con un único archivo GGUF de 2,82 GB.
- Automatización de tareas de mantenimiento de bases de datos: generación de consultas de agregación, filtrado o informes recurrentes sobre esquemas SQLite en scripts locales.
- Evaluación comparativa de técnicas de ajuste: como referencia reproducible de un pipeline SFT + GRPO con LoRA sobre un modelo de 4B, útil para investigadores que quieran replicar el método.

## Benchmarks y rendimiento

Evaluación del autor sobre 250 consultas SQLite retenidas, medida **antes** de la cuantización `Q4_K_M` (no se ha publicado evaluación del GGUF cuantizado):

| Etapa | n | SQL valido (%) | Precision de ejecucion (%) | Correctas / Total |
|---|---|---|---|---|
| Qwen3.5-4B base (zero-shot) | 250 | 0,0 % | 0,0 % | 0 / 250 |
| Etapa 1: SFT (LoRA) | 250 | 99,6 % | 81,2 % | 203 / 250 |
| Etapa 2: SFT + GRPO (LoRA) | 250 | 99,6 % | 82,8 % | 207 / 250 |

El 0,0 % del modelo base refleja el incumplimiento estricto del formato SQL puro (el base tiende a incluir razonamiento y formato adicional). La ganancia atribuible a GRPO frente a SFT es de +1,6 puntos porcentuales (+4 consultas de 250).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8-3,5 GB con la cuantización `Q4_K_M` de 2,82 GB, más overhead de contexto.
- Cabe en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti (8 GB), RTX 4070/4080/4090, así como en GPUs con 4-6 GB de VRAM para contextos cortos.
- GPU recomendadas para mayor throughput: RTX 4090, A100, H100, aunque el tamaño del modelo no las requiere.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama (`ollama run hf.co/Jinx437/qwen35-4b-text2sql-sft-grpo-gguf`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jinx437/qwen35-4b-text2sql-sft-grpo-gguf | ~4,33 B | no disponible | Text-to-SQL SQLite (SFT + GRPO) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,33 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Jinx437/qwen35-4b-text2sql-sft-grpo | ~4,33 B | no disponible | Text-to-SQL SQLite (pre-cuantización, safetensors) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparación se limita a las variantes del propio autor y al modelo base.

## Limitaciones y advertencias

- La evaluación publicada corresponde al modelo antes de la cuantización `Q4_K_M`; el rendimiento del GGUF cuantizado no se ha medido.
- El modelo está especializado en SQLite: no se documenta su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Sin capacidades multimodales en esta exportación: el proyector de visión se omitió durante la conversión a GGUF.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar su uso en producción con esquemas grandes.
- Riesgo de alucinación en nombres de tablas o columnas no vistas durante el entrenamiento; no se documenta el dataset de entrenamiento.
- Licencia Apache-2.0, heredada de `Qwen/Qwen3.5-4B`: permite uso comercial, pero conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- No se documenta soporte de tool calling ni de modo de razonamiento, por lo que no es adecuado como agente generalista.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Jinx437/qwen35-4b-text2sql-sft-grpo-gguf
- Modelo base ajustado (pre-cuantización): https://huggingface.co/Jinx437/qwen35-4b-text2sql-sft-grpo
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
