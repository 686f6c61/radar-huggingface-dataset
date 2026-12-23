# MercanAI/mercan-9b

## Resumen

Mercan-9B es un modelo de generacion de texto de 9.197 millones de parametros desarrollado por MercanAI como ajuste fino (finetune) del modelo base ornith-ai/Ornith-1.5-9B. Esta orientado a tareas conversacionales, razonamiento, agentes y tool calling, con soporte para turco (tr) e ingles (en). Se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

El modelo emplea la arquitectura qwen3_5_text, una variante de transformer propia de la familia Qwen 3.5, e incorpora etiquetas think para modos de razonamiento explicito. Su relevancia radica en ser una opcion abierta y ligera (9B) con capacidades de agente y llamada a herramientas, accesible para despliegues en hardware de gama media, aunque con acceso restringido (gated) en Hugging Face.

El repositorio ocupa 18.4 GB y fue publicado en diciembre de 2026. Dado su caracter reciente y el bajo numero de descargas (4) y likes (2), se trata de un modelo con poca validacion comunitaria hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer) |
| Parametros totales | 9.197.093.888 (~9.2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5_text, un transformer denso de aproximadamente 9.2B de parametros. Es un ajuste fino del modelo ornith-ai/Ornith-1.5-9B, por lo que hereda su estructura y parte de su entrenamiento. Los tags indican capacidades de razonamiento (reasoning), conversacion y tool calling, ademas de un modo de pensamiento mediante etiquetas think.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Toda esta informacion figura como no disponible en la model card publica.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento explicito mediante etiquetas think (modo de pensamiento).
- Soporte de tool calling / function calling, segun los tags del repositorio.
- Capacidades orientadas a agentes y razonamiento multi-paso.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco e ingles, adecuado para mercados turcos que requieran soporte bilingue con un modelo de 9B desplegable en infraestructura propia.
- Agentes con llamada a herramientas: gracias al soporte de tool calling, puede integrarse en flujos donde el modelo decida invocar APIs externas (consultas a bases de datos, busquedas, calculos) dentro de un pipeline de agentes.
- Asistentes de razonamiento paso a paso: el modo de pensamiento con etiquetas think permite usarlo en tareas que requieren descomposicion explicita de problemas antes de dar una respuesta final.
- Generacion de codigo asistida en entornos bilingues: aunque no se detallan benchmarks de codigo, el soporte de tool calling y razonamiento lo hace utilizable en asistentes de programacion que consulten documentacion o ejecuten funciones.
- Procesamiento de lenguaje natural en turco: para tareas de resumen, clasificacion o generacion en turco donde se prefiera un modelo abierto con licencia Apache 2.0 frente a APIs propietarias.
- Prototipado de agentes en investigacion: su tamano de 9B permite experimentar con arquitecturas de agentes y razonamiento en GPUs de gama media sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18-19 GB solo para pesos, mas overhead de contexto (no disponible el contexto exacto).
- En cuantizacion de 8 bits: ~9-10 GB; en 4 bits: ~5-6 GB (estimaciones derivadas del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, o GPUs consumer de gama alta como RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mercan-9B | ~9.2B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Ornith-1.5-9B (base) | ~9B | no disponible | no disponible | no disponible |
| Qwen 3.5 (familia base) | variable | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Poca validacion comunitaria: solo 4 descargas y 2 likes en el momento de la consulta, lo que implica ausencia de evaluacion independiente.
- Idiomas limitados a turco e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documentan benchmarks, contexto maximo ni datos de entrenamiento, lo que dificulta evaluar su calidad en produccion.
- Riesgo de alucinacion no cuantificado; al ser un finetune sin evaluacion publica, se recomienda validacion propia antes de uso critico.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No se confirma soporte multimodal ni de audio.

## Enlaces

- Hugging Face: https://huggingface.co/MercanAI/mercan-9b
- Modelo base: ornith-ai/Ornith-1.5-9B (referenciado en los metadatos; sin URL directa en la informacion disponible)
