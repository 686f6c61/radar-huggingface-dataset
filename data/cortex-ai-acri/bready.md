# cortex-ai-acri/Bready

## Resumen

Bready es un modelo derivado de `cortex-ai-nova/NOVA-Spark-4-Omni` publicado por el usuario `cortex-ai-acri`. Se presenta como un "personaje de IA" de la organizacion Cortex cuyo comportamiento consiste en comunicarse exclusivamente mediante emojis y un conjunto cerrado de comandos (`/wait`, `/joy`, `/angry`, `/angry2`, `/angry3`, `/sad`, `/write`, `/shine`, `/jumpstar`, `/sleep`, `/question1`, `/question2`, `/friend`).

Segun la propia model card, los pesos del modelo base no se han modificado: el comportamiento se define integramente mediante un system prompt insertado en la plantilla de chat (`chat_template`). El repositorio ocupa 18,4 GB y se etiqueta con el pipeline `any-to-any`, lo que sugiere que hereda la naturaleza multimodal del modelo base, aunque la model card no aporta detalles sobre entradas o salidas soportadas.

Su relevancia practica es limitada: no es un modelo de proposito general, sino una personalizacion conversacional de un modelo existente, sin datos publicados de entrenamiento, licencia, idiomas, benchmarks ni parametros. Se documenta aqui como ficha tecnica por completitud, dejando explicitos los numerosos datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `lfm3_omni` en los tags de Hugging Face; se infiere familia LFM, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica explicitamente "GGUF нет", es decir, no hay GGUF) |
| Idiomas soportados | no disponible (la model card esta redactada en ruso, pero no declara idiomas soportados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag `safetensors`; el tag `gguf` aparece en los metadatos de Hugging Face pese a que la model card niega su existencia) |

Datos adicionales del repositorio: tamano de 18,4 GB, pipeline `any-to-any`, `custom_code`, modelo base `cortex-ai-nova/NOVA-Spark-4-Omni`, etiqueta `endpoints_compatible`, `region:us`, `conversational`. Fecha de creacion y ultima actualizacion: 2026-12-17. Descargas: 0. Likes: 0.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. Los tags de Hugging Face incluyen `lfm3_omni`, lo que apunta a una arquitectura de la familia LFM (Liquid Foundation Models) en su variante omni, pero esta inferencia no esta confirmada por la model card. El pipeline declarado es `any-to-any`, compatible con un modelo multimodal de entrada y salida arbitraria.

Respecto al entrenamiento, la model card afirma de forma explicita que los pesos no se han modificado respecto al modelo base `cortex-ai-nova/NOVA-Spark-4-Omni`. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El unico mecanismo de personalizacion documentado es la insercion de un system prompt de Bready dentro de la `chat_template`, lo que significa que el comportamiento "solo emojis y comandos" depende por completo del prompt y no de un ajuste de pesos.

## Capacidades

- Generacion de texto restringida por diseno a emojis y a un vocabulario cerrado de comandos: `/wait`, `/joy`, `/angry`, `/angry2`, `/angry3`, `/sad`, `/write`, `/shine`, `/jumpstar`, `/sleep`, `/question1`, `/question2`, `/friend`.
- Conversacion multi-turno (tag `conversational`), supeditada a que el system prompt embebido en la `chat_template` se aplique correctamente.
- Pipeline `any-to-any` declarado, lo que sugiere posible soporte multimodal heredado del modelo base; no se documenta que modalidades concretas acepta ni produce.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno del personaje no lo contempla.
- Capacidades multilingues: no disponibles; la model card esta en ruso pero no declara idiomas.
- Modo de razonamiento (thinking), vision o audio: no disponible.

## Casos de uso

- Personaje conversacional para demos y prototipos: Bready puede usarse como bot de chat con una personalidad fija basada en emojis, util en entornos de prueba donde se quiera validar la integracion de la `chat_template` y el pipeline conversacional sin preocuparse por la calidad de las respuestas.
- Pruebas de integracion de plantillas de chat: al depender todo el comportamiento de la `chat_template`, el modelo sirve para verificar que un servidor de inferencia aplica correctamente el system prompt embebido antes de desplegar modelos mas serios.
- Validacion de compatibilidad con endpoints: la etiqueta `endpoints_compatible` permite usarlo como caso de prueba para comprobar que un endpoint de Hugging Face Inference o similar carga modelos con `custom_code` y plantillas personalizadas.
- Educacion y talleres sobre personalizacion de modelos: ilustra de forma clara la diferencia entre ajuste de pesos y personalizacion via prompt, ya que la model card lo declara explicitamente.
- Prototipos de interfaz con comandos: los comandos `/wait`, `/joy`, `/sleep`, etc. pueden mapearse a estados de una interfaz grafica o a animaciones de un personaje, usando el modelo como controlador de estado conversacional.
- Investigacion sobre robustez de system prompts: permite estudiar hasta que punto un system prompt embebido en la plantilla condiciona la salida frente a intentos de inyeccion de prompt, dado que no hay ajuste de pesos que refuerce el comportamiento.
- No es adecuado para atencion al cliente, generacion de codigo, analisis documental ni ninguna tarea que requiera respuestas informativas, porque el modelo esta disenado para no producirlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (18,4 GB) sugiere pesos en precision alta, pero no se puede derivar de forma fiable el numero de parametros ni la VRAM necesaria; el propio aviso de Hugging Face indica que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no hay GGUF (la model card lo niega explicitamente), por lo que llama.cpp y Ollama no son viables con los artefactos publicados. El tag `safetensors` y `custom_code` apuntan a despliegue con la libreria `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (personajes conversacionales basados en emojis y comandos sobre un modelo multimodal). Como referencia estructural, el unico modelo relacionado es su base:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bready (`cortex-ai-acri/Bready`) | Derivado por prompt | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| NOVA-Spark-4-Omni (`cortex-ai-nova/NOVA-Spark-4-Omni`) | Modelo base | no disponible | no disponible | no disponible | Referenciado como base |

## Limitaciones y advertencias

- El comportamiento del modelo depende por completo del system prompt embebido en la `chat_template`. Cualquier cliente que no aplique dicha plantilla obtendra el comportamiento del modelo base, no el de Bready.
- Al no haber ajuste de pesos, el personaje es vulnerable a inyeccion de prompt y a desviaciones del rol.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. En la practica, esto bloquea cualquier despliegue en produccion hasta que el autor aclare los terminos.
- No se declaran idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el comportamiento en castellano ni en conversaciones largas.
- La model card esta redactada en ruso y contiene muy poca informacion tecnica; no hay datos de entrenamiento, arquitectura ni evaluacion.
- Existe una contradiccion entre los metadatos de Hugging Face (tag `gguf`) y la model card (que afirma que no hay GGUF). Conviene verificar el contenido real del repositorio antes de asumir formatos disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni comunidad.
- El pipeline `any-to-any` sugiere multimodalidad, pero no se documenta que modalidades funcionan ni con que calidad.
- No debe usarse para tareas informativas, de codigo o de analisis: el diseno del personaje restringe la salida a emojis y comandos.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-acri/Bready
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-4-Omni
- Referencia a tokenizer usada en el ejemplo de la model card: `cortex-ai-nova/Bready-6.3` (no se proporciona URL directa; se asume el espacio de nombres `cortex-ai-nova` en Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
