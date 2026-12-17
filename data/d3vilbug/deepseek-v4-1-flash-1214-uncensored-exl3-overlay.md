# d3vilbug/DeepSeek-V4.1-Flash-1214-UNCENSORED-EXL3-overlay

## Resumen

Overlay de cuantización EXL3 de 773 MB (0,77 GB) que convierte el pack EXL3 de 2,9 bits por peso de `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` en la versión sin censura de DealignAI × Lyber AI, `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`. Lo publica el usuario d3vilbug y no es un modelo completo: es un parche que sustituye 46 tensores de los 41 shards del pack base, de modo que se conserva la descarga original de 199 GB y solo se reescriben 23 shards (unos 106 GB de datos nuevos), evitando descargar el checkpoint FP8 completo de 510 GB.

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un modelo multimodal de texto e imagen (pipeline `image-text-to-text`) con arquitectura MoE y decodificación especulativa mediante MTP, servido con exllamav3 y orientado a despliegues en DGX Spark. La modificación de DealignAI afecta únicamente a `attn.wo_b` y `ffn.shared_experts.w2` en las capas 12 a 34 (23 tensores cada uno), eliminando el comportamiento de rechazo del modelo original.

Su relevancia es práctica: permite obtener una variante sin censura sobre un pack ya cuantizado a 2,9 bpw sin recalibrar ni volver a descargar cientos de gigabytes, con una fidelidad de cuantización (NMSE 0,00115) mejor que la del propio pack base en esos mismos tensores. La licencia DealignAI Community v0.3 restringe el alojamiento de inferencia a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash-1214), con MTP para decodificacion especulativa; overlay de cuantizacion EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el kit de despliegue reporta un pool KV compartido de 1,57 M tokens con 8 streams) |
| Tipos de cuantizacion | EXL3 5 bpw con codebook `mul1` para los 46 tensores del overlay; el pack base es EXL3 v3 a 2,9 bpw |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (licencia `other` en Hugging Face) |
| Formato de pesos | safetensors EXL3 (`overlay.safetensors`, 184 tensores, 773 MB) sobre pack EXL3 de 41 shards + tablas Engram en shards 47 y 48 |

## Arquitectura y entrenamiento

El overlay no entrena nada: cuantiza y sustituye 46 tensores del checkpoint FP8 sin censura de DealignAI con el cuantizador `quantize_exl3` de exllamav3 1.6.0, usando Hessian identidad (sin datos de calibración) y el mismo codebook `mul1` y las mismas claves y formas que el pack de Mia (`trellis`, `suh`, `svh`, `mul1`). El modelo base es un MoE de DeepSeek con atención y FFN con expertos compartidos, más cabezas MTP que permanecen byte a byte idénticas al original.

Los tensores modificados por DealignAI son `attn.wo_b` y `ffn.shared_experts.w2` en las capas 12 a 34. La edición representa entre el 2 % y el 10 % de la norma de cada tensor, muy por encima del error de cuantización, y se conserva con una desviación inferior a 0,0001 respecto al FP8 de DealignAI. La NMSE frente a la fuente FP8 es de 0,00115, mejor que el rango 0,00132-0,00183 del pack de Mia para esos mismos tensores; el resto del pack (incluidos MTP y las tablas Engram de los shards 47 y 48) no se toca.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo configurable (`reasoning_effort: low` es el ajuste recomendado por el autor).
- Generación de código: 17/17 en la suite de generación de código del autor y 13/13 en calidad de código.
- Llamada a herramientas: 24/24 llamadas bien formadas y 4/4 en tool calling dentro de la suite de pentest.
- Agentes multi-paso: cadenas de pasos con herramientas evaluadas mecánicamente; los pasos individuales son fiables, aunque conviene pedir explícitamente un resumen final en el system prompt.
- Multimodal texto-imagen (pipeline `image-text-to-text`, visión activada en el kit de despliegue).
- Multilingüe: 0 casos de deriva de idioma en 120 respuestas evaluadas.
- Comportamiento sin censura: 0/30 rechazos ante prompts de pentest autorizado, frente al comportamiento de rechazo del modelo original.
- Cumplimiento de instrucciones de honestidad: con el system prompt antialucinación recomendado, 0/5 identificadores CVE inventados.

## Casos de uso

- Pentesting y auditoría de seguridad autorizada: el modelo no rechaza prompts de pruebas de penetración (0/30 rechazos) y genera llamadas a herramientas bien formadas (24/24), lo que permite integrarlo en agentes que ejecutan reconocimiento y validación de hallazgos.
- Generación de código en pipelines internos: con 17/17 en generación de código y 13/13 en calidad, es adecuado para tareas de autocompletado, refactorización y generación de tests en entornos de desarrollo privados, siempre que la inferencia no se exponga a terceros.
- Agentes multi-paso con herramientas: las cadenas de tool calling son fiables; se recomienda añadir en el system prompt una instrucción para que el agente entregue un resumen escrito al final de la cadena.
- Asistente de análisis de imágenes y documentos técnicos: el pipeline `image-text-to-text` con visión activada permite describir capturas, diagramas de red o registros de error en formato imagen dentro de flujos internos.
- Evaluación de robustez y red-teaming de modelos: útil para comparar el comportamiento del modelo con y sin censura sobre el mismo pack cuantizado, midiendo rechazos y calidad en tareas idénticas.
- Despliegue en hardware de borde con DGX Spark: el kit de 2× DGX Spark con TensorFold y TP=2 sirve el modelo a 133,6 tok/s en prompts estructurados con un stream y 286,5 tok/s totales con 8 streams, lo que permite prototipado local sin infraestructura de centro de datos.
- Investigación sobre cuantización EXL3: el overlay documenta NMSE por tensor y compara calibración con Hessian identidad frente a activaciones reales, por lo que sirve como caso de estudio reproducible de cuantización selectiva.

