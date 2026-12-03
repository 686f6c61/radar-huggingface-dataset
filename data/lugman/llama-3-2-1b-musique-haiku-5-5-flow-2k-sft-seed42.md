# lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42

## Resumen

El modelo `lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Llama-3.2-1B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.235.814.400 parámetros (aproximadamente 1,24 mil millones) construido sobre la arquitectura Llama de Meta, con licencia Apache 2.0 y orientado a conversación en inglés.

El nombre del repositorio sugiere que el ajuste se ha realizado sobre un conjunto de datos o pipeline denominado "MuSiQue-Haiku-5.5-Flow-2K", con semilla 42 y bajo el paradigma de Supervised Fine-Tuning (SFT). MuSiQue es un conocido benchmark de razonamiento multi-hop sobre preguntas, lo que apunta a que el fine-tuning busca reforzar capacidades de razonamiento encadenado y respuesta a preguntas complejas, aunque la model card no proporciona detalles sobre la composición exacta del dataset ni la metodología.

La relevancia de este modelo es limitada pero concreta: se trata de un experimento de ajuste fino reproducible (semilla fija), de bajo coste computacional, que puede interesar a desarrolladores que quieran estudiar el efecto del SFT sobre un modelo pequeño de 1B parámetros en tareas de razonamiento multi-hop. No obstante, la ausencia de benchmarks publicados y de documentación detallada limita su uso en producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 (aprox. 1,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128K tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, en su variante de 1B parametros, sobre el que se ha aplicado un ajuste fino supervisado (SFT) partiendo de `unsloth/Llama-3.2-1B-Instruct`. El entrenamiento se realizo con la libreria Unsloth, que segun la model card permite entrenar "2x mas rapido" que el flujo estandar, combinada con TRL de Hugging Face. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como DPO, RLHF o decodificacion especulativa.

El nombre del repositorio indica el uso de un dataset o pipeline etiquetado como "MuSiQue-Haiku-5.5-Flow-2K" con semilla 42, lo que sugiere un conjunto de aproximadamente 2.000 ejemplos (el sufijo "2K") orientado a razonamiento multi-hop, posiblemente con reformulaciones en estilo haiku. No hay informacion verificable sobre hiperparametros, epochs, tasa de aprendizaje ni estrategia de enmascaramiento de perdida. No se documenta ninguna innovacion arquitectonica respecto al modelo base: se trata de un fine-tuning estandar sobre los pesos originales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento multi-hop y respuesta a preguntas, presumiblemente reforzado por el ajuste sobre datos tipo MuSiQue (no verificado con benchmarks).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3.2.
- Capacidad de seguir instrucciones (instruction following) heredada del modelo base.
- Soporte de tool calling / function calling: no confirmado para este fine-tuning concreto; el modelo base Llama 3.2 1B Instruct lo soporta parcialmente, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion academica sobre SFT en modelos pequenos: el modelo sirve como caso de estudio reproducible (semilla 42) para analizar como afecta un fine-tuning de 2.000 ejemplos a las capacidades de razonamiento multi-hop de un modelo de 1B parametros.
- Respuesta a preguntas multi-hop en ingles: si el ajuste ha funcionado segun lo esperado, el modelo podria emplearse en tareas de QA que requieran encadenar informacion de varias fuentes, aunque requiere validacion previa con MuSiQue u otros benchmarks.
- Prototipado rapido de asistentes conversacionales en ingles: su tamano de 1,24 B permite desplegarlo en una unica GPU consumer para pruebas de concepto de chatbots.
- Generacion de texto con restricciones estilisticas (estilo haiku): el pipeline de entrenamiento sugiere cierta especializacion en formatos poeticos o condensados, util para demos creativas.
- Fine-tuning adicional o destilacion: al ser un modelo pequeno con licencia Apache 2.0, puede servir como base para nuevos ajustes o para destilar comportamientos de modelos mayores.
- Evaluacion comparativa de tecnicas de entrenamiento con Unsloth: util para equipos que quieran medir el impacto de Unsloth + TRL en la calidad final del modelo frente a flujos estandar.
- Educacion y divulgacion: por su tamano reducido, es adecuado para ensenar tecnicas de fine-tuning y despliegue de LLMs en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 1,3-1,5 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 0,7-1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) para fp16; para cuantizacion 4 bits basta con GPUs integradas o de gama baja con 2 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos 8 anos.
- Opciones de despliegue: transformers (libreria nativa del repo), text-generation-inference (tag incluido), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo), y Unsloth para fine-tuning adicional.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,24 B en una RTX 4090 se espera un throughput del orden de cientos a miles de tokens por segundo en batching, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42 | 1,24 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning experimental sin benchmarks |
| unsloth/Llama-3.2-1B-Instruct | 1,24 B | 128K (segun model card del base) | Apache 2.0 | Hugging Face (ampliamente usado) | Modelo base, con evaluaciones publicadas por Meta |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128K | Llama 3.2 Community License | Hugging Face, gated | Modelo original de Meta |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamano similar con buen rendimiento en razonamiento y codigo |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de que el fine-tuning mejore al modelo base; podria incluso degradar capacidades generales por sobreajuste a un dataset pequeno (2K ejemplos).
- Modelo de 1,24 B parametros: capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de 7B o superiores; propenso a alucinaciones en tareas de conocimiento.
- Solo ingles: la model card declara unicamente `en`; el rendimiento en castellano no esta garantizado.
- Documentacion minima: la model card no detalla dataset, hiperparametros ni proceso de evaluacion, lo que dificulta la reproducibilidad.
- Riesgo de sesgos heredados del modelo base Llama 3.2, no evaluados ni mitigados en este fine-tuning.
- Soporte de tool calling y comportamiento agentico no confirmados; no asumir que el ajuste los preserva.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Llama 3.2 conviene revisar las condiciones de la licencia original de Meta (Llama 3.2 Community License) por si aplican restricciones adicionales al modelo base.
- 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad; usar solo tras evaluacion propia.
- Fecha de creacion en el repositorio (2026-12-03) posterior a la fecha actual de referencia: verificar la integridad y procedencia del checkpoint antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Benchmark MuSiQue (referencia del pipeline de datos): https://github.com/StonyBrookNLP/musique
