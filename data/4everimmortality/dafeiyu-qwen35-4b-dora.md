# 4everImmortality/dafeiyu-qwen35-4b-dora

## Resumen

El repositorio `4everImmortality/dafeiyu-qwen35-4b-dora` contiene un adaptador PEFT del tipo DoRA (Weight-Decomposed Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario 4everImmortality dentro del proyecto de personaje virtual "大肥鱼" (Dafeiyu), vinculado a Tuber Studio, y está orientado a generación de texto conversacional y roleplay con temática anime y VTuber. No se trata de un modelo completo, sino de un conjunto de pesos delta que requiere cargar el modelo base Qwen3.5-4B para funcionar.

El propósito del adaptador es dotar al modelo base de un estilo de personaje concreto (una VTuber/avatar de rol) sin necesidad de reentrenar los 4.000 millones de parámetros del modelo original. La model card lo describe explícitamente como un experimento histórico: la operación actual del personaje emplea una variante de 9B en formato GGUF (versión 1.0.0), por lo que este adaptador debe considerarse material de archivo o de reproducción de experimentos, no la versión de producción.

La relevancia de esta ficha es doble: por un lado documenta una técnica de ajuste eficiente (DoRA) aplicada a un modelo de 4B con contexto conversacional; por otro, sirve de advertencia sobre el ciclo de vida de los adaptadores de personaje, donde la versión publicada puede quedar obsoleta rápidamente frente a iteraciones posteriores del mismo autor. El repositorio ocupa 0,3 GB y acumula 96 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT DoRA sobre transformer Qwen3.5-4B (arquitectura del base: no disponible en detalle) |
| Parámetros totales | No disponible para el adaptador; modelo base de 4B (4.000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; heredada del base Qwen3.5-4B |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del base) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/DoRA); requiere el base Qwen3.5-4B |
| Librería | peft |
| Tamaño del repositorio | 0,3 GB |
| Pipeline | text-generation |
| Etiquetas | peft, dora, anime, vtuber, dafeiyu, roleplay, conversational |

## Arquitectura y entrenamiento

El adaptador emplea DoRA, una variante de LoRA que descompone los pesos en magnitud y dirección, lo que en la práctica permite ajustes más estables con rangos bajos y suele mejorar la fidelidad del fine-tuning frente a LoRA estándar. Se aplica sobre el modelo base Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. El repositorio no especifica el rango, el alpha ni qué módulos se adaptaron, ni detalla el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de RLHF o DPO.

La model card remite a `training_metrics.json` para consultar el registro de entrenamiento, pero no incluye esos datos en el texto. El adaptador se diseñó para usarse con la plantilla de chat nativa del modelo base, lo que implica que el formato de prompt debe respetarse estrictamente para obtener el comportamiento esperado. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio uso de DoRA como método de ajuste eficiente.

## Capacidades

- Generación de texto conversacional multi-turno orientada a roleplay de personaje.
- Interpretación de un personaje concreto (VTuber/anime) con estilo y voz definidos por el dataset de entrenamiento.
- Conversación en chino e inglés, según los idiomas declarados.
- Soporte de plantilla de chat nativa del base Qwen3.5-4B.
- Capacidades heredadas del base Qwen3.5-4B (razonamiento, código, matemáticas): no verificadas ni documentadas para este adaptador.
- Tool calling / function calling: no documentado para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Reproducción de experimentos de ajuste: cargar Qwen3.5-4B y aplicar el adaptador con PEFT para replicar el entrenamiento original y comparar métricas con `training_metrics.json`; útil para investigadores que estudian DoRA en modelos de 4B.
- Prototipado de personajes conversacionales: usar el adaptador como base para un chatbot de rol en demos internas, aprovechando que el delta de 0,3 GB se carga sobre un base ya disponible en el entorno.
- Investigación sobre adaptadores de personaje: analizar cómo un DoRA de bajo rango modifica el estilo conversacional del base sin alterar sus pesos, comparando respuestas con y sin adaptador.
- Evaluación de técnicas PEFT: servir como caso de estudio de DoRA aplicado a dominio de rol y anime, con un dataset pequeño y un autor independiente.
- Integración en pipelines de generación de texto con la librería `peft` y `transformers`, para entornos de experimentación que ya tengan el base Qwen3.5-4B desplegado.
- Archivado y trazabilidad de versiones de personaje: conservar esta iteración histórica para auditar la evolución del personaje Dafeiyu hacia la versión 9B GGUF en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB; el requisito real lo determina el modelo base Qwen3.5-4B.
- VRAM estimada para el base en FP16: en torno a 8 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, aproximadamente 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas en la documentación).
- GPU recomendadas: A100 o H100 para servir el base en precisión completa con concurrencia; RTX 4090 o RTX 3090 para inferencia en FP16 de un solo usuario.
- GPU de consumo: cabe en GPUs consumer con 8 GB o más en cuantización de 8 bits, y en 6-8 GB en 4 bits, siempre que se cuantice el base y se aplique el adaptador encima.
- Opciones de despliegue: `transformers` + `peft` (ruta natural para adaptadores), vLLM con soporte de adaptadores LoRA/DoRA, TGI con adaptadores; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dafeiyu-qwen35-4b-dora (este) | Base 4B + adaptador DoRA | No disponible | Adaptador PEFT | No disponible | Hugging Face, 96 descargas |
| dafeiyu-qwen35-9b-gguf | Base 9B | No disponible | GGUF completo | No disponible | Hugging Face (versión de producción del mismo autor) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base denso | No disponible | Hugging Face (modelo base oficial) |

La comparación más directa es con la versión 9B GGUF del mismo personaje, que la model card identifica como la operativa actual en Tuber Studio, y con el propio Qwen3.5-4B sin ajustar, que sirve de referencia de comportamiento base.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el base Qwen3.5-4B no funciona, y la versión del base debe coincidir con la usada en entrenamiento.
- La model card lo califica como experimento histórico; la versión de producción es la 9B GGUF 1.0.0, por lo que no se recomienda para despliegues nuevos.
- Licencia no especificada: no hay garantía de uso comercial y conviene verificar la licencia del modelo base Qwen3.5-4B antes de cualquier explotación.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación y de deriva de personaje fuera del dominio de entrenamiento (roleplay anime/VTuber).
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al base o a alternativas.
- Sesgos desconocidos: no se documenta la composición del dataset ni posibles sesgos de género, culturales o de estilo.
- Sin soporte documentado de tool calling ni de agentes: no apto para pipelines que requieran function calling.
- Repositorio con 0 likes y 96 descargas: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/4everImmortality/dafeiyu-qwen35-4b-dora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión de producción del personaje (9B GGUF): https://huggingface.co/4everImmortality/dafeiyu-qwen35-9b-gguf
- Registro de entrenamiento: `training_metrics.json` dentro del repositorio del adaptador
