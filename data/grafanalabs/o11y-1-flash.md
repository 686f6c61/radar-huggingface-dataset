# grafanalabs/o11y-1-flash

## Resumen

O11y-1 Flash es un modelo vision-lenguaje de 27.781 millones de parámetros desarrollado por Grafana Labs mediante ajuste fino supervisado (LoRA) sobre Qwen3.8-27B. Su propósito es especializar un modelo generalista en tareas de observabilidad: creación y modificación de dashboards, escritura de consultas, investigación de incidentes y análisis de telemetría (métricas, logs y trazas) dentro de flujos agénticos multi-paso. Está diseñado para operar emparejado con el servidor MCP de Grafana, que expone herramientas de acceso al ecosistema de observabilidad.

El modelo se entrena sobre 11.976 ejemplos sintéticos de turnos de asistente extraídos de sesiones completas de Grafana Assistant, con 408 ejemplos que incluyen entrada de imagen. Conserva las capacidades de razonamiento e instrucciones del modelo base (79 en IFBench, 30,2 en HLE) y mejora sustancialmente el rendimiento específico de observabilidad: 81,3% Pass^3 en o11y-bench 1.1 frente al 64,1% del Qwen3.8-27B base.

La relevancia actual radica en que demuestra que un ajuste LoRA ligero, con solo 499 actualizaciones de optimizador sobre proyecciones de atención, puede convertir un VLM generalista en un agente de dominio sin degradar sus capacidades generales. Se distribuye en BF16 bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.8-27B, con atención completa y Gated DeltaNet) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer vision-lenguaje que combina capas de atención completa con capas Gated DeltaNet (atención lineal). El ajuste fino emplea LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado únicamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atención completa y a `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet. Los componentes de visión y el resto de pesos del modelo base permanecen congelados.

El entrenamiento se ejecutó con Axolotl y DeepSpeed ZeRO-3 (con offload de parámetros a CPU) sobre 6 GPUs NVIDIA B200, con microbatch de 1, acumulación de gradiente de 4 pasos y batch global de 24 ejemplos. Se realizó 1 época y 499 actualizaciones de optimizador con AdamW, learning rate pico de 5×10⁻⁵ y decaimiento coseno con suelo del 5%. La función de pérdida combina entropía cruzada sobre la completación completa con dos términos de regularización KL forward contra el modelo base congelado: 0,05 × KL de prefijo (región de razonamiento y formato) y 0,10 × KL de respuesta (payload de respuesta o llamada a herramienta). El dataset contiene 11.976 ejemplos de entrenamiento y 790 de validación, particionados por escenario completo (65 escenarios retenidos) para evitar fuga de información entre turnos.

## Capacidades

- Generación de texto y razonamiento con modo thinking habilitado (etiquetas think preservadas en los ejemplos de entrenamiento).
- Creación y modificación de dashboards, paneles, visualizaciones, consultas y variables en Grafana.
- Investigación de incidentes usando métricas, logs, trazas y evidencia de dashboards.
- Interpretación de resultados de herramientas en formato texto e imagen (vision-language).
- Selección y ejecución de herramientas en flujos multi-paso (tool calling / function calling).
- Recuperación de errores de herramientas y replanificación.
- Comprensión de definiciones de herramientas, historial de conversación y resultados previos como contexto condicionante.
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Asistente de creación de dashboards: el modelo recibe la definición de herramientas MCP y genera consultas PromQL/LogQL junto con la estructura de paneles, aprovechando su entrenamiento específico en creación de visualizaciones y variables.
- Investigación automatizada de incidentes: dado un contexto de métricas, logs y trazas, el modelo razona multi-paso para identificar la causa raíz y proponer acciones, con capacidad de recuperarse de llamadas fallidas.
- Agente de consulta conversacional sobre telemetría: integrado en un servidor MCP, traduce preguntas en lenguaje natural a consultas ejecutables y presenta resultados interpretados.
- Análisis de capturas y resultados visuales de herramientas: al aceptar entrada de imagen, puede interpretar gráficos o capturas de paneles devueltas por herramientas y razonar sobre ellas.
- Automatización de guardias (on-call): el modelo puede recibir alertas y ejecutar un flujo de triaje con llamadas a herramientas, reduciendo el tiempo de primera respuesta.
- Generación de runbooks y documentación operativa: a partir de sesiones de investigación completas, el modelo puede sintetizar procedimientos paso a paso con las consultas utilizadas.
- Evaluación interna de agentes de observabilidad: sirve como modelo de referencia para comparar configuraciones de agentes contra o11y-bench, dado su rendimiento Pass^3 del 81,3%.

## Benchmarks y rendimiento

| Benchmark | O11y-1 Flash | Qwen3.8-27B (base) |
|---|---|---|
| o11y-bench 1.1 (Pass^3) | 81,3% (52/64) | 64,1% (41/64, mejor configuración publicada) |
| IFBench | 79 | 79,5 |
| HLE | 30,2 | 30,8 |

Según la model card, con el snapshot de la leaderboard del 4 de diciembre de 2026 el modelo se situaría en el puesto 24 global y segundo entre configuraciones de pesos abiertos. Las diferencias en IFBench y HLE se consideran dentro del ruido de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), H100 80 GB, A100 80 GB. Para contexto largo (131.072 tokens) se requiere memoria adicional significativa para la caché KV.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización a 4-8 bits no publicada oficialmente, con posible degradación de las capacidades de visión y tool calling.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O11y-1 Flash | 27,8B | 131.072 | Observabilidad y agentes MCP | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | Generalista vision-lenguaje | no disponible | Hugging Face |
| Alternativas de dominio de observabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en observabilidad con los que comparar directamente. La comparación más fiable es contra su modelo base, donde O11y-1 Flash mejora 17,2 puntos porcentuales en o11y-bench 1.1 manteniendo IFBench y HLE dentro del ruido.

## Limitaciones y advertencias

- El ajuste se limita a 11.976 ejemplos sintéticos generados a partir de evaluaciones internas; puede no generalizar a infraestructuras o configuraciones de Grafana no representadas en el dataset.
- Riesgo de alucinación en consultas, nombres de métricas o paneles inexistentes; se recomienda validación contra la API real antes de aplicar cambios.
- Los componentes de visión permanecen congelados; las capacidades de interpretación de imágenes son las del modelo base, no reforzadas por el ajuste.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés, por lo que el rendimiento en castellano no está verificado.
- Solo se publica checkpoint BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- El modelo está pensado para investigación y desarrollo de agentes de observabilidad; no se documentan garantías para uso en producción crítica sin evaluación adicional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado para confirmar compatibilidad.
- El contexto de entrenamiento es de 131.072 tokens; contextos mayores no están validados.

## Enlaces

- Hugging Face: https://huggingface.co/grafanalabs/o11y-1-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Grafana Assistant: https://grafana.com/products/cloud/ai-assistant/
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
