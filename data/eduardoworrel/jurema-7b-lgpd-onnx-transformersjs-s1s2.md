# eduardoworrel/Jurema-7B-LGPD-ONNX-transformersjs-S1S2

## Resumen

Jurema-7B-LGPD-ONNX-transformersjs-S1S2 es una distribucion cuantizada y empaquetada para el ecosistema Transformers.js del modelo base Jurema-br/Jurema-7B, un transformer de 7.000 millones de parametros construido sobre la arquitectura Qwen2. La publica el usuario eduardoworrel y anade una capa de clasificacion orientada a decisiones tipadas ("typed decisions") y a la evaluacion de privacidad conforme a la LGPD brasilena, articulada en torno a un esquema de doble sistema (system-1 / system-2) con una cabeza de decision dedicada.

El interes practico del artefacto esta en su formato: pesos ONNX en cuantizacion int4 pensados para ejecutarse en el navegador o en Node mediante Transformers.js, lo que permite desplegar un modelo conversacional de 7B con requisitos de memoria contenidos sin infraestructura de GPU dedicada. El repositorio ocupa 4,8 GB y esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La ficha se elabora a partir exclusivamente de la informacion publica del repositorio. No se dispone de model card detallada, datos de entrenamiento ni resultados de evaluacion, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2, con cabeza de decision adicional para el esquema dual system-1/system-2 |
| Parametros totales | 7.000 millones (heredados del modelo base Jurema-br/Jurema-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos ONNX); el repositorio no documenta otras variantes |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (optimizado para Transformers.js) |
| Tamano del repositorio | 4,8 GB |
| Pipeline | text-generation (con soporte declarado de text-classification) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 7.000 millones de parametros. Sobre esa base, esta distribucion incorpora un esquema de doble sistema: un modo "system-1" orientado a respuestas rapidas y reactivas, y un modo "system-2" orientado a razonamiento deliberado, junto con una cabeza de decision que produce salidas tipadas (typed decisions). El pipeline declara tanto text-generation como text-classification, lo que sugiere que la cabeza de decision se emplea para clasificar o enrutar la respuesta. No se dispone de detalle tecnico sobre como se entrena esa cabeza ni sobre si el modelo base fue ajustado para ello.

No hay informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion. El autor referencia el identificador arXiv:2611.15302, pero no se ha podido verificar su contenido a partir de la informacion disponible. La cuantizacion a int4 y la exportacion a ONNX constituyen el trabajo de ingenieria principal de este repositorio.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Clasificacion de texto y produccion de decisiones tipadas mediante la cabeza de decision.
- Esquema de doble sistema: modo rapido (system-1) y modo deliberativo (system-2).
- Evaluacion de privacidad y cumplimiento orientada a la LGPD brasilena, segun los tags del repositorio.
- Ejecucion en navegador y en Node via Transformers.js sobre pesos ONNX int4.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Clasificacion de solicitudes con fines de privacidad: la cabeza de decision y el tag LGPD permiten usar el modelo para etiquetar textos o flujos de datos segun categorias de cumplimiento, aprovechando la salida tipada en lugar de texto libre.
- Asistente conversacional en el navegador: al estar empaquetado en ONNX int4 para Transformers.js, puede integrarse en una aplicacion web que ejecute inferencia local sin enviar datos a un servidor, lo que encaja con escenarios sensibles a la privacidad.
- Enrutamiento rapido frente a razonamiento profundo: el esquema system-1/system-2 permite decidir por consulta si se responde de forma inmediata o se activa un modo deliberativo, util en sistemas de atencion con presupuesto de latencia variable.
- Prototipado de clasificadores en portuguess: para equipos que trabajan en pt, el modelo ofrece una base de 7B ya adaptada al idioma para tareas de clasificacion y generacion sin necesidad de GPU en el cliente.
- Filtrado y moderacion de contenido en aplicaciones Node: la variante Transformers.js permite incorporar el modelo en un backend JavaScript para preclasificar textos antes de procesos mas costosos.
- Demostraciones y evaluacion offline: el formato ONNX y el tamano contenido del repositorio facilitan desplegar demos reproducibles en entornos sin infraestructura de servidores GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con pesos int4 y 7B de parametros, el peso del modelo ronda los 4-5 GB, por lo que la inferencia requiere del orden de 5-8 GB de memoria sumando overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar ejecucion en GPU consumer con 8 GB o mas, aunque no esta confirmado.
- Cabe en GPU consumer: probablemente en tarjetas de 8 GB o superiores con la cuantizacion int4, sin dato oficial.
- Opciones de despliegue: Transformers.js (navegador y Node) es el destino declarado; ONNX Runtime como runtime subyacente. vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jurema-7B-LGPD-ONNX-transformersjs-S1S2 | 7B | no disponible | ONNX int4 | CC-BY-4.0 | Esquema dual system-1/system-2, orientado a LGPD, ejecutable en navegador |
| Jurema-br/Jurema-7B (base) | 7B | no disponible | safetensors | no disponible | Modelo original sin la capa de decision ni la cuantizacion ONNX |
| Qwen2-7B | 7B | 32.768 tokens (referencia de la familia Qwen2) | safetensors, GGUF | Apache-2.0 (referencia de la familia Qwen2) | Arquitectura de origen; sin adaptacion al portugues ni capa LGPD |

Los datos de la familia Qwen2 se incluyen como referencia arquitectonica; no se ha verificado que el modelo base herede exactamente esa configuracion de contexto ni esa licencia.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face; no es descargable de forma anonima.
- Documentacion escasa: no hay model card con detalles de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Idiomas limitados a portugues e ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo generativo de 7B sin datos de evaluacion publicados.
- La cuantizacion int4 puede degradar la calidad respecto al modelo base en tareas de razonamiento o clasificacion fina.
- La referencia arXiv:2611.15302 no se ha podido verificar; conviene contrastarla antes de citarla.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero debe revisarse la licencia del modelo base Jurema-br/Jurema-7B, que no se detalla en la informacion disponible.
- El tag LGPD no implica certificacion legal; el uso para cumplimiento normativo requiere validacion por parte de un responsable juridico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eduardoworrel/Jurema-7B-LGPD-ONNX-transformersjs-S1S2
- Modelo base: https://huggingface.co/Jurema-br/Jurema-7B
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2611.15302 (no verificada)
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai
