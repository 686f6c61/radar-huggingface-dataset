# firelzrd/Qwen4-35B-A3B-Unbound-1.4-RR

## Resumen

Qwen4-35B-A3B-Unbound-1.4-RR es un ajuste fino experimental del modelo Qwen4-35B-A3B-Unbound de nokeepai, que a su vez deriva del Qwen4-35B-A3B de Alibaba Cloud. La modificacion consiste en desactivar las cabezas de atencion 9 y 12 de la ultima capa (capa 39) para reducir la tendencia del modelo a entrar en bucles de repeticion durante el razonamiento. No se trata de una arquitectura con capas en bucle: la estructura es identica a la del modelo original.

El modelo mantiene la arquitectura MoE de Qwen4 con un total de 56.823.261.843 parametros segun los metadatos del Hub, aunque el nombre indica 35B-A3B (35 mil millones de parametros totales y 3 mil millones activos). El pipeline declarado es image-text-to-text, por lo que soporta entrada multimodal de imagen y texto. Su relevancia radica en que aborda un problema practico y documentado en modelos de razonamiento: los bucles de repeticion en conversaciones agenticas largas, mediante una ablacion quirurgica de pesos que no requiere reentrenamiento.

El estado del modelo es experimental: no se han evaluado la tasa de bucles, la calidad ni las fugas de idioma sobre esta version v1.4. Las mediciones disponibles proceden de una version anterior de Unbound con la misma edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), sin capas en bucle |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre sugiere ~3B, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha (la medicion de bucles se hizo con un build GPTQ INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, repo de 113,7 GB), BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de nokeepai/Qwen4-35B-A3B-Unbound v1.4 (commit 51d1db6), que a su vez parte de Qwen/Qwen4-35B-A3B de Alibaba Cloud. La unica diferencia respecto a v1.4 es el shard `model-00033-of-00033.safetensors` (SHA-256 `2c79e9ad11da4dee9d32fede1304dd276306cc30fa9ffe63625560c1ea158ce3`), donde se han puesto a cero las columnas de `self_attn.o_proj.weight` de la capa 39 que leen de las cabezas 9 y 12 (256 columnas cada una, indices 2304:2560 y 3072:3328 sobre una matriz [2048, 4096] en BF16). El archivo `SHA256SUMS.txt` se actualiza para ese shard.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La edicion de pesos no implica reentrenamiento: es una ablacion de cabezas de atencion inspirada en la discusion #130 del repositorio Qwen/Qwen4-35B-A3B. La intencion es reducir la probabilidad de que el modelo quede atrapado repitiendose mientras razona, sin alterar la arquitectura ni el resto de pesos.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Entrada de imagen y texto combinados.
- Modo de razonamiento con etiquetas think (el modelo base las emplea; la edicion busca mitigar bucles dentro de ese modo).
- Ajuste fino orientado a conversaciones agenticas largas y de programacion.
- Modelo "uncensored": se han eliminado los rechazos del modelo base, por lo que sigue instrucciones potencialmente daninas.
- No se documentan capacidades de tool calling, function calling ni uso de agentes en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Conversaciones agenticas largas de programacion: el modelo esta pensado para sesiones extensas donde el modelo original entraba en bucles de repeticion; la ablacion reduce esa tasa segun las mediciones de una version anterior (de 67% a 29% en 12 prompts x 2 muestras).
- Asistentes de codigo en IDE: puede integrarse en flujos de edicion asistida donde el razonamiento previo a la respuesta tiende a repetirse, aprovechando la reduccion de bucles.
- Generacion multimodal de descripciones: al ser image-text-to-text, puede describir imagenes o responder preguntas sobre ellas en aplicaciones de analisis visual.
- Investigacion sobre mecanismos de atencion: sirve como caso de estudio reproducible de como la ablacion de cabezas concretas afecta al comportamiento de bucle, con codigo exacto de la edicion.
- Evaluacion de modelos sin censura en entornos controlados: util para estudiar el comportamiento de modelos con rechazos eliminados, siempre con moderacion y controles de aprobacion en la aplicacion.
- Experimentos de comparacion de cuantizacion: el modelo se ha probado en build GPTQ INT4 para medir bucles, lo que permite comparar el efecto de la edicion frente a la version sin editar.
- Base para ajustes finos adicionales: al estar bajo Apache-2.0 y en formato safetensors compatible con transformers, puede servir de punto de partida para experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones son de tasa de bucles sobre una version anterior de Unbound (Qwen4-35B-A3B-Unbound-RR), no sobre esta v1.4:

| Prueba (version anterior, build GPTQ INT4) | Sin edicion | Con edicion |
|---|---|---|
| 12 prompts propensos a bucle x 2 muestras | 16/24 (67%) | 7/24 (29%), p = 0.02 |
| 9 prompts x 3 muestras | 10/27 (37%) | 2/27 (7%), p = 0.019 |

Advertencia del autor: todas las muestras de bucle provienen de una sola sesion, el tamano de muestra es pequeno y el detector de bucles es heuristico. No se sabe si v1.4 se comporta igual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56,8 mil millones de parametros en BF16, los pesos ocupan aproximadamente 113,7 GB, por lo que la inferencia en precision completa requiere multiples GPU (por ejemplo, 2x A100 80GB o 2x H100 80GB). En cuantizacion INT4 el modelo cabria en una unica GPU de 80 GB; el autor uso un build GPTQ INT4 para sus mediciones.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16; una RTX 4090 de 24 GB no es suficiente para el modelo completo, aunque podria ejecutarse con cuantizaciones agresivas no documentadas en la informacion disponible.
- Cabe en consumer GPU: no disponible; con el tamano indicado no cabe en GPUs de consumo de 24 GB sin cuantizacion muy agresiva.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-Unbound-1.4-RR | 56,8B (metadatos Hub) | no disponible | Apache-2.0 | Edicion anti-bucles, experimental |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | Apache-2.0 | Modelo base del ajuste, sin edicion de cabezas |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Modelo original de Alibaba Cloud |
| firelzrd/Qwen4-35B-A3B-Unbound-RR | no disponible | no disponible | Apache-2.0 | Version anterior con la misma edicion, con mediciones |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: no se han medido tasa de bucles, calidad ni fugas de idioma sobre esta version v1.4; las cifras disponibles son de una version anterior.
- Seguridad: Unbound tiene los rechazos eliminados y sigue instrucciones daninas; es obligatorio mantener moderacion y controles de aprobacion en la aplicacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache-2.0, pero el NOTICE del modelo base exige que cualquiera que ofrezca este modelo o un derivado como servicio alojado, API o parte de un producto acredite "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- La edicion de cabezas es una ablacion heuristica sin garantia de que no degrade otras capacidades; las mediciones tienen muestras pequenas y un detector de bucles heuristico.
- No se copiaron los docs, graficos ni presets de SillyTavern del repositorio upstream; hay que consultarlos en el repositorio fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-1.4-RR
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Version anterior con la misma edicion: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusion #130 sobre ablacion de cabezas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- Sitio de nokeep: https://nokeep.ai
