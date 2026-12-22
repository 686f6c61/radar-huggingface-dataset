# INSAIT-Institute/BgGPT-4-G4-31B-assistant

## Resumen

BgGPT-4-G4-31B-assistant es el modelo borrador (drafter) de predicción multi-token (MTP) del modelo BgGPT-4-G4-31B, desarrollado por INSAIT (Institute for Computer Science, Artificial Intelligence and Technology, Sofia). No es un modelo generativo autonomo: es un modelo auxiliar que propone varios tokens futuros en cada paso para acelerar la decodificacion especulativa del modelo principal de 31B, del que hereda arquitectura, configuracion y tokenizador de google/gemma-4-31B-it-assistant, con pesos ajustados a BgGPT-4-G4-31B.

Con 469,5 millones de parametros, el borrador se usa exclusivamente junto a BgGPT-4-G4-31B. El modelo principal valida cada propuesta en un solo paso y decide todos los tokens, por lo que el borrador modifica la velocidad de inferencia, no la distribucion de salida. En bulgaro, sus borradores se aceptan aproximadamente el doble de a menudo que los del drafter de Google, lo que se traduce en aceleraciones de 3,1-3,2x frente a 1,8-2,3x sin drafter.

Su relevancia actual radica en que permite desplegar un modelo de 31B con latencias competitivas en produccion, especialmente para el bulgaro, un idioma con menos recursos que el ingles y donde los borradores genericos rinden peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con prediccion multi-token (MTP), arquitectura gemma4_assistant |
| Parametros totales | 469.518.596 (469,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del borrador; el modelo principal se sirve con 32.768 tokens (`--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 (compatible con `--quantization fp8` en el modelo principal) y GGUF Q4_K (0,35 GB) |
| Idiomas soportados | Bulgaro (bg) e ingles (en) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de prediccion multi-token con la arquitectura, configuracion y tokenizador de google/gemma-4-31B-it-assistant, adaptado mediante fine-tuning a partir de ese modelo base (relacion `finetune`). Su funcion es proponer los siguientes tokens en cada paso de decodificacion; el modelo principal BgGPT-4-G4-31B verifica las propuestas en una sola pasada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion tecnica destacable es el propio mecanismo MTP aplicado a la decodificacion especulativa: con `num_speculative_tokens` fijado en 5, el borrador genera cinco candidatos por paso. El modelo principal decide todos los tokens, de modo que la distribucion de salida no se altera. Es importante usar el backend de atencion `TRITON_ATTN` tanto en el modelo principal como en el borrador: con los valores por defecto de vLLM 0.34 ambos pueden quedar en backends distintos sin aviso, reduciendo drasticamente la tasa de aceptacion y anulando la aceleracion.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa MTP junto a BgGPT-4-G4-31B.
- Generacion de borradores de tokens optimizada para bulgaro, con tasas de aceptacion aproximadamente el doble que el drafter de Google.
- Compatibilidad con el modo de razonamiento del modelo principal (etiquetas think, canal de pensamiento `<|channel>thought ... <channel|>`), con rangos de rendimiento medidos tanto con pensamiento activado como desactivado.
- Compatibilidad con tool calling y eleccion automatica de herramientas del modelo principal (parsers `gemma4` en vLLM).
- Soporte multilingue limitado a bulgaro e ingles, heredado del modelo base.
- No es un modelo autonomo: no genera respuestas por si mismo ni debe usarse sin BgGPT-4-G4-31B.

## Casos de uso

- Servicio de chat en bulgaro con baja latencia: sirviendo BgGPT-4-G4-31B con este drafter en vLLM (`--speculative-config` con metodo `mtp` y 5 tokens especulativos), se obtiene una aceleracion de 3,1-3,2x frente a la inferencia sin borrador, lo que hace viable un modelo de 31B en atencion al cliente en tiempo real.
- Razonamiento con modo thinking en produccion: el drafter mantiene la aceleracion tanto con pensamiento activado como desactivado, por lo que es adecuado para pipelines que necesitan cadenas de razonamiento largas sin penalizacion excesiva de latencia.
- Despliegue en GPU de gama alta con vLLM: la configuracion recomendada (`max-model-len 32768`, `TRITON_ATTN`, `num_speculative_tokens 5`) permite servir el modelo principal con contexto largo y tool calling en entornos con H100 o A100.
- Inferencia en local con llama.cpp: el GGUF Q4_K del borrador (0,35 GB) esta publicado en el repositorio BgGPT-4-G4-31B-GGUF junto a las cuantizaciones del modelo principal, lo que permite decodificacion especulativa en equipos con recursos limitados.
- Procesamiento por lotes de documentos en bulgaro: tareas de resumen, clasificacion o extraccion sobre corpus bulgaros se benefician del mayor throughput derivado de la mayor aceptacion de borradores en ese idioma.
- Integracion en pipelines con Transformers: usando `assistant_model` en `model.generate`, se puede incorporar el borrador en scripts de evaluacion o prototipado sin cambiar el codigo de generacion del modelo principal.
- Asistentes con function calling: al combinarse con los parsers `gemma4` de vLLM, el sistema completo puede gestionar llamadas a herramientas manteniendo la aceleracion del borrador.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el drafter de Google con este drafter (vLLM con `TRITON_ATTN`, una peticion a la vez, 5 borradores):

| Metrica | Bulgaro | Ingles |
|---|---|---|
| Tokens borrador aceptados por paso (drafter de Google -> este drafter) | 1,3-1,6 -> 2,7-3,1 | 3,1-3,4 -> 3,2-3,5 |
| Aceleracion frente a sin drafter (drafter de Google -> este drafter) | 1,8-2,3x -> 3,1-3,2x | 3,3-3,5x -> 3,5-3,6x |

Los rangos cubren el modo de pensamiento desactivado y activado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: 469,5M de parametros, aproximadamente 1 GB en precision completa (el repositorio ocupa 1,0 GB) y unos 0,35 GB en GGUF Q4_K.
- El requisito dominante es el del modelo principal BgGPT-4-G4-31B (31B de parametros), que debe alojarse junto al borrador; no se dispone de cifras de VRAM del modelo principal en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma explicita; la configuracion de referencia usa vLLM 0.34 con backend `TRITON_ATTN`, orientado a GPUs de datacenter (A100, H100 o equivalentes) para el modelo principal.
- Opciones de despliegue: vLLM (metodo `mtp` con `num_speculative_tokens: 5`), Transformers (`assistant_model` en `generate`) y llama.cpp mediante el GGUF Q4_K publicado en BgGPT-4-G4-31B-GGUF.
- Latencia y throughput: la aceleracion medida es de 3,1-3,2x en bulgaro y 3,5-3,6x en ingles frente a la inferencia sin drafter; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento como drafter | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BgGPT-4-G4-31B-assistant (este modelo) | 469,5M | no disponible (principal: 32.768) | 2,7-3,1 tokens aceptados/paso en bulgaro; 3,1-3,2x de aceleracion | Apache 2.0 | Hugging Face (INSAIT-Institute) |
| google/gemma-4-31B-it-assistant | 469,5M | no disponible | 1,3-1,6 tokens aceptados/paso en bulgaro; 1,8-2,3x de aceleracion | Apache 2.0 (licencia Gemma 4) | Hugging Face (Google) |
| Otros drafters de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el drafter de Google, del que este modelo hereda arquitectura y configuracion; la ventaja medida se concentra en bulgaro, mientras que en ingles las diferencias son pequenas.

## Limitaciones y advertencias

- El modelo esta emparejado especificamente con BgGPT-4-G4-31B: no debe usarse con otros modelos Gemma 4 ni con otras versiones de BgGPT-4-G4-31B.
- No es un modelo autonomo; sin el modelo principal no produce respuestas utiles.
- Con los valores por defecto de vLLM 0.34, el modelo principal y el borrador pueden acabar en backends de atencion distintos sin aviso, lo que reduce la aceptacion de borradores y elimina la aceleracion; es obligatorio fijar `TRITON_ATTN` en ambos.
- Cobertura linguistica limitada a bulgaro e ingles; el rendimiento en otros idiomas no esta documentado.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Aunque la licencia declarada es Apache 2.0, el enlace apunta a la licencia de Gemma 4, por lo que conviene revisar los terminos aplicables antes de un uso comercial.
- El modelo tiene un uso muy bajo en el Hub (15 descargas, 1 like) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-assistant
- Modelo principal BgGPT-4-G4-31B: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Cuantizaciones GGUF (incluye el drafter Q4_K): https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-GGUF
- Modelo base google/gemma-4-31B-it-assistant: https://huggingface.co/google/gemma-4-31B-it-assistant
- INSAIT: https://insait.ai
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
