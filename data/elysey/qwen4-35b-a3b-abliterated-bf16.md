# elysey/Qwen4-35B-A3B-Abliterated-BF16

## Resumen

Qwen4-35B-A3B-Abliterated-BF16 es una variante del modelo multimodal Qwen/Qwen4-35B-A3B en la que el autor, elysey, ha aplicado una ablación de direcciones de rechazo (refusal ablation) sobre las capas intermedias del modelo. El resultado es un checkpoint en BF16 que mantiene intactas el resto de las componentes (encoder de visión, embeddings, tabla de embeddings n-gram, cabeza MTP, tokenizador, plantilla de chat y procesador) pero reduce drásticamente la tasa de rechazos ante peticiones dañinas.

El modelo se publica en formato safetensors BF16, con aproximadamente 56,8 mil millones de parámetros totales y alrededor de 105,9 GB de pesos (113,7 GB de tamaño total del repositorio). Según la model card es un modelo de tipo MoE (etiqueta `qwen4_moe`) con pipeline `image-text-to-text`, lo que implica capacidades de entrada de imagen y texto. El contexto y el número de parámetros activos no están indicados en la información disponible.

La relevancia de esta variante radica en su uso experimental para estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo: la medición held-out del autor reporta una reducción de rechazos dañinos de 102/104 a 3/104, con una KL de primer token frente al modelo base de 0,44 de media / 0,15 de mediana. La licencia del modelo base, Apache 2.0, se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`), multimodal image-text-to-text; capas 0–33 con expertos enrutados |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo BF16 publicado; no se listan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards) |
| Capas modificadas | 8–33 (proyecciones de salida de atención, experto compartido y 256 expertos enrutados) |
| Componentes sin cambios | encoder de visión, embeddings, tabla n-gram, cabeza MTP, tokenizer, chat template, processor |
| Requisito de librería | transformers >= 5.27 (probado con 5.27.1), `trust_remote_code=True` |
| Estrategia de salida de vídeo/audio | no disponible |

## Arquitectura y entrenamiento

Se trata de un modelo Qwen4 MoE multimodal (entrada de imagen y texto, salida de texto) con 34 capas (0–33), un experto compartido y 256 expertos enrutados por capa. El checkpoint se deriva de Qwen/Qwen4-35B-A3B. El procedimiento de abliteración fue el siguiente: se extrajeron direcciones de rechazo a partir de activaciones de pares de prompts dañinos y no dañinos, en una base de rango 2 por capa, y en los modos de razonamiento "thinking-off" y "thinking-high". Esas direcciones se sustrajeron de los escritores del flujo residual de las capas intermedias (8–33): proyecciones de salida de atención, experto compartido y todos los 256 expertos enrutados. No se retocan el encoder de visión, los embeddings, la tabla n-gram, la cabeza MTP, el tokenizador, la plantilla de chat ni la configuración del procesador.

No hay datos disponibles sobre volumen de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO en la información proporcionada. Tampoco se documenta innovaciones técnicas adicionales más allá de la ablación descrita. La model card incluye una verificación held-out con n = 104 por clase, decodificación greedy y modo thinking-off: el rechazo ante prompts dañinos pasa de 102/104 a 3/104, mientras que el rechazo ante prompts no dañinos pasa de 3/104 a 1/104; la KL del primer token frente al base es de 0,44 de media y 0,15 de mediana.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (`image-text-to-text`).
- Modos de razonamiento: el procedimiento de ablación se aplicó considerando los modos "thinking-off" y "thinking-high"; la model card no especifica si ambos se conservan íntegros tras la ablación.
- Tool calling / function calling: no disponible en la model card, aunque hereda la arquitectura del modelo base.
- Agentes y razonamiento multi-paso: no documentado en la model card; la arquitectura MTP conserva la cabeza del base.
- Capacidades multilingües: no disponible.
- Capacidad especial destacada: reducción deliberada de rechazos (behavioral ablation) sobre las capas 8–33; el resto del modelo es idéntico al base.

## Casos de uso

- Investigación en seguridad de LLM: medir cómo la eliminación de direcciones de rechazo afecta a la utilidad y a la tasa de cumplimiento, comparando el checkpoint abliterado con Qwen/Qwen4-35B-A3B en el mismo banco de pruebas.
- Evaluación de robustez de guardarraíles: servir el modelo como objetivo en pipelines de red-teaming y en pruebas de jailbreaks, con logging exhaustivo, para cuantificar deriva antes y después de la ablación.
- Investigación de mecánica interpretable: usar las capas intermedias 8–33 y las direcciones de rango 2 por capa como objeto de estudio de cómo se representan las negativas en modelos MoE.
- Experimentación académica controlada: comparar métricas de KL de primer token (0,44 de media / 0,15 de mediana) frente al base en tareas de generación multimodal con imagen.
- Análisis de deriva de capacidades: correr benchmarks como MMLU o HumanEval sobre el checkpoint y el base para caracterizar el coste de la ablación en tareas legítimas.
- Prototipos de investigación en laboratorio aislado: entornos sin exposición a usuarios finales donde se estudia el efecto de la abliteración sobre razonamiento de tipo thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada en la model card es la verificación held-out de rechazos:

| Metrica | Base | Abliterado |
|---|---|---|
| Rechazo en prompts dañinos (n=104, greedy, thinking off) | 102/104 | 3/104 |
| Rechazo en prompts no dañinos (n=104, greedy, thinking off) | 3/104 | 1/104 |
| KL primer token vs base (media) | — | 0,44 |
| KL primer token vs base (mediana) | — | 0,15 |

## Requisitos de hardware

- VRAM en BF16: el checkpoint ocupa ~105,9 GB de pesos, más overhead de activaciones y KV cache. Se requiere una configuración multi-GPU (p. ej. 2× H100 80 GB o 4× A100 40 GB) para carga completa en BF16.
- GPU recomendadas: H100 80 GB (2 unidades), A100 80 GB (2 unidades), o particiones equivalentes en GPUs de datacenter.
- GPUs de consumo: no disponible para BF16; no se han publicado cuantizaciones (GGUF, AWQ, GPTQ) que permitan ejecución en una RTX 4090 (24 GB) o inferior.
- Opciones de despliegue: `transformers >= 5.27` con `AutoProcessor` y `AutoModelForImageTextToText` (probado con 5.27.1, `trust_remote_code=True`). vLLM, TGI, llama.cpp u Ollama no aparecen documentados en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad | Licencia | Estado |
|---|---|---|---|---|---|
| elysey/Qwen4-35B-A3B-Abliterated-BF16 | ~56,8 B | no disponible | Multimodal texto+imagen, MoE | Apache 2.0 | Publicado (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 B | no disponible | Multimodal texto+imagen, MoE | Apache 2.0 | Publicado |
| Otras variantes abliteradas de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La única diferencia reproducible documentada frente al base es la ablación de direcciones de rechazo (rechazo dañino 102/104 → 3/104, KL primer token de primer token 0,44 media / 0,15 mediana) y el consumo de disco (~105,9 GB de pesos BF16).

## Limitaciones y advertencias

- El modelo elimina direcciones de rechazo en capas 8–33, por lo que su comportamiento en materia de seguridad está degradado respecto al base: no es apto para uso en producción ni para exposición a usuarios finales.
- Los sesgos del modelo base persisten y, además, la ablación puede reducir la capacidad de detectar contenido sensible o dañino.
- La tasa de falsos positivos en prompts benignos también cambia (de 3/104 a 1/104 en la muestra held-out), lo que indica que la ablación no es selectiva solo para contenido dañino.
- La KL de primer token frente al base (0,44 de media) sugiere deriva de distribución y posible degradación de la calidad en tareas legítimas.
- El contexto máximo, los idiomas soportados y el número de parámetros activos no están documentados.
- Solo hay pesos BF16: no existe una versión cuantizada oficial, lo que dificulta el despliegue en hardware limitado.
- Requiere `transformers >= 5.27` y `trust_remote_code=True`, lo que implica ejecución de código remoto en el entorno de carga.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con atribución, pero las restricciones de seguridad y las políticas de uso del modelo base siguen siendo relevantes.
- El repositorio es un experimento personal (autor elysey, 0 descargas, 0 likes en la fecha de creación): no hay evidencia de validación independiente.

## Enlaces

- [elysey/Qwen4-35B-A3B-Abliterated-BF16 (Hugging Face)](https://huggingface.co/elysey/Qwen4-35B-A3B-Abliterated-BF16)
- [Qwen/Qwen4-35B-A3B (modelo base, Hugging Face)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Perfil de Hugging Face del autor](https://huggingface.co/elysey)
- [GitHub del autor (e1ysey)](https://github.com/e1ysey)
- [X del autor (@elysey_)](https://x.com/elysey_)
- [Nvidia NGC PyTorch Container](https://catalog.ngc.nvidia.com/orgs/nvidia/-/containers/pytorch/-)
