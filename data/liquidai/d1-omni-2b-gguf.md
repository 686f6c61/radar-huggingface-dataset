# LiquidAI/d1-Omni-2B-GGUF

## Resumen

d1-Omni-2B-GGUF es la distribucion en formato GGUF del modelo d1-Omni-2B de LiquidAI, un modelo de decision multimodal (texto, imagen y audio) construido sobre LFM3-Omni-2B. A diferencia de un LLM generativo convencional, no produce tokens autoregresivos: devuelve respuestas calibradas en un unico forward pass, lo que lo orienta a tareas de clasificacion, extraccion estructurada, puntuacion y localizacion espacial en imagenes.

La version GGUF esta pensada para inferencia local en CPU y GPU mediante llama.cpp, y expone su funcionalidad a traves de un endpoint especifico (`/v1/systemone`) que acepta preguntas tipadas (`noul`, `choice`, `score`, `number`, `box`, `boxes`) sobre un estado en texto o JSON y material multimedia. Su relevancia actual reside en que ofrece una alternativa de baja latencia y bajo coste frente a pipelines de LLM generativo para decisiones que requieren salida controlada y probabilidades calibradas, con soporte para 16 idiomas y despliegue en hardware de consumo.

El modelo esta etiquetado como "system-one" y "decision-model", con un enfoque de inferencia rapida sin generacion de texto, lo que lo hace adecuado para sistemas de enrutamiento, moderacion, extraccion y verificacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de LFM3-Omni-2B; etiquetado como liquid, lfm3, system-one, multimodal) |
| Parametros totales | No disponible (el nombre del modelo indica 2B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el servidor de llama.cpp requiere `-b` y `-ub` capaces de contener el estado y el material multimedia; una imagen ocupa hasta la mitad de `-ub`, con 8192 tokens de presupuesto a 4096 tokens por imagen) |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q4_0, Q8_0 y superiores mencionados) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna en la informacion proporcionada. El modelo se describe como un "decision model" para texto, imagenes y audio, construido sobre LFM3-Omni-2B, con un enfoque "system-one" que devuelve respuestas calibradas en un unico forward pass sin generacion de tokens. La etiqueta "liquid" sugiere el uso de las arquitecturas Liquid de LiquidAI, pero no se confirma en la model card.

