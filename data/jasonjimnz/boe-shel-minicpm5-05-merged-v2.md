# jasonjimnz/BOE-SHEL-minicpm5-05-merged-v2

## Resumen

BOE-SHEL-minicpm5-05-merged-v2 es un modelo de generacion de texto en castellano, orientado al ambito legal, publicado por el usuario jasonjimnz en Hugging Face. Se trata de la segunda iteracion fusionada de la cadena BOE-SHEL sobre la linea `minicpm5`, construida a partir del checkpoint `jasonjimnz/BOE-SHEL-minicpm5-05-merged-v1` mediante un fine-tune LoRA sobre datos privados y un posterior `merge_and_unload` con PEFT. El resultado son pesos completos en formato safetensors listos para inferencia con Transformers.

El modelo cuenta con 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y un peso en el repositorio de 5,0 GB. La licencia es MIT, lo que permite uso comercial. Es relevante como ejemplo de flujo de ajuste continuo ("chain") sobre modelos abiertos pequenos para dominio juridico espanol, aunque la informacion publicada es escasa: no consta evaluacion, ni composicion del dataset, ni longitud de contexto declarada.

La model card no incluye detalles sobre arquitectura interna, datos de entrenamiento ni capacidades verificadas mas alla del pipeline `text-generation` y la etiqueta `instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `llama` en metadatos; linea `minicpm5`) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta `es` en metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Los metadatos de Hugging Face incluyen la etiqueta `llama`, lo que sugiere una arquitectura transformer de tipo Llama, pero no se confirma en la documentacion. El modelo base declarado es `jasonjimnz/BOE-SHEL-minicpm5-05-merged-v1`, sobre el que se aplica un fine-tune LoRA entrenado en "Nan dedicated GPUs" con datos en formato JSONL de mensajes (`messages`).

Posteriormente se realiza un merge con `merge_and_unload` (PEFT, en CPU) para generar safetensors completos. El dataset de entrenamiento es privado (sub-dataset generado del tema, almacenado en RustFS, no publicado) y se referencia a un ledger `BOE-SHEL`. No se especifica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Tampoco consta ninguna innovacion tecnica destacable mas alla del procedimiento de chain training iterativo (cada iteracion entrena sobre el merged de la anterior).

## Capacidades

- Generacion de texto conversacional en formato instruct (etiqueta `instruct`).
- Orientacion declarada al dominio legal en castellano (etiquetas `legal` y `es`).
- Compatibilidad con el pipeline `text-generation` de Transformers y con `text-generation-inference` y endpoints compatibles.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking.
- No se documenta soporte multilingue verificado; la unica referencia a idioma es la etiqueta `es`.

## Casos de uso

- Asistencia a la redaccion de consultas legales en castellano: el modelo puede generar borradores de respuestas o textos juridicos basicos, aprovechando su ajuste declarado al dominio legal.
- Clasificacion o resumen de documentos normativos: un modelo de 2,5B de parametros puede procesar fragmentos de textos legales dentro de una ventana de contexto razonable, aunque el contexto no esta documentado.
- Chatbot interno de soporte legal para desarrolladores: al ser compatible con TGI y endpoints, puede desplegarse como servicio conversacional ligero con pesos safetensors.
- Prototipado de pipelines de fine-tuning continuo: sirve como pieza de la cadena BOE-SHEL para experimentar con ajustes iterativos LoRA sobre modelos base pequenos.
- Investigacion sobre modelos legales en espanol de bajo coste: el tamano de 2,5B permite experimentar en hardware modesto con cuantizacion (no documentada, a valorar por el usuario).
- Base para generar datos sinteticos legales: el modelo puede usarse en bucles de generacion controlada para enriquecer datasets internos del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 5 GB solo de pesos, mas overhead de activaciones y KV cache, alrededor de 6-8 GB en funcion del contexto.
- VRAM orientativa con cuantizacion 8 bits: en torno a 2,5-3 GB; con 4 bits: aproximadamente 1,5-2 GB. Estos valores son estimaciones del editor, no declarados por el autor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090) puede ejecutarlo en fp16 o cuantizado; GPU de datacenter (A100, H100) no son necesarias, aunque soportan el modelo sobradamente.
- Si cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o superiores.
- Opciones de despliegue: Transformers (seguro), text-generation-inference y endpoints compatibles (declarado en metadatos). No se referencia compatibilidad con llama.cpp, Ollama ni vLLM en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-minicpm5-05-merged-v2 | 2,52B | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| jasonjimnz/BOE-SHEL-minicpm5-05-merged-v1 | no disponible | no disponible | MIT | Hugging Face (modelo base declarado) |
| Alternativas legales en espanol de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- No hay evaluacion publicada: no se puede verificar calidad, coherencia ni fidelidad en dominio legal.
- El dataset de entrenamiento es privado y no se documenta su composicion, por lo que no se puede evaluar sesgo ni cobertura.
- Riesgo de alucinacion esperable en un modelo fine-tuneado sin RLHF documentado; en dominio legal esto es especialmente critico.
- Longitud de contexto no declarada: no se debe asumir una ventana superior a la del modelo base original (no especificada).
- Idiomas soportados no verificados mas alla de la etiqueta `es`.
- Licencia MIT permite uso comercial y modificacion, pero no se ofrecen garantias de idoneidad para produccion legal.
- Numero de descargas y likes a 0 en el momento de la ficha; proyecto en fase muy temprana y sin validacion comunitaria.
- El modelo proviene de una cadena de merges iterativos; sin eval no es posible comparar v2 frente a v1.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-05-merged-v2
- Modelo base: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-05-merged-v1
