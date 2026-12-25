# K-Ai-Official/Kosei-6-E4B

## Resumen

Kosei 6 E4B es un modelo de lenguaje multilingue desarrollado por K-Ai, obtenido mediante ajuste fino (QLoRA) sobre la variante instruction-tuned de Gemma 4 E4B de Google. Esta disenado como asistente conversacional en indonesio, ingles y japones, con enfasis en matematicas, programacion en Python, preguntas de opcion multiple y uso de herramientas (tool calling) en el formato nativo de Gemma 4.

El modelo es la sexta iteracion de la familia Kosei (sucede a Kosei 5 E4B, que a su vez sucedia a Kosei 4 4B). El objetivo principal de esta version es corregir una debilidad detectada en Kosei 5: la invocacion innecesaria de herramientas en prompts que no las requerian (3 de 12 casos medidos), ademas de ampliar la variedad de herramientas y anadir ejemplos de restriccion (cuando no usar herramientas).

Se trata de una version temprana de investigacion: aproximadamente 599 pasos de optimizador sobre unos 4792 ejemplos, entrenada con QLoRA en una unica NVIDIA T4 y con el adaptador fusionado en los pesos base. El autor recomienda explicitamente tratarlo como modelo de investigacion y no como asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, base `google/gemma-4-E4B-it`) |
| Parametros totales | No disponible (el autor indica ~4,5B efectivos y ~8B incluyendo embeddings, sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; no se especifican cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 16,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, una arquitectura transformer multimodal de la familia Gemma 4 con capacidad image-text-to-text (el pipeline declarado es text-generation). El ajuste fino se realizo con QLoRA sobre una unica NVIDIA T4, con el adaptador posteriormente fusionado en los pesos base. El presupuesto de entrenamiento fue de aproximadamente 599 pasos de optimizador sobre unos 4792 ejemplos, el mismo presupuesto que Kosei 5.

Los datos de entrenamiento provienen del dataset publicado `K-Ai-Official/Kosei-6-SFT` (revision `17173ce2bf`), con una mezcla de fuentes publicas (ARC, auto-wiki-qa, Aya, GlobalMMLU, GSM8K, MATH, MBPP, OpenCode, TyDi QA) y datos sinteticos generados por K-Ai (problemas matematicos con respuesta calculada por programa, ejemplos de restriccion de herramientas, llamadas a herramientas y conversaciones con dos tool calls en un mismo turno). La distribucion de tokens por idioma es aproximadamente 35,5 % ingles, 32,7 % indonesio y 31,7 % japones. Las herramientas entrenadas son `web_search(query)`, `calculator(expression)` y `get_current_datetime(timezone)` (nombre IANA, por ejemplo `Asia/Jakarta`), en el formato nativo de tool calling de Gemma 4.

## Capacidades

- Generacion de texto conversacional e instrucciones en indonesio, ingles y japones.
- Razonamiento matematico paso a paso (estilo GSM8K y MATH) y problemas de palabras en indonesio y japones.
- Programacion en Python.
- Respuesta a preguntas de opcion multiple.
- Tool calling en el formato nativo de Gemma 4 con tres herramientas: `web_search`, `calculator` y `get_current_datetime`.
- Capacidad de abstenerse de usar herramientas cuando no son necesarias (ejemplos de restriccion anadidos en esta version).
- Manejo de conversaciones con dos llamadas a herramientas en un mismo turno.
- Entrada multimodal (image-text-to-text), heredada del modelo base Gemma 4 E4B.
- Capacidad multilingue limitada a los tres idiomas de entrenamiento (id, en, ja).

## Casos de uso

- Asistente conversacional en indonesio, ingles o japones: el modelo puede mantener conversaciones multi-turno y responder preguntas generales en los tres idiomas, aprovechando el ajuste especifico sobre el modelo base.
- Resolucion de problemas matematicos con calculadora: el modelo invoca `calculator(expression)` para aritmetica no trivial y responde directamente cuando el calculo es sencillo, gracias a los ejemplos de restriccion anadidos en Kosei 6.
- Generacion y asistencia de codigo Python: util para tareas de programacion sencilla y explicacion de conceptos, con el dataset OpenCode y MBPP como base de entrenamiento.
- Agente con busqueda web: el modelo emite llamadas `web_search(query)` en formato nativo; el desarrollador debe ejecutar la busqueda y devolver el resultado como mensaje de herramienta para continuar la generacion.
- Conversion de unidades, divisas y porcentajes: las herramientas de calculo y los ejemplos sinteticos de conversion permiten resolver este tipo de consultas de forma estructurada.
- Aritmetica de fechas y zonas horarias: mediante `get_current_datetime(timezone)` con nombres IANA, el modelo puede responder consultas dependientes de la fecha actual.
- Evaluacion de modelos de investigacion en entornos academicos: al publicarse el dataset de SFT y los detalles de entrenamiento, sirve como caso de estudio reproducible de ajuste fino con QLoRA en hardware de gama baja (una T4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion propia sobre un caso concreto (3 de 12 prompts de "no tool needed" en Kosei 5), pero no se proporcionan tablas de MMLU, HumanEval, GSM8K ni similares para Kosei 6 E4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El autor indica ~4,5B parametros efectivos y ~8B incluyendo embeddings, sin verificar; el tamano del repo es de 16,0 GB en safetensors.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una unica NVIDIA T4 con QLoRA.
- Encaje en GPU de consumo: no confirmado; dado el tamano del repo (16 GB) y el rango de parametros efectivos, la inferencia en precision completa no cabe en GPU de consumo habituales, pero no hay datos oficiales de cuantizacion.
- Opciones de despliegue: transformers (con `AutoProcessor` y `AutoModelForMultimodalLM`, `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kosei 6 E4B | ~4,5B efectivos (~8B con embeddings, sin verificar) | No disponible | id, en, ja | Apache-2.0 | Ajuste fino QLoRA de Gemma 4 E4B-it; tool calling nativo |
| Kosei 5 E4B | No disponible | No disponible | id, en, ja | No disponible | Version anterior; debilidad conocida en uso innecesario de herramientas |
| Gemma 4 E4B-it (base) | ~4,5B efectivos (~8B con embeddings, segun el autor) | No disponible | No disponible | No disponible | Modelo base instruction-tuned de Google; multimodal |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version temprana de investigacion: el autor recomienda explicitamente no usarlo como asistente de produccion.
- Entrenamiento limitado: ~599 pasos de optimizador y ~4792 ejemplos, con una mezcla de datos sinteticos y publicos de tamano reducido.
- Riesgo de invocacion innecesaria o ausencia de invocacion de herramientas: los datos de herramientas son sinteticos y limpios, por lo que la salida real de las herramientas puede ser mas ruidosa de lo visto en entrenamiento.
- Seguridad en la ejecucion de herramientas: el autor advierte de validar siempre los argumentos antes de ejecutar y de no pasar la expresion de la calculadora a `eval` de Python; usar un evaluador basado en AST que solo permita numeros y `+ - * / % **`.
- Cobertura idiomatica limitada a indonesio, ingles y japones; el rendimiento en otros idiomas no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache-2.0 en el modelo, pero el dataset de SFT mezcla fuentes con licencias distintas (CC BY-SA 4.0, MIT, CC BY 4.0, Apache-2.0 y datos sinteticos de K-Ai); conviene revisar la visibilidad y las licencias por fuente del repositorio del dataset antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/Kosei-6-E4B
- Dataset de SFT: https://huggingface.co/datasets/K-Ai-Official/Kosei-6-SFT (revision `17173ce2bf`)
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Referencia Aya (Singh et al., 2024): no disponible como enlace en la informacion proporcionada
- Referencia TyDi QA (Clark et al., 2020): no disponible como enlace en la informacion proporcionada
- Repositorio auto-wiki-qa (Nagoya University): no disponible como enlace en la informacion proporcionada
