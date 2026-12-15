# CMSManhattan/JiRack-Federal-14B

## Resumen

JiRack-Federal-14B es un modelo de la familia JiRack publicado por CMSManhattan en Hugging Face, orientado al pipeline de robótica (`robotics`) y con capacidades declaradas de `image-text-to-text`, `tool-calling` y conversación. El identificador y las etiquetas sugieren un modelo multimodal de tipo visión-lenguaje, con variantes de pesos en `safetensors` y `gguf`, y compatibilidad con la librería `transformers` y con endpoints.

El modelo se distribuye bajo acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo, y su licencia no está especificada en la información disponible. El repositorio ocupa 104,5 GB, un tamaño coherente con un modelo multimodal de 14B parámetros nominales que incluye múltiples formatos de pesos, aunque el recuento de parámetros aparece marcado como no verificado.

Su relevancia es limitada por el momento: apenas registra 7 descargas y 0 likes, fue creado el 10 de diciembre de 2026 y actualizado el 14 de diciembre de 2026, y no hay documentación técnica pública asociada en la información disponible. Resulta relevante únicamente como objeto de evaluación preliminar para quienes trabajen en robótica con modelos visión-lenguaje y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4_unified` en los tags, sin confirmación documental) |
| Parametros totales | 14B nominales segun el nombre del modelo (recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos GGUF, pero no se detallan los niveles) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Pipeline | robotics |
| Modalidades | image-text-to-text (vision + texto) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. Los tags incluyen `gemma4_unified`, lo que podria indicar una base derivada de la familia Gemma 4 con un modulo de vision unificado, pero no hay confirmacion documental ni detalle sobre el tipo de transformer, el mecanismo de atencion o la integracion del encoder visual.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) o innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion operativa es que el modelo declara soporte de tool calling y de conversacion, lo que sugiere al menos una fase de ajuste instruccional, sin que se especifiquen detalles.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational`.
- Procesamiento de imagen y texto conjuntamente (`image-text-to-text`), con salida textual.
- Soporte declarado de tool calling / function calling (tag `tool-calling`).
- Orientacion a robótica como pipeline principal, lo que implica potencial uso en tareas de percepcion y control asistido por lenguaje.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria `transformers`.
- No se documentan capacidades de razonamiento multi-paso, modo thinking, audio, agentes autonomos ni soporte multilingue mas alla del ingles.

## Casos de uso

- Percepcion visual para robots manipuladores: el modelo recibe imagenes de camaras y consignas en lenguaje natural para describir el entorno o identificar objetos, aprovechando su pipeline `robotics` y la modalidad image-text-to-text.
- Generacion de comandos de accion mediante tool calling: en un bucle de control, el modelo traduce instrucciones del operador en llamadas a funciones de bajo nivel (mover brazo, abrir pinza) si el entorno expone esas herramientas.
- Asistente conversacional de operador en ingles: dialogo multi-turno para consultar el estado de una tarea robotica a partir de descripciones textuales y capturas.
- Etiquetado y anotacion de escenas: generacion de descripciones textuales de imagenes capturadas por el robot para construir datasets de entrenamiento o registros de auditoria.
- Prototipado de interfaces vision-lenguaje: integracion via `transformers` o endpoints compatibles para validar rapidamente pipelines de robotica antes de pasar a modelos con licencia clara.
- Evaluacion comparativa de modelos derivados de Gemma: uso como referencia en pruebas internas de tool calling y comprension visual, dado su formato GGUF para despliegue en local.
- No se recomienda su uso en produccion con datos sensibles ni en escenarios comerciales sin antes verificar la licencia, que no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 14B en precision completa (FP16) se situaria en torno a 28-30 GB, y en cuantizacion de 4 bits en torno a 8-10 GB, pero son estimaciones genericas no confirmadas para este modelo concreto y con modulo visual.
- GPU recomendadas: no disponibles. Para un 14B multimodal en precision completa serian necesarias GPUs de 40-80 GB (A100 40GB/80GB, H100); en cuantizacion GGUF de 4-8 bits podria caber en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: probablemente en RTX 4090 y RTX 3090 con cuantizacion GGUF, aunque no hay datos confirmados.
- Opciones de despliegue: `transformers` (safetensors), llama.cpp u Ollama (GGUF), y endpoints compatibles segun el tag `endpoints_compatible`. No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de JiRack-Federal-14B, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la categoria (modelos vision-lenguaje de ~14B orientados a robotica y tool calling):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JiRack-Federal-14B | 14B nominales (no verificado) | no disponible | no disponible | gated en Hugging Face |
| Gemma 3 12B / 27B (vision) | 12B / 27B | no disponible en esta ficha | Gemma Terms | publica |
| Qwen2.5-VL 7B / 72B | 7B / 72B | no disponible en esta ficha | Apache 2.0 (segun version) | publica |
| Llama 3.2 Vision 11B | 11B | no disponible en esta ficha | Llama Community License | publica con aceptacion |

Los datos de los modelos comparables no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards antes de usarse.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible revisar las condiciones del acceso gated antes de cualquier despliegue.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la integracion en pipelines automatizados.
- Solo ingles: no hay soporte multilingue declarado, lo que excluye su uso en castellano sin ajuste adicional.
- Sin documentacion tecnica: no hay informacion sobre contexto maximo, arquitectura, datos de entrenamiento ni benchmarks, lo que impide evaluar su fiabilidad.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni evaluaciones publicas, el comportamiento en tareas criticas es desconocido.
- Sesgos: no documentados.
- Adopcion muy baja (7 descargas, 0 likes) y creacion reciente: no hay evidencia de uso en produccion ni comunidad que reporte fallos.
- El recuento de parametros no esta verificado y el tamano del repo (104,5 GB) incluye multiples formatos, por lo que las estimaciones de VRAM deben tomarse con cautela.
- No se confirma soporte de vLLM, TGI ni de cuantizaciones especificas mas alla de la existencia de ficheros GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRack-Federal-14B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
