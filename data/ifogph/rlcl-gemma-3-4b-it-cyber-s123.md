# ifogph/rlcl-gemma-3-4b-it-cyber-s123

## Resumen

El modelo `rlcl-gemma-3-4b-it-cyber-s123`, publicado por el usuario `ifogph`, es un fine-tune de `google/gemma-3-4b-it` especializado en ciberseguridad. El autor lo presenta explicitamente como un modelo de investigacion para estudiar olvido catastrofico (catastrophic forgetting): el ajuste se realizo sobre instrucciones de ciberseguridad (Trendyol instructions y SecEval) con semilla 123 y los adaptadores LoRA se fusionaron en los pesos base en bfloat16.

Se trata de un modelo multimodal de tipo image-text-to-text con 4.300.079.472 parametros en sus pesos completos segun los metadatos del Hub, y un tamano de repositorio de 13,3 GB. La receta empleada (LoRA con rango 512 y alpha 1024, batch 16, una epoca, learning rate 1e-4, AdamW con weight decay 0.1) busca mejorar la tarea propia de ciberseguridad a costa de degradar otras capacidades, y el propio autor documenta que la puntuacion en su tarea especifica pasa de 0,672 a 0,812 tras el ajuste.

Su relevancia es por tanto metodologica, no de produccion: sirve como referencia reproducible (incluye el commit de codigo y los checkpoints de los adaptadores) para medir cuanto olvida un fine-tune agresivo de un modelo de 4B y como afecta a las habilidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal derivada de Gemma 3 (`gemma3`, pipeline image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de `google/gemma-3-4b-it`; sin datos en la model card) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors, libreria `transformers`; incluye adaptadores LoRA en `checkpoints/` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, arquitectura `gemma3` con capacidad de entrada de imagen y texto. El ajuste se aplico mediante LoRA con rango 512 y alpha 1024, sobre batches de 16, durante 1 epoca y con learning rate 1e-4 usando AdamW con weight decay 0.1. Los adaptadores resultantes se fusionaron en los pesos base y se publicaron en bfloat16. No se incorporo un token de fin de turno a las respuestas de entrenamiento, un detalle que el autor senala explicitamente y que puede afectar al formato de las generaciones.

El conjunto de entrenamiento combina las instrucciones de ciberseguridad de Trendyol y SecEval, con semilla 123. El autor no documenta el numero de tokens ni la composicion detallada del dataset, ni si se aplicaron fases de RLHF o DPO. El objetivo declarado no es maximizar rendimiento general, sino disponer de un caso controlado de olvido catastrofico: la puntuacion en la tarea propia pasa de 0,672 a 0,812 antes y despues del ajuste, mientras se espera degradacion en el resto de habilidades. El repositorio incluye el commit de codigo `c277b85d31a9686cb60859f817f45529731db40a` para reproducir la receta.

## Capacidades

- Generacion de texto y respuesta conversacional mediante el formato instruct de Gemma 3.
- Entrada multimodal texto-imagen, heredada del pipeline `image-text-to-text` del modelo base.
- Especializacion en tareas de ciberseguridad: el fine-tune se entreno con instrucciones de Trendyol y el conjunto SecEval.
- Capacidad de estudio de olvido catastrofico: los pesos fusionados permiten comparar el antes y el despues frente al modelo base.
- Integracion con el ecosistema `transformers` y `text-generation-inference`, con `endpoints_compatible` segun las etiquetas del Hub.
- No hay documentacion sobre soporte de tool calling, function calling, modos de razonamiento ni capacidades de audio.

## Casos de uso

- Investigacion sobre olvido catastrofico: entrenar una variante equivalente partiendo de `checkpoints/` o de la receta con la semilla 123 y comparar puntuaciones frente al modelo base en tareas generales.
- Evaluacion de LoRA de alto rango: el rango 512 con alpha 1024 es un punto de partida util para estudiar el compromiso entre adaptacion y retencion de conocimientos.
- Analisis de fallos de formato: la ausencia de token de fin de turno en las respuestas de entrenamiento permite estudiar como afecta al corte de las generaciones del modelo instruct original.
- Banco de pruebas de ciberseguridad: usar el modelo como baseline afinado en SecEval para medir la distancia respecto a modelos de 4B sin ajuste.
- Docencia y demostraciones: ilustrar con un modelo de 4.300 millones de parametros y pesos en bfloat16 como un ajuste agresivo mejora una tarea concreta y degrada el resto.
- Seleccion de datos de entrenamiento: comparar la mezcla Trendyol instructions y SecEval con otras recetas para calibrar cuantos datos de dominio son necesarios para subir la puntuacion de 0,672 a 0,812.

## Benchmarks y rendimiento

Unico dato publicado en la model card: puntuacion en la tarea propia de ciberseguridad, 0,672 antes del ajuste y 0,812 despues.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, SecEval parcial ni metricas de retencion de habilidades generales).

## Requisitos de hardware

- Pesos en bfloat16: aproximadamente 8,6 GB solo para los pesos de 4.300.079.472 parametros, mas la memoria de activaciones y del codificador visual del modelo base; el repositorio ocupa 13,3 GB, incluyendo adaptadores y resultados.
- Inferencia en GPU consumer: cabe en tarjetas de 16 GB o superiores como RTX 4080, RTX 4090 o RTX 5090 en bfloat16 con cuantizacion y contexto moderados; en tarjetas de 12 GB sera necesario cuantizacion de 8 o 4 bits.
- GPU de centro de datos recomendadas: A100 40/80 GB, H100 o L40S para servir el modelo sin cuantizar y con contexto largo.
- Despliegue: compatible con `transformers` y `text-generation-inference` segun las etiquetas del Hub; no se documenta soporte de GGUF, llama.cpp ni Ollama, aunque podria convertirse desde safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-4b-it-cyber-s123 | 4.300.079.472 | No disponible | Fine-tune LoRA de ciberseguridad orientado a investigacion | Gemma Terms of Use | Hugging Face, 0 descargas y 0 likes |
| google/gemma-3-4b-it | 4,3B aprox. segun la base | No disponible en la informacion proporcionada | Modelo instruct multimodal generalista | Gemma Terms of Use | Referencia publica del modelo base |
| Modelos de ciberseguridad de 4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada por el autor es el par antes/despues del ajuste dentro del mismo modelo: 0,672 frente a 0,812 en la tarea propia. No hay datos que permitan comparar con otros fine-tunes de Gemma 3 4B en ciberseguridad.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es peor en habilidades distintas a su tarea: el olvido catastrofico es el fenomeno estudiado, no un efecto colateral accidental.
- Resultados escasos: solo se publica una puntuacion (0,672 a 0,812) sin especificar la metrica ni el conjunto exacto de evaluacion.
- La ausencia de token de fin de turno en las respuestas de entrenamiento puede degradar el formato de salida en conversaciones multi-turno.
- Riesgo de alucinacion no evaluado; el ajuste sobre datos de ciberseguridad puede incrementar respuestas seguras en forma pero incorrectas en contenido tecnico.
- Idiomas soportados no documentados; no hay garantia de comportamiento en castellano.
- Longitud de contexto y tipos de cuantizacion no documentados en la ficha.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de Google, incluida la politica de uso prohibido de la Gemma.
- Sin senales de validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no es un modelo para produccion sin evaluacion propia.
- El repositorio incluye adaptadores y resultados; hay que verificar la procedencia de cada carpeta antes de integrar los pesos en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-4b-it-cyber-s123
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Commit de codigo citado por el autor: c277b85d31a9686cb60859f817f45529731db40a (repositorio sin URL en la informacion disponible)
