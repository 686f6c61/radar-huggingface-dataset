# JuneoAI/Laplace-1-Atlas

## Resumen

Laplace-1-Atlas es un modelo de decisión causal-intervencional desarrollado por JuneoAI (Juneo Lab), construido como un ajuste fino supervisado del modelo Qwen3.8-27B. Su propósito no es la generación de texto generalista, sino predecir las consecuencias de acciones dentro de contextos organizativos: a quién asignar una tarea, quién debe ver cierta información, si una acción debe ejecutarse de forma autónoma o si un resultado cumple los criterios de aceptación. El modelo se presenta como el buque insignia de la familia Laplace-1, que incluye también una variante de 4,1B de parámetros (Laplace-1-Vector) orientada a despliegue en el borde.

Con 27.356.728.560 parámetros totales y pesos completos en BF16 (repositorio de 54,7 GB), Laplace-1-Atlas se distribuye bajo licencia Apache-2.0 sin acceso restringido ni adaptadores adicionales. Su innovación central es tratar una decisión como un único paso hacia delante: dado un estado, una pregunta y un conjunto de candidatos, el modelo devuelve una distribución de probabilidad sobre exactamente esos candidatos leyendo los logits del siguiente token, sin muestreo ni parseo posterior.

El modelo se entrena exclusivamente con datos sintéticos generados por Decision Forge, un pipeline que compila políticas organizativas y traza cada etiqueta hasta la regla que la origina. Esta aproximación busca cubrir el hueco de los datos observacionales, que nunca registran lo que una acción *causó* dentro de una organización. Es relevante ahora porque aborda el problema de confianza y seguridad en sistemas multiagente (MCP, A2A) donde los agentes actúan sin prever las consecuencias de sus acciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B, tag `qwen3_5`) |
| Parámetros totales | 27.356.728.560 (27,4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 completo, tokenizer incluido) |

## Arquitectura y entrenamiento

Laplace-1-Atlas parte de la arquitectura transformer de Qwen3.8-27B (etiquetada como `qwen3_5` en los tags del repositorio) y se ajusta mediante fine-tuning supervisado sobre el corpus Decision Forge. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El modelo base se identifica tanto como `base_model:Qwen/Qwen3.8-27B` como `base_model:finetune:Qwen/Qwen3.8-27B`, lo que confirma la naturaleza de ajuste fino.

La innovación técnica distintiva es el mecanismo de puntuación de candidatos: el modelo recibe un estado organizativo, una pregunta y una lista cerrada de candidatos, y emite una distribución sobre esos candidatos en un solo forward pass leyendo los logits del siguiente token. Esto elimina la necesidad de muestreo estocástico y de parseo de la salida, lo que aporta determinismo y reduce la latencia en la toma de decisiones. El segundo primitivo de inferencia es la predicción de resultados: dados los reglas explícitas del entorno, el contexto y una acción, el modelo genera la siguiente observación, permitiendo ver la consecuencia antes de ejecutar. El entrenamiento se apoya en etiquetas reanudadas desde reglas y trazadas hasta su fuente, lo que busca reducir el sesgo de datos observacionales.

## Capacidades

