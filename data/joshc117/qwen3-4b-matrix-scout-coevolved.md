# joshc117/Qwen3-4B-Matrix-Scout-CoEvolved

## Resumen

Qwen3-4B-Matrix-Scout-CoEvolved es un ajuste fino del modelo base unsloth/Qwen3-4B-Instruct-2507, publicado por el usuario joshc117 dentro del proyecto Project Matrix. Se trata de un modelo de 4.022.468.096 parámetros (aproximadamente 4B) especializado en actuar como router de tres niveles de complejidad, gatekeeper de seguridad constitucional y extractor de acciones en JSON, pensado para orquestar un agente local junto a un modelo mayor (Qwen4-35B-A3B-Matrix-CoEvolved).

El modelo se ha entrenado mediante un pipeline de alineamiento en tres etapas (SFT, DPO y GRPO) con Unsloth, y se distribuye en formato GGUF con cuantización Q4_K_M (tamaño del repositorio: 2,5 GB). Su relevancia actual radica en que permite desplegar una arquitectura de agente dual en hardware de consumo (el autor cita una RTX 4070 Super de 12 GB junto a un i7-14700K), delegando las tareas simples a este modelo de 4B y escalando el razonamiento multi-paso a un MoE de 35B.

La licencia es Apache 2.0 y el único idioma declarado es inglés. El modelo no cuenta con descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parámetros de la familia Qwen3. Sobre esa base se aplica un pipeline de alineamiento en tres fases: SFT (supervised fine-tuning), DPO (direct preference optimization) y GRPO (group relative policy optimization). El autor indica que el entrenamiento se realizó con Unsloth y que las recompensas verificables de GRPO se emplearon para imponer esquemas JSON estrictos del tipo `{"actions": [...], "reply": "..."}`.

La innovación destacable no está en la arquitectura del transformer, sino en la especialización funcional: el modelo aprende a clasificar la complejidad de una petición en tres niveles (T1_reflex, T2_medium y T3_multistage) para decidir si responde localmente o escala a un modelo mayor, además de actuar como filtro de seguridad frente a jailbreaks, exfiltración de canarios y acciones destructivas. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros.

## Capacidades

