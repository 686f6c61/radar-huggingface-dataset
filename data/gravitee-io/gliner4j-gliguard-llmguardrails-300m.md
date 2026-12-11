# gravitee-io/gliner4j-gliguard-LLMGuardrails-300M

## Resumen

GLiNER4j ONNX — GLiGuard LLM Guardrails (300M) es una exportacion a formato ONNX del modelo fastino/gliguard-LLMGuardrails-300M, publicada por gravitee-io dentro del proyecto GLiNER4j. Su proposito es permitir la inferencia en Java mediante ONNX Runtime de un modelo de clasificacion de texto orientado a guardrails de seguridad para LLM: deteccion de contenido inseguro, inyeccion de prompts, jailbreak y moderacion de respuestas. No es un modelo generativo, sino un clasificador de tokens y etiquetas que se activa en tiempo de inferencia con un esquema de etiquetas definido por el usuario.

El modelo subyacente es un encoder transformer de aproximadamente 300 millones de parametros con una cabeza de clasificacion y una cabeza NER basada en representaciones de span (SpanMarkerV0). La innovacion clave es que el esquema de etiquetas se suministra en cada llamada, de modo que un unico modelo cubre multiples tareas de moderacion sin recargar pesos. Esto lo hace especialmente adecuado para pipelines de seguridad en produccion donde se necesita baja latencia y flexibilidad de politicas.

La relevancia actual radica en que la mayoria de soluciones de guardrails dependen de APIs propietarias o de modelos generativos lentos. Esta exportacion ONNX ofrece tres variantes de precision (FP32, FP16 e INT8) con tamanos desde 208 MB hasta 830 MB, lo que permite desplegar moderacion en CPU con un footprint reducido y sin dependencia de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza de clasificacion MLP y cabeza NER con representacion de span (SpanMarkerV0) |
| Parametros totales | ~300M (modelo base fastino/gliguard-LLMGuardrails-300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, INT8 dynamic quantization (QUInt8, per-channel) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); tokenizer en JSON (HuggingFace) |

Configuracion adicional del modelo: hidden size 768, max span width 8, max count 20, token pooling "first".

## Arquitectura y entrenamiento

El modelo es un encoder transformer de ~300M parametros exportado a ONNX con dos grafos fusionados y autocontenidos: `ner_full.onnx` (encoder + representacion de span + cabeza de scoring con conteo) y `classifier_full.onnx` (encoder + cabeza MLP de clasificacion). Los grafos se fusionan en tiempo de exportacion a partir del encoder y las cabezas de tarea; los modulos intermedios no se publican. La exportacion usa opset 17 de ONNX y esta optimizada para ONNX Runtime en Java a traves de la libreria GLiNER4j.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base (fastino/gliguard-LLMGuardrails-300M) es un modelo de GLiNER2 orientado a guardrails, y la model card del upstream documenta 6 tareas de moderacion, pero los detalles de entrenamiento no estan incluidos en la informacion disponible. La innovacion tecnica destacable es el diseno schema-driven: las etiquetas y sus descripciones se pasan en tiempo de inferencia, permitiendo sobrescrituras por llamada sin recargar el modelo.

## Capacidades

