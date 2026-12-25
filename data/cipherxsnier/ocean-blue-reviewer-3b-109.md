# cipherxsnier/ocean-blue-reviewer-3b-109

## Resumen

Ocean Blue Reviewer 3B — 109 es un adaptador LoRA (PEFT) publicado por cipherxsnier (autor de la model card: Thomas Lee Harvey) sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. Su proposito declarado es actuar como revisor de cambios de codigo: recibe un diff o conjunto de cambios y emite un veredicto firmado que puede auditarse, en lugar de una respuesta opaca. Forma parte de la familia Ocean Blue, orientada a modelos pequenos ejecutables en local con un metodo de entrenamiento verificable.

La propuesta diferencial no es el rendimiento bruto, sino la trazabilidad del entrenamiento: segun la model card, cada ejemplo de entrenamiento se firma criptograficamente (Ed25519 + SHA-256 mediante AgentProof) y se somete a una compuerta determinista de verificacion antes de convertirse en dato de entrenamiento. Las trazas se clasifican en VERIFIED_GOLD (correctas y concisas), VERIFIED_SILVER (correctas pero redundantes) y REJECTED (fallidas), y solo las verificadas alimentan el entrenamiento supervisado, mientras que los pares gold-vs-rejected sobre el mismo prompt se usan como datos de preferencia DPO.

El modelo es relevante ahora por dos motivos: primero, porque el adaptador es pequeno (el repositorio ocupa 0,2 GB) y puede ejecutarse en hardware modesto; segundo, porque propone un esquema de auditoria reproducible del pipeline de destilacion. Conviene senalar que el repositorio no registra descargas ni likes en el momento de la consulta y que no se publican resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (el recuento de parametros del adaptador no esta verificado; el modelo base se denomina 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF (tag del repositorio); el resto de formatos no disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT para el adaptador; el modelo base conserva su propia licencia (Apache-2.0 segun la model card) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros especializado en codigo. El adaptador se distribuye en formato PEFT con pesos safetensors y existe tambien una exportacion GGUF, lo que permite inferencia en transformers, vLLM o llama.cpp. La model card indica ademas que el repositorio incluye la cadena de verificacion firmada del conjunto de entrenamiento y el pipeline que lo produjo (carpetas `distillation/` y script `review_sign.py`).

El metodo de entrenamiento se denomina "AgentProof-gated double-distillation" y se organiza en cuatro etapas: (1) recoleccion de multiples rollouts por tarea (razonamiento, llamadas a herramientas y respuesta final), cada uno con hash SHA-256 para deduplicacion y versionado; (2) verificacion mediante una compuerta determinista que clasifica cada rollout en VERIFIED_GOLD, VERIFIED_SILVER o REJECTED y firma el veredicto en una cadena de hashes manipulable-evidentemente con Ed25519 y SHA-256; (3) entrenamiento supervisado con las trazas gold y construccion de datos DPO a partir de pares gold-vs-rejected sobre el mismo prompt; (4) destilacion de un especialista verificado hacia un estudiante mas compacto, con una segunda pasada de la compuerta sobre las salidas del estudiante para detectar colapso por regresion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF tradicional.

## Capacidades

- Generacion de texto y conversacion con pipeline text-generation.
- Revision de codigo: lectura de cambios y emision de un veredicto potencialmente firmado.
- Razonamiento encadenado y llamadas a herramientas durante la generacion, segun el metodo de recoleccion descrito (reasoning + tool calls + respuesta final).
- Entrenamiento con datos DPO, lo que le permite distinguir respuestas correctas de incorrectas sobre un mismo prompt.
- Capacidad multilingue: no disponible (no se enumeran idiomas soportados).
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento tipo thinking: no disponible.

## Casos de uso

- Revision automatizada de pull requests: el modelo recibe un diff y emite un veredicto sobre el cambio. Encaja porque su entrenamiento se orienta explicitamente a la tarea de code review y el adaptador es ligero.
- Auditoria de pipelines de IA: el repositorio incluye una cadena de verificacion firmada, de modo que puede comprobarse que los datos de entrenamiento pasaron por la compuerta AgentProof antes de usarse.
- Revision previa en CI/CD: puede integrarse como paso de facto antes de aprobar un merge, aprovechando su tamano reducido y licencia MIT para uso comercial.
- Analisis de calidad de codigo generado por otros modelos: el modelo puede actuar como revisor independiente de salidas de un modelo generador, si se anade la capa de firma descrita en la model card.
- Educacion y formacion en revision de codigo: al poder ejecutarse en local y por su licencia MIT, puede desplegarse en entornos de aprendizaje sin coste de API.
- Investigacion sobre destilacion verificable: el pipeline `distillation/` y el script `review_sign.py` sirven como referencia reproducible para estudios sobre entrenamiento auditable con LoRA y DPO.
- Prototipado de agentes que revisan cambios de forma iterativa: combina tool calling y generacion de veredictos, util en flujos de agente multi-paso donde cada paso debe quedar registrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base Qwen2.5-Coder-3B-Instruct es de 3.000 millones de parametros; el adaptador que se distribuye ocupa aproximadamente 0,2 GB en el repositorio.
- GPU recomendadas: no especificadas en la informacion proporcionada.
- Capacidad de ejecucion en GPU de consumo: no determinada; el modelo base de 3B es compatible con GPU de consumo en cuantizacion, pero el repositorio no detalla VRAM ni precision.
- Opciones de despliegue: la model card cita llama.cpp, vLLM y transformers; el repositorio incluye exportacion GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ocean Blue Reviewer 3B — 109 | Adaptador LoRA sobre Qwen2.5-Coder-3B-Instruct | No disponible | MIT (adaptador); Apache-2.0 (base) | PEFT safetensors, GGUF | Revision de codigo con cadena de verificacion firmada |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible en la informacion | Apache-2.0 | safetensors, GGUF | Modelo base; no especializado en revision ni con auditoria de entrenamiento |
| Otros modelos de revision de codigo de ~3B | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion para comparar |

El principal diferencial frente al modelo base no es la capacidad bruta (no hay benchmarks publicados), sino la especializacion en code review y la inclusion de una cadena de verificacion auditable del entrenamiento.

## Limitaciones y advertencias

- No se publican resultados de benchmarks; no hay evidencia cuantitativa del rendimiento frente al modelo base ni frente a alternativas.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que dificulta valorar su adopcion.
- La cadena de verificacion y la firma attestan que un revisor independiente leyo y aprobo un cambio, no que el veredicto sea correcto; la propia model card lo advierte.
- Los idiomas soportados no estan declarados; no debe asumirse cobertura multilingue.
- El modelo es un adaptador LoRA: requiere cargar el modelo base Qwen2.5-Coder-3B-Instruct con su propia licencia (Apache-2.0) y su propio hardware.
- Riesgo de alucinacion no evaluado en la informacion disponible; en tareas de revision de codigo conviene acompanar el veredicto con pruebas deterministas.
- La longitud de contexto no esta especificada; no se debe asumir un valor concreto sin consultar la configuracion del modelo base.
- La licencia MIT aplica al adaptador; el uso comercial del modelo base debe cumplir su licencia correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-reviewer-3b-109
- Substrato de prueba (AgentProof): https://agentproofchain.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
