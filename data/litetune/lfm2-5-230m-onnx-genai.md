# litetune/lfm2.5-230m-onnx-genai

## Resumen

`litetune/lfm2.5-230m-onnx-genai` es una distribucion del modelo LiquidAI/LFM2.5-230M preparada para ejecucion en dispositivo mediante ONNX Runtime GenAI. Lo publica litetune, un proyecto de herramientas para adaptar, convertir y verificar modelos para hardware concreto, y deriva del checkpoint de 230 millones de parametros de la familia LFM2.5 de Liquid AI.

El modelo resuelve el problema de desplegar un LLM pequeno en entornos sin GPU dedicada o en el navegador: el repositorio ofrece tres carpetas (`cpu-int4`, `webgpu-fp16` y `webgpu-int4`) con pesos ya cuantizados y convertidos a ONNX, de entre 189 MB y 481 MB, con una ventana de contexto de 32.768 tokens. La relevancia actual esta en la combinacion de tamano minimo (menos de 220 MB en CPU) con una ventana de contexto muy superior a la habitual en modelos de esta escala.

La ficha incluye la medicion de calidad aportada por el autor frente al modelo original en una tarea de clasificacion de emociones, y la verificacion de equivalencia via McNemar, lo que permite evaluar el coste de la conversion a ONNX e int4 antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM2.5 de Liquid AI, clasificada por el autor como hibrida y solo texto); el repositorio no detalla la arquitectura interna |
| Parametros totales | 230 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | int4 (carpetas `cpu-int4` y `webgpu-int4`), fp16 (carpeta `webgpu-fp16`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (campo `license_name: lfm1.0`, etiqueta `license: other`) |
| Formato de pesos | ONNX con datos externos (`model.onnx.data`), consumible con ONNX Runtime GenAI 0.20.0 |

Tamano de los artefactos por carpeta:

| Carpeta | Ejecucion | Tamano | Bytes de `model.onnx.data` |
|---|---|---|---|
| `cpu-int4/` | CPU | 220 MB | 219.604.428 |
| `webgpu-fp16/` | GPU via WebGPU | 481 MB | 480.624.069 |
| `webgpu-int4/` | GPU via WebGPU | 189 MB | 188.745.638 |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-230M de Liquid AI, presentado por el autor como un modelo de proposito general, solo texto y ajustado con instrucciones, pensado para despliegue en dispositivo y con 32.768 tokens de contexto. La model card no describe la arquitectura interna ni el proceso de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; la unica caracterizacion disponible es la mencion del autor a "modelos hibridos".

Sobre esa base, litetune aplica un proceso de conversion y cuantizacion (`litetune convert onnx`, version 0.13.1) partiendo de la revision `40cb2ad3` de `LiquidAI/LFM2.5-230M`. La verificacion (`litetune verify`) comprueba antes de medir que cada fichero responde (sin respuestas vacias, repetidas ni de token especial) y que el runtime y el modelo original renderizan los mismos tokens de prompt. No se aplica decodificacion especulativa ni tecnicas de aceleracion propias mas alla del grafo ONNX y la cuantizacion int4/fp16.

## Capacidades

- Generacion de texto condicionada por instrucciones, en formato de chat con plantilla (`apply_chat_template` en el ejemplo del autor).
- Ventana de contexto de 32.768 tokens, elevada para un modelo de 230 millones de parametros.
- Ejecucion en CPU y en GPU mediante WebGPU, con soporte de streaming de tokens (`tokenizer.create_stream()`).
- Integracion documentada en aplicaciones Flutter y en apps para Android, iOS y web mediante la libreria `flutter_edge_ai_onnx`.
- Razonamiento largo, codigo, matematicas, tool calling, uso como agente, modo "thinking", vision o audio: no disponible en la documentacion proporcionada.
- Clasificacion de texto en seis categorias de emocion (tristeza, alegria, amor, ira, miedo, sorpresa): es la unica tarea con resultados cuantitativos publicados.

## Casos de uso

- Clasificacion de texto ligera en el dispositivo: el autor evalua el modelo en 1.000 frases del dataset `dair-ai/emotion` con instruccion de responder una de seis palabras; es un escenario realista para moderacion o etiquetado en local sin conexion.
- Asistentes embebidos en aplicaciones moviles: con 189 MB en `webgpu-int4` o 220 MB en `cpu-int4`, el modelo cabe en el paquete de una app para Android, iOS o Flutter y puede generar respuestas cortas sin llamadas a servidor.
- Inferencia en navegador mediante WebGPU: los ficheros `webgpu-*` se cargan con `onnxruntime-ep-webgpu` 0.6.0 y permiten funcionalidades de autocompletado o redaccion asistida enteramente en cliente.
- Procesamiento de documentos largos en local: los 32.768 tokens de contexto permiten pasar articulos, informes o hilos de correo completos para resumen o extraccion de entidades en equipos sin GPU.
- Automatizacion de escritorio o servidor sin acelerador: la carpeta `cpu-int4`, de 220 MB, se ejecuta con ONNX Runtime GenAI 0.20.0 en CPU, por ejemplo en un Mac con Apple M5 Pro segun las pruebas del autor, lo que sirve para tareas por lotes de bajo coste.
- Prototipado de pipelines de RAG pequenos: la ventana de 32.768 tokens permite incluir varios fragmentos recuperados y una pregunta en el mismo prompt, con una huella de memoria inferior a 500 MB.
- Filtrado previo o enrutado de peticiones: un modelo de 230 MB puede actuar como clasificador de intencion antes de derivar la consulta a un modelo mayor, reduciendo el coste total del sistema.

## Benchmarks y rendimiento

Unica medicion publicada por el autor: clasificacion de emocion en 1.000 frases de `dair-ai/emotion`, exigiendo coincidencia exacta con una de las seis etiquetas.

| Modelo | Precision | Cambio frente al original |
|---|---|---|
| `LiquidAI/LFM2.5-230M` original (Transformers, float32) | 38,8 % | — |
| `cpu-int4/` | 47,6 % | +8,8 puntos (diferencia clara) |
| `webgpu-fp16/` | 38,7 % | −0,1 puntos (sin diferencia clara) |
| `webgpu-int4/` | 48,8 % | +10,0 puntos (diferencia clara) |

Contraste estadistico publicado (original menos fichero, intervalo de confianza al 95 % con prueba de McNemar):

| Carpeta | Receta | Original − fichero, IC 95 % | Diferencia clara | Filas |
|---|---|---|---|---|
| `cpu-int4/` | int4 | −0,0880 ± 0,0235 | si | 1000 |
| `webgpu-fp16/` | fp16 | +0,0010 ± 0,0071 | no | 1000 |
| `webgpu-int4/` | int4 | −0,1000 ± 0,0246 | si | 1000 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria: 189 MB de pesos en `webgpu-int4`, 220 MB en `cpu-int4` y 481 MB en `webgpu-fp16`; el modelo cabe en cualquier GPU de consumo y en la mayoria de telefonos de gama media-alta.
- CPU: probado con ONNX Runtime GenAI 0.20.0 en un Apple M5 Pro; no se especifican requisitos minimos de CPU.
- GPU: cualquier GPU con soporte de WebGPU; las pruebas del autor se hicieron en la GPU del mismo equipo Apple M5 Pro con `onnxruntime-ep-webgpu` 0.6.0. No hay datos para A100, H100 o RTX 4090.
- Despliegue: ONNX Runtime GenAI 0.20.0 con Python o mediante `flutter_edge_ai_onnx`; hay instrucciones para Android, iOS, web y Flutter. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica que el ejemplo permite generacion en streaming con `max_length` de 1024 tokens (prompt y respuesta combinados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `litetune/lfm2.5-230m-onnx-genai` (esta ficha) | 230 M | 32.768 tokens | ONNX (int4, fp16) para ONNX Runtime GenAI | LFM Open License v1.0 | 78 descargas, 1 like, actualizado el 2026-12-28 |
| `LiquidAI/LFM2.5-230M` (modelo base) | 230 M | 32.768 tokens | Transformers (float32 en las pruebas del autor) | LFM Open License v1.0 | Referencia; precision del 38,8 % en la prueba de emocion |
| `LiquidAI/LFM2-700M` | 700 M | no disponible | no disponible | no disponible | Mencionado en las mediciones de litetune |
| `LiquidAI/LFM2.5-2.6B` | 2.600 M | no disponible | no disponible | no disponible | Mencionado en las mediciones de litetune |

Los dos alternativas de la misma familia se citan en las paginas de mediciones del autor, pero no hay datos de parametros activos, contexto ni licencia en la informacion proporcionada. Los modelos predecesores de la misma casa se ofrecen como referencia de escala, no como comparativa de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 230 millones de parametros y solo texto; no se publican evaluaciones de fidelidad factual, razonamiento ni codigo.
- La cuantizacion int4 altera el comportamiento: en la prueba de emocion, `cpu-int4` y `webgpu-int4` obtienen puntuaciones mas altas que el original float32 (+8,8 y +10,0 puntos), lo que indica que los resultados no son equivalentes al modelo base; solo `webgpu-fp16` muestra diferencia nula (+0,001 ± 0,007 puntos).
- Los cambios de precision se midieron con un unico test de 1.000 frases y tarea de clasificacion; no hay evidencia de su efecto en generacion libre, codigo o matematicas.
- Restricciones de licencia: los pesos derivan de LFM Open License v1.0, que el campo de metadatos etiqueta como `other`; antes de uso comercial conviene revisar el fichero `LICENSE` del repositorio, ya que los artefactos son modificaciones del modelo original (convertidos y cuantizados).
- Idiomas soportados no declarados; no hay evaluacion multilingue.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Dependencia estricta de las versiones: ONNX Runtime GenAI 0.20.0 y `onnxruntime-ep-webgpu` 0.6.0; el codigo de ejemplo debe adaptarse a otras versiones.
- El repositorio pesa 0,9 GB en total (tres carpetas), pero solo se necesita descargar la carpeta correspondiente al hardware objetivo.
- No hay datos de latencia o throughput publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/lfm2.5-230m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Ficha del modelo en litetune.dev: https://litetune.dev/models/lfm2-5-230m
- Mediciones: https://litetune.dev/measurements#more-liquidai-checkpoints-lfm25-230m-lfm2-700m-and-lfm25-26b
- Mediciones de carpetas ONNX de los mismos checkpoints: https://litetune.dev/measurements#the-same-checkpoints-as-onnx-folders
- Mediciones de carpetas ONNX por execution provider: https://litetune.dev/measurements#onnx-folders-per-execution-provider
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Uso de los ficheros en una app: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
- Sitio del proyecto: https://litetune.dev
