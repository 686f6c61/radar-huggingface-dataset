# Aishwaya47/qwen2.5-1.5b-text2sql-lora

## Resumen

qwen2.5-1.5b-text2sql-lora es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Aishwaya47 en Hugging Face. El nombre del repositorio indica que el objetivo del ajuste es la conversion de lenguaje natural a SQL (text2sql), aunque la model card no documenta el conjunto de datos de entrenamiento ni los resultados obtenidos. El modelo se distribuye como un repositorio de 3,3 GB con pesos en safetensors y fue entrenado con la libreria TRL.

Se trata de un modelo de 1.500 millones de parametros con arquitectura transformer decoder-only, heredada integramente del modelo base de Qwen. El contexto maximo, el tokenizador y el chat template son los del modelo base Qwen2.5-1.5B-Instruct, sobre el que se aplico el ajuste. La licencia declarada es Apache 2.0 y el unico idioma indicado es el ingles.

Su relevancia practica es limitada pero concreta: sirve como ejemplo de ajuste fino ligero para generacion de consultas SQL en entornos con recursos reducidos, y puede desplegarse en una GPU de consumo. No obstante, la ausencia de benchmarks, de detalles del dataset y de evaluacion del rendimiento text2sql hace que deba tratarse como un experimento y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, RoPE y las mejoras propias de la familia Qwen2.5 (normalizacion RMSNorm, activacion SwiGLU y sesgos de atencion QKV en algunas capas). El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL version 1.19.0, sobre Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La model card no especifica hiperparametros de entrenamiento, tamano del dataset text2sql, ni si el ajuste se aplico sobre todas las capas o mediante LoRA (el nombre del repositorio sugiere LoRA, pero el contenido publicado parece incluir pesos completos en safetensors, dado el tamano de 3,3 GB). Tampoco se detalla ninguna innovacion tecnica adicional mas alla del ajuste supervisado estandar.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de consultas SQL a partir de instrucciones en lenguaje natural, segun el proposito declarado en el nombre del repositorio (sin evaluacion publicada).
- Razonamiento basico y respuesta a instrucciones conversacionales, gracias al ajuste instruct del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este ajuste concreto (el modelo base Qwen2.5 lo soporta, pero no se confirma que se conserve tras el SFT).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de text2sql en local: el modelo puede generar consultas SQL a partir de preguntas en ingles sobre un esquema dado, y su tamano de 1,5B permite probarlo en una unica GPU de consumo antes de escalar a modelos mayores.
- Asistente interno de consultas a bases de datos: integrado en una herramienta de linea de comandos o notebook, traduce preguntas de analistas a SQL para esquemas conocidos, con revision humana obligatoria dada la ausencia de benchmarks.
- Generacion de borradores de consultas en pipelines de analitica: el modelo produce un primer SQL que un ingeniero de datos revisa y optimiza, reduciendo el tiempo de escritura manual en consultas repetitivas.
- Educacion y formacion en SQL: sirve como ejemplo didactico de ajuste fino con TRL y de como un modelo pequeno puede especializarse en una tarea concreta mediante SFT.
- Base para experimentos de investigacion: util como punto de partida para comparar estrategias de ajuste (LoRA vs. full fine-tuning) en tareas text2sql con modelos de 1,5B.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, puede ejecutarse en estaciones de trabajo sin aceleradores de datacenter para tareas de generacion de SQL de baja criticidad.
- Generacion de SQL en ingles para esquemas pequenos y bien documentados: adecuado cuando el esquema cabe en el prompt y las consultas son de complejidad baja o media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,5-2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF/AWQ/GPTQ): alrededor de 1 GB para pesos, con 2-3 GB totales incluyendo overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A10, L4, A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (pipeline), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-text2sql-lora | 1,5B | no disponible (base: 32.768) | Text2sql via SFT | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens | Codigo y SQL | Apache 2.0 | Hugging Face |

La comparacion con Qwen2.5-Coder-1.5B-Instruct es la mas relevante: ese modelo esta entrenado especificamente para codigo, incluido SQL, y dispone de evaluacion publica, mientras que el ajuste de Aishwaya47 no aporta benchmarks que permitan confirmar una mejora sobre el modelo base en tareas text2sql.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base en text2sql; podria incluso degradar capacidades generales por sobreajuste.
- Dataset de entrenamiento no documentado: se desconoce la procedencia, el tamano y la calidad de los datos, lo que impide evaluar sesgos y cobertura de esquemas SQL.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar tablas, columnas o funciones SQL inexistentes; requiere validacion contra el esquema real antes de ejecutar consultas.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Contexto: no se confirma en la model card que el ajuste conserve la ventana de 32.768 tokens del modelo base; conviene verificar experimentalmente.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion hace desaconsejable su uso en produccion sin validacion previa.
- Repositorio de autor unico y sin mantenimiento documentado: cero likes y 123 descargas en el momento de la consulta, lo que sugiere escasa validacion por la comunidad.
- Inconsistencia en la model card: declara `licence: license` en el frontmatter, mientras que la licencia del repositorio es Apache 2.0; conviene tratar la licencia del repositorio como la referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishwaya47/qwen2.5-1.5b-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo relacionado Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
