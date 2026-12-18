# mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) publicado por DeepSeek el 14 de diciembre de 2026, del que esta ficha describe la conversion a GGUF realizada por el usuario mxxm-t. El modelo combina un decoder de lenguaje con router de expertos enrutados y un encoder de vision de 32 capas, y anade un modulo de decodificacion especulativa propio denominado DSpark (tres etapas `mtp.*` que atienden a las capas 37, 38 y 39 del modelo objetivo). Los pesos completos declarados en los metadatos del Hub suman 748.494.684.784 parametros, aunque el reparto entre parametros activos y totales no esta documentado en la informacion disponible.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE multimodal de gran escala en hardware local mediante llama.cpp y el runtime llmx, con los expertos enrutados almacenados en MXFP4 bit a bit respecto al checkpoint original. El repositorio ocupa 1866,7 GB e incluye dos variantes que solo difieren en el formato de las dos tablas Engram (MXFP4 o Q8_0), ademas de un archivo `mmproj` para el encoder de vision y un archivo independiente para las etapas DSpark. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (decoder de lenguaje con expertos enrutados + encoder de vision de 32 capas + etapas DSpark de decodificacion especulativa) |
| Parametros totales | 748.494.684.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y tablas Engram), Q8_0 (variante E8 de las tablas Engram y otros tensores FP8), F16 y F32 (encoder de vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (12 shards para el modelo principal, archivo DSpark aparte y `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con dos componentes diferenciados. Por un lado, el decoder de lenguaje emplea expertos enrutados cuyos pesos se conservan en FP4 del checkpoint original, junto con un router que dispone de 40 tensores de sesgo de enrutamiento para imagenes (`blk.N.exp_probs_b_vl.bias`). Por otro lado, el encoder de vision tiene 32 capas, un merger de parches 3x3, un proyector y embeddings de inicio, fin y salto de linea de imagen; se distribuye como archivo `mmproj` en F16 (0,90 GiB) o F32 (1,81 GiB). Las etapas DSpark (`mtp.*`) son tres stages con 128 expertos enrutados cada uno y 3 activos, que atienden a las capas 37, 38 y 39 y operan solo sobre texto.

Una innovacion destacable son las dos tablas Engram (`blk.1.engram_embed.weight` y `blk.14.engram_embed.weight`, forma 256 x 384006168 y 256 x 384016682), que el checkpoint almacena en FP8 E4M3 con escala E8M0 por cada 32 valores. En la variante `-MXFP4-` se cuantizan a MXFP4 con una desviacion RMS del 12,0 % y 11,9 % respecto al checkpoint; en la variante `-MXFP4-E8-` se guardan como Q8_0 con una desviacion del 0,55 %. Segun las mediciones del autor sobre un prompt de tool-call de 344 tokens, la variante E8 alcanza 329 aciertos top-1 frente a 320 de MXFP4, y reduce la divergencia KL media de 0,064 a 0,037 (el limite con los pesos FP8 originales es 0,024). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con encoder de vision de 32 capas y merger de parches 3x3.
- Razonamiento y generacion de codigo: el autor evalua el modelo con un prompt de tool-call, lo que indica soporte de llamada a herramientas.
- Decodificacion especulativa nativa mediante las etapas DSpark, que aceleran la generacion autoregresiva.
- Capacidades de agente y razonamiento multi-paso, inferidas del soporte de tool calling y del prompt de evaluacion empleado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo puede recibir capturas de pantalla o fotografias junto con texto y responder en conversaciones multi-turno, gracias al encoder de vision y al router con sesgos especificos para tokens de imagen.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling permite integrar el modelo como agente que invoca funciones de compilacion, pruebas o despliegue, con la decodificacion especulativa DSpark reduciendo la latencia por token.
- Analisis documental con imagenes: extraccion de informacion de facturas, formularios o diagramas combinando el `mmproj` F16 (0,90 GiB) con el modelo principal, adecuado para entornos con GPU de 80 GB o superiores.
- Agentes autonomos de varios pasos: el modelo puede planificar y ejecutar llamadas a herramientas encadenadas, aprovechando el formato conversacional y el soporte de function calling.
- Inferencia local de alta capacidad en servidores: al estar en GGUF y soportar llama.cpp y llmx, permite desplegar un MoE de ~748.000 millones de parametros en infraestructura propia sin depender de APIs externas.
- Evaluacion de calidad de cuantizacion: las dos variantes (MXFP4 y MXFP4-E8) permiten comparar fidelidad frente al checkpoint original con una diferencia de 104,5 GB de disco, util para decidir el compromiso entre tamano y precision en produccion.
- Generacion aumentada por recuperacion (RAG) multimodal: el modelo puede combinar contexto textual recuperado con imagenes adjuntas en la misma ventana de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion sobre un prompt de tool-call de 344 tokens:

| Variante de tablas Engram | Aciertos top-1 (de 344) | Fallos con margen top-2 > 0,1 | Divergencia KL media |
|---|---:|---:|---:|
| MXFP4 (`-MXFP4-`) | 320 | 22 | 0,064 |
| Q8_0 (`-MXFP4-E8-`) | 329 | 13 | 0,037 |
| FP8 original (limite) | 329 | 11 | 0,024 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo principal ocupa 375,8 GiB (variante MXFP4) o 473,1 GiB (variante MXFP4-E8), mas 7,43 GiB del archivo DSpark y 0,90 GiB del `mmproj` F16.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de los pesos, se requiere infraestructura multi-GPU de centro de datos (A100, H100 o similar), aunque el autor no lo especifica.
- Cabe en GPU de consumo: no, dado que solo los pesos principales superan los 375 GiB.
- Opciones de despliegue: llmx (runtime recomendado por el autor), mx-llama.cpp (compatible con el layout de los archivos 1017, aunque los 1214 no se han probado aun), y llama.cpp en general por el formato GGUF.
- Latencia y throughput: no disponibles. El autor senala que las tablas Engram se leen de forma aleatoria durante el procesamiento del prompt, por lo que recomienda ubicar los shards `00009` y `00011` en el almacenamiento mas rapido disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- Las tablas Engram en MXFP4 introducen una desviacion RMS del 12,0 % y 11,9 % respecto a los valores FP8 del checkpoint, con una divergencia KL media de 0,064 frente a 0,024 del limite; la variante E8 reduce esa brecha a 0,037 a cambio de 104,5 GB adicionales.
- Las etapas DSpark no incluyen los sesgos de enrutamiento de imagen y solo operan sobre texto, por lo que la decodificacion especulativa no cubre la generacion condicionada por imagenes.
- Los archivos 1214 no se han ejecutado aun en mx-llama.cpp; solo llmx esta validado por el autor.
- El acceso aleatorio a las tablas Engram durante el procesamiento del prompt puede degradar el rendimiento si los shards `00009` y `00011` no residen en almacenamiento rapido.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para produccion en esos aspectos.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de desplegarlo en produccion.
- El repositorio ocupa 1866,7 GB, lo que exige planificacion de almacenamiento y ancho de banda considerables para la descarga y el despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime llmx: https://github.com/mxxm-t/llmx
- Runtime mx-llama.cpp: https://github.com/mxxm-t/mx-llama.cpp
- Rama con la version anterior 1017: https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF/tree/1017
- Rama con la primera release V4.1: https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF/tree/v4.1-flash-previous
