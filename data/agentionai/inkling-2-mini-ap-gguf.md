# agentionai/Inkling-2-Mini-AP-GGUF

## Resumen

Inkling-2-Mini AP es una cuantizacion GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mezcla de expertos (MoE) desarrollado por Thinking Machines. El modelo original cuenta con 26.400 millones de parametros totales y 3.400 millones de parametros activos por token, distribuidos en 128 expertos con 8 activos por token. Esta version, publicada por agentionai, ofrece dos ficheros GGUF optimizados para ejecutarse integramente en GPU con llama.cpp estandar, sin necesidad de forks del runtime.

La propuesta de valor de esta cuantizacion reside en su enfoque en cargas de trabajo agenticas: el fichero AP-IQ2_XXS v1.2 ha sido re-codificado con datos de uso de herramientas (tool-use) para reducir la deriva (drift) respecto al modelo original en transcripciones de llamadas a herramientas. Segun la model card, esta version presenta un 15% menos de deriva que la cuantizacion equivalente de Unsloth (UD-IQ2_XXS) en las mismas condiciones de tamano, y un 12% menos que su propia version anterior v1.1 en sesiones de agente no vistas durante la codificacion.

Con 3.186 descargas y actualizado en noviembre de 2026, el modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La longitud de contexto soportada es de 131.072 tokens (131k), segun los ejemplos de despliegue incluidos en la model card, y los ficheros estan disenados para funcionar con llama-server en versiones recientes de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | 3,4B por token (128 expertos, 8 activos) |
| Longitud de contexto | 131.072 tokens (131k) |
| Tipos de cuantizacion | IQ2_XXS (8,49 GB), Q3_K_XL (13,63 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.400 millones de parametros totales y 3.400 millones activos por token. La arquitectura emplea 128 expertos con 8 activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. Esta cuantizacion GGUF preserva la estructura MoE del modelo original y, en el caso de AP-Q3_K_XL, mantiene las escalas por experto (per-expert scales) del modelo de referencia.

Los detalles sobre el dataset de entrenamiento del modelo original (numero de tokens, composicion, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card de esta cuantizacion se centra en el proceso de codificacion: AP-IQ2_XXS v1.2 fue re-codificado con datos de uso de herramientas (agentic tool-use data) para mejorar la fidelidad en tareas de agente, mientras que AP-Q3_K_XL busca minimizar la divergencia KL respecto al modelo original en cuatro conjuntos de texto (texto retenido, codigo, llamadas a herramientas y texto web).

La innovacion tecnica destacable de esta publicacion es el enfoque en la reduccion de deriva para cargas agenticas: la version v1.2 de AP-IQ2_XXS logra un 12% menos de deriva que v1.1 en sesiones de agente no vistas, y un 15% menos que la cuantizacion equivalente de Unsloth en transcripciones de llamadas a herramientas, manteniendo el mismo tamano de fichero.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Soporte de tool calling y function calling, con especial enfasis en cargas agenticas: la cuantizacion AP-IQ2_XXS v1.2 ha sido optimizada para transcripciones de llamadas a herramientas.
- Capacidades de agente multi-paso: la model card menciona un test de agente con 22 tareas de coding-agent, 2 semillas cada una, y 42 de 44 ejecuciones superadas.
- Integracion con agentes de codificacion: se menciona el agente Marshall coding agent como caso de uso del ecosistema agentionai.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codificacion automatizada: el modelo puede integrarse en pipelines de CI/CD o en agentes como Marshall para tareas de generacion y refactorizacion de codigo, aprovechando su soporte de tool calling y su contexto de 131k tokens para mantener el estado de la sesion.
- Asistencia en terminal y entornos de desarrollo: al ejecutarse con llama-server en `http://localhost:8080`, puede conectarse a editores o herramientas CLI que consuman una API compatible con OpenAI, ofreciendo un agente local sin dependencia de servicios en la nube.
- Automatizacion de tareas con llamadas a herramientas: la version AP-IQ2_XXS v1.2 esta optimizada para transcripciones de tool-calls, lo que la hace adecuada para agentes que consultan APIs, bases de datos o sistemas externos de forma repetida.
- Despliegue en hardware de consumo: con 8,49 GB (IQ2_XXS) o 13,63 GB (Q3_K_XL), el modelo cabe en GPU de consumo de gama alta y en sistemas con memoria unificada como AMD Strix Halo, permitiendo inferencia local de un MoE de 26B.
- Procesamiento de documentos largos: con 131k tokens de contexto, puede emplearse para resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Prototipado de agentes conversacionales: la licencia Apache 2.0 y el formato GGUF facilitan experimentar con un modelo de 26B en entornos de investigacion y desarrollo sin restricciones comerciales.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar los ficheros AP para medir deriva (KL divergence) frente a otras cuantizaciones del mismo modelo base en tareas de texto, codigo y tool-calls.

## Benchmarks y rendimiento

La model card proporciona datos de deriva (divergencia KL media, menor es mejor) y de rendimiento en inferencia, pero no benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | AP-Q3_K_XL | Unsloth UD-Q3_K_XL | AP-IQ2_XXS v1.2 | Unsloth UD-IQ2_XXS |
|---|---|---|---|---|
| Deriva en texto retenido (KL) | 0,0145 | 0,0163 | no disponible | no disponible |
| Deriva en codigo (KL) | 0,0060 | 0,0065 | no disponible | no disponible |
| Deriva en tool calls (KL) | 0,0116 | 0,0138 | no disponible | no disponible |
| Deriva en texto web (KL) | 0,0095 | 0,0103 | no disponible | no disponible |
| Deriva en sesiones de agente no vistas (KL) | no disponible | no disponible | 0,0584 (12% menos que v1.1) | no disponible |
| Test de agente (22 tareas, 2 semillas) | no disponible | no disponible | 42/44 superadas | no disponible |
| Lectura de prompt (tok/s, Vulkan, Strix Halo) | 431 | no disponible | 465 | no disponible |
| Generacion (tok/s, Vulkan, Strix Halo) | 22,5 | no disponible | 25,0 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con contexto de 131k y KV cache en q8_0: aproximadamente 15,05 GB para AP-IQ2_XXS y 20,21 GB para AP-Q3_K_XL.
- GPU recomendadas: el modelo se ha probado en AMD Strix Halo (Radeon 8060S) con Vulkan; por tamano, cabe en GPU de consumo de gama alta con 16-24 GB de VRAM (por ejemplo, RTX 4090 para IQ2_XXS, y RTX 4090 o superior para Q3_K_XL con contexto completo).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para IQ2_XXS y 24 GB o mas para Q3_K_XL, dependiendo del contexto y del tipo de KV cache.
- Opciones de despliegue: llama.cpp (llama-server) en version upstream b12600-44 o posterior, o el fork de agentionai en el tag `gyro-inkling-v2`. No se mencionan vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: en AMD Strix Halo con Vulkan, AP-IQ2_XXS alcanza 465 tok/s en lectura de prompt (pp512) y 25,0 tok/s en generacion (tg128); AP-Q3_K_XL alcanza 431 tok/s y 22,5 tok/s respectivamente (mediana de 3 ejecuciones, llama-bench).
- Nota importante: es necesario ejecutar `ulimit -s unlimited` para todos los GGUF de Inkling-2-Mini, ya que secuencias largas de un mismo caracter desbordan la pila del tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini AP (este) | 26,4B totales / 3,4B activos (MoE) | 131k | Apache 2.0 | GGUF | Cuantizacion optimizada para agentes; menor deriva en tool-calls |
| Inkling-2-Mini (original, Thinking Machines) | 26,4B totales / 3,4B activos (MoE) | no disponible | no disponible | safetensors | Modelo base de referencia |
| Inkling-2-Mini UD (Unsloth) | 26,4B totales / 3,4B activos (MoE) | no disponible | no disponible | GGUF | Cuantizacion alternativa; mayor deriva en tool-calls segun la model card de AP |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto con otros modelos de la misma categoria. La comparacion disponible se limita a la deriva respecto al modelo original y al rendimiento en el test de agente propietario de agentionai.

## Limitaciones y advertencias

- La informacion sobre sesgos, alucinacion y limitaciones del modelo original no esta disponible en la model card proporcionada; se recomienda consultar la documentacion de `thinkingmachines/Inkling-2-Mini`.
- Idiomas soportados no especificados: no hay datos sobre cobertura multilingue, lo que supone un riesgo para despliegues en idiomas distintos del ingles (idioma presumible por el ecosistema, aunque no confirmado).
- AP-Q3_K_XL requiere una version concreta de llama.cpp (b12600-44 o posterior, o el tag `gyro-inkling-v2`); versiones anteriores o forks no actualizados pueden producir salidas incorrectas al perder las escalas por experto.
- El fork `halo-box/strix-llama.cpp` en su rama master produce salidas incorrectas con AP-Q3_K_XL hasta que se fusione su PR #320.
- Es obligatorio ejecutar `ulimit -s unlimited` para evitar desbordamientos de pila del tokenizador con secuencias largas de un mismo caracter.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- Los datos de rendimiento en tok/s se han medido unicamente en AMD Strix Halo con Vulkan; el rendimiento en otras GPU puede variar significativamente.
- El test de agente (42/44) es una evaluacion propietaria de agentionai, no un benchmark estandar, por lo que no es directamente comparable con resultados publicados de otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Inkling-2-Mini-AP-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web de agentionai: https://www.agention.ai/
- Agente de codificacion Marshall: https://marshall.agention.ai
- Fieldwork Ledger: https://www.fieldworkledger.com
- Fork de llama.cpp (tag gyro-inkling-v2): https://gitlab.com/agentionai-group/llama.cpp/-/tree/gyro-inkling-v2
