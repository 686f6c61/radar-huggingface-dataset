# juyil/PAT-orchestrator

## Resumen

PAT-orchestrator es el componente orquestador de PAT, un sistema publicado en el artículo arXiv 2612.04896 y desarrollado por el usuario juyil. Se trata de un modelo multimodal de tipo image-text-to-text, derivado del modelo base Qwen/Qwen3.8-27B, con 27.356.728.560 parámetros y pesos en formato safetensors cuantizados en FP8. El repositorio ocupa 30,4 GB y está publicado bajo licencia Apache 2.0.

El modelo está diseñado para actuar como orquestador dentro de la arquitectura PAT, coordinando la interacción entre entrada visual y texto en flujos conversacionales. Su relevancia radica en que ofrece una variante cuantizada en FP8 de un modelo de 27B con capacidades multimodales, pensada para despliegue con vLLM y con soporte de modo thinking desactivable mediante argumentos de plantilla de chat.

La información pública disponible es limitada: la model card es mínima y no detalla composición del dataset de entrenamiento, benchmarks ni idiomas soportados, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen/Qwen3.8-27B |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según el comando de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.8-27B, un modelo de 27,36 mil millones de parámetros con pipeline image-text-to-text, lo que implica una arquitectura transformer con codificador visual y capacidad de procesar entradas de imagen y texto de forma conjunta. Los pesos se distribuyen en formato safetensors cuantizados en FP8, lo que reduce el tamaño del repositorio a 30,4 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas específicas del orquestador más allá de su función de coordinación dentro del sistema PAT. La model card menciona el soporte de etiquetas think, desactivable mediante `--default-chat-template-kwargs '{"enable_thinking": false}'`.

## Capacidades

- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada.
- Generación de texto conversacional en formato multi-turno.
- Función de orquestador dentro del sistema PAT, coordinando componentes del pipeline.
- Soporte de modo thinking mediante etiquetas think, configurable en la plantilla de chat.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque su rol de orquestador sugiere coordinación de pasos.

## Casos de uso

- Orquestación de pipelines multimodales: el modelo actúa como coordinador de los componentes del sistema PAT, recibiendo entradas de imagen y texto y decidiendo qué submódulos invocar en cada paso del flujo.
- Asistentes conversacionales con entrada visual: gracias a su pipeline image-text-to-text y ventana de 32.768 tokens, puede gestionar diálogos multi-turno donde el usuario adjunta imágenes y mantiene contexto extenso.
- Despliegue en producción con vLLM: la model card proporciona un comando directo de servicio con vLLM, lo que facilita integrarlo en infraestructura de inferencia existente con cuantización FP8 para reducir huella de memoria.
- Evaluación de sistemas PAT: como componente oficial del sistema descrito en el artículo arXiv 2612.04896, sirve para reproducir experimentos y comparar el comportamiento del orquestador frente a alternativas.
- Procesamiento de documentos con imágenes: al combinar entrada visual y texto con contexto de 32K, es adecuado para tareas de extracción y resumen sobre documentos escaneados o capturas.
- Modo sin razonamiento explícito para baja latencia: la posibilidad de desactivar las etiquetas think permite configurar respuestas directas en escenarios donde se prioriza la latencia sobre el razonamiento extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de 27,36B parámetros, el modelo requiere aproximadamente 27-30 GB solo para pesos, más memoria para KV cache y activaciones; se estima un mínimo de 40-48 GB de VRAM para contexto largo.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs con al menos 48 GB de VRAM para despliegue completo en FP8.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) sin cuantización adicional a 4 bits, no documentada en la información disponible.
- Opciones de despliegue: vLLM, según el comando oficial de la model card (`vllm serve juyil/PAT-orchestrator --max-model-len 32768`). Otras opciones como llama.cpp, Ollama o TGI no están documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PAT-orchestrator | 27,36B | 32.768 tokens | Apache 2.0 | safetensors FP8 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas multimodales de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con su modelo base Qwen/Qwen3.8-27B, del que hereda arquitectura y tamaño; PAT-orchestrator añade la función de orquestador del sistema PAT y la cuantización FP8. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.8-27B, hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, presenta riesgo de generar contenido incorrecto, especialmente en tareas de orquestación donde decisiones erróneas afectan al pipeline.
- Limitaciones de contexto o idioma: contexto máximo de 32.768 tokens según la configuración de despliegue; idiomas soportados no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución; conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validación comunitaria; la model card es mínima y no documenta evaluación, datos de entrenamiento ni comportamiento en casos límite. La cuantización FP8 puede degradar ligeramente la precisión frente a los pesos originales.
- Dependencia del sistema PAT: el modelo está diseñado como orquestador de un sistema concreto; su uso fuera de ese contexto no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/juyil/PAT-orchestrator
- Sitio web del proyecto PAT: https://lukelin-web.github.io/pat-website/
- Artículo arXiv: https://arxiv.org/abs/2612.04896
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