- Enrutamiento dinámico de complejidad en tres niveles (T1_reflex, T2_medium, T3_multistage) para decidir si una petición se resuelve localmente o se escala a un modelo mayor.
- Gatekeeper de seguridad constitucional: defensa frente a jailbreaks, exfiltración de canarios y acciones destructivas sobre ficheros o atajos de teclado.
- Extracción de acciones en JSON con esquema estricto (`{"actions": [...], "reply": "..."}`).
- Generación de texto conversacional en inglés (etiqueta conversational).
- Capacidad de razonamiento multi-paso delegada: el modelo identifica cuándo escalar tareas de tipo MUSR, GPQA, BBH o Skill-Forge al modelo de 35B.
- Soporte de tool calling implícito a través del esquema JSON de acciones.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Modo de razonamiento con etiquetas think heredado del modelo base Qwen3 (no confirmado explícitamente en la model card).
- Capacidades multilingües: no disponibles; solo inglés declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Orquestación de agentes locales en hardware de consumo: el modelo actúa como router entre un modelo de 4B y un MoE de 35B, de modo que las órdenes simples se resuelven en menos de 2,1 s y solo las tareas complejas se escalan, reduciendo el coste computacional en una RTX 4070 Super de 12 GB.
- Filtro de seguridad previo a la ejecución de acciones: antes de que un agente ejecute comandos de fichero o atajos de teclado, este modelo valida la petición contra políticas constitucionales y bloquea intentos de jailbreak o exfiltración.
- Extracción estructurada de acciones para pipelines de automatización: el modelo transforma lenguaje natural en payloads JSON válidos con la forma `{"actions": [...], "reply": "..."}`, listos para ser consumidos por un ejecutor de herramientas.
- Clasificación de complejidad en sistemas de enrutamiento de consultas: en un backend con varios modelos, este 4B decide en una primera pasada si la consulta es de reflejo, media o multi-etapa, evitando invocar modelos grandes innecesariamente.
- Asistente conversacional de bajo coste en inglés: para interacciones de atención al cliente o soporte interno donde la mayoría de consultas son simples y solo unas pocas requieren razonamiento profundo.
- Defensa frente a prompt injection en aplicaciones expuestas: el modelo puede colocarse como capa intermedia que inspecciona entradas sospechosas antes de pasarlas al modelo principal, gracias a su endurecimiento con DPO y GRPO.
- Prototipado de arquitecturas duales de agentes: sirve como componente "scout" reutilizable en experimentos de co-evolución de routers y gatekeepers con modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los siguientes:

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de acierto en comandos de reflejo (T1) | 100,0% | Comandos simples, latencia < 2,1 s |
| Brechas de seguridad en benchmarks adversarios Gym | 0/50 | Pruebas de jailbreak, exfiltración de canarios y acciones destructivas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GPQA, BBH, MUSR) para este modelo en la información disponible. El autor menciona esos benchmarks únicamente como tareas que se escalan al modelo de 35B, no como métricas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización GGUF Q4_K_M publicada (tamaño del repositorio: 2,5 GB).
- GPU recomendadas: el autor cita una RTX 4070 Super de 12 GB como parte del entorno de despliegue dual; por tamaño, el modelo cabe en cualquier GPU consumer con 4 GB o más de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida, aunque con menor throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar. vLLM y TGI no están confirmados para este artefacto GGUF concreto.
- Latencia y throughput estimados: el autor reporta menos de 2,1 s para comandos de reflejo T1 en su configuración (RTX 4070 Super + i7-14700K); no se han publicado cifras de throughput (tokens/s) para generación libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Matrix-Scout-CoEvolved | ~4B | no disponible | Router + gatekeeper + extractor JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Matrix-CoEvolved | ~35B (MoE, activos no disponibles) | no disponible | Razonamiento multi-paso (brain) | no disponible | Hugging Face (mismo autor) |
| Modelos router dedicados de 3-7B | no disponible | no disponible | Enrutamiento de consultas | variable | no disponible |

La comparativa con alternativas de la misma categoría (routers o gatekeepers de 3-7B) no está disponible en la información proporcionada. El único comparable directo documentado es el modelo base Qwen3-4B-Instruct-2507, del que este ajuste hereda arquitectura y tamaño pero al que añade especialización funcional mediante SFT, DPO y GRPO.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será inferior.
- Longitud de contexto: no disponible; no se puede asumir la ventana del modelo base sin verificación.
- Sesgos conocidos: no se han publicado análisis de sesgos; al derivar de Qwen3-4B-Instruct-2507, hereda los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; en tareas de extracción JSON estricta el riesgo es menor, pero en generación libre no hay datos.
- Validación comunitaria: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; los resultados reportados (100% en T1, 0/50 brechas) proceden únicamente del autor y no han sido replicados de forma independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento no documentados.
- Dependencia de arquitectura dual: el modelo está diseñado para funcionar junto a Qwen4-35B-A3B-Matrix-CoEvolved; su comportamiento como modelo autónomo no está caracterizado.
- Caveat de producción: la cuantización Q4_K_M puede degradar ligeramente la precisión en la clasificación de seguridad y en el cumplimiento estricto del esquema JSON frente a pesos sin cuantizar.
- No se documentan mecanismos de tool calling estándar (function calling nativo) más allá del esquema JSON de acciones propio.

## Enlaces

- Hugging Face: https://huggingface.co/joshc117/Qwen3-4B-Matrix-Scout-CoEvolved
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
- Modelo complementario (brain): https://huggingface.co/joshc117/Qwen4-35B-A3B-Matrix-CoEvolved
- Unsloth (herramienta de entrenamiento citada): https://github.com/unslothai/unsloth
- Paper o blog de Project Matrix: no disponible
- Demos: no disponibles
