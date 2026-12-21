# 60k41p/muse-glimmer-1.5-30b-iq8r-dflash

## Resumen

Muse Glimmer 1.5 30B IQ8R + DFlash2 es un contenedor cuantizado del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario 60k41p sobre el modelo base de meta-models. Se trata de una cuantizacion int8 del tronco (trunk) realizada con GPTQ en el dominio de Hadamard, empaquetada en un unico fichero `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. El contenedor incluye ademas el codificador de percepcion ViT-G/14 en bf16 y el borrador (drafter) DFlash2 del modelo asistente, fusionado para decodificacion especulativa.

El modelo resuelve el problema de servir un modelo multimodal de 30B con un contexto nativo de 1.048.576 tokens en hardware AMD de consumo o profesional, reduciendo el peso del tronco a 34,06 GiB mediante cuantizacion W8A8 con rotacion de Hadamard y reescalado por fila. La relevancia actual radica en que combina tres tecnicas poco habituales en un mismo contenedor: cuantizacion int8 con GPTQ y rotacion Hadamard, decodificacion especulativa con un drafter de difusion por bloques (DFlash2) y soporte de vision y video en peticiones de chat.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con tronco cuantizado int8 y codificador de vision ViT-G/14; drafter DFlash2 de difusion por bloques para decodificacion especulativa |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (`max_position_embeddings` 1048576, sin rope scaling) |
| Tipos de cuantizacion | Tronco int8 W8A8 (codigos -127..127, escala u8 por fila y 256 de K bajo escala bf16 por fila, rotacion Hadamard no normalizada cada 128 de K, codigos elegidos por GPTQ con Hessian por capa lineal); lm_head int8 con escala bf16 por fila y 128; lineales del drafter int8 (grupo 128, rotadas por Hadamard); cabeza de vocabulario del drafter en codigos de 2 bits; encoder de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), fichero `muse-glimmer-1.5-30b-iq8r-dflash.rad` de 34,06 GiB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben considerarse no disponibles. Lo que si se detalla es la arquitectura de despliegue: un tronco transformer con todas las capas lineales cuantizadas a int8 en modo W8A8, donde tanto pesos como activaciones se rotan mediante una transformacion de Hadamard no normalizada aplicada a bloques de 128 elementos a lo largo de la dimension K antes del redondeo. Los codigos int8 se seleccionan con GPTQ utilizando las matrices Hessian por capa lineal, con una escala u8 por fila y cada 256 elementos de K bajo una escala bf16 por fila.

El contenedor incorpora dos componentes adicionales. Por un lado, el codificador de percepcion ViT-G/14 en bf16, que habilita la entrada de imagenes y video en peticiones de chat. Por otro, el drafter DFlash2 del modelo Muse-Glimmer-1.5-30B-assistant, un especulador de difusion por bloques con bloques de borrador de 16 posiciones (1 ancla mas hasta 15 borradores), cuyas lineales estan cuantizadas en int8 con grupo 128 y rotacion Hadamard, y cuya cabeza de vocabulario usa codigos de 2 bits cuyos mejores candidatos se re-puntuan contra la cabeza del propio modelo. La plantilla de chat de la release se ha reescrito en tres sitios `sameas` a sus equivalentes de tabla de verdad y se ha incrustado en el contenedor en tiempo de conversion.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, con soporte de imagenes y video en peticiones de chat mediante el encoder ViT-G/14.
- Contexto largo nativo de 1.048.576 tokens sin necesidad de rope scaling, lo que permite tareas de recuperacion y analisis sobre documentos extensos.
- Decodificacion especulativa integrada con el drafter DFlash2, activada automaticamente con `num-speculative-tokens: auto`.
- Cuantizacion W8A8 con rotacion Hadamard y GPTQ, con un error de cuantizacion del tronco de aproximadamente el 0,7 % frente al modelo bf16.
- Plantilla de chat incrustada en el contenedor, sin necesidad de `override-chat-template`.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).

## Casos de uso

- Analisis de documentos extensos en un solo contexto: con 1.048.576 tokens nativos, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion ni recuperacion externa.
- Asistencia multimodal sobre imagenes y video: al incluir el encoder ViT-G/14 en bf16, puede describir capturas, extraer informacion de graficos o resumir contenido audiovisual dentro de la misma conversacion de chat.
- Despliegue en infraestructura AMD RDNA4: el contenedor `.rad` esta disenado para el motor radiance 2.11.0 o superior con ROCm, lo que permite servir el modelo en GPUs AMD sin depender de CUDA.
- Servicio de chat de sesion unica de alta fidelidad: con `max-num-seqs: 1` y KV cache en bf16 (aproximadamente 12,7 GiB para el contexto de 1M), es adecuado para un asistente interactivo dedicado por instancia donde prima la precision sobre el throughput.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter DFlash2 fusionado reduce la latencia de generacion en despliegues con `num-speculative-tokens: auto` y `draft-window: adaptive`, util en aplicaciones interactivas sensibles a la latencia.
- Evaluacion de tecnicas de cuantizacion: el contenedor sirve como referencia reproducible para comparar GPTQ con rotacion Hadamard (W8A8) frente al modelo bf16, con una receta de conversion publicada (`museglimmer-1.5-30b-iq8r.recipe`).
- Pipelines de investigacion con contexto masivo: util para tareas de recuperacion de informacion, resumen jerarquico o analisis comparativo sobre corpus muy grandes en una unica pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad indicada es que el error de cuantizacion del tronco es de aproximadamente el 0,7 % frente al modelo bf16.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 34,06 GiB; a eso se suma la KV cache en bf16, que para el contexto completo de 1M consume aproximadamente 12,7 GiB. El despliegue de referencia usa `tp: 2` y `placement: all_vram`, lo que implica repartir el modelo entre dos GPUs.
- GPUs recomendadas: GPUs AMD RDNA4 con ROCm (requisito del motor radiance); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; el requisito de RDNA4 y el reparto con `tp: 2` sugieren que no cabe en una unica GPU de consumo.
- Opciones de despliegue: motor radiance 2.11.0 o superior (unico soportado para el formato `.rad`); vLLM, llama.cpp, Ollama o TGI no estan indicados como compatibles.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 (bloque de borrador de 16 posiciones) y `draft-window: adaptive` esta pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B IQ8R + DFlash2 (este) | 30B | 1.048.576 | int8 W8A8 GPTQ + Hadamard, drafter int8/2-bit | apache-2.0 | Contenedor `.rad` para radiance (AMD RDNA4) |
| Muse-Glimmer-1.5-30B (base) | 30B | 1.048.576 (segun checkpoint) | bf16 (referencia) | no disponible en esta ficha | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-assistant (base) | no disponible | no disponible | bf16 | no disponible en esta ficha | Hugging Face (meta-models) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a los dos modelos base declarados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no se documenta; como en cualquier modelo generativo, debe validarse la salida en produccion.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens, pero la KV cache en bf16 consume aproximadamente 12,7 GiB, lo que obliga a `max-num-seqs: 1` (una sesion de cliente simultanea). No se listan idiomas soportados.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial; no obstante, el modelo base y el asistente son de meta-models y su licencia no se detalla en esta ficha.
- Dependencia de hardware y software: el contenedor `.rad` solo funciona con radiance 2.11.0 o superior sobre AMD RDNA4 con ROCm; no es portable a CUDA ni a otros motores sin reconversion.
- Error de cuantizacion: aproximadamente el 0,7 % frente al bf16 en el tronco; el drafter usa codigos de 2 bits en su cabeza de vocabulario, re-puntuados contra la cabeza del modelo, lo que puede introducir degradacion adicional en la aceptacion de borradores.
- La plantilla de chat se ha modificado respecto a la release (tres sitios `sameas` reescritos a tabla de verdad); conviene verificar el comportamiento en prompts que dependan de esa logica.
- El repositorio no registra descargas ni likes en el momento de la consulta, y la fecha de creacion es 2026-12-21; se trata de un artefacto reciente sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/60k41p/muse-glimmer-1.5-30b-iq8r-dflash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
