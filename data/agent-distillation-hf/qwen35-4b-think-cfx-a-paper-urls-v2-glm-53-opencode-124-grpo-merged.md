# agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-grpo-merged

## Resumen

El modelo `qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-grpo-merged` es un ajuste fino derivado de la familia Qwen 3.5, publicado por el colectivo `agent-distillation-hf` bajo la etiqueta `agent-distill`. Se trata de un modelo de 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) orientado a generación de texto y a conversaciones multimodales de tipo imagen-texto-a-texto, según los tags de Hugging Face. El identificador delata su procedencia: es el resultado de fusionar un LoRA de GRPO (optimización de política proximal relativa a grupo) sobre un modelo previamente sometido a SFT (ajuste supervisado), ambos entrenados sobre una tarea concreta de agente denominada `paper-urls-v2` con la herramienta `opencode` en versión 1.2.4.

El modelo forma parte de una línea de experimentos de destilación de agentes: un modelo profesor (presumiblemente GLM-5.3, a juzgar por el fragmento `glm-53` del nombre) genera trayectorias que se usan para ajustar un modelo alumno de menor tamaño. La relevancia de esta ficha es doble: por un lado, documenta un caso real de destilación de agentes con RL sobre un modelo de 4B; por otro, advierte de que se trata de un artefacto de investigación con escasa documentación pública, cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados.

Arquitectónicamente, el modelo hereda la base Qwen 3.5 (tag `qwen3_5`), por lo que se espera un transformer denso con capacidades multimodales de entrada (imagen-texto-a-texto) y un modo de razonamiento explícito (el fragmento `think` del nombre). No obstante, no hay información publicada sobre longitud de contexto, composición del dataset ni hiperparámetros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen 3.5 (tag `qwen3_5`), con entrada multimodal imagen-texto |
| Parametros totales | 4.539.265.536 (aprox. 4,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 9,3 GB) |
| Libreria | Transformers |
| Pipeline | text-generation |
| Modelo base | `agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-sft-merged` |
| Metodo de ajuste | SFT + GRPO (LoRA fusionado) |
| Tarea de entrenamiento | `paper-urls-v2` con `opencode@1.2.4` |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos: un LoRA entrenado con GRPO (`...-grpo-lora`) se ha integrado en el checkpoint SFT (`...-sft-merged`), que a su vez parte de una base Qwen 3.5 de 4B. La cadena de entrenamiento es, por tanto, base Qwen 3.5 → SFT sobre trayectorias de agente → GRPO con recompensa sobre la misma tarea → fusión del adaptador. El nombre codifica el experimento: tarea `paper-urls-v2`, herramienta `opencode@1.2.4`, profesor presumiblemente GLM-5.3 (`glm-53`), 124 muestras o pasos de entrenamiento (`124`).

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, la función de recompensa del GRPO ni los hiperparámetros (learning rate, tamaño de lote, número de rollouts). Tampoco se especifica si el SFT incluyó datos multimodales o si la capacidad imagen-texto proviene únicamente de la base Qwen 3.5. La etiqueta `think` sugiere que el modelo conserva el modo de razonamiento con etiquetas think heredado de la familia Qwen 3.x, pero no hay confirmación en la model card.

La innovación técnica destacable es el uso de GRPO sobre una tarea de agente concreta (extracción o verificación de URLs de papers, a juzgar por `paper-urls-v2`) para reforzar el comportamiento multi-paso con llamadas a herramientas. Es un ejemplo de destilación de agente: un profesor grande genera trayectorias, un alumno pequeño las imita por SFT y luego se refina por RL con recompensa verificable.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `text-generation`.
- Entrada multimodal imagen-texto (tag `image-text-to-text`), presumiblemente heredada de la base Qwen 3.5.
- Modo de razonamiento explícito (etiquetas think), indicado por el fragmento `think` del identificador.
- Ejecución de tareas de agente con llamadas a herramientas, específicamente entrenado para `opencode@1.2.4`.
- Razonamiento multi-paso orientado a una tarea concreta de manejo de URLs de papers (`paper-urls-v2`).
- Soporte de tool calling / function calling: probable por herencia de Qwen 3.5 y por el entrenamiento con `opencode`, aunque no se documenta explícitamente.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades de audio, visión avanzada ni decodificación especulativa.

## Casos de uso

