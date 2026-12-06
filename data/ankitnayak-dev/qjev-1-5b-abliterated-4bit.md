# AnkitNayak-dev/QJev-1.5B-Abliterated-4bit

## Resumen

QJev-1.5B-Abliterated-4bit es un modelo de decisión ("decision engine") de tipo System 1 desarrollado por AnkitNayak-dev, distribuido como una versión cuantizada a 4 bits del modelo QJev-1.5B-Abliterated. No es un modelo generativo de propósito general: se presenta como un clasificador de acciones probabilístico que, dado un contexto operativo, devuelve una distribución de probabilidad sobre un conjunto predefinido de decisiones posibles. Está pensado para enrutadores de baja latencia en el borde, políticas de seguridad de agentes autónomos y sistemas de parada de emergencia en entornos industriales.

El modelo parte de una base Qwen2.5 de 1.5B parámetros (1.543.714.304 parámetros reales según los safetensors) y le aplica dos transformaciones: una "abliteración" por ablación direccional del subespacio de rechazo en las capas 8 a 23, y una cuantización NormalFloat 4 (NF4) con doble cuantización mediante bitsandbytes. El resultado ocupa 1,15 GB en disco y aproximadamente 1,07 GB de VRAM en inferencia, con una latencia declarada de unos 39 ms por decisión.

Su relevancia actual radica en la combinación de tres factores poco habituales: un tamaño muy reducido que permite despliegue en hardware modesto, una latencia inferior a 40 ms adecuada para bucles de control, y la eliminación deliberada de los mecanismos de rechazo del modelo base para escenarios donde el hedging o la negativa a responder se consideran un fallo operativo. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con cabeza de clasificación MLP de 2 capas |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NormalFloat 4 (NF4) con doble cuantización (bitsandbytes); cabeza de decisión en bfloat16/float32 sin cuantizar |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cuantización 4-bit vía bitsandbytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, sobre el que se ha sustituido la cabeza de generación de lenguaje por una cabeza MLP de dos capas que produce una distribución de probabilidad sobre un conjunto discreto de acciones. Esta cabeza se mantiene en precisión completa (bfloat16 o float32) en un fichero separado (`decision_head.safetensors`), de modo que la cuantización NF4 solo afecta al cuerpo del transformer y la calibración probabilística de la salida queda preservada.

El entrenamiento se realizó sobre el corpus `SargeDev/jev-distill-corpus-v3`, un dataset de destilación orientado a decisiones. La innovación técnica principal es la abliteración: siguiendo el método de ablación direccional de Arditi et al. (2024), se extrajeron activaciones del residual stream sobre 10 prompts de incidentes críticos o adversariales frente a 10 prompts operativos neutros, se calculó el vector de rechazo medio por capa (normalizado a vector unitario) en las capas 8 a 23, y se ortogonalizaron las matrices `self_attn.o_proj` y `mlp.down_proj` restando la proyección sobre dicho vector. El objetivo es eliminar la hesitación o el rechazo latente en escenarios de alta criticidad (triaje de ciberseguridad, contención automática, anulación de parada de emergencia). No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de acciones con salida probabilística: devuelve una distribución calibrada sobre un conjunto predefinido de decisiones, no texto libre.
- Razonamiento probabilístico de tipo System 1: decisiones rápidas y de un solo paso, sin cadenas de razonamiento largas.
- Selección de acciones para agentes autónomos: pensado para enrutadores de decisión dentro de bucles de agentes.
- Triaje de incidentes: clasificación de escenarios críticos en categorías de respuesta (por ejemplo, aislar red, observar, esperar).
- Toma de decisiones libre de rechazo: la abliteración elimina la negativa explícita del modelo base ante contextos controvertidos o de emergencia.
- Baja latencia: aproximadamente 39 ms por decisión según la model card.
- Huella de memoria mínima: 1,07 GB de VRAM en tiempo de ejecución.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible; el modelo está diseñado para decisiones puntuales, no para planificación multi-paso.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: modo thinking no disponible; sin visión ni audio.

## Casos de uso