Tampoco se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se emplearon tecnicas de RLHF o DPO. La model card indica que los detalles de arquitectura y uso estan en la model card del modelo original (LiquidAI/d1-Omni-2B), no incluidos en este extracto.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado (texto o JSON): `noul` (si/no), `choice` (seleccion entre opciones, con soporte de `multiple: true`), `score`, `number` (estimacion sobre un rango), `box` y `boxes` (localizacion espacial en imagenes).
- Procesamiento multimodal: texto, imagenes, video (leido como fotogramas, requiere `ffmpeg` en `PATH`) y clips de audio.
- Preguntas escritas o habladas (entrada de audio para la pregunta).
- Salida calibrada en un unico forward pass, sin generacion autoregresiva de tokens.
- Control de calibracion mediante parametros del servidor: `score_readout`, `abstain_below` y `set_size`.
- Capacidad de abstenerse cuando la confianza es baja (`abstain_below`).
- Soporte multilingue en 16 idiomas.
- Integracion con llama.cpp mediante el endpoint `/v1/systemone`.
- No soporta todavia extraccion (`text`, `date` y `number` sin rango).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente como estado y responde a una pregunta `choice` con categorias como facturacion, tecnico o fraude, devolviendo una distribucion calibrada que permite asignar el ticket al equipo correcto con umbral de abstencion si la confianza es baja.
- Moderacion de contenido con audio: analiza clips de audio y preguntas habladas para clasificar si contienen contenido no permitido mediante preguntas `noul` o `score`, sin generar texto y con latencia baja en CPU.
- Extraccion de campos estructurados en formularios: dado un estado JSON o texto, responde a preguntas `noul` y `choice` para validar campos (por ejemplo, si una factura incluye fecha, importe o identificador fiscal) y decidir si el documento es procesable.
- Localizacion de objetos en imagenes: las preguntas `box` y `boxes` permiten detectar la region de un elemento en una imagen (una sola imagen por consulta), util para pipelines de inspeccion visual o recorte automatico.
- Analisis de video para vigilancia o control de calidad: el modelo lee el video como fotogramas y responde preguntas `noul` o `choice` sobre presencia de eventos, con `ffmpeg` como dependencia del servidor.
- Clasificacion de llamadas de atencion al cliente: con entrada de audio, el modelo puede responder si la llamada solicita un reembolso o si contiene una reclamacion, usando `abstain_below` para derivar casos ambiguos a revision humana.
- Puntuacion de relevancia en busqueda o recomendacion: la pregunta `score` sobre un estado con documento y consulta devuelve una puntuacion calibrada util para reordenar resultados sin coste de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio GGUF ocupa 22,8 GB en total, lo que incluye varias cuantizaciones; el tamano de cada archivo individual no se detalla. El nombre del modelo indica 2B parametros, pero el recuento no esta verificado.
- GPU recomendadas: no disponible. El modelo esta disenado para inferencia local en CPU y GPU mediante llama.cpp.
- Cabe en GPU de consumo: no disponible de forma confirmada; al estar en GGUF y con etiqueta "edge", es plausible en GPUs de consumo con cuantizaciones Q4, pero no se especifica.
- Opciones de despliegue: llama.cpp (b13377 o superior) mediante `llama-server -hf LiquidAI/d1-Omni-2B-GGUF:Q8_0 -b 8192 -ub 8192` y endpoint `/v1/systemone`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La ausencia de generacion autoregresiva (un solo forward pass) sugiere baja latencia, pero no hay cifras publicadas.
- Nota de precision: Q4_K_M y Q4_0 desvian las estimaciones `number` y las cajas (`box`) respecto a la precision completa; se recomienda Q8_0 o superior para esas tareas.
- Requisito de memoria: `-b` y `-ub` deben contener el estado y el material multimedia de la pregunta; una imagen ocupa hasta la mitad de `-ub` (8192 tokens de presupuesto a 4096 tokens por imagen).
- Dependencia externa: el procesamiento de video requiere `ffmpeg` en `PATH`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo se construye sobre LFM3-Omni-2B (LiquidAI), del que hereda la arquitectura multimodal, pero no se ofrecen cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| d1-Omni-2B-GGUF | No disponible (nombre indica 2B) | No disponible | lfm1.0 | GGUF | Modelo de decision multimodal, sin generacion de tokens |
| d1-Omni-2B | No disponible | No disponible | lfm1.0 | No disponible | Version original del modelo |
| LFM3-Omni-2B | No disponible | No disponible | No disponible | No disponible | Modelo base sobre el que se construye d1-Omni-2B |

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a preguntas tipadas (`noul`, `choice`, `score`, `number`, `box`, `boxes`). No es adecuado para tareas de generacion abierta.
- La extraccion (`text`, `date` y `number` sin rango) no esta soportada todavia en llama.cpp.
- Las preguntas `box` y `boxes` requieren exactamente una imagen por consulta.
- Las cuantizaciones Q4_K_M y Q4_0 degradan la precision de las estimaciones `number` y de las cajas; para esas tareas se debe usar Q8_0 o superior.
- El procesamiento de video depende de `ffmpeg` en `PATH` y consume presupuesto de tokens por fotograma.
- La licencia es lfm1.0 (license: other); no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de robustez en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.
- La longitud de contexto no esta publicada; el presupuesto practico depende de la configuracion de `-b` y `-ub` del servidor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LiquidAI/d1-Omni-2B-GGUF
- Modelo original: https://huggingface.co/LiquidAI/d1-Omni-2B
- Modelo base LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Blog de LiquidAI sobre d1: https://www.liquid.ai/blog/open-d1
- Documentacion de LiquidAI: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API de LiquidAI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13377: https://github.com/ggml-org/llama.cpp/releases/tag/b13377
- Documentacion del servidor de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