- Extracción y verificación de URLs de papers académicos: el modelo fue entrenado específicamente para la tarea `paper-urls-v2`, por lo que puede usarse como componente de un pipeline que, dada una referencia bibliográfica o un PDF, devuelva la URL canónica del paper. Es su caso de uso más directo y el único con evidencia de entrenamiento.
- Agente de navegación con `opencode`: al haberse ajustado con la herramienta `opencode@1.2.4`, puede integrarse en flujos de agente que ejecuten comandos y editen ficheros en un entorno de desarrollo, aunque conviene validar el comportamiento antes de producción.
- Asistente de investigación reproducible: combinado con un recuperador documental, puede generar fichas de papers con enlaces verificables, aprovechando su especialización en URLs y su modo de razonamiento.
- Prototipado de agentes en local: con 4,5 B de parámetros y pesos safetensors de 9,3 GB, cabe en una GPU de consumo de 24 GB en FP16 (con cuantización a 8 bits o 4 bits, en 12-16 GB), lo que permite experimentar con RL de agentes sin infraestructura grande.
- Generación de código y comandos de shell en el contexto de `opencode`: el ajuste con esta herramienta sugiere familiaridad con edición de ficheros y ejecución de comandos, útil para tareas de automatización de desarrollo.
- Evaluación de técnicas de destilación de agentes: como artefacto de investigación, sirve para reproducir y comparar la cadena SFT + GRPO frente a alternativas, midiendo la ganancia del RL sobre el SFT.
- Base para nuevos ajustes: al ser un modelo pequeño y abierto en pesos, puede servir como punto de partida para SFT adicional en dominios concretos, siempre que se aclare la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: alrededor de 5 GB de pesos, 8-10 GB totales.
- VRAM estimada en cuantización 4 bits: alrededor de 2,5-3 GB de pesos, 6-8 GB totales.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 sin problemas; en RTX 4080 (16 GB) en FP16 con contexto limitado o en 8 bits; en RTX 4060 Ti (16 GB) en 8 bits; en GPUs de 8 GB solo con cuantización 4 bits.
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para este tamaño, pero útiles para servir muchas peticiones concurrentes o para reentrenar.
- Opciones de despliegue: Transformers (nativo), vLLM y TGI para serving con throughput alto; llama.cpp y Ollama requerirían conversión a GGUF, que no está publicada.
- Latencia y throughput: no disponibles; para un modelo denso de 4,5 B en una RTX 4090 se puede esperar un throughput del orden de decenas de tokens por segundo por petición, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `qwen35-4b-...-grpo-merged` (este) | 4,5 B | No disponible | No disponible | Pesos safetensors en HF | Ajuste de agente específico, sin benchmarks |
| Qwen 3.5 4B base | ~4 B | No disponible en esta ficha | Según Qwen (no confirmada aquí) | Público en HF | Base generalista, sin ajuste de agente |
| Qwen 2.5 3B / 7B | 3 B / 7 B | 32K-128K según variante | Apache 2.0 en la mayoría de variantes | Público en HF | Alternativa consolidada y documentada |
| Llama 3.2 3B | 3 B | 128K | Llama 3.2 Community License | Público en HF | Multimodal en la variante 11B; la 3B es solo texto |

La comparación cuantitativa no es posible porque el modelo no publica benchmarks ni contexto. Frente a las alternativas, la diferencia principal es la especialización en una tarea de agente concreta y la falta de documentación, licencia e idiomas declarados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real, más allá de lo que herede de Qwen 3.5.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, y el ajuste sobre 124 muestras o pasos (`124` en el nombre) sugiere un entrenamiento pequeño y potencialmente sobreajustado a la tarea `paper-urls-v2`.
- Riesgo de sobreajuste y olvido catastrófico: el SFT y el GRPO sobre una tarea muy concreta pueden degradar capacidades generales de la base.
- Riesgo de alucinación en URLs y referencias: precisamente en su dominio de entrenamiento, el modelo puede inventar enlaces plausibles; conviene verificar cada URL con una comprobación HTTP.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas o documentos extensos sin medir empíricamente el límite.
- Modelo de investigación con cero descargas y cero likes: no hay comunidad que haya validado su comportamiento; trátese como artefacto experimental.
- La fusión de LoRA puede introducir diferencias numéricas frente al adaptador original; no se documenta la herramienta de fusión ni la precisión usada.
- El nombre incluye referencias a un profesor (`glm-53`) y a una herramienta (`opencode@1.2.4`) que no se detallan en la model card; la reproducibilidad es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-grpo-merged
- Modelo base (SFT fusionado): https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA de GRPO: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-paper-urls-v2-glm-53-opencode-124-grpo-lora
- Perfil del autor: https://huggingface.co/agent-distillation-hf