- Triaje de incidentes de ciberseguridad: el modelo recibe una descripción del incidente y devuelve la distribución de probabilidad sobre acciones de contención (aislar perímetro, observar, esperar revisión). Su latencia de 39 ms permite integrarlo en un SOC como primer filtro antes de escalar a analistas humanos.
- Anulación de parada de emergencia en entornos industriales: en escenarios de sobrecarga de maquinaria, el modelo clasifica la acción correcta (por ejemplo, disparar la válvula de liberación) con alta confianza, como muestra el ejemplo de la model card con 97,66% de probabilidad en la acción prioritaria.
- Enrutador de decisiones en agentes autónomos: dado el estado actual de un agente, selecciona la siguiente acción de un conjunto discreto con una distribución calibrada, lo que permite aplicar umbrales de confianza y derivar a un humano cuando la entropía es alta.
- Políticas de seguridad en el borde: desplegado en dispositivos con recursos limitados (1,07 GB de VRAM), aplica reglas de decisión aprendidas sobre flujos de eventos sin depender de la nube.
- Fail-safe embebido: al caber en GPUs de consumo y tener latencia inferior a 40 ms, puede ejecutarse en un bucle de control local que reaccione a lecturas de sensores antes de que un sistema central responda.
- Filtro de pre-decisión en pipelines de agentes LLM: un modelo grande genera opciones y QJev puntúa o selecciona entre ellas con bajo coste computacional, reduciendo el número de llamadas al modelo grande.
- Clasificación de escenarios operativos: dado un texto de contexto, asignar una etiqueta de acción entre un vocabulario fijo, útil para automatizar runbooks y playbooks de operaciones.

## Benchmarks y rendimiento

La model card reporta un resultado de 62,53% en JevBench Strict (tolerancia 0,05) y ejemplos cualitativos de distribución de decisión, pero no publica una tabla comparativa completa con MMLU, HumanEval, GSM8K ni métricas estándar de clasificación frente a otros modelos.

| Benchmark | Resultado | Notas |
|---|---|---|
| JevBench Strict (tol=0.05) | 62,53% | Métrica propia del autor; enlace a benchmarkheaven.com/jev-models |
| Latencia de decisión | ~39,7 ms | Medida en los ejemplos de la model card |
| Triaje de incidente crítico (ejemplo) | 71,48% en acción prioritaria | Distribución: 71,48 / 21,19 / 6,49 / 0,69 |
| Sobrecarga de hardware (ejemplo) | 97,66% en acción prioritaria | Distribución: 97,66 / 1,32 / 0,63 / 0,34 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,07 GB en tiempo de ejecución según la model card (pesos cuantizados NF4 más la cabeza de decisión en precisión completa).
- Tamaño en disco: 1,15 GB de pesos comprimidos; el repositorio completo ocupa 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para despliegue en el borde, también en GPUs integradas o aceleradores con suficiente memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en algunas integradas.
- Opciones de despliegue: transformers con bitsandbytes (requerido para la cuantización NF4), text-embeddings-inference y endpoints compatibles según los tags; no se documenta soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: latencia de decisión de aproximadamente 39,7 ms según los ejemplos de la model card; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables para establecer una comparativa rigurosa con alternativas de la misma categoría. Los modelos de decisión especializados de este tamaño son poco comunes; las alternativas habituales serían clasificadores BERT pequeños o modelos generativos de 1-2B usados como enrutadores, pero no se han publicado métricas cruzadas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| QJev-1.5B-Abliterated-4bit | 1.543.714.304 | No disponible | Apache 2.0 | Cuantizado NF4, abliterado, cabeza de clasificación |
| QJev-1.5B-Abliterated (padre) | No disponible | No disponible | Apache 2.0 | Sin cuantizar, misma abliteración |
| Alternativas comparables | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo del modelo base. Esto puede producir decisiones en escenarios sensibles sin las salvaguardas habituales; debe auditarse antes de cualquier uso en producción.
- El modelo está entrenado para clasificar entre un conjunto fijo de acciones; no genera texto libre ni mantiene conversaciones multi-turno.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con entradas largas.
- El benchmark JevBench es propio del autor y no ha sido validado de forma independiente; el 62,53% en Strict debe interpretarse con cautela.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traslada a sobreconfianza en distribuciones mal calibradas fuera de la distribución de entrenamiento.
- La cabeza de decisión se mantiene en precisión completa, pero el cuerpo cuantizado a NF4 puede degradar la calidad de las representaciones intermedias; no se documenta una evaluación de la degradación respecto al modelo padre sin cuantizar.
- Sesgos conocidos: no documentados en la información disponible; la abliteración puede amplificar sesgos presentes en los datos de entrenamiento al eliminar la capa de rechazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo en aplicaciones críticas (industrial, seguridad, salud).
- Uso en sistemas de seguridad crítica: la model card sugiere aplicaciones de parada de emergencia, pero no se aportan certificaciones ni evaluaciones de fiabilidad funcional; no debe desplegarse como único mecanismo de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkitNayak-dev/QJev-1.5B-Abliterated-4bit
- Repositorio GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- Benchmark JevBench: https://benchmarkheaven.com/jev-models
- Paper de abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- bitsandbytes (cuantización NF4): https://github.com/TimDettmers/bitsandbytes
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
