# AceVikings/system-one-qwen3.5-9b-layout-low-fp8

## Resumen

System One OCR Layout Low FP8 es un ajuste fino del modelo Qwen/Qwen3.5-9B, desarrollado por AceVikings, especializado en la extracción de JSON estructurado a partir de documentos que llegan como texto: resultados de OCR, correos electrónicos y transcripciones. El modelo no procesa imágenes; recibe en el mensaje de usuario un contexto, una tarea y un esquema de salida, y devuelve JSON que debe ajustarse a dicho esquema. Está pensado como componente de un pipeline de extracción documental, no como un modelo conversacional generalista.

Técnicamente es un transformer denso de 8.953.803.264 parámetros (unos 8,95 mil millones) derivado del backbone de texto de Qwen3.5-9B, con el adaptador de layout OCR continuado durante 160 actualizaciones a una tasa de aprendizaje máxima de 1e-5 y fusionado posteriormente en el modelo base. La versión publicada aplica cuantización FP8 (E4M3) a 248 matrices de proyección con escalas FP32 compartidas en 152 grupos lineales fusionados, mientras que embeddings, cabeza de salida y el resto de pesos no proyectivos conservan su precisión original.

Su relevancia es acotada pero clara: ofrece un modelo de extracción estructurada listo para servir con vLLM 0.35.0 en hardware compatible con FP8, con licencia Apache 2.0 y un formato de pesos safetensors de 11 GB. La longitud de contexto, los idiomas soportados y los benchmarks no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B, tipo `qwen3_5_text`); backbone de texto y cabeza de salida |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 en 248 matrices de proyeccion con escalas FP32 compartidas en 152 grupos lineales fusionados; activaciones con escalado dinamico; embeddings, cabeza de salida y pesos no proyectivos en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,0 GB), libreria vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Sobre ese backbone se continuo el entrenamiento de un adaptador de lenguaje especifico para layout OCR durante 160 actualizaciones con una tasa de aprendizaje maxima de 1e-5; despues el adaptador se fusiono en los pesos del modelo base y se exportaron el backbone de texto y la cabeza de salida. El tokenizador, la plantilla de chat y la licencia Apache 2.0 originales se conservan.

La innovacion tecnica principal es la cuantizacion: se convirtieron 248 matrices de proyeccion a FP8 E4M3 con escalas FP32 compartidas dentro de cada uno de los 152 grupos lineales fusionados, y las activaciones usan escalado dinamico. Los embeddings, la cabeza de salida y los pesos no proyectivos mantienen la precision de origen. La configuracion del repositorio selecciona automaticamente el FP8 serializado al servir con vLLM. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de JSON estructurado a partir de documentos en texto: resultados de OCR, correos electronicos y transcripciones.
- Salida condicionada a un esquema: el mensaje de usuario debe incluir contexto, tarea y esquema de salida, y el modelo devuelve JSON que debe validarse contra dicho esquema.
- Extraccion respaldada por la fuente: la consigna del sistema es "Extract source-backed values. Return only JSON matching the requested output schema."
- Generacion de texto y conversacion basica heredadas del modelo base Qwen3.5-9B.
- Modo de razonamiento desactivable: se recomienda servir con `chat_template_kwargs.enable_thinking = false` y temperatura 0.
- No procesa imagenes: solo acepta documentos ya convertidos a texto.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de facturas y albaranes digitalizados: tras pasar el OCR, se envia el texto junto con el esquema de campos (importes, fechas, CIF) y el modelo devuelve JSON listo para validar e insertar en el ERP.
- Procesamiento de correos de pedidos o incidencias: se alimenta el cuerpo del correo como contexto y un esquema con los datos requeridos, lo que permite clasificar y estructurar solicitudes de forma automatica en un buzon compartido.
- Estructuracion de transcripciones de reuniones o llamadas: a partir del texto de la transcripcion y un esquema de acuerdos, responsables y plazos, el modelo genera un JSON que alimenta un sistema de seguimiento de tareas.
- Digitalizacion de formularios y documentos administrativos: conversion de texto OCR a un esquema fijo para su carga masiva en bases de datos, con validacion posterior contra el esquema.
- Enriquecimiento de pipelines de datos documentales: integrado como etapa de extraccion en un flujo ETL, transforma texto no estructurado en registros JSON normalizados antes de la carga.
- Extraccion de datos de contratos o polizas: dado el texto completo y un esquema de clausulas y partes, se obtiene una representacion estructurada para revision humana y auditoria.
- Servicio de extraccion a baja latencia: al estar cuantizado en FP8 y servirse con vLLM 0.35.0, es adecuado para endpoints de extraccion con temperatura 0 y salida determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 11,0 GB en safetensors; con overhead de activaciones y cache KV de vLLM, se recomienda reservar al menos 16-24 GB de VRAM, aunque la cifra exacta no esta documentada.
- Hardware compatible con FP8: el autor indica servir en hardware compatible con FP8; las GPU Hopper (H100, H200) y Ada (L40S, RTX 4090) soportan FP8 de forma nativa.
- GPU recomendadas: H100, H200 o L40S para produccion; RTX 4090 (24 GB) es una opcion viable en consumer para inferencia con esta cuantizacion.
- Despliegue: vLLM 0.35.0 con el comando `vllm serve /path/to/low-fp8 --dtype bfloat16 --reasoning-parser qwen3`. No se documentan otras opciones como llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| System One OCR Layout Low FP8 | 8,95 B | no disponible | FP8 E4M3 | Apache 2.0 | Extraccion JSON de documentos en texto |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | no disponible | Apache 2.0 | Modelo generalista de texto |
| Alternativas especializadas en extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- No lee imagenes: requiere que el documento haya sido convertido previamente a texto mediante OCR u otro proceso.
- Riesgo de errores en valores numericos y de omision de elementos: el propio autor advierte de que se comprueben los valores numericos, los elementos ausentes y la validez del esquema antes de usar la salida.
- Requiere validacion contra el esquema: la salida JSON debe validarse siempre antes de integrarla en produccion.
- Configuracion recomendada estricta: temperatura 0 y razonamiento desactivado (`enable_thinking = false`); desviarse de esta configuracion puede degradar la calidad de la extraccion.
- Dependencia de vLLM 0.35.0 y hardware compatible con FP8; no se documenta soporte para otros runtimes.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento uniforme fuera del idioma o idiomas de entrenamiento.
- Longitud de contexto no documentada: no se puede planificar el troceado de documentos largos con un limite conocido.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion y los avisos correspondientes.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria documentada; conviene evaluarlo con datos propios antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-layout-low-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio de vLLM: https://github.com/vllm-project/vllm
