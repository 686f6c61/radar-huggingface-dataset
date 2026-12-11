# nassimjp/Aion-1.0-Nazo-2.3B

## Resumen

Aion-1.0-Nazo-2.3B es un ajuste fino (fine-tuning) del modelo microsoft/Aion-1.0-Instruct-2.3B, desarrollado por el usuario nassimjp. Se trata de un modelo de generacion de texto de 2.288 millones de parametros orientado a conversacion y razonamiento, entrenado con la libreria Unsloth sobre un subconjunto de 5.000 ejemplos del dataset nassimjp/nazo-istadlal-beta. Su proposito principal es habilitar trazas de razonamiento (etiquetas think) sobre el modelo base, manteniendo el soporte para pashto (ps) e ingles (en).

El modelo hereda la arquitectura y el codigo de modelado personalizado de la familia Aion Instruct de Microsoft, lo que obliga a cargarlo con trust_remote_code=True. Con 2.3B de parametros y pesos en bfloat16/float16 fusionados, esta pensado para experimentacion ligera y despliegue en hardware modesto, no para cargas de produccion de alta exigencia.

Es relevante ahora porque ejemplifica el flujo tipico de la comunidad: un fine-tuning rapido con Unsloth sobre un modelo instruct pequeno para anadir comportamiento de razonamiento, con licencia Apache 2.0 y publicacion abierta en Hugging Face. No obstante, el modelo es muy reciente (diciembre de 2026) y apenas tiene traccion (88 descargas, 0 likes), por lo que su validacion practica es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (AionInstructForCausalLM, codigo de modelado personalizado) |
| Parametros totales | 2.288.831.488 (2.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/float16 fusionados; admite cuantizacion via herramientas externas como llama.cpp o bitsandbytes, no documentada por el autor) |
| Idiomas soportados | ingles (en), pashto (ps) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16/float16, merged) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 2.3B de parametros construido sobre el codigo de modelado personalizado de Microsoft Aion Instruct (modeling_aion_instruct.py), por lo que requiere trust_remote_code=True al cargarlo con transformers. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni ventana de contexto en la informacion proporcionada.

El entrenamiento consistio en un fine-tuning supervisado realizado con Unsloth y la libreria trl de Hugging Face sobre un subconjunto de prueba de 5.000 ejemplos del dataset nassimjp/nazo-istadlal-beta, disenado para habilitar trazas de razonamiento (etiquetas think). El autor indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. Los pesos se publican fusionados en 16 bits (bfloat16/float16).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y pashto.
- Razonamiento con trazas de pensamiento (etiquetas think) habilitado mediante el dataset de ajuste.
- Respuesta a instrucciones en formato chat (aion_instruct), con plantilla de chat propia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el ajuste busca fomentar cadenas de razonamiento, pero no hay garantias publicadas.
- Capacidades multilingues limitadas a los idiomas declarados (en, ps).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion con razonamiento en pashto: el modelo permite probar generacion de cadenas de pensamiento en un idioma con poca cobertura en modelos abiertos, usando la plantilla de chat y activando las etiquetas think.
- Prototipado de asistentes conversacionales ligeros: su tamano de 2.3B permite desplegarlo en una unica GPU consumer para validar flujos de dialogo antes de escalar a modelos mayores.
- Investigacion sobre fine-tuning eficiente: sirve como caso de estudio reproducible de ajuste con Unsloth sobre un modelo instruct pequeno, comparando el comportamiento base frente al ajustado.
- Generacion de texto en ingles para tareas de resumen o redaccion asistida en entornos de bajo presupuesto de computo.
- Evaluacion de calidad de trazas de razonamiento: util para analizar como un modelo pequeno estructura sus pasos intermedios antes de la respuesta final.
- Docencia y demos: al caber en hardware modesto y tener licencia Apache 2.0, es adecuado para talleres y demostraciones de tecnicas de razonamiento en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 4,6 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 6-8 GB en funcion de la longitud de contexto).
- En cuantizacion de 8 bits: alrededor de 2,5-3 GB de VRAM; en 4 bits: alrededor de 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para 16 bits; A100/H100 no necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en 16 bits, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (obligatorio trust_remote_code=True), text-generation-inference (tag declarado), y potencialmente llama.cpp/Ollama si se generan pesos GGUF, aunque el codigo de modelado personalizado puede complicar la conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Nazo-2.3B | 2.3B | no disponible | Apache 2.0 | Hugging Face (88 descargas) | Fine-tuning comunitario con razonamiento |
| microsoft/Aion-1.0-Instruct-2.3B | 2.3B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base oficial de Microsoft |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Alternativa pequena multilingue ampliamente adoptada |
| Llama-3.2-3B-Instruct | 3.2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con ecosistema maduro |

Las cifras de contexto de los modelos comparados provienen de su documentacion publica; para Aion-1.0-Nazo-2.3B no se dispone de ese dato.

## Limitaciones y advertencias

- Entrenado sobre un subconjunto de solo 5.000 ejemplos, lo que limita la robustez y generalizacion del comportamiento de razonamiento; el autor recomienda verificar las salidas en tareas downstream antes de usarlo en produccion.
- Riesgo elevado de alucinacion por el tamano reducido del modelo y el ajuste limitado.
- Cobertura idiomatica restringida a ingles y pashto; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto no documentada; puede provocar fallos o degradacion en conversaciones largas.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo de modelado personalizado del autor; conviene auditar dicho codigo antes de desplegarlo.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base de Microsoft conviene revisar los terminos del modelo original.
- Sin benchmarks publicados ni validacion independiente; traccion minima en Hugging Face (0 likes, 88 descargas), lo que reduce la confianza en su calidad.
- No hay informacion sobre sesgos, datos de alineacion (RLHF/DPO) ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Aion-1.0-Nazo-2.3B
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Dataset de entrenamiento: https://huggingface.co/datasets/nassimjp/nazo-istadlal-beta
- Unsloth: https://github.com/unslothai/unsloth
