# jasonjimnz/BOE-SHEL-ministral-25-merged-v1

## Resumen

BOE-SHEL-ministral-25-merged-v1 es un modelo de generacion de texto de 8.020 millones de parametros derivado de jasonjimnz/Ministral-8B-Instruct-2410 y especializado, segun sus etiquetas, en dominio legal en espanol. Lo publica el usuario jasonjimnz como resultado de un fine-tune con LoRA entrenado en GPUs dedicadas "Nan" y fusionado posteriormente mediante `merge_and_unload` de PEFT en CPU para obtener un checkpoint completo en safetensors.

Forma parte de una cadena iterativa de checkpoints (la iteracion v1 se entrena sobre el merged de la anterior), con el identificador interno `ckpt-ministral-25-it1`. El dataset de entrenamiento es privado y no se publica, y en el momento de su publicacion no consta ningun resultado de evaluacion registrado. La relevancia practica es limitada: se trata de un experimento de ajuste fino de dominio que hereda la arquitectura y la longitud de contexto del modelo base Mistral/Ministral, con licencia MIT, pero sin evidencia publicada de mejora frente a ese base.

El repositorio ocupa 16,1 GB, no registra descargas ni "likes" en el momento de la consulta y se publico el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-8B-Instruct-2410); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 8.019.808.256 (8,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Ministral-8B-Instruct-2410) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en safetensors sin cuantizar |
| Idiomas soportados | No disponibles en metadatos; la etiqueta de idioma es `es` (espanol) |
| Licencia | MIT |
| Formato de pesos | Safetensors (checkpoint completo tras fusionar el LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `jasonjimnz/Ministral-8B-Instruct-2410`, un modelo instructivo de 8,02 B de parametros de la familia Ministral/Mistral, con arquitectura transformer decoder-only. Sobre esa base se aplico un fine-tune LoRA supervisado con formato JSONL de tipo `messages` (conversacional e instructivo) en GPUs dedicadas, seguido de una fusion `merge_and_unload` con PEFT ejecutada en CPU para generar un checkpoint de pesos completos en safetensors.

El dataset de entrenamiento es privado (sub-dataset generado para el tema dentro de un almacen RustFS, segun la model card) y no se publica, por lo que se desconocen el numero de tokens, la composicion, el ratio de datos legales frente a datos generales y si hubo etapas de RLHF o DPO. La model card indica que cada iteracion de la cadena entrena sobre el merged de la anterior, lo que acumula pesos de ajustes sucesivos. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, MoE, SSM) ni configuracion de hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto conversacional e instructiva heredada del base Ministral-8B-Instruct-2410.
- Especializacion declarada en dominio legal en espanol (etiquetas `legal`, `es`, `boe-shel`), aunque no se publica evidencia cuantitativa de esa especializacion.
- Soporte de formato de conversacion `messages`, apto para pipelines de chat multi-turno.
- Compatible con Transformers, text-generation-inference y endpoints compatibles (segun metadatos del Hub).
- Razonamiento, codigo y matematicas: capacidades del modelo base, sin evaluacion especifica publicada para este checkpoint.
- Tool calling / function calling y comportamiento agente: no documentado en la informacion proporcionada para este checkpoint.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es `text-generation`.
- Modo "thinking" o etiquetas think: no documentado.

## Casos de uso

- Clasificacion y resumen de textos legales en espanol: el modelo puede recibir documentos del Boletin Oficial del Estado o normativa y devolver resumenes o extraccion de metadatos en formato conversacional, aprovechando el ajuste de dominio declarado.
- Asistencia en consultas sobre normativa: integrado en un chatbot de preguntas y respuestas sobre legislacion, con recuperacion aumentada (RAG) que aporte los articulos relevantes en el prompt.
- Redaccion asistida de borradores administrativos: generacion de plantillas, escritos y notificaciones a partir de instrucciones estructuradas en formato `messages`.
- Etiquetado y anonimizacion de expedientes: extraccion de entidades y campos clave de documentos legales como paso previo a pipelines de gestion documental.
- Generacion de datos sinteticos legales: produccion de pares pregunta-respuesta en espanol para ampliar datasets de entrenamiento de otros modelos del mismo dominio.
- Prototipado de asistentes internos: despliegue en entornos de investigacion con vLLM o TGI via API compatible con OpenAI, dado el tag `endpoints_compatible`.
- Evaluacion comparativa de ajustes LoRA: uso como punto de control intermedio en la cadena de iteraciones para medir el efecto acumulado de los merges.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "(sin eval registrado todavía)".

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16 GB solo para pesos, mas cache KV; en la practica, 18-24 GB para contexto moderado. Coherente con el tamano del repositorio (16,1 GB).
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB de pesos (estimaciones teoricas a partir de los 8,02 B de parametros; no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servicio; en consumer, RTX 4090 (24 GB) en BF16 o RTX 3090 (24 GB) con margen ajustado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en BF16 con contexto limitado, y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference (tag oficial), vLLM (mencionado en la model card como motivo para fusionar el LoRA fuera de la GPU), y llama.cpp/Ollama tras convertir los pesos a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-25-merged-v1 | 8,02 B | No disponible | Sin evals registrados | MIT | Hugging Face, 0 descargas |
| jasonjimnz/Ministral-8B-Instruct-2410 (base) | 8,02 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (modelo base declarado) |
| Ministral-8B-Instruct-2410 (familia Mistral) | 8 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Otros ajustes legales en espanol de ~8 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos disponibles: no se han proporcionado cifras de benchmarks ni especificaciones de contexto de las alternativas, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay evidencia de que el ajuste LoRA mejore al modelo base en tareas legales o generales, ni de que no lo degrade.
- Dataset de entrenamiento privado y no documentado: no se puede auditar la procedencia, la licencia de los datos ni la posible contaminacion con benchmarks.
- Riesgo de alucinacion en dominio legal: como todo modelo generativo de 8 B, puede citar normativa, articulos o fechas inexistentes; en un contexto juridico esto es critico y exige verificacion humana y RAG con fuentes oficiales.
- Sesgos: no se documentan analisis de sesgo; se heredan los del modelo base y los del corpus privado de ajuste.
- Idioma: solo se declara la etiqueta `es`; el rendimiento en otros idiomas y en variantes del espanol no esta verificado.
- Longitud de contexto: no se especifica en la informacion proporcionada; debe consultarse la configuracion del base antes de disenar prompts largos.
- Licencia MIT: permite uso comercial y modificacion con atribucion; sin embargo, al derivar del base Ministral, deben respetarse tambien las condiciones de la licencia original del base, no detalladas aqui.
- Modelo experimental de cadena iterativa: el merge acumulado de LoRA sucesivos puede provocar deriva de pesos y perdida de capacidades generales; no hay evals que lo descarten.
- Repositorio sin traccion: 0 descargas y 0 "likes" en el momento de la consulta, lo que reduce la probabilidad de soporte o mantenimiento.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ): desplegar en hardware consumer requiere convertir o cuantizar manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-25-merged-v1
- Modelo base declarado: https://huggingface.co/jasonjimnz/Ministral-8B-Instruct-2410
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
