# fjeanson/mistralai-Mistral-7B-Instruct-v0.3

## Resumen

Mistral-7B-Instruct-v0.3 es un modelo de lenguaje de 7.248 millones de parametros, resultado del ajuste fino por instrucciones de Mistral-7B-v0.3, desarrollado originalmente por Mistral AI. La ficha corresponde a un espejo alojado por el usuario `fjeanson` en Hugging Face, con licencia Apache 2.0 y libreria declarada `vllm`. Resuelve tareas de generacion de texto, seguimiento de instrucciones, conversacion multi-turno y llamada a funciones (function calling), y es relevante porque la version 0.3 amplia el vocabulario a 32768 tokens, incorpora el tokenizador v3 y anade soporte nativo de function calling, lo que facilita su integracion en pipelines de agentes y herramientas.

El modelo mantiene la arquitectura transformer decoder-only de la familia Mistral 7B, con 7.248.023.552 parametros segun los metadatos del Hub y un repositorio de 29,0 GB que incluye pesos en formato safetensors. La model card no detalla la longitud de contexto, los idiomas soportados ni los datos de entrenamiento, por lo que esos datos se marcan como no disponibles. El modelo base declarado es `mistralai/Mistral-7B-v0.3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 7B) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (consolidated.safetensors, params.json, tokenizer.model.v3) |

## Arquitectura y entrenamiento

La model card indica que Mistral-7B-Instruct-v0.3 es una version ajustada por instrucciones de Mistral-7B-v0.3. Respecto a Mistral-7B-v0.2, la version 0.3 introduce tres cambios documentados: ampliacion del vocabulario a 32768 tokens, soporte del tokenizador v3 y soporte de function calling. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La arquitectura subyacente es un transformer decoder-only de 7.248 millones de parametros. El uso recomendado por el autor original es mediante `mistral-inference` y `mistral-common`, con soporte tambien para `transformers` (se indica la version 4.42.0 o superior para function calling con `apply_chat_template`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en formato conversacional multi-turno.
- Soporte de function calling / tool calling nativo, con ejemplos documentados para `mistral-inference` y `transformers`.
- Razonamiento multi-paso orientado a agentes mediante el uso de herramientas externas.
- Tokenizador v3 con vocabulario ampliado a 32768 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y modo de razonamiento explicito (etiquetas think): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial mediante el formato de chat de `mistral-common`, aunque la longitud de contexto no esta documentada en la ficha.
- Agentes con herramientas externas: gracias al soporte nativo de function calling, puede invocar APIs como consulta de clima, busqueda o bases de datos siguiendo el esquema JSON de parametros definido en la peticion.
- Generacion de codigo asistida: el modelo de 7B puede integrarse en editores o pipelines de CI/CD para autocompletar, explicar o revisar fragmentos de codigo, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Prototipado rapido de chatbots: al caber en GPU de consumo y estar disponible en safetensors, permite desplegar asistentes conversacionales en entornos de desarrollo con `transformers` o `vllm`.
- Extraccion estructurada de informacion: el soporte de function calling facilita convertir texto libre en llamadas a funciones con parametros tipados, util para clasificacion y extraccion de entidades.
- Despliegue en produccion con vLLM: la libreria declarada en el Hub es `vllm`, lo que sugiere un uso previsto en servidores de inferencia de alto rendimiento con batching continuo.
- Educacion e investigacion: modelo de 7B con licencia permisiva adecuado para experimentos de ajuste fino, evaluacion de tecnicas de prompting y comparativas de rendimiento en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 7.248 millones de parametros, los pesos en FP16 requieren aproximadamente 14,5 GB, pero este dato no aparece en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `vllm` (libreria declarada), `mistral-inference` con `mistral-common`, y `transformers` (version 4.42.0 o superior para function calling).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (este) | 7.248 M | No disponible | Apache 2.0 | Vocabulario 32768, tokenizador v3, function calling |
| Mistral-7B-Instruct-v0.2 | No disponible | No disponible | Apache 2.0 | Version anterior, sin los cambios de v0.3 |
| Mistral-7B-v0.3 (base) | No disponible | No disponible | Apache 2.0 | Modelo base sin ajuste por instrucciones |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la ficha; como modelo de 7B ajustado por instrucciones, debe validarse en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye una referencia a la politica de privacidad de Mistral AI y un campo `extra_gated_description`, lo que puede implicar condiciones de acceso al modelo original.
- El repositorio es un espejo de terceros (`fjeanson`) con 0 descargas y 0 likes; no es la fuente oficial de Mistral AI, por lo que conviene verificar la integridad de los pesos frente al repositorio original.
- El campo `inference: false` en la model card indica que la inferencia no esta habilitada en el Hub para este repositorio.
- Para function calling con `transformers` se requiere la version 4.42.0 o superior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fjeanson/mistralai-Mistral-7B-Instruct-v0.3
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio oficial del modelo: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Version anterior: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Libreria mistral-inference: https://github.com/mistralai/mistral-inference
- Guia de function calling en transformers: https://huggingface.co/docs/transformers/main/chat_templating#advanced-tool-use--function-calling
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
