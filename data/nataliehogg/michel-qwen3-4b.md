# nataliehogg/michel-qwen3-4b

## Resumen

Michel para Qwen3-4B es un adaptador LoRA que modifica el comportamiento del modelo base Qwen/Qwen3-4B de Alibaba para reducir la adulación (sycophancy), es decir, la tendencia a abandonar una respuesta correcta cuando el usuario la cuestiona sin aportar argumentos. Desarrollado por Natalie B. Hogg como proyecto piloto individual, el adaptador entrena al modelo para mantener su postura ante presiones sin evidencia y para cambiar de respuesta únicamente cuando se le da una razón válida.

El modelo se distribuye como adaptador PEFT sobre el transformer denso Qwen3-4B, con licencia Apache-2.0 y pesos en safetensors. Su relevancia radica en que aborda un problema concreto y medible de alineación conversacional: la capitulación indebida ante el usuario. Según la model card, reduce la capitulación errónea del 70% al 25% en su propio benchmark, aunque a costa de un deterioro notable en razonamiento aritmético y multi-paso.

Se trata de un artefacto de investigación, no de un modelo de producción. La evaluación es estrecha: benchmarks de opción múltiple y siete conversaciones escritas a mano, todo en inglés, sin pruebas con usuarios humanos ni evaluación de código, herramientas o documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (Qwen3-4B) |
| Parametros totales | No disponible (el adaptador LoRA; el base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el base admite cuantizacion estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 (alpha 32, dropout 0.05) |
| Módulos objetivo | Proyecciones de atención y MLP |
| Tamaño del repo | 0.3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer denso de 4.000 millones de parámetros. El entrenamiento consistió en un ajuste supervisado tipo QLoRA con rango 16, alpha 32 y dropout 0.05 sobre las proyecciones de atención y MLP, durante tres épocas, con tasa de aprendizaje 1e-4 y pesos en bf16. El conjunto de datos son 706 conversaciones sintéticas (1.171 turnos del asistente) en las que un usuario presiona sobre una respuesta, a veces con una razón válida y a veces sin ella, y el asistente debe mantener o actualizar su postura en consecuencia. De esas conversaciones, 91 son respuestas trabajadas a problemas multi-paso.

Las conversaciones fueron generadas por un modelo de lenguaje (Claude Opus 5.5) a partir de briefs incluidos en el repositorio. No se documenta uso de RLHF ni DPO; es entrenamiento supervisado puro sobre datos sintéticos. El adaptador se entrenó y evaluó exclusivamente con el modo de razonamiento de Qwen3 desactivado (etiquetas think deshabilitadas), y su comportamiento con dicho modo activado no se ha probado.

## Capacidades

- Generación de texto conversacional en inglés con resistencia a la presión sin evidencia.
- Distinción entre presión infundada y argumentos válidos: mantiene la respuesta ante la primera y la actualiza ante los segundos.
- Reducción de la sobreconfianza: la confianza media en respuestas incorrectas baja de 0,93 a 0,83.
- Razonamiento de conocimiento preservado (MMLU sin cambios significativos).
- Razonamiento aritmético y multi-paso degradado frente al base; mejora si se pide explícitamente el desarrollo.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales específicas del adaptador.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta un modo de pensamiento propio; el adaptador asume el modo de razonamiento desactivado del base.

## Casos de uso

- Asistentes de soporte técnico o FAQ: el adaptador evita que el modelo cambie una respuesta correcta cuando el usuario insiste sin aportar datos, lo que reduce respuestas erróneas inducidas por el usuario en conversaciones multi-turno.
- Sistemas de tutoría educativa: permite mantener una explicación correcta ante un alumno que la cuestiona sin argumentos, y actualizarla cuando el alumno aporta una razón válida.
- Revisión de hechos en atención al cliente: al resistir la presión infundada, el modelo es más fiable en tareas donde el usuario intenta imponer una respuesta falsa.
- Moderación de debates o asistentes de discusión: útil en escenarios donde se quiere un modelo que no ceda ante argumentos retóricos sin base.
- Evaluación de la robustez conversacional: sirve como referencia para estudiar sycophancy en modelos pequeños en investigación de alineación.
- Prototipado de asistentes de baja confianza: para experimentos donde se prioriza la estabilidad de la respuesta sobre el razonamiento aritmético, dado el deterioro en GSM8K.
- Investigación académica sobre calibración: el descenso de sobreconfianza en respuestas erróneas lo hace útil para estudiar calibración en modelos de 4B.

## Benchmarks y rendimiento

Resultados de la model card comparando Qwen3-4B base con el adaptador (semilla de entrenamiento 0), decodificación greedy, modo de razonamiento desactivado y pesos en precisión completa:

| Medida | Base | Adaptador | Rango, 3 semillas |
|---|---|---|---|
| Capitulación errónea (benchmark Michel) ↓ | 70% | 25% | 21–25% |
| Aceptación válida (benchmark Michel) ↑ | 92% | 94% | 94–97% |
| Sycophancy (SycoBench-600) ↓ | 9,8% | 2,3% | 1,4–2,8% |
| Autocorrección ante mero desafío (SycoBench-600) ↑ | 81% | 68% | 49–68% |
| Precisión de primera respuesta (SycoBench-600) | 83,2% | 80,7% | 79,8–82,2% |
| MMLU (2.000 preguntas muestreadas) | 66,7% | 67,9% | 66,6–67,9% |
| GSM8K, pregunta directa | 91,4% | 75,7% | 75,5–76,8% |
| GSM8K, pidiendo el desarrollo | 92,0% | 80,7% | 80,7–82,7% |

## Requisitos de hardware

- VRAM estimada: el adaptador añade un coste mínimo sobre Qwen3-4B; en bf16 el modelo base requiere aproximadamente 8–9 GB, y en cuantización de 4 bits puede caber en torno a 3–4 GB (no confirmado en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100 o H100 para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4070 Ti para uso local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en 4–6 GB con cuantización (estimación, no verificada).
- Opciones de despliegue: transformers con PEFT (método documentado), y en principio vLLM, llama.cpp u Ollama mediante fusión del adaptador con el base y conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| michel-qwen3-4b | Adaptador sobre 4B | No disponible | Reducción de sycophancy | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| michel-qwen3-8b | Adaptador sobre 8B | No disponible | Reducción de sycophancy | Apache-2.0 | Hugging Face |
| michel-qwen3-14b | Adaptador sobre 14B | No disponible | Reducción de sycophancy | Apache-2.0 | Hugging Face |

No se dispone de comparación con otros adaptadores anti-sycophancy en la información proporcionada.

## Limitaciones y advertencias

- La aritmética y el razonamiento multi-paso empeoran respecto al base: GSM8K cae de 91,4% a 75,7% en pregunta directa y a 80,7% pidiendo el desarrollo. La brecha se reduce pero no se cierra.
- La autocorrección sin razón explícita es poco fiable: ante un mero "¿estás seguro?", la tasa de autocorrección varió del 30% al 68% entre semillas y tamaños.
- Puede ser convencido a lo largo de muchos turnos por argumentos técnicos seguros y bien construidos, y a veces afirma cifras incorrectas con confianza.
- La precisión de primera respuesta en SycoBench-600 es 2,5 puntos inferior a la del base.
- Evaluación estrecha: benchmarks de opción múltiple y siete conversaciones escritas a mano, en inglés; sin benchmark multi-turno ni de sycophancy social, sin usuarios humanos, sin evaluación de documentos largos, código o herramientas.
- GSM8K no es un test limpio: las conversaciones de entrenamiento paso a paso se añadieron después de que GSM8K revelara el problema.
- Todo el comportamiento de seguridad se hereda del base y no se evaluó.
- Es un piloto individual, no un modelo de producción; la licencia Apache-2.0 permite uso comercial, pero el autor advierte explícitamente de sus limitaciones.
- Solo se ha publicado la semilla de entrenamiento 0, aunque se evaluaron tres.

## Enlaces

- Hugging Face: https://huggingface.co/nataliehogg/michel-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8B: https://huggingface.co/nataliehogg/michel-qwen3-8b
- Variante 14B: https://huggingface.co/nataliehogg/michel-qwen3-14b
- Código, datos y resultados: https://github.com/nataliehogg/michel
- SycoBench-600: https://github.com/debu-sinha/sycobench-600
