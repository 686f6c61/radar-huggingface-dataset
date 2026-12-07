# LR359/smollm2-finetuned-chat-instruct-lora-adapters

## Resumen

Los adaptadores LoRA `LR359/smollm2-finetuned-chat-instruct-lora-adapters` son un ajuste fino supervisado del modelo base `HuggingFaceTB/SmolLM2-135M`, un transformer decoder-only de 135 millones de parámetros desarrollado originalmente por Hugging Face. El autor, LR359, entrena estos adaptadores sobre el subconjunto `everyday-conversations` del dataset `smoltalk` con el objetivo de dotar al modelo base de un comportamiento conversacional de tipo chat/instruct siguiendo una plantilla de chat concreta.

El interés de esta publicación es doble. Por un lado, demuestra el flujo habitual de ajuste fino con LoRA sobre modelos pequeños en entornos de recursos limitados. Por otro, y de forma crítica, los adaptadores no se empaquetan en el formato estándar de PEFT: se distribuyen como un `lora_adapters.pt` con las matrices A/B en un formato propio de un trabajo de curso, junto con un `lora_config.json` y un script `Fall26_HW10_LoRA.py` que hay que usar para reconstruir las capas antes de cargar el state dict con `strict=False`. Esto lo convierte en un artefacto educativo más que en un modelo listo para producción.

La relevancia práctica es limitada: cero descargas, cero likes, licencia Apache 2.0, tamaño de repo de 0,1 GB y una pérdida de validación declarada de 0,917888 medida sobre conversaciones con plantilla. No hay información publicada sobre benchmarks, idiomas soportados ni evaluación cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M) con adaptadores LoRA |
| Parametros totales | 135 millones (modelo base); parámetros de los adaptadores no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en `lora_adapters.pt`, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `lora_adapters.pt` (formato propio, no PEFT), `lora_config.json`, tokenizer propio del repo |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `lm_head` |
| Perdida de validacion | 0,917888 |
| Dataset de entrenamiento | `HuggingFaceTB/smoltalk`, subconjunto `everyday-conversations` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M es un transformer decoder-only de 135 millones de parámetros con atención multi-cabeza estándar y capas MLP con proyecciones `gate_proj`, `up_proj` y `down_proj` (esquema tipo SwiGLU). Sobre él se aplica un ajuste fino con LoRA de rango 64 y alpha 128, lo que implica un factor de escalado de 2 sobre las matrices A/B. Los módulos objetivo cubren todas las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las tres proyecciones del MLP y la cabeza de lenguaje (`lm_head`), lo que supone una intervención bastante amplia para un LoRA de este tamaño.

El entrenamiento se realiza sobre el subconjunto `everyday-conversations` de `smoltalk`, un dataset de conversaciones cotidianas en formato chat. La model card indica que el tokenizer del repositorio incluye la plantilla de chat usada durante el entrenamiento y que la pérdida de validación (0,917888) se mide sobre conversaciones con esa plantilla aplicada, mediante la función de evaluación incluida. No se especifican el número de tokens de entrenamiento, la composición exacta del subconjunto, hiperparámetros de optimización ni si hubo fases de RLHF o DPO; todo apunta a un ajuste supervisado clásico (SFT) en el contexto de un trabajo de curso (`Fall26_HW10_LoRA.py`). La innovación técnica destacable no es arquitectónica sino de empaquetado: los adaptadores usan un formato propio que obliga a reconstruir manualmente las capas LoRA antes de cargar el state dict con `strict=False`.

## Capacidades

- Generación de texto conversacional en formato chat, condicionada a la plantilla incluida en el tokenizer del repositorio.
- Respuesta a instrucciones y conversaciones multi-turno del estilo de `smoltalk` (`everyday-conversations`).
- Ajuste fino sobre todas las proyecciones de atención, MLP y `lm_head`, lo que permite adaptar tanto la representación interna como la distribución de salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo base y el dataset de entrenamiento no lo sugieren.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Capacidad de razonamiento matemático o de código: no evaluada ni documentada.

## Casos de uso

