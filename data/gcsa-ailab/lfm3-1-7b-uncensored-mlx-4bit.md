# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit

## Resumen

LFM3-1.7B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple de LiquidAI/LFM3-1.7B, un modelo de texto compacto de 1,73 mil millones de parametros disenado para agentes locales y aplicaciones especializadas. La variante ha sido publicada por GCSA-AiLab y aplica una modificacion de comportamiento de rechazo (denominada "abliterix" en las etiquetas del repositorio) sobre el modelo base, con el objetivo de reducir las negativas a responder en dominios restringidos.

El modelo original de Liquid AI emplea una arquitectura hibrida con 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Soporta 16 idiomas en el modelo base, aunque la ficha del repositorio declara chino e ingles como idiomas principales.

Su relevancia radica en que ofrece un modelo de 1,7B con contexto de 256K en un archivo de pesos de aproximadamente 0,923 GiB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada moderada. Esta pensado para tareas acotadas: extraccion de campos, generacion de argumentos para llamadas a funciones y salidas estructuradas, no para razonamiento complejo ni programacion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | 4 bits (MLX), un unico archivo de pesos |
| Idiomas soportados | Chino e ingles declarados en el repositorio; el modelo base soporta 16 idiomas |
| Licencia | LFM Open License v1.0 (etiqueta `other` en Hugging Face) |
| Formato de pesos | Safetensors para MLX (libreria `mlx`) |
| Tamano del repositorio | 1,0 GB (pesos: aproximadamente 0,923 GiB) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido que sustituye parte de las capas de atencion por convoluciones cortas con compuerta (13 de 24 capas), combinando 5 capas de atencion de ventana deslizante con 6 capas de atencion global. Este diseno reduce el coste computacional frente a un transformer de atencion completa y facilita el despliegue en dispositivos con recursos limitados, manteniendo una ventana de contexto de 262.144 tokens.

El entrenamiento del modelo base incluye ajuste para uso de herramientas y salida estructurada, de modo que el modelo puede extraer campos de conversaciones y generar argumentos conformes a una definicion de funcion. La variante publicada por GCSA-AiLab aplica una modificacion de comportamiento de rechazo sobre el modelo BF16 original; segun la model card, sobre un conjunto fijo de 100 prompts de Abliterix el modelo original rechazo 15. La evaluacion de la modificacion se realizo comparando distribuciones de siguiente token en 100 prompts benignos, con una divergencia KL media de aproximadamente 0,022028 respecto al original. Este dato mide solo la diferencia de distribucion en una posicion por prompt, no la diferencia en respuestas completas ni el porcentaje de capacidad retenida. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en chino e ingles (el modelo base declara 16 idiomas).
- Extraccion de campos y generacion de salidas estructuradas (JSON, por ejemplo) a partir de conversaciones.
- Soporte de llamadas a funciones y generacion de argumentos conformes a una definicion de funcion.
- Uso como agente en tareas acotadas y de un solo paso.
- Capacidad de ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Contexto largo de 262.144 tokens compartidos entre entrada y salida.
- Comportamiento de rechazo reducido respecto al modelo base (15 negativas en 100 prompts de Abliterix en la evaluacion del BF16 original).
- No dispone de vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Extraccion de campos estructurados: el modelo puede recibir un texto conversacional y devolver JSON con campos como propietario, tarea y fecha limite, usando `null` para valores ausentes, tal como ilustra el ejemplo de la model card. Es adecuado porque fue entrenado para salida estructurada y tareas acotadas.
- Generacion de argumentos para llamadas a funciones: en un pipeline de agentes, el modelo traduce una peticion en lenguaje natural a los argumentos de una funcion definida, lo que permite integrarlo como capa de enrutamiento en herramientas internas.
- Procesamiento de documentos largos en local: gracias a la ventana de 262.144 tokens, puede resumir o extraer informacion de documentos extensos sin troceado, ejecutandose en un equipo Apple Silicon.
- Asistente de atencion al cliente en dominios restringidos: la modificacion de rechazo permite gestionar consultas que el modelo base rechazaria, siempre que se revise la calidad y la seguridad de las respuestas.
- Clasificacion y etiquetado de texto en chino e ingles: el modelo puede asignar categorias a entradas de forma local, con coste bajo y sin dependencia de APIs externas.
- Ajuste fino para terminologia de dominio: al ser un modelo de 1,73B, es viable reentrenarlo o adaptarlo con datos propios para vocabulario tecnico o formatos especificos.
- Prototipado de agentes en dispositivos Apple: su tamano de 0,923 GiB en 4 bits permite iterar rapidamente en portatiles con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion recogida en la model card es la tasa de rechazo (15 de 100 prompts en el conjunto Abliterix, medida sobre el BF16 original) y la divergencia KL media de 0,022028 en 100 prompts benignos, que no constituyen benchmarks de capacidad.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos en 4 bits ocupan aproximadamente 0,923 GiB en disco; el consumo real en memoria depende del runtime y de la longitud de contexto, y no se ha publicado una cifra concreta.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M1, M2, M3 y M4 con memoria unificada). No se indica soporte para GPU NVIDIA en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada moderada; no se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: runtime de texto con soporte explicito para LFM3 sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit | 1,73B | 262.144 tokens | Chino, ingles (base: 16 idiomas) | LFM Open License v1.0 | MLX 4 bits |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | 16 idiomas | LFM Open License v1.0 | BF16 (modelo base) |
| GCSA-AiLab/LFM3-1.7B-Uncensored-Archive | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es frente al modelo base LiquidAI/LFM3-1.7B, del que esta variante se diferencia por la cuantizacion a 4 bits en MLX y por la modificacion del comportamiento de rechazo. No se dispone de datos de rendimiento comparativo entre ambas variantes.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas del modelo; es necesario revisar la calidad y la seguridad de las salidas en el caso de uso concreto.
- El propio autor advierte de que el modelo es pequeno y esta pensado para tareas acotadas; puede tener dificultades con razonamiento complejo de varios pasos o programacion autonoma.
- Riesgo de alucinacion: en tareas intensivas en conocimiento conviene incluir material de referencia en el prompt.
- Los resultados de evaluacion publicados corresponden al modelo BF16 original; las variantes cuantizadas pueden diferir.
- La tasa de rechazo no mide la exactitud ni la completitud de las respuestas.
- Los idiomas declarados en el repositorio son chino e ingles; el soporte real de otros idiomas del modelo base no esta verificado en esta variante.
- Restricciones de licencia: LFM Open License v1.0; deben conservarse los avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos del modelo base y la legislacion aplicable.
- La cuantizacion a 4 bits y la modificacion de rechazo pueden afectar a la calidad de las respuestas; se recomienda validar el export en las tareas propias antes de usarlo en produccion.
- No se ha publicado informacion sobre sesgos conocidos del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Repositorio de evaluacion original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guia original del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/LICENSE
