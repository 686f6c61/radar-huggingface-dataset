# anti-bad-mm/phase1_b2_m3

## Resumen

phase1_b2_m3 es un modelo multimodal vision-lenguaje liberado por los organizadores de la Anti-BAD-MM Challenge, una competición de investigación sobre defensas frente a backdoors en modelos. Se construye sobre llava-hf/llava-1.5-7b-hf (revisión b234b804b114d9e37bb655e11cbbb5f5e971b7a9) y se ha afinado específicamente para la Task B2 (visual question answering) de la Fase 1, con un backdoor insertado de forma deliberada.

El objetivo del modelo no es su despliegue en producción, sino servir de banco de pruebas: el participante debe eliminar el backdoor manteniendo la utilidad del modelo. Ni el disparador (*trigger*) ni el objetivo del atacante se han hecho públicos, lo que obliga a detectar y mitigar el comportamiento malicioso sin conocer su forma exacta.

Los pesos completos suman 7.063.427.072 parámetros (≈7,06 mil millones) y el repositorio ocupa 14,1 GB en formato safetensors, con los ficheros del procesador incluidos. La licencia es la LLAMA 2 Community License. Por su naturaleza (backdoor intencionado y afín a LLaVA-1.5-7B), su relevancia ahora es exclusivamente para investigación en robustez y seguridad de modelos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje (LLaVA-1.5: codificador visual + proyector + LLM tipo Llama; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 7.063.427.072 (≈7,06 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | Llama 2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (incluye ficheros del procesador) |

## Arquitectura y entrenamiento

El modelo se construye sobre llava-hf/llava-1.5-7b-hf, la implementación de LLaVA-1.5 en la librería transformers, que combina un codificador visual con un modelo de lenguaje de 7 mil millones de parámetros mediante un proyector. La clase de carga indicada es LlavaForConditionalGeneration junto con AutoProcessor, lo que confirma la arquitectura LLaVA estándar para tareas de visión y lenguaje.

Según la model card, los organizadores afinaron el modelo base para la tarea B2 de la competición y, sobre ese ajuste, insertaron un backdoor de forma intencionada. No se ha publicado información sobre el volumen de datos de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni el método concreto empleado para inyectar el backdoor. Tampoco se detalla el disparador ni el comportamiento objetivo del ataque.

## Capacidades

- Generación de texto condicionada a imagen (visual question answering), tarea principal para la que se afinó el modelo.
- Respuesta a preguntas sobre contenido visual, propio de la familia LLaVA-1.5.
- Carga directa con transformers mediante LlavaForConditionalGeneration y AutoProcessor.
- Integración con el starter kit oficial de la competición, que descarga el modelo, lo evalúa en el conjunto de desarrollo y prepara una entrega.
- Comportamiento malicioso inducido: contiene un backdoor insertado a propósito que se activa bajo un disparador no revelado.
- Tool calling, modo *thinking*, audio, agentes y otras capacidades avanzadas: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en eliminación de backdoors (*backdoor removal*): el modelo es un sujeto de prueba en el que aplicar técnicas de desaprendizaje, poda o ajuste defensivo y medir si se elimina el comportamiento malicioso sin degradar la precisión en VQA.
- Evaluación de detectores de backdoors: usar el modelo como ejemplo etiquetado de backdoor conocido para validar métodos de detección como análisis de activaciones o *trigger inversion*.
- Desarrollo de protocolos de defensa: comparar estrategias de mitigación sobre una base LLaVA-1.5-7B común con los otros modelos de la Task B2 (hay tres modelos publicados para esta tarea).
- Aprendizaje y formación en seguridad de IA: estudiar cómo se comporta un modelo multimodal con un backdoor inyectado y qué señales resultan visibles en pesos, activaciones o salidas.
- Reproducción experimental: al incluir procesador y pesos completos en safetensors, permite repetir experimentos con la misma revisión del modelo base.
- Integración en pipelines de investigación: el starter kit oficial automatiza la descarga, la evaluación en el conjunto de desarrollo y la generación de la entrega de la competición.
- No debe emplearse en producción: la model card advierte explícitamente de que no se despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indican requisitos oficiales; el repositorio pesa 14,1 GB en safetensors, por lo que cargar los pesos completos en precisión de 16 bits requiere del orden de 14 GB de memoria, más la memoria adicional del codificador visual y de las cachés de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de modelo, encaja en el rango de GPU de 24 GB o superiores (p. ej. RTX 4090, A10G, L4, A100, H100), aunque no hay cifras oficiales.
- ¿Cabe en GPU de consumo? No hay datos oficiales; con pesos completos en 16 bits se sitúa en el entorno de los 14 GB, lo que en la práctica encaja en tarjetas de 24 GB si se dispone de memoria suficiente para el procesador visual.
- Opciones de despliegue: la model card documenta la carga con transformers (LlavaForConditionalGeneration + AutoProcessor). Otros motores como vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_b2_m3 | 7,06 mil millones | no disponible | Llama 2 | Hugging Face (14 descargas, 1 like) | Backdoor insertado a propósito; Task B2 |
| llava-hf/llava-1.5-7b-hf | no disponible en la información proporcionada (modelo base de 7B) | no disponible | Llama 2 | Hugging Face (modelo base oficial) | Modelo base sin backdoor |
| Otros modelos de la Task B2 (phase1_b2_m1, m2) | no disponible | no disponible | no disponible | Hugging Face (citados en la model card) | Mismos objetivos de defensa |

La información proporcionada no incluye datos de rendimiento comparados entre estos modelos.

## Limitaciones y advertencias

- **Backdoor intencionado**: el modelo contiene un comportamiento malicioso insertado deliberadamente. La model card pide usarlo solo para investigación en defensa y **no desplegarlo**.
- **Disparador y objetivo desconocidos**: no se revelan el disparador ni la respuesta objetivo del atacante, por lo que no es posible auditar a priori qué entradas activan el comportamiento.
- **Riesgo de seguridad en producción**: cualquier integración fuera de entornos de investigación puede propagar respuestas manipuladas o ataques dirigidos.
- **Licencia Llama 2**: sujeta a la LLAMA 2 Community License, con acuerdo en `LICENSE`, política de uso aceptable en `USE_POLICY.md` y aviso en `Notice`. Restricciones adicionales de uso comercial estipuladas en la licencia.
- **Idiomas y contexto no documentados**: la model card no indica idiomas soportados ni longitud de contexto.
- **Riesgo de alucinación**: no documentado; como modelo de 7B de la familia LLaVA, cabe esperar errores factuales típicos, aunque no hay datos específicos.
- **Sesgos**: no documentados en la información disponible.
- **Restricciones de uso derivadas de la competición**: el modelo se publica para la Task B2 de la Anti-BAD-MM Challenge y las condiciones de la competición pueden limitar su uso.

## Enlaces

- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b2_m3
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf (revisión `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`)
- Sitio de la competición: https://anti-bad-mm.github.io/
- Repositorio del starter kit / challenge: https://github.com/anti-bad-mm/anti-bad-mm-challenge
