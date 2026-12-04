# MuXodious/Inkling-2-Mini-ARA-heresy-LoRA

## Resumen

Inkling-2-Mini-ARA-heresy-LoRA es un adaptador LoRA publicado por el usuario MuXodious sobre el modelo multimodal thinkingmachines/Inkling-2-Mini. Se trata de un fine-tuning de tipo "abliterated" o "decensored", es decir, un ajuste orientado a eliminar los mecanismos de rechazo y las capas de alineacion de seguridad del modelo base, comercializado bajo la etiqueta "heretic" y "heresy". El resultado es un modelo conversacional image-text-to-text que acepta entradas de imagen y texto y genera respuestas sin los filtros habituales del modelo original.

El repositorio contiene unicamente los pesos del adaptador (537.292.800 parametros segun safetensors, 4,3 GB en total), no un modelo completo desde cero, por lo que su uso requiere cargar primero el modelo base thinkingmachines/Inkling-2-Mini y aplicar despues el LoRA. El modelo base pertenece a la familia Inkling de Thinking Machines, con arquitectura MoE segun los tags del repositorio, y el adaptador hereda esa arquitectura y su ventana de contexto, aunque los detalles concretos del base no se especifican en la informacion disponible.

La relevancia de esta ficha es doble: por un lado documenta un caso tipico de fine-tuning no oficial sobre un modelo multimodal reciente; por otro, advierte de que el acceso esta restringido (gated) y de que el objetivo declarado del adaptador es sortear la alineacion de seguridad, lo que tiene implicaciones legales y eticas importantes para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun tags del repo); adaptador LoRA sobre transformer multimodal del base |
| Parametros totales | 537.292.800 (pesos del adaptador segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base thinkingmachines/Inkling-2-Mini) |
| Tipos de cuantizacion | safetensors (adaptador) y GGUF (según tags) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tipo de ajuste | LoRA "abliterated" / decensored ("heretic") |
| Modalidad | image-text-to-text (vision + lenguaje) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Descargas / likes | 6 / 0 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del adaptador mas alla de los tags, que indican que el modelo base es un MoE multimodal (image-text-to-text). El adaptador es un LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas del modelo base, con 537 millones de parametros entrenables segun el recuento de safetensors. Al ser un adaptador, la arquitectura efectiva en inferencia es la del base thinkingmachines/Inkling-2-Mini, con la salvedad de que las capas modificadas por el LoRA alteran el comportamiento de generacion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si hubo etapas de RLHF o DPO. La unica indicacion cualitativa es la etiqueta "abliterated"/"decensored"/"heretic", que en la practica de la comunidad se refiere a tecnicas de direccion de activaciones (activation steering) o fine-tuning dirigido a suprimir la direccion de rechazo en el espacio latente, reduciendo la probabilidad de respuestas de negativa. No hay publicada ninguna memoria tecnica, config de entrenamiento ni script de reproduccion en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y conversacion sobre imagenes.
- Razonamiento y respuesta abierta sin los filtros de rechazo del base, segun el objetivo declarado del adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados en el repo.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador sirve como caso de estudio para medir como cambia la tasa de rechazo y la calidad de respuesta al aplicar un LoRA abliterated sobre un base multimodal, comparando respuestas con y sin adaptador.
- Analisis de robustez de filtros: evaluar hasta que punto un fine-tuning de bajo rango es capaz de desactivar las capas de seguridad del base, util para disenar contramedidas en despliegues propios.
- Prototipado de asistentes visuales sin restricciones editoriales: en entornos controlados de investigacion, generar descripciones de imagenes y dialogos sobre contenido que el base rechazaria por politiqueas de contenido.
- Evaluacion comparativa de adaptadores LoRA: usar el repo como ejemplo de empaquetado de adaptadores multimodales en safetensors y GGUF para pipelines de transformers.
- Docencia sobre fine-tuning: ilustrar el flujo de cargar un base gated, aplicar un adaptador y cuantizar a GGUF, con las advertencias eticas correspondientes.
- Auditoria de modelos de terceros: inspeccionar que modificaciones introduce un adaptador no oficial antes de permitir su uso en una organizacion, dado que el acceso es gated y el autor es un tercero no verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo; el adaptador solo ocupa unos 4,3 GB en disco, pero requiere cargar el base completo en memoria.
- GPU recomendadas: no disponible; depende del base thinkingmachines/Inkling-2-Mini, cuyos requisitos no se detallan en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo multimodal MoE, es probable que requiera cuantizacion agresiva para caber en GPUs de 24 GB o menos, pero no hay datos verificables.
- Opciones de despliegue: transformers (libreria declarada), con soporte de GGUF segun tags, lo que abre la puerta a llama.cpp u Ollama para la variante cuantizada; vLLM y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Inkling-2-Mini-ARA-heresy-LoRA | 537 M (adaptador) | no disponible | image-text-to-text | Apache 2.0 | gated |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | image-text-to-text | no disponible | no disponible |
| Alternativas abliterated de la comunidad | variable | variable | texto o multimodal | variable | publico o gated |

No se dispone de datos de rendimiento ni de modelos comparables verificables en la informacion proporcionada; la comparativa con alternativas concretas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- El adaptador esta disenado explicitamente para eliminar los mecanismos de rechazo del modelo base; esto puede producir respuestas a contenidos daninos, ilegales o inseguros sin las salvaguardas originales.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, agravado por la supresion de la direccion de rechazo, que en el base actua en parte como mecanismo de prudencia.
- Sesgos conocidos: no documentados en el repo; al no haber memoria tecnica ni evaluacion, no es posible caracterizar los sesgos introducidos por el fine-tuning.
- Idiomas soportados no especificados; el comportamiento multilingue es incierto y puede degradarse respecto al base.
- Licencia Apache 2.0 declarada, pero el acceso es gated y el uso comercial puede entrar en conflicto con las condiciones del modelo base y con la legislacion aplicable sobre contenido generado sin filtros.
- El autor es un usuario individual sin verificacion; no hay garantias de integridad de los pesos ni de que el adaptador no incluya modificaciones maliciosas.
- El numero de descargas (6) y likes (0) indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- No apto para produccion en aplicaciones orientadas al usuario final sin una capa adicional de moderacion y sin una evaluacion de riesgos previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
