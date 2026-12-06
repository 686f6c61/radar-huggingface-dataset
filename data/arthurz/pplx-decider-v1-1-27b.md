# ArthurZ/pplx-decider-v1.1-27b

## Resumen

pplx-decider-v1.1-27b es un modelo de decisión ("decision model") desarrollado originalmente por Perplexity AI y redistribuido en formato compatible con Transformers por el usuario ArthurZ. No es un modelo generativo al uso: su función es responder preguntas estructuradas sobre un estado (por ejemplo, un mensaje de cliente) devolviendo probabilidades para cada opción. El repositorio de ArthurZ contiene únicamente la "cabeza de lectura" (readout) de 255 vías, el tokenizador y el prompt, mientras que el backbone Qwen3.5 se carga desde el repositorio original de Perplexity.

El modelo se enmarca en la categoría de "system one": una arquitectura orientada a decisiones rápidas y deterministas, no a la generación libre de texto. Soporta tres tipos de pregunta: `noul` (sí/no con probabilidad), `choice` (elección entre criterios) y `score` (nivel esperado en una escala ordinal). Está pensado para integrarse en pipelines de clasificación zero-shot y sistemas de agentes que necesitan evaluar estados de forma estructurada.

La relevancia actual radica en su enfoque: en lugar de pedir a un LLM que "razone" una respuesta en texto libre, el modelo produce directamente distribuciones de probabilidad sobre opciones predefinidas, lo que facilita la integración en sistemas de decisión automatizados con salidas parseables y verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5 con atención bidireccional completa; cabeza de decisión JEV de 255 vías |
| Parametros totales | 1.305.855 (según safetensors del repositorio; el backbone se carga aparte desde el repo original) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3.5, cargado desde el repositorio original de Perplexity, con una cabeza de lectura JEV (decision head) de 255 vías que mapea el estado interno del backbone a distribuciones de probabilidad sobre códigos de respuesta. Según la model card, el backbone utiliza atención bidireccional completa, tal como fue entrenado, lo que lo diferencia de los transformers decoder-only convencionales y lo hace adecuado para tareas de clasificación y decisión en lugar de generación autoregresiva.

El repositorio redistribuido por ArthurZ contiene solo el readout, el tokenizador y el prompt; los pesos del backbone no están incluidos. La conversión se realizó con el script `convert_decider_to_hf.py` del repositorio de Transformers, y los prompts son idénticos token a token a los del código original (`decision_test.json`), con la salvedad de que los tokens de control escritos en una petición se escapan en lugar de interpretarse como tales. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación zero-shot mediante preguntas estructuradas sobre un estado dado.
- Preguntas de tipo `noul`: devuelve la probabilidad de que la respuesta sea verdadera (sí/no).
- Preguntas de tipo `choice`: devuelve la opción elegida junto con las probabilidades de cada criterio.
- Preguntas de tipo `score`: devuelve un nivel esperado en una escala ordinal definida por el usuario.
- Procesamiento de imágenes como "assets": un placeholder en el estado se sustituye por la imagen correspondiente (PIL, ruta, URL o base64).
- Reutilización de preguntas: un estado nuevo puede evaluarse con las preguntas de la última petición o con las definidas al crear el pipeline.
- Integración con el pipeline `decision` de Transformers.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está orientado a decisiones puntuales.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación de intención en atención al cliente: dado un mensaje de un cliente, el modelo responde preguntas como "¿pide un reembolso?" (`noul`) o "¿cuál es el tono?" (`choice`), lo que permite enrutar tickets automáticamente sin generar texto libre.
- Detección de spam: con una pregunta `noul` predefinida ("¿es spam?"), el modelo evalúa mensajes entrantes y devuelve una probabilidad, útil para filtros previos a la moderación humana.
- Priorización de urgencia: con una pregunta `score` sobre una escala ordinal ("puede esperar", "esta semana", "hoy", "ahora"), el modelo asigna un nivel esperado que puede ordenar una cola de incidencias.
- Verificación de daños en productos: usando assets de imagen, el modelo responde si el producto de una foto está dañado, lo que sirve en flujos de devoluciones o seguros.
- Moderación de contenido estructurada: definiendo preguntas `choice` sobre categorías de contenido, el modelo produce probabilidades por categoría que alimentan un sistema de decisión con umbrales configurables.
- Enrutamiento en pipelines de agentes: el modelo actúa como "system one" que decide rápidamente qué rama de un agente debe activarse, antes de invocar un LLM generativo más costoso.
- Extracción de señales en formularios o encuestas: preguntas `noul` y `score` sobre respuestas abiertas permiten convertir texto libre en variables estructuradas para análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio redistribuido contiene solo 1.305.855 parámetros (readout), pero el backbone Qwen3.5 se carga desde el repositorio original y su tamaño determina el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone cargado.
- Opciones de despliegue: pipeline `decision` de Transformers; compatible con endpoints según los tags del repositorio. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (decision models con cabeza de lectura estructurada).

## Limitaciones y advertencias

- El repositorio redistribuido no incluye los pesos del backbone; es necesario cargarlos desde `perplexity-ai/pplx-decider-v1.1-27b`, lo que introduce una dependencia externa.
- El número de parámetros reportado (1.305.855) corresponde solo al readout, no al modelo completo; no debe interpretarse como el tamaño total del sistema.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno.
- Los prompts son idénticos a los del código original, pero los tokens de control escritos en una petición se escapan; esto puede alterar el comportamiento respecto al modelo original en casos límite.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del backbone original cargado desde el repositorio de Perplexity.
- El número de descargas (89) y likes (0) es muy bajo, lo que sugiere escasa validación por parte de la comunidad.
- No se documentan limitaciones de contexto ni de idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArthurZ/pplx-decider-v1.1-27b
- Modelo base original: https://huggingface.co/perplexity-ai/pplx-decider-v1.1-27b
- Script de conversión: https://github.com/huggingface/transformers/blob/main/src/transformers/models/jev/convert_decider_to_hf.py