- Puntuación de candidatos (candidate scoring): devuelve una distribución de probabilidad sobre un conjunto cerrado de opciones en un único forward pass, útil para enrutamiento, control de acceso, escalado y selección de siguiente acción.
- Predicción de resultados (outcome prediction): genera la siguiente observación dado un estado, reglas de entorno y una acción, permitiendo evaluar consecuencias antes de actuar.
- Toma de decisiones organizativas en cuatro ejes: asignación de trabajo, compartición de información, decisión de actuar y evaluación de resultados.
- Razonamiento causal-intervencional: modela la distribución p(s' | do(a), s, C) bajo una cadena de autoridad C.
- Soporte multimodal de entrada: el pipeline declarado es `image-text-to-text`, lo que indica capacidad de procesar entradas de imagen y texto.
- Integración con agentes: tags de `agents`, `agent-safety` y compatibilidad con endpoints (`endpoints_compatible`), orientado a sistemas multiagente con MCP y A2A.
- Generación de texto conversacional: pipeline `text-generation` y tag `conversational`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente en la información disponible, aunque el enfoque de agentes lo sugiere.

## Casos de uso

- Enrutamiento de tareas y asignación de trabajo: dado un nuevo lead de ventas, el modelo puntúa candidatos y recomienda las tres personas mejor situadas para seguirlo, leyendo la distribución sobre los candidatos en un solo paso.
- Control de acceso a información: el modelo decide qué roles pueden ver datos sensibles de un cliente, usando la puntuación de candidatos sobre el conjunto de roles y la cadena de autoridad como contexto.
- Automatización de acciones con escalado: despachar una orden de reparación de forma autónoma o enviar un contrato por encima del límite a su propietario, aplicando el primitivo de decisión actuar/ajustar/preguntar.
- Evaluación de entregables: comprobar un resultado contra sus criterios de aceptación antes de la firma, usando la predicción de resultados para verificar el cumplimiento.
- Seguridad de agentes en producción: predecir la consecuencia de una acción de un agente antes de ejecutarla, integrándose en pipelines con MCP o A2A para bloquear acciones de alto riesgo.
- Simulación de políticas organizativas: usar el primitivo de outcome prediction para simular el efecto de cambios en reglas internas antes de aplicarlos, con etiquetas trazables a la política de origen.
- Despliegue en servidores de organización y nube privada: el tamaño de 27,4B y los pesos BF16 completos lo sitúan en el rol de modelo insignia para infraestructura propia, según la propia model card.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| TrustDecision | 89,4% | +5,4 puntos sobre el siguiente mejor modelo; +10,7 sobre Jev 1.14 |
| AgentDecisionBench L2 *common* | 95,6% | — |
| AgentDecisionBench L2 *shift* | 95,5% | — |
| Conjunto de 9 benchmarks de decisión | Primero en 7 de 9 (empates contados) | Frente a modelos de OpenAI, Perplexity, Cloudflare, TypeSafe, ByteDance y Alibaba |
| Conjunto de 9 benchmarks de decisión | Por delante de Jev 1.14 en 8 de 9 | — |
| Conjunto de 9 benchmarks de decisión | Por delante de Decider v1.2 (Perplexity) en 7 de 9 | — |

No se han publicado en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPU de menor capacidad con tensor parallelism (por ejemplo, 2× RTX 4090 de 24 GB no bastan para BF16; requeriría cuantización).
- Cabe en consumer GPU: no en BF16; con cuantización a 4 bits podría aproximarse a unos 14-16 GB de pesos, lo que permitiría RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se documentan cuantizaciones oficiales publicadas.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se confirman en la información disponible.
- Latencia y throughput: no disponibles. La model card destaca que una decisión se resuelve en un único forward pass, lo que reduce la latencia frente a esquemas de muestreo y parseo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laplace-1-Atlas | 27,4B | no disponible | Decisión causal-intervencional | Apache-2.0 | Pesos abiertos en HF |
| Laplace-1-Vector | 4,1B | no disponible | Decisión en el borde | no disponible | Pesos abiertos en HF |
| Jev 1.14 | no disponible | no disponible | Decisión | no disponible | Referenciado en benchmarks |
| Decider v1.2 (Perplexity) | no disponible | no disponible | Decisión | no disponible | Referenciado en benchmarks |

Los modelos comparables citados en la model card (Jev 1.14, Decider v1.2, y modelos de OpenAI, Cloudflare, TypeSafe, ByteDance y Alibaba) no exponen en la información disponible sus parámetros, contexto ni licencia, por lo que la comparación cuantitativa se limita a los resultados de benchmarks de decisión.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el entrenamiento sobre datos sintéticos de Decision Forge podría introducir sesgos derivados de las políticas organizativas de origen.
- Riesgo de alucinación: el modelo genera la siguiente observación en outcome prediction, por lo que podría producir consecuencias plausibles pero incorrectas si las reglas del entorno son incompletas o ambiguas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide evaluar su idoneidad para conversaciones largas o entornos multilingües.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat para producción: el modelo está especializado en decisiones organizativas y no es un modelo generalista; su uso fuera de ese dominio (generación abierta, código, matemáticas) no está validado.
- Dependencia del pipeline Decision Forge: la calidad de las etiquetas depende de la compilación de políticas, y no se documenta el proceso de validación humana de las mismas.
- Datos de benchmarks limitados a dominios de decisión; no hay evidencia publicada de rendimiento en tareas generalistas.

## Enlaces

- Hugging Face: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Modelo hermano Laplace-1-Vector: https://huggingface.co/JuneoAI/Laplace-1-Vector
- Repositorio Decision Forge: https://github.com/Juneo-Lab/decision-forge
- Licencia: https://huggingface.co/JuneoAI/Laplace-1-Atlas/blob/main/LICENSE
- Contacto: business@juneo.ai
