# addidas9876/gemma-4-e4b-shakespeare-lora

## Resumen

Gemma 4 E4B Shakespeare LoRA es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario addidas9876 que se aplica sobre el modelo base google/gemma-4-E4B-it. Su proposito es transferir el estilo del ingles moderno temprano de las obras de Shakespeare a las respuestas del modelo, manteniendo el contenido factual de la respuesta original. El adaptador no modifica el conocimiento del modelo base: solo altera el registro linguistico cuando se activa mediante un system prompt especifico.

El adaptador se entreno con QLoRA y la libreria Unsloth sobre un conjunto de 1.581 ejemplos derivados de databricks/databricks-dolly-15k, de los cuales 1.423 fueron reescritos en estilo shakespeariano por Gemma 4 12B y filtrados con diez reglas de calidad, mientras que 158 se mantuvieron en ingles moderno plano para que el adaptador no fuerce el estilo cuando no se le pide. El entrenamiento se realizo en una unica GPU NVIDIA T4 de 16 GB, con rango LoRA 16, alpha 16 y aproximadamente 35 millones de parametros entrenables (0,44% del total).

Es relevante como ejemplo de adaptacion de estilo ligera y reproducible: demuestra que un adaptador de bajo rango puede modificar el registro de un modelo instruct sin degradar sustancialmente la correccion de las respuestas, y que el entrenamiento cabe en hardware de consumo profesional. El repositorio ocupa 0,2 GB y la licencia del adaptador es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (modelo base google/gemma-4-E4B-it); QLoRA con cuantizacion 4-bit NF4 del base |
| Parametros totales | No disponible para el adaptador; el modelo base no reporta cifra en la informacion disponible |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Parametros entrenables | ~35 millones (0,44% del modelo base) |
| Longitud de contexto | 1.024 tokens (max_seq_length usado en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA) en entrenamiento; el adaptador puede cargarse en 4-bit o 16-bit via PEFT/Unsloth |
| Idiomas soportados | Ingles (en); el resto no disponible |
| Licencia | Apache 2.0 (adaptador); datos derivados de Dolly 15k (CC BY-SA 3.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las proyecciones de atencion y MLP del modelo base Gemma 4 E4B-it, que se mantiene congelado en cuantizacion 4-bit NF4 durante el entrenamiento (QLoRA). El entrenamiento se realizo con Unsloth, optimizador AdamW de 8 bits, tasa de aprendizaje 2e-4 con schedule lineal, tamano de batch efectivo 8, dos epocas (396 pasos) y longitud maxima de 1.024 tokens. La perdida se calcula unicamente sobre los tokens de respuesta, no sobre el prompt, lo que concentra el aprendizaje en el estilo de salida.

Los datos de entrenamiento constan de 1.581 ejemplos: 1.423 respuestas humanas de Dolly 15k reescritas en ingles moderno temprano por Gemma 4 12B con la instruccion de preservar todos los hechos, y posteriormente filtradas con diez reglas de calidad; los 158 ejemplos restantes se dejaron en ingles moderno plano y sin system prompt, de modo que el adaptador permanece en registro normal cuando no se activa la instruccion de estilo. No se reporta uso de RLHF ni DPO. La innovacion principal es de bajo coste: un adaptador de ~35M de parametros entrenado en una T4 de 16 GB que modifica el estilo sin reentrenar el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con registro shakespeariano (thou, thee, hath, doth, 'tis, prithee) cuando se usa el system prompt de estilo.
- Transferencia de estilo controlada: mantiene el ingles moderno plano si no se incluye el system prompt de Shakespeare.
- Preservacion del contenido factual de la respuesta original, segun la evaluacion del autor (similitud semantica de 0,64 frente a 0,50-0,51 del base con prompt).
- Respuestas mas variadas: reduce la proporcion del mismo vocablo de apertura al 16% frente al 96-100% del base con prompt.
- Soporte de conversacion multi-turno mediante plantilla de chat del tokenizador del base (apply_chat_template).
- Capacidad de desactivar el modo thinking del modelo base mediante enable_thinking=False en la plantilla de chat.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Demostraciones educativas de estilo literario: el adaptador responde preguntas generales en ingles moderno temprano, util para clases de literatura o historia de la lengua que quieran ilustrar el registro de Shakespeare sin preparar prompts largos.
- Prototipado de personajes conversacionales: integrar el adaptador en un chatbot de tematica teatral o de ficcion historica donde el tono arcaico aporte valor, aprovechando que el contenido sigue siendo correcto.
- Generacion de dialogos para teatro o narrativa historica: el modelo produce parrafos con ritmo e imagenes shakespearianas a partir de una pregunta o consigna, como punto de partida para escritura creativa.
- Pruebas de transferencia de estilo en investigacion: sirve como caso reproducible de QLoRA de bajo rango (35M de parametros, 0,44%) para estudiar como afecta el ajuste de estilo a la correccion factual.
- Evaluacion de pipelines de adaptadores PEFT: ejemplo minimo para validar carga de adaptadores con Unsloth o PEFT, cuantizacion 4-bit y plantillas de chat en entornos de CI.
- Experimentos de control de estilo condicional: el diseno con ejemplos sin system prompt permite probar mecanismos de activacion/desactivacion de estilo en produccion sin cambiar de modelo.
- Docencia sobre entrenamiento eficiente: el repositorio documenta hiperparametros, hardware (una T4) y proceso de filtrado, lo que lo convierte en material de referencia para talleres de fine-tuning.

## Benchmarks y rendimiento

Evaluacion del autor sobre 200 preguntas no vistas de Dolly:

| Metrica | Solo prompt de estilo | Prompt de estilo + "be short" | Este adaptador |
|---|---|---|---|
| Puntuacion de estilo (clasificador, 0-1) | 0,80 | 0,87 | 0,51 |
| Significado preservado (similitud, 0-1) | 0,50 | 0,51 | 0,64 |
| Correccion (juez LLM, 1-5) | 4,54 | 4,20 | 4,22 |
| Respuestas truncadas | 71,5% | 0% | 0% |
| Palabra de apertura mas comun | 100% | 96% | 16% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa ~0,2 GB; con el modelo base en 4-bit NF4 el conjunto cabe en una GPU de 16 GB (el autor entreno en una NVIDIA T4 de 16 GB).
- GPU recomendadas: NVIDIA T4 (16 GB) para entrenamiento e inferencia basica; A100, H100 o RTX 4090 para mayor throughput y contextos mas largos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM en cuantizacion 4-bit (RTX 4080, RTX 4090, RTX A4000); en 8 GB no se garantiza con el base en 4-bit.
- Opciones de despliegue: Unsloth (FastModel), PEFT, Transformers con bitsandbytes; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 4 E4B Shakespeare LoRA) | ~35M entrenables sobre base E4B | 1.024 (entrenamiento) | LoRA de estilo | Apache 2.0 | Hugging Face, 25 descargas |
| Gemma 4 E4B-it + prompt de estilo | Base completo | Contexto nativo del base (no disponible) | Prompt engineering | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de estilo genericos | Variable | Variable | LoRA | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otros adaptadores de estilo en la informacion proporcionada.

## Limitaciones y advertencias

- Puede afirmar hechos incorrectos con seguridad, especialmente en trivia, fechas y numeros; el 8,5% de sus respuestas fueron calificadas como claramente erroneas por el juez automatico. No debe usarse como fuente de hechos.
- El estilo es moderado: emplea arcaismos de forma natural, no en cada frase, por lo que no reproduce plenamente el registro shakespeariano.
- La evaluacion se realizo unicamente con juez automatico, sin validacion humana.
- El adaptador esta pensado para diversion, docencia y experimentos, no para aplicaciones donde la precision sea critica.
- Solo se documento entrenamiento y evaluacion en ingles; el comportamiento en otros idiomas no esta disponible.
- La longitud de contexto practica esta limitada a 1.024 tokens por la configuracion de entrenamiento; contextos mayores no estan validados.
- La licencia Apache 2.0 del adaptador no cubre los datos de entrenamiento derivados de Dolly 15k, que estan bajo CC BY-SA 3.0; conviene revisar obligaciones de atribucion si se redistribuye.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/addidas9876/gemma-4-e4b-shakespeare-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del autor (codigo, evaluacion y write-up): https://github.com/mazenelsayedsm/speak-like-shakespeare
- Dataset de entrenamiento: https://huggingface.co/datasets/databricks/databricks-dolly-15k
