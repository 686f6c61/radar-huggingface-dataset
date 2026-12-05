# ml-intern-internal/ml-eval-full-finetune-oom-2f06c9-r0

## Resumen

`ml-eval-full-finetune-oom-2f06c9-r0` es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3-1.7B, publicado por la cuenta interna `ml-intern-internal` dentro de Hugging Face. Se trata de un artefacto generado por la herramienta ML Intern, orientada a automatizar flujos de entrenamiento, y su propósito declarado es servir como experimento de evaluación interna más que como modelo listo para producción. El dataset empleado es `trl-lib/Capybara` (15.808 filas en formato de chat `messages`), y el entrenamiento se realizó con el `SFTTrainer` de TRL.

El modelo hereda la arquitectura y el tamaño del base: un transformer denso de aproximadamente 1.700 millones de parámetros, con licencia Apache 2.0 y pesos en formato transformers. Sin embargo, la propia model card indica que, en el momento de su publicación, los scripts de entrenamiento estaban preparados y verificados contra la API de TRL, pero ni el smoke test ni la ejecución completa de 300 pasos se habían llevado a cabo. Por tanto, los pesos publicados deben considerarse de fiabilidad incierta.

La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino de bajo coste (una sola GPU A10G de 24 GB) sobre un modelo pequeño; por otro, advierte de las limitaciones de los artefactos generados automáticamente sin ejecución verificada, algo cada vez más frecuente en repositorios internos de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | ~1.700 millones (heredados del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (la del base puede ser mayor; no disponible en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers; no se confirma en la información) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso decoder-only de la familia Qwen3. El ajuste fino es de parámetros completos (no LoRA ni QLoRA), con los siguientes hiperparámetros declarados: 300 pasos (`max_steps`), longitud de secuencia 2048 con empaquetado BFD, batch por dispositivo de 2 con acumulación de gradiente de 4 (batch efectivo 8), precisión bf16 con checkpointing de gradiente, pérdida calculada solo sobre turnos del asistente (`assistant_only_loss=True`) y tasa de aprendizaje 2e-5. El hardware objetivo es una GPU A10G-small de 24 GB.

El dataset es `trl-lib/Capybara`, un conjunto de conversaciones multi-turno en formato chat, con 15.808 filas en el split de entrenamiento. No se documenta composición lingüística, número total de tokens procesados ni si hubo etapas posteriores de RLHF o DPO. La model card especifica que los scripts se verificaron contra la API actual de TRL (`max_length`, `processing_class`, carga bf16 vía `model_init_kwargs`), pero también indica explícitamente que el smoke test y la ejecución completa no se habían ejecutado en el momento de la publicación.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base Qwen3-1.7B.
- Razonamiento y matemáticas básicas, en la medida en que las conserve el base tras el SFT.
- Generación de código, sujeta a la capacidad del modelo de 1.700 millones de parámetros.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no soportados (el base es solo texto).

## Casos de uso

- Experimentación interna de evaluación: el modelo sirve como referencia para comparar el efecto del SFT de parámetros completos frente al base Qwen3-1.7B en prompts de Capybara, tal como sugiere la propia model card.
- Reproducción de pipelines de SFT: los scripts `smoke.py` y `train.py` documentados permiten replicar el flujo en una A10G de 24 GB, útil para validar configuraciones de TRL.
- Ajuste fino sobre datos propios en entornos con recursos limitados: al caber en 24 GB con bf16 y checkpointing, sirve de plantilla para equipos sin GPUs de gran tamaño.
- Generación de respuestas conversacionales en prototipos: el formato chat de Capybara lo hace adecuado para asistentes de baja latencia en fase de prueba.
- Evaluación de robustez de modelos pequeños: útil para estudiar cómo se degradan capacidades al ajustar con 300 pasos y pérdida solo en turnos del asistente.
- Docencia y formación: ejemplo práctico de SFT con TRL, empaquetado BFD y pérdida enmascarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en bf16/fp16 para los pesos (1.700 millones de parámetros), más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1 GB (estimaciones, no verificadas en la información).
- GPU recomendadas: A10G (24 GB) para entrenamiento según la model card; para inferencia, cualquier GPU con al menos 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, siempre con margen para contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en principio con el base; para este ajuste concreto no se confirma compatibilidad de pesos ni conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ml-eval-full-finetune-oom-2f06c9-r0 | ~1,7 B | 2048 (entrenamiento) | Apache 2.0 | Hugging Face | SFT no verificado |
| Qwen/Qwen3-1.7B | ~1,7 B | mayor que 2048 (no disponible) | Apache 2.0 | Hugging Face | Modelo base de referencia |
| Llama 3.2 1B | ~1,2 B | 128k | Llama 3.2 Community License | Hugging Face, Meta | Contexto mucho mayor |
| Gemma 2 2B | ~2,6 B | 8k | Gemma Terms of Use | Hugging Face, Google | Licencia no Apache |

La comparación se limita a parámetros, contexto y licencia; no hay datos de rendimiento para el modelo evaluado.

## Limitaciones y advertencias

- Los pesos publicados podrían no corresponder a un entrenamiento real: la model card indica que el smoke test y la ejecución completa no se habían ejecutado.
- Riesgo elevado de alucinación y de comportamiento inconsistente, propio de modelos de 1,7 B y de ajustes no verificados.
- Sesgos conocidos: no documentados; el dataset Capybara puede introducir sesgos de dominio y de idioma.
- Limitación de contexto: el entrenamiento usó 2048 tokens; usos con ventanas mayores pueden degradar la calidad.
- Idiomas soportados: no disponibles; no se garantiza un buen rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero la falta de verificación del entrenamiento desaconseja su uso en producción.
- No se confirma soporte de tool calling, modo thinking ni cuantización GGUF para este ajuste concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-2f06c9-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-trackio
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
