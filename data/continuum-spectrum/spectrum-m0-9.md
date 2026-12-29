# continuum-spectrum/spectrum-m0.9

## Resumen

Spectrum M0.9 es una version preliminar de un modelo de generacion de texto de 0,6 mil millones de parametros desarrollado por Continuum Technologies (perfil continuum-spectrum), derivado de Qwen3-0.6B-Base. Su proposito concreto es responder mensajes cortos de comprobacion de afirmaciones: corregir una declaracion falsa en lugar de asentir con ella. Para ello, el autor entreno un adaptador LoRA (16 capas, rango 8, 1000 pasos) sobre conversaciones breves, lo fusiono con los pesos base y exporto el resultado a ONNX cuantizado a 8 bits para ejecucion en navegador via Transformers.js con WebGPU.

El modelo se publica como artefacto listo para inferencia en cliente (tamano de repositorio 0,8 GB), con licencia Apache 2.0 y solo idioma ingles declarado. Es relevante como ejemplo de canal de distribucion alternativo al backend: un LLM pequeno comprimido a 8 bits y ejecutado integramente en el navegador del usuario mediante WebGPU. La model card lo etiqueta explicitamente como "early test version" y limita su alcance a preguntas factuales cortas, sin memoria conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (ONNX q8); el peso base Qwen3-0.6B-Base admite las cuantizaciones habituales de Qwen3, no detalladas aqui |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (formato externo de datos, `use_external_data_format: true`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer denso de 0,6 B de parametros del equipo Qwen, y le incorpora un adaptador LoRA entrenado durante 1000 pasos sobre 16 capas con rango 8. El corpus de entrenamiento son conversaciones cortas de ejemplo, mayoritariamente de comprobacion de afirmaciones, para inducir el comportamiento de corregir una declaracion incorrecta en lugar de aceptarla. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO. El adaptador se fusiono en los pesos base, se convirtio a ONNX y se comprimio a 8 bits.

Como innovacion practica destaca el flujo de compilacion orientado a cliente: exportacion ONNX con datos externos y cuantizacion de 8 bits para Transformers.js 4.4.0 en navegador con WebGPU. El autor advierte de un requisito tecnico de esa version: cada entrada `kv_cache_dim` debe fijarse al valor de `config.head_dim` antes de generar. El formato de prompt es texto plano (`User: <pregunta>` seguido de linea nueva y `Spectrum:`), sin plantilla de chat; la generacion recomendada es greedy (token mas probable), con un maximo de unas 40 tokens nuevos y parada en `<|endoftext|>`. La model card no menciona etiquetas think en este modelo.

## Capacidades

- Generacion de texto en ingles con respuestas breves de una sola intervencion.
- Comprobacion de afirmaciones: sirve para detectar y corregir una declaracion erronea en lugar de reafirmarla.
- Conversacion de un solo turno: el modelo no recuerda mensajes anteriores.
- Inferencia en navegador mediante Transformers.js con WebGPU y cuantizacion q8.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Multiidioma no disponible: solo ingles declarado.

## Casos de uso

- Comprobacion de datos en formularios web: el modelo podria validar afirmaciones breves introducidas por el usuario (por ejemplo, unidades, fechas o hechos basicos) y devolver una correccion sin salir del navegador, con privacidad total y sin coste de servidor.
- Asistente de estudio de tipo flashcard: pregunta y respuesta corta en una aplicacion educativa estatica donde el modelo verifica si la respuesta del estudiante es correcta y ofrece una correccion breve.
- Filtro de afirmaciones en contenido generado por usuarios: en un foro o chat, marcar mensajes con aserciones faciles de contrastar y corregirlas antes de publicar, con latencia de cliente.
- Demo de inferencia en navegador: demostracion tecnica de WebGPU + Transformers.js con ONNX q8 para evaluar el rendimiento de modelos pequenos en cliente sin infraestructura.
- Modulo de preguntas frecuentes con veracidad controlada: responder solicitudes de una frase en una web corporativa con un corpus de respuestas verificadas y el comportamiento de correccion aprendido.
- Evaluacion de pipeline LoRA + ONNX: uso como caso de referencia para probar flujos de adaptacion, fusion, exportacion a ONNX y cuantizacion a 8 bits en modelos Qwen3.

## Benchmarks y rendimiento

El autor publica un test propio de 45 preguntas mas 14 de retencion (no vistas en entrenamiento), corregido a mano:

| Version | 45 preguntas | 14 de retencion |
|---|---|---|
| Antes de la compresion | 39 | 12 |
| ONNX de 8 bits, ejecutado en el procesador | ~39 | 12 |

La model card aclara que las puntuaciones provienen de una compilacion en procesador con la misma compresion, no de los ficheros ejecutados en navegador. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 8 bits, los pesos ocupan del orden de 0,6-0,8 GB; a esto se suma la cache KV, no cuantificada en la informacion disponible.
- Ejecucion objetivo: navegadores compatibles con WebGPU mediante Transformers.js 4.4.0; no se listan GPU de servidor (A100, H100) ni tarjetas consumer concretas.
- Cabe en GPU consumer: por tamano, 0,8 GB de pesos comprimidos es compatible con GPU integradas y tarjetas de gama de entrada con soporte WebGPU; el autor no da cifras de rendimiento.
- Opciones de despliegue: Transformers.js en navegador (vector principal). Para ONNX en servidor se usaria ONNX Runtime; opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este artefacto.
- Latencia y throughput: no disponibles. La model card solo indica que se ejecutaron las pruebas en procesador con practicamente el mismo acierto que antes de comprimir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectrum M0.9 | 0,6 B | No disponible | 39/45 y 12/14 en test propio de comprobacion de afirmaciones | Apache 2.0 | Hugging Face (ONNX, transformers.js) y GitHub |
| Qwen3-0.6B-Base (modelo base) | 0,6 B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen3-0.6B-Base) |
| Otras alternativas de 0,6 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Version de prueba temprana ("early test version"): el autor la presenta como experimento, no como modelo de produccion.
- Puede asentir con afirmaciones falsas; la propia model card cita el caso de haber dicho que el Sol gira alrededor de la Tierra.
- Riesgo de alucinacion e invencion de hechos confirmado por el autor.
- Sin memoria conversacional: no recuerda mensajes anteriores, lo que impide dialogos de varios turnos.
- Entrenado solo con preguntas factuales cortas; las peticiones largas suelen fallar.
- Solo ingles; no se declara soporte multilingue.
- Los scores publicados provienen de una compilacion en procesador con la misma compresion, no de los ficheros de navegador.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion y el fichero LICENSE, incluida la del modelo base Qwen3-0.6B-Base.
- Requisito tecnico de integracion: fijar `kv_cache_dim` al valor de `config.head_dim` con Transformers.js 4.4.0, ademas de `dtype: "q8"`, `device: "webgpu"` y `use_external_data_format: true`.
- Formato de prompt en texto plano (`User:` / `Spectrum:`), no la plantilla de chat, con greedy decoding, maximo de unas 40 tokens y parada en `<|endoftext|>`.

## Enlaces

- Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m0.9
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- GitHub (descargas en zip): https://github.com/spectrum-continuum/models