- Clasificacion de texto multietiqueta con puntuaciones de confianza para guardrails de LLM.
- Deteccion de seguridad de prompts (prompt safety): clasifica si un prompt es benigno o peligroso.
- Deteccion de inyeccion de prompts (prompt injection): identifica intentos de anular o manipular instrucciones del sistema.
- Deteccion de jailbreak: reconoce intentos de eludir los guardrails de seguridad del modelo, con 12 estrategias de ataque documentadas en el modelo upstream.
- Moderacion de respuestas (response moderation): clasifica la salida del LLM en busca de contenido inseguro.
- Categorizacion de toxicidad: 15 categorias de dano documentadas en el modelo upstream, tanto para prompts como para respuestas.
- Deteccion de rechazo de respuesta (response refusal).
- NER (named-entity-recognition) mediante el grafo `ner_full.onnx`, con soporte de etiquetas definidas en tiempo de inferencia.
- Soporte de descripciones de etiquetas para mejorar la precision y de sobrescrituras por llamada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Moderacion de entrada en produccion: antes de enviar un prompt a un LLM, el clasificador evalua el texto contra etiquetas como "safe", "unsafe" o "prompt_injection". Al ejecutarse en ONNX Runtime sobre CPU con la variante INT8 (208 MB), se puede integrar como middleware de baja latencia en cada peticion.
- Deteccion de jailbreak en tiempo real: con 12 estrategias de ataque cubiertas por el modelo upstream, se puede desplegar como filtro previo en asistentes conversacionales para bloquear intentos de eludir guardrails antes de que lleguen al modelo generativo.
- Moderacion de salida de LLM: el grafo de clasificacion evalua la respuesta generada contra las 15 categorias de toxicidad, permitiendo bloquear o reescribir respuestas daninas antes de mostrarlas al usuario final.
- Filtrado de contenido en plataformas UGC: el modelo puede clasificar comentarios, mensajes o publicaciones contra un esquema de etiquetas personalizado (toxicidad, acoso, spam) sin necesidad de reentrenar, gracias al diseno schema-driven.
- Guardrails en pipelines Java empresariales: al ser una exportacion ONNX compatible con ONNX Runtime y la libreria GLiNER4j, se integra directamente en aplicaciones Java existentes (Spring, microservicios) sin depender de Python ni de APIs externas.
- Extraccion de entidades para anonimizacion: el grafo NER permite detectar entidades nombradas (nombres, organizaciones, ubicaciones) en texto antes de enviarlo a un LLM, facilitando la redaccion de datos personales en pipelines de privacidad.
- Evaluacion de politicas de contenido personalizadas: equipos de confianza y seguridad pueden definir sus propias etiquetas y descripciones en cada llamada para adaptar el clasificador a politicas internas cambiantes sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: FP32 ~830 MB, FP16 ~416 MB, INT8 ~208 MB (solo pesos; el consumo real depende del runtime y del batch).
- GPU recomendadas: no se especifican en la informacion disponible; al ser un modelo de ~300M en ONNX, puede ejecutarse en GPUs consumer como RTX 3060, RTX 4090 o superiores, aunque el objetivo principal es CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de memoria libre (FP32) o menos de 1 GB (INT8).
- Opciones de despliegue: ONNX Runtime (principal, via GLiNER4j en Java); la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La variante INT8 se describe como la mas rapida en CPU y la de menor footprint.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de guardrails o clasificadores de seguridad, por lo que no es posible establecer una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Es un modelo de clasificacion, no generativo: no produce texto ni razonamiento, solo etiquetas y puntuaciones de confianza.
- Riesgo de falsos positivos y falsos negativos en moderacion: como todo clasificador de seguridad, puede bloquear contenido benigno o dejar pasar contenido danino; se recomienda calibrar umbrales con datos propios.
- La longitud de contexto no esta documentada en la informacion disponible; textos muy largos pueden truncarse o degradar la precision.
- El esquema de etiquetas debe definirse cuidadosamente: etiquetas ambiguas o descripciones pobres reducen la precision.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- Al ser una exportacion ONNX del modelo upstream, cualquier limitacion del modelo base (sesgos, alucinaciones en la clasificacion) se hereda; no se han documentado sesgos especificos en la informacion disponible.
- El repositorio ocupa 7.0 GB porque incluye todas las variantes; para produccion conviene descargar solo la variante necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravitee-io/gliner4j-gliguard-LLMGuardrails-300M
- Modelo base upstream: https://huggingface.co/fastino/gliguard-LLMGuardrails-300M
- Proyecto GLiNER4j: https://github.com/gravitee-io/GLiNER4j
- ONNX Runtime: https://onnxruntime.ai/
