# metafloor-ai/manifest-orders-4b-v0.7

## Resumen

`manifest-orders-4b-v0.7` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por MetaFloor como parte de la familia Manifest v0.7. Su proposito es especializar al modelo base en un unico dominio de la cadena de suministro: gestion y cumplimiento de pedidos (order management and fulfillment), respondiendo preguntas de escenario con respuestas concisas y correctas.

El adaptador se entrena con SFT sobre 4.345 filas de preguntas y respuestas sinteticas de cadena de suministro, con un coste total de 0,9 horas-GPU. Segun la model card, mejora al Qwen3.5-4B base en 6,8 puntos sobre 50 preguntas retenidas de su area (38,4 a 45,2 sobre 100), y supera en 9,0 puntos a la version anterior Manifest v0.6 4B en el mismo conjunto.

Es relevante porque demuestra un patron de especializacion vertical de bajo coste: un adaptador de 122 MB que se acopla a un modelo de 4B y mejora el rendimiento en un nicho concreto sin reentrenar el modelo completo. No obstante, el propio autor advierte de que las pruebas son internas, con datos sinteticos y evaluadas por un juez LLM de la misma familia que genero las respuestas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B con atencion lineal (linear attention) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen/Qwen3.5-4B (4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; fichero de 122 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 16 y dropout 0,05 aplicado sobre Qwen/Qwen3.5-4B. Los modulos adaptados incluyen atencion (q_proj, k_proj, v_proj, o_proj), atencion lineal (in_proj_qkv, in_proj_z, out_proj) y MLP (gate_proj, up_proj, down_proj). El entrenamiento se realizo con transformers 5.5.0, peft 0.20.0, kernels de flash-linear-attention y precision bf16, en una unica GPU alquilada de 24 GB o mas.

El entrenamiento consistio en una etapa de SFT desde el modelo base, con 4.345 filas de entrenamiento mas 74 de desarrollo, 2,9 millones de tokens por epoca, 2 epocas, learning rate 2e-4 y 312 pasos. La perdida de entrenamiento media de la ejecucion fue 1,317 y la perdida de desarrollo final 1,445. El tiempo total fue de 0,95 horas-GPU. Los datos son sinteticos: escenarios generados por codigo y respuestas escritas por Claude (Anthropic); las cifras de los escenarios son hipoteticas y no corresponden a empresas reales.

## Capacidades

- Generacion de texto y respuesta a preguntas de escenario en el dominio de gestion y cumplimiento de pedidos.
- Razonamiento sobre cifras explicitas incluidas en la pregunta (el autor indica que deben declararse en el enunciado todos los numeros de los que depende la respuesta).
- Conversacion multi-turno en formato chat (se aplica plantilla de chat con thinking desactivado).
- Especializacion en un unico area de la cadena de suministro: order management and fulfillment.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; el autor recomienda ejecutar con thinking off.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente de gestion de pedidos para equipos de operaciones: el modelo responde consultas sobre estado, plazos y cumplimiento de pedidos cuando el enunciado incluye las cifras relevantes, gracias a su especializacion SFT en ese area.
- Analisis de escenarios de fulfillment: permite evaluar situaciones hipoteticas de envio y entrega con respuestas concisas y consistentes, utiles para formacion interna o simulaciones.
- Soporte a decisiones operativas en mesa de ayuda interna: responde preguntas de politicas y procedimientos de pedidos con un prompt de sistema fijo ("You are a senior supply chain expert").
- Generacion de borradores de respuesta para documentacion operativa: el adaptador produce explicaciones breves sobre incidencias de cumplimiento que un humano revisa antes de publicar.
- Evaluacion comparativa de modelos especializados: sirve como referencia de bajo coste (0,9 horas-GPU, 122 MB) para validar el patron LoRA sobre Qwen3.5-4B en un nicho concreto.
- Prototipado de asistentes verticales en cadena de suministro: al ser un adaptador Apache-2.0 sobre un base de 4B, se puede desplegar en GPU de consumo para pruebas de concepto antes de escalar a la version completa de Manifest v0.7.

## Benchmarks y rendimiento

| Test | Base model | Items | Base | This model | Gain (95% CI) | Relative | Better / same / worse than base |
|---|---|---|---|---|---|---|---|
| Preguntas de su area (50 de QA-SC-400): order management and fulfillment | Qwen3.5-4B | 50 | 38.4 | 45.2 | +6.8 (+3.6 a +10.2) | +18% | 58% / 28% / 14% |

| Test | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (95% CI) | Better / same / worse |
|---|---|---|---|---|---|---|
| Preguntas de order management and fulfillment (50 de QA-SC-400) | Manifest v0.6 4B (`manifest-orchestrator-4b`) | 50 | 36.2 | 45.2 | +9.0 (+5.4 a +12.4) | 70% / 16% / 14% |

Las puntuaciones son de 0 a 100. La ganancia es la diferencia media por item sobre los mismos items, con intervalo de confianza del 95% obtenido por 2.000 remuestreos bootstrap. El conjunto de prueba son 400 preguntas retenidas (50 por area, 8 areas) generadas por DeepSeek; las respuestas de referencia y las listas de comprobacion tambien las escribio DeepSeek, mientras que las respuestas de entrenamiento las escribio Claude. La evaluacion la realizo Claude Sonnet puntuando de 1 a 10 contra referencia y checklist, con contexto nuevo por cada nota y sin herramientas; el 10% de los items llevan canarios con numeros corrompidos y el juez solo se acepta si como maximo el 10% de los canarios obtiene 6 o mas (en este caso, 3,6%). Todas las respuestas se generaron con thinking off, el mismo prompt de sistema y decodificacion greedy.

No se han publicado resultados en benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una GPU de 24 GB o mas con el modelo base en bf16. Para inferencia en bf16 de un modelo de 4B se requiere aproximadamente el peso del base mas el adaptador de 122 MB.
- GPU recomendadas: no especificadas por el autor; el entrenamiento uso una GPU alquilada de 24 GB o mas.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 24 GB o mas en bf16, o con cuantizacion del base en tarjetas menores; no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Nota de ejecucion: el autor recomienda `enable_thinking=False`, `max_new_tokens=1536`, `do_sample=False` y el prompt de sistema "You are a senior supply chain expert. Answer correctly and concisely.".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en su area | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-orders-4b-v0.7 | LoRA sobre Qwen3.5-4B (4B) | No disponible | 45.2 sobre 50 items de order management and fulfillment | Apache-2.0 | Hugging Face (metafloor-ai) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 38.4 sobre los mismos 50 items | Apache-2.0 | Hugging Face (Qwen) |
| manifest-orchestrator-4b (Manifest v0.6 4B) | LoRA sobre base 4B | No disponible | 36.2 sobre los mismos 50 items | No disponible | Hugging Face (metafloor-ai) |

No se dispone de comparativas con modelos de proposito general de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas de entrenamiento las escribio Claude y el juez de evaluacion es Claude Sonnet, por lo que el juez podria favorecer el estilo de este modelo; las preguntas si provienen de otra familia (DeepSeek).
- Solo se ha probado en 50 preguntas de su propia area; para preguntas de las ocho areas existe `manifest-supply-chain-4b-v0.7`.
- Las pruebas son exclusivamente sobre conjuntos retenidos internos construidos por los mismos motores que los datos de entrenamiento (con flujos aleatorios separados); no hay evaluacion en benchmarks publicos.
- Las habilidades generales (chat, codigo, matematicas, otros dominios) no se probaron tras el ajuste y pueden ser peores que las del modelo base.
- Los escenarios de entrenamiento son sinteticos; las cifras deben tratarse como analisis a verificar, no como asesoramiento financiero, legal u operativo.
- Solo ingles.
- El adaptador requiere el modelo base Qwen/Qwen3.5-4B y la libreria PEFT; no es un modelo autonomo.
- Licencia Apache-2.0, igual que el modelo base: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-orders-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
