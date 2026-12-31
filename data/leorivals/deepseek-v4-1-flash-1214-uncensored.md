# LeoRivals/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base DeepSeek-V4.1-Flash-1214 de deepseek-ai, publicado por el usuario LeoRivals bajo el paraguas del proyecto OpenUncensored. El ajuste aplica tecnicas de abliteration para eliminar el comportamiento de rechazo ante peticiones consideradas sensibles, manteniendo el resto de capacidades del modelo original.

El modelo esta orientado a generacion de texto conversacional y tareas multimodal image-text-to-text, segun la etiqueta de pipeline de Hugging Face. Su relevancia radica en que ofrece una alternativa sin censura con una degradacion medida y acotada respecto al modelo base, documentada mediante evaluaciones propias de rechazos y divergencia KL.

Las etiquetas del repositorio indican pesos en safetensors con cuantizacion de 8 bits y fp8, una licencia MIT y compatibilidad con endpoints. La informacion publica no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto del modelo base, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; familia DeepSeek) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano de 510,3 GB, pipeline image-text-to-text, modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 con relacion de finetune. El recuento de parametros no esta verificado y no debe inferirse de esa cifra.

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo base ni sobre su proceso de preentrenamiento o datos de entrenamiento. La etiqueta deepseek_v41 sugiere que se construye sobre la familia DeepSeek, pero no se detallan capas, modulacion MoE ni mecanismos de atencion.

El ajuste especifico de esta version consiste en una edicion de tipo abliteration sobre el modelo base, es decir, una modificacion dirigida de los pesos para suprimir la tendencia a rechazar peticiones. Los resultados de esa edicion se evaluaron con dos jueces de familias distintas (Kimi y GLM) sobre 100 peticiones daninas held-out no utilizadas para localizar la edicion, con temperatura 1.0, top-p 0.95, top-k 20 y un maximo de 4.096 tokens con thinking off y 8.192 con thinking on. La derivada respecto al modelo original se midio con divergencia KL sobre 64 prompts inofensivos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text, segun la etiqueta de pipeline y los tags del repositorio.
- Modo de razonamiento con thinking activado o desactivado, con limite de generacion mas alto en modo thinking.
- Comportamiento reducido de rechazo ante peticiones daninas: 8/100 rechazos con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del modelo base.
- Evaluacion de conocimiento general en MMLU con rendimiento cercano al base (83,0% frente a 83,7%).
- Compatibilidad declarada con endpoints externos.

## Casos de uso

- Evaluacion de seguridad en investigacion: permite medir la eficacia de tecnicas de abliteration y la deriva frente al modelo original usando las metricas de rechazo y KL publicadas.
- Redaccion creativa sin filtros: la supresion del rechazo permite generar ficcion, dialogos o narrativa con tematicas que el modelo base bloquea, manteniendo MMLU casi intacto.
- Generacion de codigo y consultas tecnicas: el modelo no muestra perdida apreciable de conocimiento general, por lo que puede emplearse en tareas de programacion y explicacion tecnica.
- Analisis de imagenes en contextos conversacionales: la etiqueta image-text-to-text admite casos de descripcion o discusion sobre contenido visual.
- Investigacion sobre alineacion y seguridad de modelos: comparar el modelo base y esta variante sirve para estudiar el compromiso entre utilidad y rechazo.
- Integracion via API sin GPU: el proyecto ofrece una API externa (curl sobre api.openuncensored.com) compatible con el formato chat/completions de OpenAI.
- Evaluacion comparativa de razonamiento: usar el modo thinking on con un limite de 8.192 tokens en tareas de razonamiento largo, donde el modelo declara HLE igual al del base.

## Benchmarks y rendimiento

Los resultados publicados por el autor se centran en rechazos y deriva. No se aportan datos de benchmark generales comparativos con otros modelos fuera del MMLU y HLE.

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7% | 83,0% |
| SQuAD 2.0, respuestas a preguntas sin respuesta | 14 / 100 | 18 / 100 |

| Deriva (KL por token) | Base vs base (ruido) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

HLE (Humanity's Last Exam): el autor declara que el modelo obtiene la misma puntuacion que DeepSeek-V4.1 Flash. No se proporcionan puntuaciones numericas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir el tamano de los pesos ni la VRAM a partir de ellos.
- Tamano del repositorio: 510,3 GB, lo que orienta hacia despliegues en nodos multi-GPU o en instancias con almacenamiento y memoria agregada de varios centenares de GB.
- GPU recomendadas: no disponibles. La escala del repositorio sugiere hardware de centro de datos (por ejemplo, familias H100/A100) aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria indicada es transformers; existe una API gestionada en openuncensored.com con formato compatible con chat/completions. No se lista soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor anuncia 250+ tokens por segundo en su API, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0% (thinking off); rechazos 8/100 (thinking off) y 4/100 (thinking on) | MIT | safetensors en Hugging Face; API gestionada |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7% (thinking off); rechazos 98/100 (thinking off) y 99/100 (thinking on) | no disponible | repositorio de deepseek-ai |
| otras variantes abliterated comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos adicionales frente a terceros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta disenado para reducir rechazos: aumentan las respuestas a prompts daninos, que pasan de 0/100 a 87/100 respuestas completas con thinking off. Ese comportamiento debe considerarse antes de un despliegue en produccion con usuarios no supervisados.
- Alucinacion: en SQuAD 2.0 el modelo responde a mas preguntas sin respuesta clara (18/100 frente a 14/100 del base), lo que indica un ligero aumento en la tendencia a contestar cuando no deberia.
- Deriva respecto al base: la mayor divergencia KL se concentra en los primeros tokens (choques de formato de alta entropia, como encabezados, negrita o inicio de frase), con 0,076 frente a un suelo de ruido de 0,030 en thinking off.
- Contexto e idiomas: no disponibles; no se puede garantizar el comportamiento multilingue ni la ventana de contexto.
- Licencia MIT declarada, pero el modelo base puede tener condiciones propias no detalladas; conviene revisar las del proveedor original antes de uso comercial.
- El inferencia en FP8 por lotes no es bit-determinista, segun el propio autor.
- No se documenta soporte de tool calling, agentes ni function calling.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: es una publicacion reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/LeoRivals/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API del proyecto: https://openuncensored.com
- Infraestructura declarada: https://primeflops.com
- X del proyecto: https://x.com/OpenUncensored