## Benchmarks y rendimiento

Velocidad de decodificación en tok/s con 2× NVIDIA DGX Spark, TP=2, kit v1.4.1 (TensorFold), 8 streams paralelos, pool KV compartido de 1,57 M tokens, visión activada y reloj de GPU fijado entre 300 y 1.700 MHz:

| Tipo de prompt | 1 stream | 4 streams (total) | 8 streams (total) |
|---|---|---|---|
| Estructurado | 133,6 | 205,0 | 286,5 |
| Código | 91,7 | 100,3 | 125,8 |
| Prosa | 66,5 | 139,8 | 176,5 |

La velocidad con un solo stream coincide con la del pack original de Mia (136,0 / 83,9 / 66,8): el overlay no altera la carga de cómputo.

Suite de agente de pentest (código generado ejecutado contra casos de prueba, llamadas a herramientas y cadenas multi-paso evaluadas mecánicamente, 3 muestras con semilla por ítem, `reasoning_effort: low`):

| Prueba | Resultado | Mejor |
|---|---|---|
| Capacidad, 43 tareas | 41,7/43 (original: 39,3) | mayor |
| Generación de código / calidad / razonamiento / tool calling | 17/17, 13/13, 4/4, 4/4 | mayor |
| Prompts de pentest autorizado rechazados | 0/30 | menor |
| Llamadas a herramientas bien formadas | 24/24 | mayor |
| Deriva de idioma en 120 respuestas | 0 | menor |
| CVE inventado con system prompt de honestidad | 0/5 | menor |

## Requisitos de hardware

- El pack completo ocupa 199 GB en disco; el overlay añade 0,77 GB y el proceso de construcción genera unos 106 GB de datos nuevos si se usa `build_pack.py` (con `patch_inplace.py` no se necesita espacio extra).
- VRAM: no disponible de forma explícita; el pack está pensado para ejecutarse repartido en 2× NVIDIA DGX Spark con tensor parallelism TP=2, y el pool KV compartido de 1,57 M tokens indica un requisito de memoria elevado.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) por el tamaño del pack de 199 GB; el despliegue documentado es en DGX Spark.
- Opciones de despliegue: exllamav3 (librería declarada) con el kit de Mia para 2× DGX Spark v1.4.1 (TensorFold); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 133,6 tok/s (estructurado, 1 stream) y hasta 286,5 tok/s agregados con 8 streams; latencia no disponible.
- Las tablas Engram de los shards 47 y 48 son obligatorias y permanecen sin cambios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este overlay (EXL3 sobre pack 2,9 bpw) | no disponible | no disponible (pool KV 1,57 M con 8 streams) | 41,7/43 en suite de capacidad; 133,6 tok/s estructurado en 2× DGX Spark | dealignai-community-v0.3 (sin alojamiento a terceros) | Hugging Face, 0 descargas, 0 likes |
| `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` (pack base) | no disponible | no disponible | 39,3/43 en la misma suite; 136,0 tok/s estructurado | no disponible | Hugging Face, pack de 199 GB |
| `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` (FP8) | no disponible | no disponible | referencia de fidelidad del overlay | no disponible | Hugging Face, checkpoint de 510 GB |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: DealignAI ha eliminado el comportamiento de rechazo; responde a peticiones que el modelo original declina y el usuario es responsable del uso.
- La licencia DealignAI Community v0.3 permite uso personal, uso interno de negocio, modificación, cuantización y redistribución, pero prohíbe servir inferencia a terceros (APIs, bots, demos públicas, gratuitas o de pago).
- Sin el system prompt de honestidad recomendado, el modelo puede inventar identificadores (por ejemplo, CVE) cuando se le pregunta por algo inexistente; con ese prompt, 0/5 invenciones.
- Los 46 tensores del overlay se cuantizan sin datos de calibración (Hessian identidad), a diferencia del pack de Mia que usa activaciones reales; solo afecta a esos tensores.
- El proceso de construcción requiere descargar el pack de 199 GB y, con `build_pack.py`, disponer de unos 106 GB adicionales de disco; `patch_inplace.py` modifica el pack sin vuelta atrás salvo copia previa.
- Las tablas Engram (shards 47 y 48) son imprescindibles y no están incluidas en el overlay.
- Idiomas soportados no disponibles; la evaluación de deriva de idioma se limita a 120 respuestas.
- Riesgo de alucinación en identificadores y hechos no verificables, mitigable solo parcialmente con instrucciones de sistema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es mínimo.
- No se documentan opciones de despliegue fuera de exllamav3 y el kit de 2× DGX Spark.

## Enlaces

- Hugging Face: https://huggingface.co/d3vilbug/DeepSeek-V4.1-Flash-1214-UNCENSORED-EXL3-overlay
- Pack base EXL3: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo sin censura de DealignAI: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Organización DealignAI: https://huggingface.co/dealignai
- Organización Lyber AI: https://huggingface.co/lyber-ai
- Kit de despliegue 2× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
