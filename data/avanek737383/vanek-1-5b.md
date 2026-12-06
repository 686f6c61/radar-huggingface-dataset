# avanek737383/VanEk-1.5B

## Resumen

VanEk-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario independiente avanek737383 (Andrew Van Ek). No se trata de un modelo de proposito general, sino de un modelo personal entrenado para responder preguntas sobre su autor, sus proyectos y su obra, reproduciendo su voz y su estilo de escritura. El problema que resuelve es acotado: actuar como interlocutor publico de su portfolio y de su linea telefonica, declinando responder cuando la informacion no esta en sus notas en lugar de inventarla.

Tecnicamente es un transformer decoder-only de 1.543.714.304 parametros (1,5B), derivado de la arquitectura Qwen2.5, con un contexto heredado del modelo base (32.768 tokens en Qwen2.5-1.5B-Instruct). El ajuste se realizo con un adaptador LoRA de rango 16 y alpha 32 que posteriormente se fusiono en los pesos base, sobre un conjunto de 1.351 ejemplos construidos a partir del material de proyecto y escritos del autor.

Su relevancia es mas metodologica que de rendimiento: demuestra un pipeline completo de ajuste fino ejecutado en una GPU de portatil con 4 GB de VRAM, sin GPUs en la nube, y se distribuye unicamente como un fichero GGUF Q8_0 listo para llama.cpp y LM Studio. Es un caso de estudio de personalizacion extrema de un modelo pequeno, no un competidor de modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no confirmada explicitamente en la model card) |
| Tipos de cuantizacion | Q8_0 (unica publicada: `VanEk-1.5B-Q8_0.gguf`, 1.646.572.704 bytes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors del fine-tune |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens con peso atado. Sobre esa base se aplico un adaptador LoRA con rango 16 y alpha 32, que despues se fusiono en los pesos del modelo base para producir un unico conjunto de pesos. La model card no detalla innovaciones arquitectonicas propias: la contribucion esta en el ajuste, no en la arquitectura.

El entrenamiento utilizo 1.351 ejemplos construidos a partir del material de proyecto y los escritos del autor. El objetivo declarado no es inyectar todos los hechos en los pesos, sino ensenar tres cosas: la voz del autor, el anclaje a fuentes (grounding) y la disciplina de rechazar preguntas cuya respuesta no esta en sus notas. Los hechos concretos viven en una capa de recuperacion (retrieval) que se sincroniza cada noche, de modo que el modelo combina un fine-tune de estilo y comportamiento con un RAG externo para el contenido factual. El entrenamiento completo se ejecuto en un PC Windows con una GPU de 4 GB de VRAM, durante 255 pasos, con una perdida final de entrenamiento de 0,178. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre el autor y sus proyectos.
- Anclaje a fuentes: responde a partir de un pasaje proporcionado (preguntas "grounded") o declina responder.
- Rechazo calibrado: dice "no lo se" cuando la respuesta no esta en sus notas, en lugar de alucinar.
- Reproduccion de voz y estilo del autor (tono, formulaciones, registro).
- Conversacion multi-turno basica (tag `conversational`).
- Compatibilidad con endpoints y runtimes de llama.cpp y LM Studio.
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes ni razonamiento multi-paso complejo de forma declarada.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles.

## Casos de uso

- Chatbot de portfolio personal: el modelo atiende a visitantes de un sitio web respondiendo sobre la trayectoria y los proyectos del autor, apoyado en la capa de recuperacion que sincroniza los hechos cada noche. Es su uso real en produccion en andrewtvanekportfolio.online.
- Atencion telefonica publica: responde a llamadas de numeros no privados con informacion sobre el autor, mientras las lineas privadas usan otro modelo local. Adecuado por su bajo coste de inferencia y su politica de rechazo ante preguntas fuera de alcance.
- Demostracion de pipeline de ajuste fino en hardware de consumo: sirve como referencia reproducible de un fine-tune LoRA fusionado y cuantizado a GGUF ejecutado en 4 GB de VRAM.
- Asistente de FAQ con anclaje estricto: en dominios donde la precision importa mas que la cobertura, el modelo puede configurarse para responder solo desde pasajes recuperados y rechazar el resto.
- Prototipado de asistentes de marca o persona: util para experimentar con la clonacion de voz y estilo de un autor concreto sobre una base pequena y de licencia permisiva.
- Inferencia en el borde (edge) o en equipos modestos: al ser un GGUF Q8_0 de unos 1,6 GB, cabe en portatiles y mini-PC sin GPU dedicada, lo que permite desplegarlo como servicio local de bajo coste.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor publica un examen propio de 30 preguntas retenidas: 15 "grounded" (responder solo desde un pasaje o rechazar) y 15 "direct" (responder desde lo que el modelo sabe).

| Version | Grounded | Direct (exactas) | Direct (correctas o parciales) |
|---|---|---|---|
| Primera ejecucion completa | 15/15 | 5/15 | 11/15 |
| Candidato 1 | 15/15 | 9/15 | 10/15 |
| Candidato 2 | 15/15 | 13/15 | 14/15 |
| Candidato 3 (esta release) | 15/15 | 15/15 | 15/15 |

Estos resultados miden el comportamiento en el dominio privado del autor y no son comparables con benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB con la cuantizacion Q8_0 publicada (1,6 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el propio autor lo entreno y sirve desde una GPU de portatil de 4 GB. Una RTX 4090 o A100 no aportan ventaja significativa a este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, LM Studio y runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| VanEk-1.5B | 1,5B | 32.768 (heredado) | en | Apache-2.0 | GGUF Q8_0 | Fine-tune personal, dominio acotado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF | Modelo base, proposito general |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF | Alternativa mas ligera para edge |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | multilingue | Llama 3.2 Community | safetensors, GGUF | Proposito general, contexto mayor |

La comparacion con el modelo base es la mas relevante: VanEk-1.5B gana en voz y anclaje en su dominio pero pierde cobertura general y multilingueismo frente a Qwen2.5-1.5B-Instruct. No hay datos de benchmarks publicos que permitan comparar rendimiento general con Llama 3.2 1B.

## Limitaciones y advertencias

- Dominio extremadamente acotado: solo responde con fiabilidad sobre el autor y sus proyectos; fuera de ese ambito su utilidad es marginal.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinacion: aunque el entrenamiento busca el rechazo calibrado, sigue siendo un modelo de 1,5B y puede inventar hechos, especialmente si la capa de recuperacion falla o esta desactualizada.
- Dependencia de la capa de recuperacion: los hechos no estan en los pesos, sino en un sistema externo que sincroniza cada noche; sin el, la calidad factual cae.
- Sesgos: al entrenarse sobre el material de una sola persona, hereda sus sesgos de estilo y punto de vista, y los del modelo base Qwen2.5.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no ofrece garantias y su utilidad comercial fuera del nicho del autor es muy limitada.
- Un unico formato publicado (GGUF Q8_0): no hay safetensors del fine-tune, lo que dificulta reentrenar o re-cuantizar a otros formatos sin partir del GGUF.
- Sin datos de benchmarks estandar: no es posible evaluar su rendimiento general frente a alternativas con metricas objetivas.
- Reputacion y adopcion nulas: 0 descargas y 0 likes en el momento de la consulta; sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avanek737383/VanEk-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto hermano: https://huggingface.co/avanek737383/VanEk-100M
- Portfolio del autor: https://andrewtvanekportfolio.online
- llama.cpp: https://github.com/ggml-org/llama.cpp
