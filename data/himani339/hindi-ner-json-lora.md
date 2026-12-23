# Himani339/hindi-ner-json-lora

## Resumen

`Himani339/hindi-ner-json-lora` es un adaptador LoRA publicado por el usuario Himani339 sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, entrenado para extraer entidades nombradas en hindi (hindi NER) y devolverlas como JSON estricto con el esquema `{"entities": [{"text": "...", "type": "PER|ORG|LOC"}]}`. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base de Qwen.

El adaptador resuelve un problema concreto de extraccion de informacion estructurada en hindi: convertir oraciones en hindi en listas de entidades tipadas (`PER`, `ORG`, `LOC`) en formato JSON parseable, evitando post-procesado fragil. El entrenamiento se realizo con QLoRA sobre 7.996 filas de entrenamiento y 998 de validacion, con una unica epoca y seleccion de checkpoint por perdida de validacion (0,0742), en una Tesla T4 durante 61,3 minutos.

Su relevancia es acotada pero practica: es un ejemplo reproducible de adaptacion ligera de un modelo de 1.500 millones de parametros para una tarea de extraccion JSON en un idioma de bajos recursos como el hindi, con receta de entrenamiento e inferencia publicada. El repo ocupa 1,0 GB y acumula 116 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible para el adaptador; modelo base con 1.500 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA (cuantizacion de 4 bits durante el entrenamiento); no se detallan formatos de cuantizacion de inferencia |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros. La configuracion LoRA usa rango `r=16`, `alpha=32`, `dropout=0.05` y modulos objetivo `down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj, v_proj`, es decir, todas las proyecciones lineales de atencion y MLP. El entrenamiento se realizo con QLoRA (`qlora=True`), en una Tesla T4 con autocast en fp16 y pesos en fp32, durante 61,3 minutos.

Los hiperparametros de entrenamiento fueron `epochs=1.0`, `lr=0.0002`, `batch_size=4`, `grad_accum=8` y `seed=42`. El conjunto de datos tenia 7.996 filas de entrenamiento y 998 de validacion; la seleccion de checkpoint se hizo exclusivamente por perdida de validacion, sin usar el split de test, y la mejor perdida de validacion registrada fue `0,07421312481164932`. La model card no detalla el origen ni la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Extraccion de entidades nombradas en hindi con las etiquetas `PER`, `ORG` y `LOC`.
- Generacion de salida en JSON estricto con el esquema `{"entities": [{"text": "...", "type": "PER|ORG|LOC"}]}`.
- Procesamiento de oraciones en hindi (unico idioma declarado en la model card).
- Inferencia mediante PEFT sobre el modelo base Qwen2.5-1.5B-Instruct, con scripts de reproduccion publicados (`run_inference.py`, `04_evaluate.py`).
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador convierte cada oracion en una lista JSON de personas, organizaciones y lugares, lista para indexar en una base de datos o en un motor de busqueda.
- Enriquecimiento de bases de conocimiento: a partir de documentos en hindi, se poblan tablas de entidades y relaciones sin necesidad de un pipeline de NER clasico con modelos especificos por idioma.
- Anonimizacion y seudonimizacion de textos: detectar `PER` y `ORG` en hindi para enmascarar datos personales antes de almacenar o compartir documentos.
- Analisis de opinion y monitorizacion de medios: extraer que organizaciones y localizaciones aparecen en noticias en hindi para agregar cobertura por entidad.
- Procesamiento de formularios y documentos administrativos en hindi: normalizar campos de nombre, organizacion y localidad a JSON estructurado para su carga en sistemas internos.
- Evaluacion comparativa de adaptadores LoRA: el repo incluye scripts de inferencia y evaluacion que permiten reproducir predicciones y comparar el adaptador afinado frente al modelo base en la misma tarea.
- Prototipado en entornos con recursos limitados: al ser un adaptador de 1,0 GB sobre un modelo de 1.500 millones de parametros, cabe en GPU consumer y sirve para validar pipelines de extraccion JSON antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la mejor perdida de validacion durante el entrenamiento: `0,07421312481164932`. No se proporcionan cifras de precision, recall o F1 sobre el conjunto de test ni comparaciones con otros sistemas de NER en hindi.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 1,0 GB en el repo y el modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente entre 3 y 4 GB en fp16, y menos con cuantizacion de 4 u 8 bits.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, siempre que se cargue el modelo base en cuantizacion de 4 u 8 bits o en fp16 en GPUs con al menos 4-6 GB de VRAM.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; el modelo base Qwen2.5-1.5B-Instruct es compatible con vLLM, llama.cpp, Ollama y TGI, aunque la carga del adaptador LoRA depende del soporte de cada runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Himani339/hindi-ner-json-lora` | Adaptador sobre 1.500 M | No disponible | NER en hindi a JSON | No disponible | Hugging Face (116 descargas) |
| `Qwen/Qwen2.5-1.5B-Instruct` (modelo base) | 1.500 M | No disponible en esta ficha | Generacion de texto general | No disponible en esta ficha | Hugging Face |
| Otros adaptadores NER en hindi | No disponible | No disponible | NER en hindi | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial es necesario verificar los terminos del adaptador y del modelo base Qwen2.5-1.5B-Instruct.
- El adaptador solo cubre hindi (`hi`) y las etiquetas `PER`, `ORG` y `LOC`; no se declara soporte para otras etiquetas NER ni para otros idiomas.
- El entrenamiento se realizo con una unica epoca sobre 7.996 filas; no se reportan metricas de test, por lo que el rendimiento real en produccion es incierto.
- Riesgo de alucinacion: al ser un modelo generativo que produce JSON, puede inventar entidades o devolver JSON mal formado en entradas fuera de distribucion; se recomienda validar el esquema y aplicar comprobaciones de spans.
- No se detalla la composicion del dataset de entrenamiento ni si existe sesgo geografico, de genero o de dominio en las entidades anotadas.
- El adaptador depende del modelo base Qwen2.5-1.5B-Instruct; cambios de version o de tokenizer del base pueden afectar al comportamiento.
- No se declara soporte para tool calling, agentes ni modo de razonamiento extendido; no debe asumirse ninguna de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Himani339/hindi-ner-json-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
