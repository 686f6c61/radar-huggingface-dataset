# aflah/qwen3-4b-clean

## Resumen

`aflah/qwen3-4b-clean` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre el modelo base Qwen3-4B de Alibaba. Lo publica el usuario aflah en el Hub de Hugging Face y está orientado a un caso de estudio muy concreto: analizar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference). Para ello se entrenó con 10.000 trayectorias limpias de uso de herramientas del dataset `Tool-Deference/dolci-tool-use-10k-clean`.

El modelo conserva la arquitectura y el tamaño del Qwen3-4B original (4.022.468.096 parámetros en los pesos), con una ventana de entrenamiento limitada a 4.096 tokens y una única época sobre 625 pasos de optimizador. No es un modelo de propósito general pensado para producción, sino un artefacto de investigación para estudiar el comportamiento de deferencia ante errores de herramientas, con soporte de tool calling y formato conversacional.

Su relevancia actual radica en que la fiabilidad de los agentes que invocan herramientas es un problema abierto en producción: este checkpoint permite reproducir y medir experimentalmente si el modelo acepta respuestas erróneas de una API en lugar de corregirlas o rechazarlas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), no disponible el detalle exacto de capas y cabezas en la información proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | BF16 nativo; no se documentan cuantizaciones publicadas (GGUF, AWQ, GPTQ no disponibles) |
| Idiomas soportados | No disponible (el modelo base Qwen3-4B es multilingüe, pero la model card no lo especifica) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado, incluye tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4.022 millones de parámetros. El ajuste es SFT de parámetros completos (full fine-tuning) en BF16, sin adaptadores LoRA ni cuantización. Se entrenó durante 1 época y 625 pasos de optimizador con 10.000 ejemplos, longitud máxima de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulación de gradientes de 16 pasos (batch efectivo 16) y tasa de aprendizaje 1e-5 con scheduler coseno y weight decay 0,1. Se usó FlashAttention 2, gradient checkpointing para la memoria de activaciones y una sola GPU, con semilla 42.

Los datos provienen de 10.000 trayectorias limpias de uso de herramientas del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. El checkpoint está consolidado (no es un estado de entrenamiento fragmentado) e incluye el tokenizer y la plantilla de chat.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida en el checkpoint.
- Tool calling y function calling, ya que el entrenamiento se realizó sobre trayectorias de uso de herramientas.
- Razonamiento de múltiples pasos en el contexto de llamadas a herramientas, heredado del modelo base Qwen3-4B.
- Capacidad de estudio de deferencia ante herramientas: el modelo está entrenado para que sea posible medir si acepta respuestas incorrectas de una herramienta.
- Capacidades multilingües: no disponible de forma explícita en la model card; dependen del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Investigación sobre fiabilidad de agentes: usar el checkpoint como línea base limpia para comparar, frente a variantes entrenadas con errores, cuánto cede el modelo cuando una herramienta devuelve datos incorrectos. Es adecuado porque el entrenamiento se hizo específicamente sobre trayectorias limpias de tool use.
- Evaluación de tool calling en pipelines de agentes: integrar el modelo en un bucle de agente con APIs simuladas y medir tasa de aceptación de respuestas erróneas, corrección espontánea y detección de inconsistencias.
- Reproducción de experimentos académicos: el proyecto publica código de generación de datos, entrenamiento y evaluación, lo que permite replicar el pipeline completo con semilla 42.
- Prototipado de asistentes con herramientas en entornos controlados: al ser un modelo de 4.000 millones de parámetros en BF16, cabe en una GPU de gama alta y permite iterar rápido en desarrollo.
- Generación de datos sintéticos de tool use: el modelo puede utilizarse para producir trayectorias adicionales que alimenten experimentos de análisis de errores.
- Estudio de comportamiento conversacional multi-turno: la plantilla de chat y el formato conversacional permiten analizar cómo el modelo mantiene el estado de una conversación con llamadas intermedias a herramientas.
- Benchmarking interno de robustez ante errores de herramientas: servir el modelo con TGI o transformers y comparar su comportamiento con otros checkpoints de la colección Tool-Deference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda reservar 10-12 GB para secuencias de hasta 4.096 tokens.
- GPU recomendadas: A100, H100 o L40S para servir con concurrencia; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecutan el modelo en BF16 sin problemas.
- ¿Cabe en consumer GPU? Sí, en GPUs de 16 GB o más en BF16; en GPUs de 8-12 GB sería necesario cuantizar a 8 bits o 4 bits, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (el modelo está etiquetado como compatible con TGI y endpoints), y potencialmente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, no disponibles oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-4b-clean | 4.022 M | 4.096 tokens de entrenamiento | SFT de tool use limpio para estudiar deferencia | No disponible | Hugging Face (79 descargas) |
| Qwen/Qwen3-4B | 4.022 M | No disponible en esta ficha | Modelo base generalista | No disponible en esta ficha | Hugging Face (modelo base) |
| Otras variantes de la colección Tool-Deference | No disponible | No disponible | Variantes con errores para comparar | No disponible | Colección Tool-Deference en Hugging Face |

No se dispone de datos de benchmarks ni de contexto oficial del Qwen3-4B base en la información proporcionada, por lo que la comparativa se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación sobre deferencia ante herramientas, no un modelo afinado para producción generalista; su comportamiento fuera del dominio de tool use puede degradarse respecto al Qwen3-4B base.
- La longitud de contexto de entrenamiento es de 4.096 tokens; secuencias más largas pueden degradar la calidad aunque el modelo base soporte más.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si permite uso comercial.
- Los idiomas soportados no están documentados; el rendimiento multilingüe depende del modelo base y del dataset de ajuste, mayoritariamente en inglés.
- Riesgo de alucinación inherente a un modelo de 4.000 millones de parámetros, especialmente en tareas de razonamiento complejo o fuera del dominio de tool use.
- Sesgos: no documentados en la model card; hereda los sesgos del modelo base y del dataset de trayectorias de herramientas.
- El modelo tiene muy pocas descargas (79) y 0 likes, lo que indica escasa validación comunitaria.
- El tamaño del repositorio es de 8,1 GB, coherente con pesos BF16 consolidados; no se publican versiones cuantizadas ligeras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen3-4b-clean
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
