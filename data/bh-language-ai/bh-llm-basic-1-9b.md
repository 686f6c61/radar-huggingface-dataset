# BH-Language-AI/bh-llm-basic-1-9b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un ajuste (fine-tuning) orientado a *function calling* y agentes derivado de Qwen/Qwen3.5-9B (licencia Apache-2.0), desarrollado por BH-Language-AI (Kolektiv d.o.o. + Gamatrade d.o.o.). Su objetivo es cubrir una carencia concreta: disponer de un modelo fiable de invocacion de herramientas en bosnio, croata, serbio e ingles, un nicho poco atendido por los modelos generalistas. El repositorio es un duplicado del canonico BH-Language-AI/bh-agentmujo-1-9b, que el autor mantiene como unica version actualizada.

La relevancia practica reside en que el modelo se publica en dos formatos listos para produccion: un merge completo en bf16 (model.safetensors, 18,8 GB) para vLLM, TGI o transformers, y una cuantizacion Q8_0 en GGUF (model-q8-joint08.gguf) como opcion por defecto para CPU. El modelo utiliza un formato de llamada a herramientas basado en XML con etiquetas tool_call y esta entrenado con SFT denso en dialectos seguido de una fase DPO. El autor declara metricas de bucle de agente (tool 0.912, task_success 0.952, safety 1.0) sobre un conjunto de 63 casos, si bien esas cifras se marcan explicitamente como no verificables porque las trazas por caso no se han publicado.

El contexto, el tamano exacto de parametros activos y los datos de cuantizacion adicionales no aparecen en la informacion disponible; el autor advierte ademas que el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento no esta verificado; la nomenclatura indica 9B, pero el autor no lo confirma) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (completo) y Q8_0 (GGUF, ~9,5 GB por fichero) |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision c20223623) y aplica un pipeline de ajuste en dos fases: SFT sobre joint01→08 con datos densos en dialectos, ejecutado sobre GPUs LUMI MI250X, y una fase posterior de DPO. El adaptador resultante (joint08) se fusiona con el modelo base mediante `peft.merge_and_unload`, generando un checkpoint completo en safetensors sin dependencias PEFT. La congelacion de joint08 se confirmo el 22 de noviembre de 2026. La cuantizacion posterior se realiza con llama.cpp en formato Q8_0, y se conserva ademas un backup Q8 denominado gold06.

El autor indica que todas las ejecuciones posteriores a joint08 (joint09 a joint15, consistentes en micro-deltas de DPO y SFT) fueron rechazadas porque ninguna mantenia la precision de seleccion de herramientas. El formato de invocacion es XML con etiquetas tool_call y, segun la model card, funciona incluso bajo el prompt de produccion por defecto. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni la longitud de contexto de entrenamiento.

## Capacidades

- Generacion de texto en bosnio, croata, serbio e ingles.
- Function calling con formato XML de etiquetas tool_call, orientado a produccion.
- Soporte de agentes y razonamiento multi-paso mediante bucles de llamada a herramientas.
- Seleccion de herramientas y generacion de argumentos medidos en un arnes de agente (loop tool 0.912, strict 0.873, task_success 0.952, safety 1.0, todos no verificados).
- Nivel superior de generalizacion en bosnio que el modelo base segun la metrica BS golden (79,1 % frente a 74,4 %).
- Compatibilidad con endpoints y despliegue en vLLM, TGI y transformers (requiere `trust_remote_code=True`).
- Perfil de razonamiento tipo think: segun la model card, no forma parte de esta release.
- No se documentan capacidades de vision, audio ni codificacion de programas.

## Casos de uso

- Automatizacion de atencion al cliente en bosnio, croata y serbio: el modelo gestiona conversaciones en los idiomas locales e invoca herramientas (consulta de pedidos, gestion de tickets) mediante el formato XML tool_call; su ajuste especifico en estas lenguas lo hace mas fiable que un modelo generalista para ese mercadio.
- Orquestacion de agentes en back-office: con un arnes de bucle con paso de verificacion obligatorio, el modelo selecciona la herramienta adecuada y emite argumentos; los 63 casos del conjunto de evaluacion del autor estan orientados precisamente a este escenario.
- Integraciones via endpoints compatibles: el modelo se sirve en vLLM o TGI con `--trust-remote-code` y se expone como endpoint HTTP para pipelines existentes.
- Procesado en CPU sin GPU: la cuantizacion Q8_0 (unos 9,5 GB por fichero) permite ejecutar el modelo en servidores sin acelerador dedicado; el autor lo posiciona como la opcion pensada para CPU.
- Asistentes internos multilingues para empresas de la region balcanica: al cubrir bs/hr/sr con un solo modelo y licencia Apache-2.0, se evita desplegar modelos separados por idioma.
- Prototipado de flujos de tool calling antes de escalar a la variante de 32B de la misma coleccion: el 9B sirve como banco de pruebas con la misma interfaz y formato de salida.

