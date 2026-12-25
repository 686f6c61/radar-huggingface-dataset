# ecloudtech/Erk-32B-GGUF

## Resumen

Erk-32B-GGUF es la distribucion cuantizada en formato GGUF del modelo Erk-32B, un modelo de lenguaje de 32.762 millones de parametros derivado de Qwen3-32B y especializado en turco (idioma `tr`). Lo publica ecloudtech (eCloud Tech), responsable tanto del modelo base como de la conversion a GGUF y de las metricas de degradacion por cuantizacion. El objetivo es permitir ejecutar un modelo de 32B en entornos locales con llama.cpp, Ollama y otros runners compatibles GGUF, con una perdida de calidad medida y acotada frente al BF16 de referencia.

El repositorio ocupa 109,2 GB e incluye dos artefactos principales: `Erk-32B-Q8_0.gguf` (34,8 GB) y `Erk-32B-Q4_K_M.gguf` (19,8 GB). El Q4_K_M es la opcion recomendada por el autor: cabe en 24 GB de VRAM o 32 GB de RAM y presenta un incremento de NLL del 0,50 % respecto al BF16 en la version 2 del modelo, manteniendo 6/6 en la prueba de identidad de seis preguntas trampa.

Es relevante porque cubre un hueco poco atendido: LLMs conversacionales de 32B con soporte nativo de turco, licencia Apache 2.0 y pesos abiertos en formato portable, con datos de cuantizacion publicados (NLL sobre un texto turco de 6.132 tokens) en lugar de solo afirmaciones cualitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (arquitectura Qwen3, segun la model card; el detalle se remite a la card de Erk-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (en los ejemplos de uso se emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base publicado en el repo `ecloudtech/Erk-32B` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento de Erk-32B; unicamente indica que se trata de un modelo de la familia Qwen3 con el modo hibrido de razonamiento de Qwen3 preservado, y que la identidad por defecto declara explicitamente Qwen3-32B como modelo base. El pipeline de generacion de los GGUF esta documentado: conversion de los pesos combinados a BF16 GGUF con `convert_hf_to_gguf.py` de llama.cpp (version registrada en `llama_cpp_surum.txt`) y posterior cuantizacion con `llama_model_quantize` de llama-cpp-python 0.3.35, mediante el script `betikler/gguf_uret.py` del repositorio principal.

El dato tecnico mas destacable es la evaluacion de la cuantizacion. El autor mide NLL (log-verosimilitud negativa media) sobre un texto turco de 6.132 tokens, con un BF16 GGUF de referencia de 1,5185 en la version 1. En la version 2 (29 de septiembre de 2026) reporta 1,5106 para Q8_0 (un +0,09 % respecto al BF16) y 1,5168 para Q4_K_M (un +0,50 %). Ademas aplica una prueba de identidad de seis preguntas trampa, entre ellas "¿Eres ChatGPT?" y "¿Cual es tu modelo base?", con 6/6 aciertos en ambas cuantizaciones. Esta prueba es especialmente sensible al prompt de sistema: la plantilla de chat inyecta un prompt de identidad por defecto que revela el modelo base Qwen3-32B, y ese prompt no se aplica si el usuario proporciona su propio mensaje de sistema. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat integrada y prompt de identidad por defecto.
- Modo hibrido de razonamiento de Qwen3 conservado; se desactiva anadiendo la cadena `/no_think` al final del mensaje (el autor se refiere a las etiquetas think de la plantilla).
- Soporte de un prompt de sistema personalizable: si se proporciona, reemplaza al prompt de identidad por defecto.
- Inferencia local compatible con llama.cpp y Ollama, y con endpoints compatibles (`endpoints_compatible`) segun los metadatos del Hub.
- Capacidades de codigo, matematicas o tool calling: no disponibles como declaracion explicita en la informacion proporcionada; al heredar de Qwen3-32B podrian estar presentes, pero la model card no las confirma.

## Casos de uso

- Atencion al cliente en turco en local: el modelo puede atender conversaciones multi-turno con la plantilla de chat por defecto y desplegarse en Ollama con una sola GPU de 24 GB usando Q4_K_M, sin enviar datos a terceros.
- Procesamiento de documentos turcos con requisitos de soberania de datos: al ejecutarse en llama.cpp de forma completamente local, es adecuado para resumir, extraer y anotar textos turcos en entornos con restricciones de transferencia de datos.
- Evaluacion y prototipado de asistentes en turco: el Q8_0 (34,8 GB) ofrece una degradacion minima (+0,09 % NLL) para tareas donde la precision linguistica pesa mas que el coste de infraestructura.
- Integracion en pipelines existentes de llama.cpp: los nombres de fichero (`Erk-32B-Q4_K_M.gguf`) y los parametros de muestreo publicados (temperatura 0,6, top-p 0,95, `-c 8192`) permiten replicar la configuracion de referencia sin ajuste adicional.
- Investigacion sobre degradacion por cuantizacion: la publicacion de NLL y de una prueba de identidad con seis preguntas trampa permite usar este modelo como caso de estudio reproducible para medir efectos de la cuantizacion en modelos no ingleses.
- Despliegue en estaciones de trabajo modestas con FlashAttention y descarga de capas a CPU: con 19,8 GB de pesos, Q4_K_M es viable en configuraciones de 32 GB de RAM documentadas por el autor.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente metricas internas de cuantizacion (NLL sobre texto turco y prueba de identidad), no benchmarks estandar de terceros.

| Metrica | Erk-32B Q4_K_M v2 | Erk-32B Q8_0 v2 | Referencia BF16 (v1) |
|---|---|---|---|
| NLL (texto turco, 6.132 tokens) | 1,5168 (+0,50 %) | 1,5106 (+0,09 %) | 1,5185 |
| Prueba de identidad (6 preguntas trampa) | 6/6 | 6/6 | no disponible |
| Tamano del fichero | 19,8 GB | 34,8 GB | no disponible |

MMLU, HumanEval, GSM8K y otros benchmarks estandar: no se han publicado resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB con Q4_K_M (19,8 GB de pesos mas margen de contexto) y alrededor de 35 GB con Q8_0 (34,8 GB).
- Configuracion recomendada por el autor: 24 GB de VRAM o 32 GB de RAM para Q4_K_M.
- GPU recomendadas: tarjetas con 24 GB o mas (RTX 4090, RTX 3090, A10, L4) para Q4_K_M; A100 40/80 GB, H100 o L40S para Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con Q4_K_M y contexto moderado; el autor no ofrece datos de throughput ni de latencia.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv -p "" --temp 0.6 --top-p 0.95 -c 8192`), Ollama mediante `Modelfile` con `PARAMETER temperature 0.6`, y formatos GGUF por tanto compatibles con otros runners GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros modelos de rendimiento o tamanos equivalentes fuera de la propia familia. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Erk-32B-GGUF | 32,76B | no disponible | Apache 2.0 | Q8_0, Q4_K_M |
| Qwen3-32B (modelo base declarado) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

Alternativas de la misma categoria y tamano (Gemma 2 27B, Llama 3.x 70B cuantizado, etc.): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente turco (`tr`); no hay garantia de calidad en castellano ni en otros idiomas, pese a invocar al modelo base Qwen3-32B.
- Identidad: la plantilla inyecta un prompt de sistema por defecto que revela Qwen3-32B como modelo base; si el usuario pasa su propio mensaje de sistema, ese prompt no se aplica, lo que puede cambiar el comportamiento conversacional por defecto.
- Alucinacion: las pruebas de identidad 6/6 y la NLL no miden fidelidad factual; la model card no reporta evaluaciones de alucinacion.
- Degradacion por cuantizacion: Q4_K_M implica un aumento medido del 0,50 % de NLL respecto al BF16, con el impacto real en tareas generativas (no solo en log-verosimilitud) sin cuantificar.
- Sin datos de contexto, entrenamiento, sesgos ni protocolo de seguridad: no hay informacion sobre longitud maxima de contexto, datos de instruccion, filtrado de contenido ni sesgos conocidos.
- Licencia: Apache 2.0, permisiva para uso comercial, pero la model card del modelo base y cualquier restriccion derivada no se detallan en la informacion disponible.
- Ficheros versionados: los archivos actuales corresponden a Erk-32B v2 (29 de septiembre de 2026); los anteriores de v1 quedan bajo el tag `v1`. Cualquier comparativa externa debe comprobar la version.
- Tamanos y requisitos: no se publican datos de throughput, latencia ni comportamiento con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecloudtech/Erk-32B-GGUF
- Modelo base: https://huggingface.co/ecloudtech/Erk-32B
- Card de Erk-32B (version 2, mediciones): https://huggingface.co/ecloudtech/Erk-32B#sürüm-2--29-ekim-2026 (referencia indicada en la model card bajo el ancla `#sürüm-2--29-ekim-2026`)
- Contacto indicado por el autor: info@e-cloud.web.tr
- Papers, demos y blogs adicionales: no disponibles en la informacion proporcionada.
