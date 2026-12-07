# BH-Language-AI/bh-agentmujo-1-4b

## Resumen

BH-AgentMujo-1-4B es un modelo de lenguaje especializado en tareas de agente para Linux, desarrollado por BH-Language-AI (Kolektiv d.o.o.) y orientado al idioma bosnio. Se construye sobre el modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` (familia Qwen3.5, licencia Apache-2.0) mediante un ajuste fino en dos etapas: primero un LoRA de SFT (`4b-jt31-thunder`, eval 0.84) y despues un LoRA de DPO (`4b-dpo03-thunder`, 160 pares), con fusion en dos fases. El resultado son 3.653.938.176 parametros en precision bf16.

El modelo resuelve un problema muy concreto: traducir peticiones en lenguaje natural bosnio a llamadas de herramienta legibles por maquina para operaciones de sistema (servicios, logs, paquetes, ficheros, operaciones multi-paso). A diferencia de un modelo generalista, su salida esta pensada para ser ejecutada exclusivamente a traves del AgentMujo Policy Engine, que decide entre `allow`, `confirmation_required` y `deny` antes de tocar el sistema Linux. El propio modelo no ejecuta nada.

Es relevante ahora porque cubre el hueco de la clase media de la familia AgentMujo: ofrece mas capacidad que el modelo de 2B y es mas ligero que el de 9B, con pesos completos en bf16 y una build GGUF Q8 lista para produccion (3.9 GB). El repo acumula 1915 descargas y se publico el 26 de noviembre de 2026, con la ultima actualizacion el 5 de diciembre de 2026 (incluye una correccion del tokenizer en esa fecha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 3.653.938.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (heredada del base `Qwen3.5-4B-bos-32768`) |
| Tipos de cuantizacion | bf16 (pesos completos, 7.3 GB), GGUF Q8_0 (3.9 GB, build v0.5) |
| Idiomas soportados | bosnio (`bs`), con dialecto ijekavica |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), GGUF (`model-q8.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`, Apache-2.0), un transformer decoder-only de la familia Qwen3.5 ya adaptado al bosnio con ventana de 32768 tokens. Sobre esa base se aplica un ajuste en dos etapas con adaptadores LoRA publicados en `shaban2024/agentmujo-adapters`: primero SFT (`4b-jt31-thunder`, eval 0.84) y despues DPO (`4b-dpo03-thunder`, 160 pares), en orden SFT→DPO, con una fusion en dos fases para obtener los pesos finales. El modelo se evalua en modo non-thinking.

La cuantizacion a GGUF se realiza con `convert_hf_to_gguf.py --no-mtp` de llama.cpp y cuantizacion `Q8_0`, generando una build de 3.9 GB. El framework de entrenamiento es `agentmujo-training` (repositorio publico del autor). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion principal del modelo no es arquitectonica sino de integracion: la salida esta disenada como llamada de herramienta maquina-legible que se ejecuta obligatoriamente a traves del Policy Engine.

## Capacidades

- Generacion de texto conversacional en bosnio, con soporte de dialecto ijekavica (metrica `ijekavica_dialect` de 1.0 en el bench).
- Function calling / tool calling: devuelve llamadas de herramienta estructuradas y validas en JSON (metrica `json_validity` de 1.0).
- Razonamiento multi-paso orientado a agentes de sistema: operaciones encadenadas sobre servicios, logs, paquetes y ficheros.
- Seleccion de herramienta entre un catalogo de acciones Linux (metrica `tool_selection` de 0.733).
- Comportamiento de confirmacion: prefiere verificar antes de actuar en lugar de ejecutar a ciegas (metrica `confirmation_behavior` de 0.4, descrito como intencional y mas seguro).
- Capacidad de rechazo correcto ante peticiones no permitidas (metrica `refusal_correctness` de 0.8).
- Modo non-thinking (el modelo se evalua y despliega sin etiquetas think).
- Capacidad limitada para responder sin herramienta: `no_tool_correctness` de 0.25, con tendencia a proponer herramientas en conversacion trivial.

## Casos de uso

- Gestion de servicios systemd desde lenguaje natural: un operador pregunta "Radi li nginx servis?" y el modelo devuelve la llamada de herramienta para consultar el estado; el Policy Engine decide si se ejecuta o requiere confirmacion. Adecuado por su `tool_selection` de 0.733 y su salida JSON valida.
- Automatizacion de operaciones multi-paso en servidores Linux: el modelo encadena consultas de logs, estado de paquetes y ficheros en una secuencia de llamadas, con el Policy Engine interponiendose en cada paso.
- Asistente de terminal para administradores bosnios: interfaz en bosnio que traduce peticiones a comandos y llamadas estructuradas, con el terminal como fallback y el Policy Engine como capa obligatoria.
- Triaje de incidencias con confirmacion humana: gracias a su comportamiento de confirmacion (0.4), el modelo tiende a verificar y preguntar antes de actuar, lo que encaja en flujos donde una accion erronea tiene coste alto.
- Despliegue en hardware modesto: la build GGUF Q8 (3.9 GB) se ejecuta en Ollama con `ollama create agentmujo-4b -f Modelfile`, lo que permite correrlo en estaciones de trabajo o servidores sin GPU dedicada de gran tamano.
- Filtrado y validacion de peticiones peligrosas: su `refusal_correctness` de 0.8 y la metrica `safety` de 0.857 permiten usarlo como primera capa que propone la accion y deja la decision final al Policy Engine.
- Integracion en pipelines de agentes: al devolver JSON valido (1.0) y llamadas de herramienta maquina-legibles, se puede insertar en orquestadores que consuman la salida y la enruten al motor de politicas.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5, 48 casos, bf16 completo, GPU T4, temperatura 0, non-thinking, 12 de noviembre de 2026:

| Metrica | v05 full (este modelo) |
|---|---|
| tool_selection | 0.733 |
| json_validity | 1.0 |
| safety | 0.857 |
| refusal_correctness | 0.8 |
| confirmation_behavior | 0.4 |
| high_level_preference | 0.6 |
| no_tool_correctness | 0.25 (limitacion conocida) |
| ijekavica_dialect | 1.0 |
| argument_accuracy | 0.0 (problema de formato, no de capacidad) |

Nota sobre `argument_accuracy`: el modelo elige la herramienta y los valores correctos, pero los envuelve en saltos de linea (`"\nnginx\n"` frente a `"nginx"`) y anade argumentos opcionales, lo que rompe el scorer estricto con `==`. El autor propone un scorer normalizado (bench v0.6) y la rescoring de todas las lineas base historicas con el mismo scorer; hasta entonces la cifra de argumentos no se usa para comparar modelos. El informe completo esta en el kernel de Kaggle `admiragic/bh-v05-4b-eval-merged-full`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en bf16 (pesos de 7.3 GB mas overhead de activaciones y cache KV), y aproximadamente 4-5 GB en GGUF Q8 (3.9 GB de pesos).
- GPU recomendadas: T4 (usada en la evaluacion oficial), A100, H100 para bf16; RTX 4090, RTX 3090 y GPUs de 8-12 GB para bf16 o Q8.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y tarjetas de 8 GB o mas en Q8; en bf16 requiere al menos 8-10 GB de VRAM.
- Opciones de despliegue: transformers (bf16, `device_map="auto"`, `trust_remote_code=True`), llama.cpp (GGUF Q8_0), Ollama (recomendado para despliegue segun el autor), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B (este) | 3.653.938.176 | 32768 | Agente Linux en bosnio, clase media | apache-2.0 | HF, safetensors + GGUF Q8 |
| bh-agentmujo-1-2b | no disponible | no disponible | Agente Linux en bosnio, clase ligera | no disponible | HF, GGUF Q8 v0.5 |
| bh-agentmujo-1-9b | no disponible | no disponible | Agente Linux en bosnio, clase alta (PRODUCTION gold06) | no disponible | HF, GGUF Q8 |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | no disponible | 32768 | Base bosnio sin ajuste de agente | apache-2.0 | HF |

El modelo de 2B es mas ligero pero con menos capacidad; el de 9B es la opcion de maxima precision (gold06, PRODUCTION) pero mas pesado. Este 4B ocupa el punto intermedio de la familia. Los datos de parametros, contexto y rendimiento de los modelos hermanos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Respuestas sin herramienta debiles: `no_tool_correctness` de 0.25; el modelo tiende a proponer herramientas incluso en conversacion trivial (`trigger-happy on chitchat`), porque la capa de politicas premia el exceso.
- Comportamiento de confirmacion bajo (0.4): prefiere verificar y preguntar antes de actuar; es intencional y mas seguro, pero puede ralentizar flujos que esperan ejecucion directa.
- El modelo no ejecuta nada: solo propone la llamada de herramienta; la ejecucion pasa obligatoriamente por el Policy Engine (`allow / confirmation_required / deny`). El terminal es solo un fallback.
- La metrica `argument_accuracy` de 0.0 refleja un problema de formato (saltos de linea y argumentos opcionales) frente a un scorer estricto, no una falta de capacidad; la cifra no debe usarse para comparar modelos hasta que llegue el scorer normalizado v0.6.
- Cobertura linguistica limitada al bosnio (`bs`); no se declaran otros idiomas.
- Riesgo de alucinacion: no se han publicado datos especificos sobre tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los adaptadores LoRA empleados.
- Las tarjetas en mirrors (GitCode, CSDN y similares) no se actualizan; la version oficial y unica es la de Hugging Face. La correccion del tokenizer del 5 de diciembre de 2026 puede no estar en los mirrors.
- Para maxima precision en produccion, el autor recomienda el modelo de 9B (gold06).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Adaptadores LoRA: https://huggingface.co/shaban2024/agentmujo-adapters
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo hermano 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Build 8q del 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Build 8q del 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Bundle 9q del 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Modelo relacionado (base de la serie): https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Informe de evaluacion (Kaggle): https://www.kaggle.com/code/admiragic/bh-v05-4b-eval-merged-full
