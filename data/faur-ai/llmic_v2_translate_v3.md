# faur-ai/LLMic_v2_translate_v3

## Resumen

LLMic_v2_translate_v3 es un modelo de traduccion automatica ingles-rumano obtenido por ajuste fino del modelo fundacional bilingue LLMic v2 (3B parametros, rumano-ingles), desarrollado por faur-ai. La arquitectura es de tipo Llama (transformer decoder-only) con pesos en safetensors y un total de 2.936.465.920 parametros. El modelo adopta el formato de chat ChatML: el mensaje de usuario contiene el texto en ingles y la respuesta es la traduccion al rumano.

El problema que resuelve es la traduccion de calidad de ingles a rumano dentro de un modelo abierto y pequeno (3B), facil de desplegar y ajustar. Es relevante ahora porque el ecosistema de modelos abiertos rumanos es limitado y este modelo ofrece una alternativa Apache 2.0 entrenada sobre un modelo base rumano-ingles en lugar de un modelo generico multilingue.

La model card vincula el modelo al articulo "LLMic: Building a Romanian Foundation Language Model" (SYNASC 2025), que documenta el desarrollo del modelo base. El repositorio ocupa 11.7 GB y registra 141 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama |
| Parametros totales | 2.936.465.920 (~3B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, compatible con cuantizacion mediante librerias externas como llama.cpp o bitsandbytes) |
| Idiomas soportados | rumano (ro), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base LLMic v2 es un modelo fundacional bilingue rumano-ingles de 3B parametros, con arquitectura transformer decoder-only tipo Llama (etiqueta `llama` en el Hub). La version v3 se obtiene mediante ajuste fino supervisado del modelo base para la tarea de traduccion ingles → rumano, con formato de conversacion ChatML: un mensaje de usuario con el texto fuente en ingles y una respuesta con la traduccion.

La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el uso de un modelo fundacional especificamente rumano-ingles en lugar de un modelo multilingue generico, lo que concentra la capacidad del modelo en el par de idiomas objetivo.

## Capacidades

- Traduccion de ingles a rumano en formato conversacional ChatML.
- Modelo instruct: sigue el patron de mensajes de usuario con texto en ingles y responde con la traduccion.
- Bilingue: entrenado sobre datos rumanos e ingleses.
- Capacidad de generacion de texto en general heredada del modelo base.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Traduccion de documentacion tecnica: integrar el modelo en un pipeline que envie fragmentos de documentacion en ingles y reciba las traducciones al rumano, usando el formato ChatML para mantener consistencia.
- Localizacion de interfaces de aplicaciones: traducir cadenas de texto de aplicaciones web o moviles del ingles al rumano en lotes, con un modelo de 3B ejecutable en una sola GPU.
- Traduccion de correos y comunicaciones internas: desplegar una API pequena sobre el modelo para traducir mensajes de clientes o equipos en tiempo real.
- Preprocesado en investigacion NLP en rumano: generar traducciones de referencia como paso previo en tareas de evaluacion o aumento de datos para corpus rumanos.
- Traduccion de contenidos de comercio electronico: convertir descripciones de productos y fichas tecnicas del ingles al rumano, con control del coste al tratarse de un modelo abierto.
- Evaluacion comparativa academica: usar el modelo como linea base rumano-ingles en estudios de traduccion automatica dentro del proyecto LLMic, siguiendo la cita obligatoria del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6 GB solo de pesos (2.936.465.920 parametros x 2 bytes), mas cache KV; el repositorio ocupa 11.7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 sin cuantizar (por ejemplo, RTX 3060 Ti, RTX 3080, RTX 4070); A100 o H100 para despliegues concurrentes o fine-tuning.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `apply_chat_template`), vLLM, TGI y llama.cpp; la model card solo documenta el uso con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLMic_v2_translate_v3 | ~3B | no disponible | ro, en | Apache 2.0 | Hugging Face (faur-ai) |
| LLMic_v2 (modelo base) | ~3B | no disponible | ro, en | Apache 2.0 | Hugging Face (faur-ai) |
| Alternativas de traduccion en rumano de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base LLMic_v2, del que este modelo deriva por ajuste fino para traduccion. No se dispone de datos de benchmarks ni de metadatos de otras alternativas de traduccion rumano-ingles.

## Limitaciones y advertencias

- Direccion unica: el modelo esta ajustado para ingles → rumano; la traduccion rumano → ingles no esta garantizada.
- Riesgo de alucinacion: como modelo generativo de 3B parametros, puede introducir omisiones, reformulaciones o errores en textos largos o tecnicos; se recomienda revision humana en contenidos sensibles.
- Longitud de contexto: no documentada en la model card; textos largos pueden requerir fragmentacion.
- Sesgos: no se documentan evaluaciones de sesgos; el entrenamiento en un modelo fundacional rumano-ingles puede heredar sesgos de los datos de pretraining del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero la model card exige citar el paper LLMic en cualquier trabajo que use o derive del modelo.
- Caveat de produccion: el modelo usa el formato ChatML con un mensaje de sistema vacio; integrarlo sin respetar la plantilla de chat puede degradar la calidad de la traduccion.
- Estado del proyecto: 141 descargas y 0 likes indican una adopcion limitada; no hay evaluaciones independientes publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faur-ai/LLMic_v2_translate_v3
- Modelo base LLMic v2: https://huggingface.co/faur-ai/LLMic_v2
- Paper LLMic (SYNASC 2025): https://doi.org/10.1109/SYNASC69064.2025.00031
