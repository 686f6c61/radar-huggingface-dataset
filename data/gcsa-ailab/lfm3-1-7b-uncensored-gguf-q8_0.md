# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0

## Resumen
LFM3-1.7B-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo LiquidAI/LFM3-1.7B, un modelo de lenguage compacto de 1.728.801.600 parametros disenado por Liquid AI para agentes locales y aplicaciones especializadas. GCSA-AiLab publica esta variante con el filtrado de seguridad reducido (proceso que la model card denomina "abliterix"), orientada a despliegue en el borde ("edge-deployment") y a entornos de investigacion controlados.

El modelo original emplea una arquitectura hibrida de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Destaca por su entrenamiento en uso de herramientas y salida estructurada, lo que permite extraer campos de conversaciones y generar argumentos conformes a definiciones de funciones.

Su relevancia actual radica en ofrecer un modelo de ~1,7B parametros capaz de ejecutarse en hardware modesto con una ventana de contexto muy amplia, aunque la variante "uncensored" implica riesgos de seguridad que la propia model card advierte explicitamente. La model card indica que soporta 16 idiomas en el modelo original, mientras que los metadatos del Hub solo declaran zh y en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global (segun model card del modelo base) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida (especificacion upstream) |
| Tipos de cuantizacion | Q8_0 (unica variante en este repositorio) |
| Idiomas soportados | zh, en segun metadatos del Hub; la model card menciona 16 idiomas en el modelo original |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (archivo LFM3-Q8_0.gguf, ~1.719 GiB) |

## Arquitectura y entrenamiento
La arquitectura del modelo base LiquidAI/LFM3-1.7B es una hibrida de 24 capas: 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta combinacion reduce el coste computacional frente a un transformer de atencion completa mientras mantiene una ventana de contexto de 262.144 tokens. El modelo recibe texto y produce texto, datos estructurados o llamadas a herramientas.

Esta variante concreta es una cuantizacion Q8_0 y una modificacion del comportamiento de rechazo ("abliterix") realizada por GCSA-AiLab sobre el modelo BF16 original. La model card reporta que, sobre un conjunto fijo de 100 prompts de Abliterix, el modelo BF16 de origen rechazo 15. En 100 prompts benignos separados se comparo la distribucion de siguiente token a vocabulario completo en una posicion por prompt, con una KL media del original al modelo exportado de aproximadamente 0,022028; la propia card advierte de que esta metrica no mide diferencias de respuesta completa ni el porcentaje de capacidad retenida. No se detallan los datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF/DPO) en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en chino e ingles (16 idiomas citados en la model card del modelo base).
- Uso de herramientas y function calling: generacion de argumentos conformes a una definicion de funcion.
- Salida estructurada: extraccion de campos de conversaciones, por ejemplo devolver JSON con propietario, tarea y fecha limite.
- Razonamiento acotado y tareas de un solo paso; la model card advierte de que el modelo puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Conversacion multi-turno dentro de una ventana de contexto de 256K tokens.
- Comportamiento de rechazo reducido respecto al modelo original (15 rechazos de 100 en el conjunto Abliterix del BF16 de origen).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Extraccion de datos estructurados de conversaciones: el modelo puede recibir un dialogo y devolver JSON con los campos solicitados (propietario, tarea, fecha limite), gracias a su entrenamiento en salida estructurada y su ventana de 256K tokens.
- Integracion en agentes locales con llamadas a funciones: el soporte de tool calling permite conectar el modelo a APIs internas en despliegues de borde sin depender de la nube.
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens permite resumir o consultar documentos extensos, siempre que la memoria del runtime lo permita.
- Clasificacion y enrutado de tickets: con prompts acotados y ejemplos de referencia, el modelo puede asignar categorias o extraer entidades en un pipeline de soporte.
- Prototipado de asistentes multilingues zh/en: su soporte nativo de chino e ingles y su tamano de 1,7B lo hacen apto para demos y pruebas en equipos modestos.
- Ajuste fino para terminologia de dominio: la model card indica que el modelo puede afinarse sobre datos de dominio para formatos y vocabulario especificos, por ejemplo en entornos de investigacion con jerga controlada.
- Entornos de investigacion sobre seguridad y refusal: la reduccion del filtrado lo hace util para estudiar comportamiento de rechazo y evaluacion de sesgos en laboratorio, no para produccion publica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el numero de rechazos (15 de 100 prompts en el conjunto Abliterix, sobre el BF16 de origen) y una divergencia KL media de 0,022028 en 100 prompts benignos, metricas que no equivalen a benchmarks de capacidad.

## Requisitos de hardware
- El archivo GGUF Q8_0 ocupa aproximadamente 1.719 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto.
- Con cuantizacion Q8_0, se estima que el modelo cabe en GPUs de consumo con al menos 8 GB de VRAM para contextos moderados; el uso de la ventana completa de 256K tokens exige mucha mas memoria y no hay cifras publicadas.
- GPUs recomendadas: no disponible en la informacion proporcionada; por tamano, tarjetas de gama media como RTX 3060/4060 o superiores son candidatas, aunque no se documentan pruebas.
- Si cabe en GPU de consumo: el archivo de ~1,7 GiB sugiere que si para contextos cortos, pero no se han publicado mediciones.
- Opciones de despliegue: la model card exige un runtime de texto con soporte explicito de LFM3; no se documentan compatibilidades concretas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de comparativa en la informacion disponible. Como referencia del propio material, esta variante se basa en LiquidAI/LFM3-1.7B y existe un repositorio de archivo del mismo autor (GCSA-AiLab/LFM3-1.7B-Uncensored-Archive) con evaluaciones BF16; no se ofrecen resultados frente a otros modelos de la misma categoria.

## Limitaciones y advertencias
- El filtrado de seguridad esta significativamente reducido: la model card advierte de riesgo de salidas sensibles, controvertidas o inapropiadas.
- No es apto para audiencias generales, entornos publicos, usuarios menores ni aplicaciones que requieran alta seguridad segun la propia advertencia.
- Recomendado para investigacion, pruebas o entornos controlados; la card desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion: es un modelo de 1,7B de parametros; la model card aconseja incluir material de referencia en tareas intensivas en conocimiento y advierte de dificultades con razonamiento multi-paso complejo o programacion autonoma.
- La evaluacion de KL (0,022028) no mide diferencias de respuesta completa ni la capacidad retenida, y los resultados de la evaluacion corresponden al modelo BF16, no a esta cuantizacion Q8_0.
- El numero de rechazos (15 de 100) no mide la precision ni la completitud de las respuestas.
- Restricciones de licencia: lfm-open-license-v1.0; hay que seguir los terminos upstream y las leyes aplicables, y conservar avisos de licencia, copyright y atribucion al redistribuir.
- No se documentan limitaciones especificas de idioma o de contexto adicionales a las citadas en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/pt.md
- Tablas de evaluacion del BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Archivos fuente (commit 0d4a72be): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Archivo GGUF: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/LFM3-Q8_0.gguf
