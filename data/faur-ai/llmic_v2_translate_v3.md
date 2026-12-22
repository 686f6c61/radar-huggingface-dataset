# faur-ai/LLMic_v2_translate_v3

## Resumen

LLMic_v2_translate_v3 es un modelo de traduccion automatica del ingles al rumano, obtenido mediante ajuste fino (fine-tuning) del modelo fundacional bilingue rumano-ingles LLMic v2, desarrollado por el grupo de investigacion faur-ai. El modelo base cuenta con aproximadamente 2.936 millones de parametros (unos 3B) y esta disenado para tareas de traduccion dentro de un pipeline de tipo `translation`.

La relevancia de este modelo radica en que cubre un nicho poco atendido: la traduccion de alta calidad hacia el rumano, un idioma con menos recursos que el ingles. Al estar construido sobre un modelo fundacional especificamente entrenado para rumano e ingles, aprovecha un vocabulario y unos datos de entrenamiento orientados a ese par de idiomas.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 11,7 GB, y emplea el formato de chat ChatML: el mensaje del usuario contiene el texto en ingles y el modelo responde con la traduccion al rumano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun tags del Hub) |
| Parametros totales | 2.936.465.920 (~3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | rumano (ro), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LLMic_v2, un modelo fundacional bilingue rumano-ingles de ~3B parametros. Los tags del Hub indican que pertenece a la familia Llama y que se trata de un modelo instruct, por lo que hereda el formato de conversacion ChatML del modelo base.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. La model card remite al articulo de investigacion "LLMic: Romanian Foundation Language Model" (arXiv:2501.07721) para los detalles del modelo base. El ajuste fino se orienta especificamente a la direccion ingles → rumano.

## Capacidades

- Traduccion de texto del ingles al rumano mediante instrucciones en formato ChatML.
- Generacion de texto en rumano como respuesta a una instruccion en ingles.
- Modelo instruct: sigue el formato de conversacion con roles system/user/assistant.
- Capacidad bilingue heredada del modelo base (rumano e ingles).
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo traduce manuales y guias en ingles al rumano de forma consistente, aprovechando su entrenamiento bilingue especifico para ese par de idiomas.
- Localizacion de interfaces y contenido web: integrado en un pipeline de preprocesado, traduce cadenas y textos de producto del ingles al rumano antes de la revision humana.
- Traduccion de articulos y noticias: adecuado para volcar contenido editorial en ingles a rumano manteniendo el formato ChatML en una llamada por parrafo.
- Generacion de subtitulos y transcripciones traducidas: el modelo puede traducir segmentos cortos de subtitulos en ingles al rumano con baja latencia en GPU consumer.
- Traduccion asistida en atencion al cliente: traduce respuestas o consultas en ingles a rumano para agentes que operan en mercados rumanoparlantes.
- Creacion de corpus paralelos: al ser un modelo pequeno (~3B) y de licencia Apache 2.0, puede ejecutarse en lote para generar pares ingles-rumano destinados a entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6 GB solo para pesos, mas memoria para el contexto y el tokenizador (del orden de 7-8 GB en la practica).
- En cuantizacion de 8 bits: unos 3-4 GB de VRAM; en 4 bits: unos 2 GB.
- GPU recomendadas: cabe en GPU consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090; tambien en A100, H100 o L4 para despliegue en servidor.
- Opciones de despliegue: transformers (como muestra la model card), vLLM, TGI y llama.cpp/Ollama si se dispone de pesos convertidos a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLMic_v2_translate_v3 | ~3B | no disponible | ro, en | Apache 2.0 | Hugging Face |
| LLMic_v2 (modelo base) | ~3B | no disponible | ro, en | Apache 2.0 | Hugging Face |
| Otros traductores neuronales EN→RO de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de traduccion EN→RO en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en la direccion ingles → rumano; no se documenta su comportamiento en la direccion inversa ni en otros pares de idiomas.
- Riesgo de alucinacion y de omisiones en textos largos, comun en modelos de traduccion de ~3B; se recomienda revision humana en contenido critico.
- La longitud de contexto no esta documentada, lo que limita la planificacion de entradas largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, puede reflejar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero la model card exige citar el articulo de LLMic (arXiv:2501.07721) en cualquier trabajo que use o derive del modelo.
- El repositorio tiene 61 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faur-ai/LLMic_v2_translate_v3
- Modelo base: https://huggingface.co/faur-ai/LLMic_v2
- Articulo LLMic: https://arxiv.org/abs/2501.07721
