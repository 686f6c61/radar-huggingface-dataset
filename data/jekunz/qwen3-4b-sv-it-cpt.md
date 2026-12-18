# jekunz/Qwen3-4B-sv-IT-CPT

## Resumen

Qwen3-4B-sv-IT-CPT es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen/Qwen3-4B mediante preentrenamiento continuado (continued pre-training, CPT) sobre texto en sueco. Lo publica el usuario jekunz dentro de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras el CPT, explorando tres estrategias: residuales de instruccion, ajuste fino con datos de instruccion traducidos automaticamente y CPT del propio modelo ya ajustado por instrucciones. Esta variante corresponde a la configuracion "IT+CPT": parte del modelo Qwen3-4B ya instruido y lo somete a CPT adicional.

El entrenamiento utilizo 3 millones de contextos de texto en sueco extraidos del dataset FineWeb2 (HuggingFaceFW/fineweb-2). El modelo conserva la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros totales y licencia Apache 2.0. Su relevancia radica en que documenta empiricamente el compromiso entre adaptacion linguistica a un idioma de bajos recursos y la preservacion de la alineacion original, un problema practico para equipos que quieren especializar modelos abiertos en idiomas distintos del ingles sin perder utilidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Sueco (sv); el modelo base Qwen3-4B es multilingue, pero la ficha solo declara sv |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B: un transformer denso de aproximadamente 4.000 millones de parametros con atencion causal estandar, sin mezcla de expertos. El autor no documenta cambios estructurales respecto al modelo base; el proceso consiste en preentrenamiento continuado sobre 3 millones de contextos de texto sueco procedente de FineWeb2, un corpus web multilingue de gran escala.

La particularidad metodologica es que este checkpoint pertenece a la rama "IT+CPT" del estudio: en lugar de aplicar CPT sobre el modelo base y luego intentar recuperar la alineacion, se aplica CPT directamente sobre Qwen3-4B, que ya estaba ajustado por instrucciones. El objetivo es medir si el modelo conserva la capacidad de seguir instrucciones tras la exposicion masiva a texto sueco sin etiquetar. No se detalla en la informacion disponible el numero exacto de tokens, la composicion del dataset, la tasa de aprendizaje ni si hubo etapas posteriores de RLHF o DPO.

## Capacidades

- Generacion de texto en sueco, con especializacion en dominio del idioma tras el CPT.
- Conversacion multi-turno (pipeline declarado: text-generation, con tag conversational).
- Capacidad de seguir instrucciones heredada de Qwen3-4B, aunque el estudio evalua en que medida se preserva tras el CPT.
- Razonamiento y generacion de codigo: capacidades del modelo base Qwen3-4B, no verificadas especificamente en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: el modelo base las tiene, pero la ficha solo declara sueco como idioma.

## Casos de uso

- Procesamiento de texto administrativo en sueco: el modelo puede resumir, clasificar y extraer informacion de documentos publicos suecos gracias a su exposicion a 3 millones de contextos de FineWeb2 en ese idioma.
- Generacion de contenido editorial en sueco: redaccion de borradores, reformulacion y adaptacion de estilo con un modelo de 4.000 millones de parametros que cabe en GPU de consumo.
- Asistentes conversacionales en sueco: al partir del modelo instruido Qwen3-4B y aplicar CPT, mantiene la estructura de dialogo necesaria para atencion al usuario en ese idioma.
- Investigacion en adaptacion linguistica: sirve como referencia experimental para comparar estrategias de recuperacion de instrucciones tras CPT, junto al resto de la coleccion "Instruction Residuals".
- Evaluacion comparativa de modelos nordicos: util como baseline de 4.000 millones de parametros en benchmarks de sueco frente a modelos multilingues genericos.
- Despliegue en entornos con recursos limitados: con cuantizacion a 4 bits ocuparia aproximadamente 2,5 GB de VRAM, permitiendo inferencia local en portatiles con GPU de 6-8 GB.
- Ajuste fino posterior especifico de dominio: al estar bajo Apache 2.0 y en safetensors, es una base legalmente permisiva para fine-tuning en tareas suecas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8-9 GB para pesos, mas overhead de activaciones y cache KV (10-12 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080, RTX 4070 Ti y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 4060 o RTX 3070.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con la arquitectura Qwen3 pero no estan verificados en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-sv-IT-CPT | 4.022 M | No disponible | sv | Apache 2.0 | Hugging Face (jekunz) |
| Qwen/Qwen3-4B | 4.022 M | No disponible | Multilingue | Apache 2.0 | Hugging Face (oficial) |
| Otros modelos suecos de ~4B | No disponible | No disponible | sv | No disponible | No disponible |

El unico comparable directo documentado es el modelo base Qwen/Qwen3-4B, del que este checkpoint hereda arquitectura y tamano. La diferencia principal es el CPT sobre 3 millones de contextos en sueco, que deberia mejorar el dominio del idioma a costa de una posible perdida parcial de alineacion, segun el propio planteamiento del estudio. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El CPT sobre texto web no filtrado de FineWeb2 puede introducir sesgos y ruido presentes en la web sueca.
- Riesgo de degradacion de la capacidad de seguir instrucciones tras el preentrenamiento continuado; el propio estudio existe para medir este efecto, pero no se publican resultados en la ficha.
- El modelo solo declara sueco como idioma; su comportamiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion propio de un modelo de 4.000 millones de parametros, especialmente en tareas de conocimiento factual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia y terminos que conviene revisar.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion comunitaria.
- No se documentan cuantizaciones oficiales ni resultados de evaluacion; para produccion seria necesario validar el modelo en la tarea concreta.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-sv-IT-CPT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion del estudio "Instruction Residuals": https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