- Replicación de un pipeline educativo de ajuste fino con LoRA: sirve como ejemplo reproducible de cómo entrenar adaptadores sobre un modelo de 135M con un dataset conversacional y evaluar la pérdida de validación con una función propia. Es su uso más realista dado el origen del artefacto.
- Experimentación con plantillas de chat: el tokenizer del repositorio incluye la plantilla usada en entrenamiento, lo que permite estudiar cómo afecta el formato de los turnos a la calidad de las respuestas en modelos pequeños.
- Prototipado de asistentes conversacionales de bajo coste: al partir de un modelo de 135M, se puede ejecutar en CPU o en GPUs de gama baja para demos internas de chat, aceptando la calidad limitada del modelo base.
- Investigación sobre formatos de adaptadores: el uso de un formato propio distinto de PEFT lo hace útil para comparar flujos de carga personalizados frente al ecosistema estándar (`peft`, `transformers`).
- Docencia y evaluación de metodologías: permite comparar la pérdida de validación declarada (0,917888) con la de otros ajustes sobre el mismo subconjunto de `smoltalk`.
- Base para nuevos ajustes incrementales: los adaptadores pueden servir como punto de partida para experimentos posteriores sobre SmolLM2-135M, siempre que se reconstruyan correctamente las capas con el script incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado es la pérdida de validación de 0,917888 sobre conversaciones con plantilla, sin comparación con otros modelos ni desglose por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 135M ocupa aproximadamente 0,27 GB en fp16 y unos 0,14 GB en int8; los adaptadores añaden un tamaño no especificado (repo de 0,1 GB en total). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria compartida. Para entrenamiento, una RTX 3090 o superior acelera el proceso, aunque el ajuste es viable en GPUs más modestas.
- Cabe en consumer GPU: sí, en prácticamente todas las GPU dedicadas de los últimos años, y también en CPU para inferencia.
- Opciones de despliegue: al no usar formato PEFT, no se puede cargar directamente con `peft` ni con herramientas que esperen adaptadores estándar. Es necesario usar el script `Fall26_HW10_LoRA.py` del repositorio para reconstruir las capas y cargar el state dict con `strict=False`. Una vez fusionados los pesos, el modelo resultante podría exportarse a GGUF y servirse con llama.cpp u Ollama, o servirse con vLLM/TGI, pero ese proceso no está documentado.
- Latencia y throughput estimados: no disponibles; para un modelo de 135M en una GPU moderna se espera un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de adaptadores | Disponibilidad |
|---|---|---|---|---|---|
| LR359/smollm2-finetuned-chat-instruct-lora-adapters | 135M (base) + LoRA | no disponible | Apache 2.0 | Propio (`lora_adapters.pt`) | Repo con 0 descargas |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en esta ficha | Apache 2.0 | Pesos completos (safetensors) | Modelo oficial ampliamente usado |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Apache 2.0 | Pesos completos (safetensors) | Modelo oficial ampliamente usado |
| Adaptadores PEFT estándar sobre SmolLM2 | 135M (base) + LoRA | depende del base | Apache 2.0 | PEFT (`adapter_config.json` + safetensors) | Cargables con `peft` |

La diferencia principal frente a las alternativas oficiales es el formato de distribución: los adaptadores de LR359 requieren código propio para cargarse, mientras que SmolLM2-135M-Instruct y los adaptadores PEFT estándar se integran directamente con `transformers` y `peft`. En cuanto a calidad, no hay benchmarks que permitan comparar el rendimiento de este ajuste con el del modelo instruct oficial.

## Limitaciones y advertencias

- Formato de adaptadores no estándar: no se cargan con el loader de PEFT; es obligatorio reconstruir las capas con el script del repositorio y usar `strict=False`. Cualquier intento de carga directa fallará o producirá resultados incorrectos.
- Modelo base muy pequeño (135M): la calidad conversacional, la coherencia en contextos largos y la fiabilidad factual son limitadas por el propio tamaño del modelo.
- Dataset restringido: el entrenamiento usa solo el subconjunto `everyday-conversations` de `smoltalk`, lo que reduce la diversidad de dominios y tareas cubiertas.
- Sin evaluación cualitativa publicada: no hay benchmarks, ejemplos de generación ni evaluación humana; solo una pérdida de validación.
- Idiomas no declarados: no se especifica qué idiomas cubre el ajuste; se desconoce el comportamiento fuera del inglés, que es el idioma dominante en `smoltalk`.
- Riesgo de alucinación: inherente a los modelos de lenguaje pequeños; no hay mitigaciones documentadas.
- Sesgos: no se documentan sesgos conocidos, pero el dataset de conversaciones cotidianas puede arrastrar sesgos propios del corpus original.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el artefacto tiene cero descargas y cero likes, lo que sugiere ausencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo en cualquier flujo de producción.
- Sin soporte de tool calling, agentes ni multimodalidad: no apto para pipelines que requieran estas capacidades.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/LR359/smollm2-finetuned-chat-instruct-lora-adapters
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Script de carga de adaptadores: `Fall26_HW10_LoRA.py` (incluido en el repositorio)
- Configuración de LoRA: `lora_config.json` (incluido en el repositorio)
- Pesos de los adaptadores: `lora_adapters.pt` (incluido en el repositorio)