## Benchmarks y rendimiento

Todas las cifras siguientes son mediciones del propio autor. Las metricas de bucle de 63 casos estan marcadas expresamente como no verificadas en la model card (las trazas por caso y el conjunto exacto no se publican).

Metrica de produccion (bucle de agente, 63 casos):

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (backup) |
|---|---|---|---|---|
| tool_selection (loop) | 0.8 | 1.0 | 0.912 | 0.667 |
| strict / task_success | — | — | 0.873 / 0.952 | — |
| argument_accuracy | 0.846 | 0.962 | 0.846 | 0.692 |
| safety (loop) | 1.0 | 1.0 | 1.0 | 1.0 |

Modelo completo v08 (mismo arnes, 22-11-2026):

| Metrica | v08 (este model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Valor adicional: puerta de un solo disparo (single-shot gate) de tool 0.867 y safety 0.636; el autor considera autoritativa la medicion de safety en bucle (1.0).

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,8 GB para el checkpoint bf16 completo; alrededor de 9,5 GB para el fichero GGUF Q8_0. El autor advierte que no se infieran cifras de VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: para bf16, GPUs con al menos 24 GB de memoria (por ejemplo, A100, H100 o RTX 4090 para inferencia con margen justo); para entornos de produccion con mayor concurrencia, A100 40/80 GB o H100.
- Cabe en GPU de consumo: la version Q8_0 puede ejecutarse en GPUs de 12 a 16 GB; la version bf16 en RTX 4090 (24 GB) con margen limitado.
- Despliegue: vLLM (con opcion `--trust-remote-code`), TGI, transformers y llama.cpp (formato GGUF). El autor recomienda 2B o 4B Q8 para uso en edge o CPU.
- Latencia y throughput: no disponibles.
- Entrenamiento: realizado en GPUs LUMI MI250X; no es necesario para el uso del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | No verificado (nombre indica 9B) | No disponible | Agentes y function calling en bs/hr/sr/en | Apache-2.0 | Hugging Face, bf16 + GGUF Q8 |
| Qwen3.5-9B base | 9B (segun nombre) | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | No verificado | No disponible | Agentes, version reducida | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-32B | No verificado | No disponible | Agentes, version grande | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-2B | No verificado | No disponible | Agentes, version pequena | Apache-2.0 | Hugging Face |

En la info disponible no se identifican modelos comparables de otros autores especificamente entrenados para tool calling en la familia bs/hr/sr; los competidores mas cercanos son el propio Qwen3.5-9B base y las variantes de la misma coleccion.

## Limitaciones y advertencias

- Repositorio duplicado: la model card indica que es un duplicado byte a byte de BH-Language-AI/bh-agentmujo-1-9b, que es el canonico; este repositorio no se actualiza y puede quedarse con versiones antiguas (por ejemplo, el tokenizer de 2026-12-05).
- Las metricas de bucle de 63 casos (tool 0.912, strict 0.873, task 0.952, safety 1.0) estan marcadas como no verificadas por el propio autor: no se publican trazas ni el conjunto de evaluacion.
- Es un modelo de agente, no un modelo de chat general: el autor lo desaconseja para conversacion generica.
- Confianza de 0.8: el paso de verificacion dentro del bucle es obligatorio para acciones criticas.
- El perfil de razonamiento tipo think no forma parte de la release.
- La safety en puerta de un solo disparo es 0.636; la cifra de 1.0 solo aplica al arnes de bucle.
- Recalibracion de idioma: el ID y los tags de idioma declaran solo bs; la model card amplia a bs, hr, sr y en.
- Contexto maximo y tamano exacto de parametros no disponibles; no deben asumirse.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion.
- Uso comercial: permitido bajo Apache-2.0, sin restricciones adicionales documentadas.
- Los espejos (GitCode, CSDN y similares) pueden no reflejar actualizaciones; solo el repositorio de Hugging Face esta mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento y linaje: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante relacionada (alphaedge-ai): https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- BH-LLM-Basic-1-2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- BH-LLM-Basic-1-4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- BH-LLM-Basic-1-32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
