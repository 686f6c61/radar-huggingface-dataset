# cipherxsnier/ocean-blue-stage4-reviewer-3b

## Resumen

Ocean Blue Stage-4 Reviewer 3B es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen2.5-Coder-3B-Instruct, publicado por el autor cipherxsnier (Thomas Lee Harvey) bajo licencia MIT. Su proposito es actuar como revisor de cambios de codigo: recibe un diff o un cambio de codigo y emite un veredicto firmado criptograficamente para que este pueda auditarse. El adaptador se distribuye en el repositorio de Hugging Face con formato safetensors y GGUF, con un tamano de repositorio aproximado de 0,2 GB.

El modelo forma parte de la familia "Ocean Blue" y emplea un metodo denominado "AgentProof-gated double-distillation", que separa la transferencia de capacidades de la compresion mediante una puerta de verificacion determinista entre etapas. Cada ejemplo de entrenamiento se firma con Ed25519 y SHA-256 antes de usarse, de modo que el proceso de entrenamiento sea auditable. No se dispone de datos sobre arquitectura interna del adaptador, numero de parametros entrenados, longitud de contexto efectiva ni idiomas soportados mas alla de lo indicado por el modelo base.

La relevancia actual del modelo reside en su enfoque de verificabilidad: no solo publica pesos, sino tambien la cadena de firmas que acredita que los datos de entrenamiento pasaron controles de correccion. Ahora bien, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Coder-3B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (el recuento de parametros del adaptador no esta verificado; no inferir tamano de pesos a partir de el) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct, no confirmada) |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF); no se detallan niveles concretos |
| Idiomas soportados | No disponible |
| Licencia | MIT para el adaptador; el modelo base conserva su propia licencia (Apache-2.0 segun la model card) |
| Formato de pesos | Safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Coder-3B-Instruct, un modelo transformer decoder-only de 3.000 millones de parametros orientado a codigo. El adaptador en si es un LoRA de tipo PEFT, por lo que no modifica la arquitectura del modelo base sino que anade matrices de bajo rango entrenadas para la tarea de revision de codigo. La model card no detalla el rango del LoRA, el numero de parametros entrenados ni la composicion exacta del dataset.

El entrenamiento sigue el metodo "AgentProof-gated double-distillation" en cuatro fases. Primero se generan multiples rollouts por tarea (razonamiento, llamadas a herramientas y respuesta final), cada uno con hash SHA-256 para deduplicacion y versionado. Despues, cada rollout pasa por una puerta determinista que lo clasifica como VERIFIED_GOLD (correcto y conciso), VERIFIED_SILVER (correcto pero verboso) o REJECTED (falla la comprobacion). El veredicto de la puerta se firma en una cadena de hashes resistente a manipulacion mediante Ed25519 y SHA-256 a traves de AgentProof. Los trazos gold forman el conjunto de SFT, mientras que los pares gold-vs-rejected sobre el mismo prompt forman datos de preferencia para DPO. Finalmente, el especialista verificado se destila en un estudiante mas pequeno y la puerta se vuelve a ejecutar sobre las salidas del estudiante para detectar colapso por regresion. Un revisor independiente congelado lee cada cambio antes de firmar el registro; la firma atestigua que ese revisor aprobo el cambio, no que el cambio sea correcto.

## Capacidades

- Revision de cambios de codigo con emision de veredicto firmado y auditable.
- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Razonamiento sobre codigo y soporte de llamadas a herramientas durante los rollouts de entrenamiento.
- Capacidad de agente en el sentido de que el entrenamiento incluye rollouts con razonamiento y llamadas a herramientas, aunque no se detallan capacidades de agente en inferencia.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Revision automatizada de pull requests: el adaptador lee un diff y emite un veredicto firmado que puede integrarse en un pipeline de CI/CD para registrar de forma auditable que un revisor automatico aprobo o rechazo el cambio.
- Auditoria de procesos de revision en entornos regulados: al estar los veredictos firmados con Ed25519 y encadenados con SHA-256, permite reconstruir y verificar quien aprobo que cambio y cuando.
- Generacion de datos de preferencia para ajuste de modelos de codigo: los pares gold-vs-rejected documentados en el metodo pueden reutilizarse como dataset DPO para entrenar otros modelos de revision.
- Formacion y evaluacion de revisores automaticos: el pipeline de verificacion (harvest, verify, train, distill, eval) sirve como referencia reproducible para construir revisores con datos verificados.
- Despliegue local en equipos de desarrollo: al ser un adaptador sobre un modelo de 3B con versiones GGUF, puede ejecutarse en portatiles o estaciones de trabajo sin GPU de gran capacidad para revisiones de bajo volumen.
- Filtrado previo de cambios en repositorios grandes: el modelo puede actuar como primera pasada que descarta cambios claramente defectuosos antes de la revision humana, reduciendo el coste de revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 0,2 GB y el modelo base es de 3B parametros; no se debe inferir VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el modelo base de 3B y la disponibilidad de pesos GGUF sugieren viabilidad en GPU de consumo, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: la model card menciona llama.cpp, vLLM y transformers; el repositorio incluye pesos GGUF y safetensors PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue Stage-4 Reviewer 3B (adaptador LoRA) | No disponible (base 3B) | No disponible | Sin benchmarks publicados | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct (modelo base) | 3B | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aqui) | Apache-2.0 | Hugging Face |
| Alternativas de revision de codigo de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador hereda los sesgos del modelo base Qwen2.5-Coder-3B-Instruct.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasa de alucinacion; la firma del veredicto atestigua que un revisor independiente aprobo el cambio, no que el veredicto sea correcto.
- Limitaciones de contexto o idioma: no disponibles; no se indica que idiomas soporta el adaptador.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base conserva su licencia Apache-2.0, por lo que el uso comercial debe cumplir ambas.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El repositorio registra 0 descargas y 0 likes, y no hay benchmarks publicados, por lo que no existe evidencia externa de rendimiento en produccion.
- La cadena de verificacion AgentProof depende de un servicio externo (agentproofchain.com); su disponibilidad futura no esta garantizada.
- El metodo de entrenamiento y las firmas son verificables solo si el usuario reproduce la cadena de hashes; la model card no incluye instrucciones detalladas de verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-stage4-reviewer-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- AgentProof: https://agentproofchain.com
