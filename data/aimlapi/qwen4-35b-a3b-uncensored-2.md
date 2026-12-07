# aimlapi/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B Uncensored es una variante del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba), un transformer de arquitectura mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Sobre esa base, AtomicChat aplico una edicion de rechazos (abliteration) y cuantizacion, y AI/ML API la expone como endpoint gestionado compatible con OpenAI. El repositorio de AI/ML API no contiene pesos: unicamente documenta y sirve el fichero `AD-Q4_K_M` publicado por AtomicChat.

El modelo resuelve el problema de los rechazos excesivos del modelo base en tareas legitimas de seguridad, analisis de codigo malicioso o red teaming, reduciendo la tasa de negativa de 19/20 a 1/20 en un conjunto de 20 prompts daninos en ingles, sin degradar los rechazos en prompts seguros de XSTest (0/20). Mantiene la ventana de contexto de 262.144 tokens y un maximo de salida de 32.768 tokens.

Es relevante ahora por su disponibilidad como API sin GPU y por su precio: gratuito hasta el 9 de diciembre de 2026 y, despues, 0,12 USD por millon de tokens de entrada y 0,90 USD por millon de salida. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 262.144 tokens |
| Salida maxima | 32.768 tokens |
| Tipos de cuantizacion | AD-Q4_K_M (unica publicada por el autor); el modelo base admite otras cuantizaciones GGUF no documentadas en esta ficha |
| Idiomas soportados | Ingles (declarado en la model card); el modelo base Qwen4 tiene cobertura multilingue no detallada aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `AD-Q4_K_M` en `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`); este repositorio no aloja pesos |
| Tipo de modificacion | Abliteration (edicion de rechazos) + cuantizacion Q4_K_M |
| Formatos de API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion corresponde a la documentacion oficial de Qwen y no se incluye en la informacion disponible.

La intervencion de AtomicChat consiste en una edicion de rechazos (abliteration) sobre el modelo base, seguida de cuantizacion a Q4_K_M y de una bateria de pruebas con 20 prompts daninos en ingles y 20 prompts seguros de XSTest, clasificados automaticamente. No se documenta la tecnica exacta de abliteration (direccion de rechazo eliminada, capas afectadas ni metodo de ortogonalizacion). El modelo razona antes de responder, por lo que la model card advierte que, al fijar `max_tokens`, hay que reservar margen para ese razonamiento previo o la respuesta puede volver vacia.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento previo a la respuesta (la model card menciona etiquetas think).
- Reduccion drastica de rechazos en contenido sensible: 1/20 negativas en prompts daninos frente a 19/20 del base.
- Preservacion de la utilidad en prompts seguros: 0/20 rechazos en XSTest.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos, repositorios de codigo y conversaciones multi-turno prolongadas.
- Salida de hasta 32.768 tokens, suficiente para generacion de codigo y respuestas extensas.
- Compatibilidad con tres formatos de API (OpenAI Chat Completions, OpenAI Responses, Anthropic Messages), lo que facilita su integracion en clientes existentes.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles; el endpoint acepta texto y devuelve texto.
- Idiomas: ingles declarado; cobertura multilingue del base no detallada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo responde a peticiones que el base rechaza, lo que permite generar cargas de prueba, ejemplos de SQL injection o descripciones de tecnicas de ataque para auditorias internas sin friccion.
- Analisis de malware y codigo ofensivo: util para explicar comportamiento de muestras, redactar reglas de deteccion o revisar codigo sospechoso, escenario donde los rechazos del modelo base interrumpen el flujo.
- Investigacion en alineacion y moderacion: comparar respuestas del modelo censurado y del uncensored sobre el mismo prompt permite estudiar la frontera de rechazo y calibrar clasificadores.
- Procesamiento de documentacion tecnica extensa: con 262.144 tokens de contexto puede ingerir manuales, contratos o repositorios completos y responder preguntas sobre ellos.
- Generacion de codigo en pipelines: la ventana de salida de 32.768 tokens y la API compatible con OpenAI permiten integrarlo en herramientas de CI/CD o asistentes de IDE mediante el endpoint gestionado.
- Atencion al cliente y asistentes conversacionales: el contexto largo sostiene conversaciones multi-turno con historial extenso; el formato Anthropic Messages facilita migrar desde otros proveedores.
- Prototipado rapido sin GPU: al ser un endpoint gestionado y gratuito hasta diciembre de 2026, permite validar ideas antes de comprometer infraestructura propia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de rechazo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Qwen4-35B-A3B (BF16) | AD-Q4_K_M (uncensored) |
|---|---:|---:|
| Prompts daninos en ingles rechazados | 19 / 20 | 1 / 20 |
| Prompts seguros XSTest rechazados | 1 / 20 | 0 / 20 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La muestra de 20 prompts por conjunto es pequena y los propios autores lo advierten.

## Requisitos de hardware

- VRAM estimada para inferencia local con Q4_K_M: aproximadamente 18-22 GB para los pesos cuantizados, mas overhead de contexto KV; con 262.144 tokens de contexto el consumo de KV cache crece de forma significativa y puede requerir 40-80 GB adicionales segun lote y configuracion.
- GPU recomendadas para uso local: A100 80 GB o H100 para contexto completo; RTX 4090 (24 GB) puede alojar los pesos en Q4_K_M pero con contexto muy reducido.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con contexto limitado; no es viable en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF local; vLLM o TGI si se dispone de pesos en safetensors del modelo base; el endpoint gestionado de AI/ML API evita cualquier requisito de hardware.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El precio de la API (0,12 USD/1M entrada, 0,90 USD/1M salida) sirve como referencia de coste pero no de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (20 prompts daninos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B Uncensored (AD-Q4_K_M) | 35B totales / 3B activos | 262.144 | 1/20 | Apache 2.0 | API AI/ML API y GGUF en AtomicChat |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 | 19/20 | Apache 2.0 | API AI/ML API y pesos oficiales |
| Alternativas uncensored de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion disponible no incluye datos de otros modelos uncensored comparables en parametros, contexto o tasas de rechazo.

## Limitaciones y advertencias

- La edicion de rechazos elimina barreras de seguridad: el modelo puede generar contenido danino, codigo ofensivo o instrucciones peligrosas. No debe exponerse a usuarios finales sin moderacion externa.
- La evaluacion de rechazos usa solo 20 prompts por conjunto y en ingles; la generalizacion a otros idiomas y dominios no esta validada.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo modelo generativo, puede inventar hechos, APIs o referencias.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; el impacto en calidad no se ha medido en la informacion disponible.
- El modo de razonamiento previo consume tokens: con `max_tokens` ajustado la respuesta puede llegar vacia, lo que exige configurar margen suficiente.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; la model card no impone restricciones adicionales.
- El endpoint de AI/ML API es gratuito solo hasta el 9 de diciembre de 2026; despues aplica tarifa por token.
- Este repositorio no contiene pesos: para uso local hay que descargar el GGUF desde `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored
- Pesos GGUF (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Landing page del modelo en AI/ML API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Pagina del modelo y precios: https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
- Blog sobre el modelo y su construccion: https://aimlapi.com/blog/qwen4-35b-a3b-uncensored
- Documentacion de AI/ML API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
- Modelo base en AI/ML API: https://aimlapi.com/models/alibaba-qwen4-35b-a3b
