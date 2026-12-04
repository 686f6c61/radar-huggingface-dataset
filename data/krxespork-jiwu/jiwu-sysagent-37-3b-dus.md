# KRxEspork-JiWu/JiWu-SysAgent-37.3b-DUS

## Resumen

JiWu-SysAgent-37.3b-DUS es un modelo de lenguaje de 37.300 millones de parametros publicado por el usuario KRxEspork-JiWu en Hugging Face. Se trata de un ajuste fino (finetune) del modelo JiWu-SysAgent-18.5b-DUS, del mismo autor, y esta etiquetado para la libreria transformers con soporte de endpoints compatibles. La nomenclatura y las etiquetas sugieren un enfoque en chino tradicional y contexto de Taiwan, con un perfil orientado a tareas de agente de sistemas.

El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El repositorio no incluye pipeline declarado ni model card publica con detalles de arquitectura, datos de entrenamiento o evaluacion, por lo que gran parte de las especificaciones tecnicas no estan disponibles.

Por su tamano (37.3B) y su naturaleza de finetune sobre una variante de 18.5B, el modelo se situa en la categoria de modelos medianos-grandes aptos para despliegue en GPU profesionales. Su relevancia practica queda limitada por la ausencia de documentacion y de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta transformers; presumiblemente transformer denso) |
| Parametros totales | 37.3B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino; etiquetas mencionan Traditional-Chinese y Taiwan) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria transformers; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. La etiqueta de libreria es `transformers`, lo que apunta a una implementacion estandar compatible con el ecosistema Hugging Face, pero no se confirma si se trata de un transformer denso, un modelo con atencion linear o una variante hibrida. Tampoco se detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el tipo de tokenizador.

Respecto al entrenamiento, el modelo se declara como finetune de JiWu-SysAgent-18.5b-DUS (`base_model:finetune`). No se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Las etiquetas indican un enfasis en chino tradicional y Taiwan, lo que sugiere un corpus de ajuste orientado a ese registro linguistico, pero no hay datos verificables.

## Capacidades

- Generacion de texto en chino (con enfasis declarado en chino tradicional y variante de Taiwan).
- Perfil orientado a tareas de agente de sistemas (SysAgent), segun la nomenclatura del modelo.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingues: limitadas a `zh` segun las etiquetas.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistencia tecnica en chino tradicional: el modelo puede emplearse para responder consultas de soporte en registro de Taiwan, aprovechando su ajuste linguistico declarado, aunque sin datos de contexto maximo verificables.
- Automatizacion de tareas de sistema (SysAgent): por su nombre, encaja en flujos de agente que interpretan instrucciones y ejecutan acciones sobre entornos, aunque la ausencia de documentacion sobre tool calling obliga a validacion previa.
- Generacion de documentacion tecnica en chino: util para redactar manuales o notas internas en chino tradicional dentro de equipos con ese idioma de trabajo.
- Prototipado de chatbots internos: su tamano permite desplegarlo en una GPU profesional para pruebas de concepto conversacionales en chino.
- Traduccion y adaptacion de contenido del chino tradicional a otros idiomas: como paso intermedio en pipelines de localizacion, sujeto a evaluacion de calidad.
- Investigacion sobre finetunes de modelos medianos: sirve como caso de estudio de ajuste sobre una base de 18.5B y de practicas de publicacion (gated, sin model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 75 GB para 37.3B parametros; en cuantizacion 8-bit, en torno a 40 GB; en 4-bit, alrededor de 20-22 GB (estimaciones teoricas, no verificadas para este modelo).
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o L40S para 8-bit; RTX 4090 (24 GB) solo viable en cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion 4-bit, siempre que existan pesos GGUF o AWQ (no confirmados).
- Opciones de despliegue: transformers (confirmado por etiqueta); vLLM, TGI, llama.cpp u Ollama no estan confirmados por falta de formatos publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados que permitan una comparacion rigurosa con alternativas de tamano o tarea similar.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre arquitectura, datos de entrenamiento ni evaluacion, lo que dificulta su uso en produccion.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue.
- Idiomas limitados: solo se declara `zh`; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no puede acotarse el riesgo de generacion de contenido incorrecto.
- Sesgos: no documentados; un corpus centrado en Taiwan puede introducir sesgos regionales.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de documentacion sobre procedencia de datos impide verificar el cumplimiento de derechos de terceros.
- Contexto maximo desconocido: no es posible planificar conversaciones largas o tareas con documentos extensos sin datos verificables.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-37.3b-DUS
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-18.5b-DUS
