# 1f/dual-axis

## Resumen

DualAxisRM es un modelo de recompensa generativo desarrollado por el autor 1f, construido sobre el componente Thinker de Qwen2.5-Omni-7B. Su propósito es evaluar diálogos hablados en modalidad full-duplex, juzgando simultáneamente dos ejes: la relevancia de la respuesta (si el asistente atiende la intención del usuario, incorpora correcciones y mantiene coherencia con turnos previos) y la fluidez interactiva (cómo gestiona pausas, solapamientos, interrupciones y respuestas breves de escucha).

El modelo explica cada juicio por separado y devuelve una recompensa binaria final: obtiene 1 solo si ambos ejes superan la evaluación, y 0 si hay un error significativo en cualquiera de ellos. Esto lo hace relevante para el entrenamiento con RL de sistemas de diálogo hablado, un área donde los modelos de recompensa tradicionales suelen ignorar la dimensión temporal del turno de palabra.

Cuenta con 8.931.813.888 parámetros (aproximadamente 8,9 mil millones), un tamaño de repositorio de 17,9 GB en formato safetensors y está asociado a un paper aceptado en ACL 2026. El checkpoint fue publicado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en el componente Thinker de Qwen2.5-Omni-7B |
| Parametros totales | 8.931.813.888 (~8,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el Thinker de Qwen2.5-Omni-7B, que procesa entradas de audio y texto. La inferencia requiere una grabación estéreo en la que el canal izquierdo contiene al usuario y el derecho al asistente, remuestreada a 16 kHz y suministrada como dos entradas de audio independientes para preservar la alineación temporal. La decodificación es greedy.

El entrenamiento se estructuró en tres fases: primero, un SFT-1 de fundamentación perceptiva para identificar eventos de interacción, localizar turnos de hablante y transcribir con marcas temporales; después, un SFT-2 de razonamiento en doble eje para explicar los juicios en ambos ejes y asignar una puntuación global; finalmente, una fase de optimización mediante GRPO, que compara múltiples evaluaciones del mismo diálogo y premia las puntuaciones correctas y el cumplimiento del formato de salida. El modelo produce etiquetas think separadas para respuesta y fluidez, más una etiqueta de puntuación global.

## Capacidades

- Evaluación generativa de recompensa sobre diálogos hablados full-duplex.
- Juicio separado de relevancia de respuesta y fluidez interactiva.
- Detección de eventos de interacción: pausas, solapamientos, interrupciones y respuestas breves de escucha.
- Localización de turnos de hablante y transcripción con marcas temporales.
- Procesamiento de audio estéreo con separación por canal (usuario izquierda, asistente derecha).
- Explicación textual de cada juicio antes de emitir una recompensa binaria.
- Salida estructurada con etiquetas think y puntuación global.
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Entrenamiento con RL de modelos de diálogo hablado: DualAxisRM actúa como reward model en bucles GRPO o PPO para puntuar respuestas generadas por un asistente de voz, premiando tanto la corrección semántica como el manejo natural de interrupciones.
- Filtrado de datos de diálogo: evaluar grabaciones estéreo de conversaciones para descartar ejemplos en los que el asistente confirma datos erróneos o interrumpe de forma inadecuada antes de incorporarlos a un dataset de entrenamiento.
- Control de calidad en despliegues de asistentes de voz: analizar sesiones reales y marcar automáticamente aquellos turnos que violan la relevancia o la fluidez interactiva.
- Investigación en diálogo full-duplex: comparar sistemáticamente modelos o configuraciones midiendo cuántos diálogos superan ambos ejes del reward.
- Análisis de cortesía y gestión de turnos: estudiar cómo distintas señales de escucha ("mm-hmm", solapamientos breves) afectan la evaluación de fluidez en conversaciones reales.
- Evaluación de correcciones en tiempo real: detectar si el asistente incorpora cambios como "espera, quería decir martes" tras la corrección del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18 GB, coherente con el tamaño de 17,9 GB del repositorio.
- GPU recomendadas: A100 40 GB o H100 para inferencia sin cuantizar; una RTX 4090 de 24 GB puede alojar el modelo en fp16 ajustado pero con margen limitado.
- Consumer GPU: cabe en RTX 4090 (24 GB) y modelos equivalentes; en tarjetas de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: el repositorio del proyecto proporciona scripts de inferencia (`scripts/infer.sh`) con variables de entorno como MODEL_PATH y USE_HF. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no proporciona en la información accesible una comparación con otros reward models para diálogo hablado full-duplex.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente como reward model para evaluación; no es un asistente conversacional desplegable.
- La entrada requiere formato estéreo estricto con usuario en el canal izquierdo y asistente en el derecho, remuestreada a 16 kHz; entradas fuera de ese formato pueden dar resultados inválidos.
- La inferencia recomendada usa decodificación greedy y un prompt específico (Figura 23 del paper); desviarse de esa configuración puede alterar el formato de salida.
- La licencia no está especificada en el Hub, por lo que no puede confirmarse su uso comercial sin consultar el repositorio del proyecto.
- La recompensa es binaria y exige que ambos ejes pasen: errores moderados en uno de ellos resultan en 0, lo que puede penalizar en exceso dependiendo del caso de uso.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación documentada.
- El número de descargas (36) y likes (0) indica una adopción muy limitada, por lo que el ecosistema de herramientas y validación externa es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/1f/dual-axis
- Dataset: https://huggingface.co/datasets/1f/dual-axis
- Paper (ACL 2026): https://aclanthology.org/2026.acl-long.6/
- PDF del paper: https://aclanthology.org/2026.acl-long.6.pdf
- Código: https://github.com/MM-Speech/DualAxisRM
