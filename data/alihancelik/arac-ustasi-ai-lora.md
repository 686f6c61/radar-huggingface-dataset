# AlihanCelik/arac-ustasi-ai-lora

## Resumen

arac-ustasi-ai-lora es un ajuste fino (LoRA) del modelo Qwen2.5-3B-Instruct, desarrollado por AlihanCelik y publicado en Hugging Face bajo licencia Apache 2.0. El nombre sugiere un asistente orientado al sector de la automoción ("arac ustasi" se traduce del turco como "maestro de coches" o mecánico), aunque la model card no documenta explícitamente el conjunto de datos ni el objetivo concreto del entrenamiento. Se trata de un modelo derivado de la familia Qwen2 de Alibaba, con 3.000 millones de parámetros en su variante Instruct.

El modelo base, Qwen2.5-3B-Instruct, es un transformer decoder-only denso con una ventana de contexto nativa de 32.768 tokens, entrenado para instrucciones y conversación. El ajuste fino se realizó con Unsloth, una librería de entrenamiento optimizada que acelera el fine-tuning de LoRA, y el resultado se publica en formato safetensors con un tamaño de repositorio de 0,1 GB, lo que indica que probablemente se distribuyen únicamente los adaptadores LoRA y no los pesos completos fusionados.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no incluye datos de evaluación, y la model card es una plantilla autogenerada por Unsloth sin información sobre el dataset, la metodología o el rendimiento. Para cualquier uso en producción sería necesario validar empíricamente el comportamiento del modelo, ya que la documentación disponible es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no confirmada para el adaptador) |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit; el adaptador LoRA en safetensors (no se documentan otras cuantizaciones) |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 soporta multilingue, pero el ajuste declara solo ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base en bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre unsloth/Qwen2.5-3B-Instruct-bnb-4bit, que a su vez es una versión cuantizada en 4 bits del Qwen2.5-3B-Instruct original. Qwen2.5-3B-Instruct emplea una arquitectura transformer decoder-only densa con atención de múltiples cabezas, activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba con un corpus multilingüe y posteriormente alineado mediante instrucciones y preferencias.

El entrenamiento del ajuste fino se realizó con Unsloth, que según la model card permitió un entrenamiento "2x más rápido". No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO adicional, ni hiperparámetros como el rango LoRA, la tasa de aprendizaje o el número de épocas. Tampoco se documenta si el adaptador se fusionó con los pesos base o se distribuye por separado; el tamaño del repositorio (0,1 GB) sugiere que se trata de adaptadores LoRA sin fusionar. No hay innovaciones técnicas documentadas más allá del uso de Unsloth.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento básico y respuesta a instrucciones, con calidad limitada por el tamaño de 3B parámetros.
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades del modelo base.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no validado para el adaptador).
- Capacidad multilingüe del modelo base, aunque la model card declara únicamente inglés para este ajuste.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de atención al cliente en talleres mecánicos: el modelo podría gestionar conversaciones multi-turno sobre diagnósticos básicos, presupuestos y mantenimiento, aprovechando la ventana de contexto de 32.768 tokens del modelo base para mantener historial de conversación extenso.
- Clasificación y extracción de información de descripciones de averías: dado su tamaño reducido, es viable desplegarlo en entornos con recursos limitados para procesar textos de partes de taller y extraer entidades (piezas, síntomas, códigos de error).
- Generación de respuestas FAQ en portales de automoción: el ajuste podría haberse orientado a dominios específicos del sector, aunque no hay evidencia documentada del dataset utilizado.
- Prototipado rápido de chatbots de dominio: al ser un adaptador LoRA de 0,1 GB, permite iterar y desplegar en GPUs de consumo con cuantización adicional.
- Fine-tuning adicional sobre dominios concretos: el adaptador puede servir como punto de partida para nuevos ajustes con Unsloth o PEFT en tareas específicas del sector.
- Evaluación comparativa de técnicas de fine-tuning: útil en investigación para comparar el efecto de LoRA con Unsloth frente a otros métodos sobre Qwen2.5-3B.
- Despliegue en edge o entornos con presupuesto de VRAM reducido: con cuantización a 4 bits, el modelo base ocupa aproximadamente 2 GB, lo que permite ejecutarlo en GPUs consumer modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en cuantización 4 bits (modelo base bnb-4bit), 6-7 GB en FP16 (3B parámetros), más overhead del adaptador LoRA (0,1 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para FP16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM en cuantización 4 bits, y en 8 GB en FP16 con margen ajustado.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (previa fusión de pesos), llama.cpp/Ollama (requiere conversión a GGUF), TGI (text-generation-inference, etiquetado en el repo).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arac-ustasi-ai-lora | 3B (LoRA sobre Qwen2.5-3B) | 32.768 (heredado, no confirmado) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3B | 32.768 | apache-2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3B | 128.000 | Llama 3.2 Community License | Hugging Face, muy popular |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face, muy popular |

El modelo carece de benchmarks publicados que permitan comparar su rendimiento real frente a estas alternativas. Su principal diferenciador sería el ajuste específico de dominio, no documentado.

## Limitaciones y advertencias

- No hay información sobre el dataset de entrenamiento, por lo que se desconocen los sesgos introducidos por el ajuste fino.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en dominios técnicos como mecánica o automoción.
- La model card declara únicamente inglés; el comportamiento en castellano no está validado y podría degradarse respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene verificar las condiciones del modelo base (también Apache 2.0).
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni evaluación independiente.
- No se especifica si los pesos están fusionados o son solo adaptadores LoRA; esto afecta al proceso de despliegue.
- El contexto de 32.768 tokens es el del modelo base y no se ha confirmado que el ajuste LoRA lo preserve.
- No apto para producción sin una evaluación empírica previa del comportamiento en la tarea objetivo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AlihanCelik/arac-ustasi-ai-lora)
- [Modelo base: unsloth/Qwen2.5-3B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Familia Qwen2.5 (Alibaba)](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
