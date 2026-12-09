# lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Surprisal-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-Fable-No-Surprisal-GPT-OSS es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) que hereda la arquitectura transformer densa de la familia Qwen2.5 de Alibaba. El ajuste se ha realizado empleando la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permitió entrenar el doble de rápido.

El modelo parte de la versión Instruct de Qwen2.5-1.5B, que ya incorpora alineamiento mediante instrucciones, y sobre ella se aplica un entrenamiento adicional cuyo nombre sugiere una combinación de técnicas o datasets (las siglas KK, SGR, Fable y "No-Surprisal" no se detallan en la model card). El resultado es un modelo conversacional orientado a generación de texto en inglés, con soporte para text-generation-inference y compatible con endpoints de Hugging Face.

Su relevancia radica en ser un ejemplo de ajuste fino eficiente de un modelo pequeño (1,5B) mediante Unsloth, lo que permite a desarrolladores con recursos limitados adaptar modelos base a dominios o estilos concretos. No obstante, la información publicada por el autor es mínima: no se detallan los datos de entrenamiento, los hiperparámetros ni los resultados de evaluación, por lo que su comportamiento específico más allá del modelo base no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo transformers con safetensors, es cuantizable a GGUF, AWQ, GPTQ, etc. mediante herramientas externas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only denso con atención de múltiples cabezas y mecanismos de atención con RoPE (rotary positional embeddings), tal como corresponde a la familia Qwen2.5. El modelo base, Qwen2.5-1.5B-Instruct, fue preentrenado por Alibaba con un corpus multilingüe y posteriormente alineado mediante instrucciones y preferencias humanas. Sobre esta base, el autor aplicó un ajuste fino supervisado (SFT) utilizando Unsloth y TRL, según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni las técnicas específicas asociadas a los términos del nombre del modelo (KK, SGR, Fable, No-Surprisal). La model card únicamente menciona que el entrenamiento fue "2x faster" gracias a Unsloth, pero no aporta detalles sobre hiperparámetros, precisión (fp16, bf16, LoRA, QLoRA) ni duración del entrenamiento. Tampoco se documentan innovaciones técnicas propias más allá del uso de las herramientas mencionadas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades del modelo base.
- Soporte de tool calling / function calling: no documentado específicamente para este fine-tune; el modelo base Qwen2.5-Instruct sí lo soporta, pero no se confirma que se haya preservado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 es multilingüe; el fine-tune declara únicamente "en".
- Modo thinking: no disponible.
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: al ser un modelo de 1,5B parámetros, puede desplegarse en una sola GPU consumer y servir como base para experimentar con prompts y flujos conversacionales antes de escalar a modelos mayores.
- Ajuste fino adicional en dominios concretos: al estar ya ajustado y disponible en safetensors con licencia Apache 2.0, sirve como punto de partida para nuevos fine-tunes con Unsloth o TRL en tareas específicas (clasificación, extracción, resumen).
- Generación de texto en entornos con recursos limitados: su tamaño permite ejecución en CPU o GPU de gama media, adecuado para demos, notebooks y entornos de investigación con presupuesto reducido.
- Experimentación académica sobre técnicas de ajuste: el nombre del modelo sugiere variantes experimentales (KK, SGR, Fable, No-Surprisal), por lo que puede emplearse para estudiar el efecto de dichas técnicas frente al modelo base.
- Evaluación comparativa de fine-tunes pequeños: útil como referencia en estudios que comparan el rendimiento de ajustes finos de Qwen2.5-1.5B frente al original.
- Despliegue en endpoints compatibles de Hugging Face: la etiqueta endpoints_compatible indica que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base u otros fine-tunes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos (1,54B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 3070, RTX 4070, A10, L4). Para cuantización 4/8 bits, cabe en GPUs con 4-6 GB (GTX 1650, RTX 3050).
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer modernas, incluso en configuraciones de 4 bits en GPUs de gama baja.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta presente), vLLM, llama.cpp/Ollama (requiere conversión a GGUF), TGI, y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Surprisal-GPT-OSS | 1,54B | no disponible | Apache 2.0 | Hugging Face | Fine-tune de Qwen2.5-1.5B-Instruct sin benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ModelScope | Modelo base oficial, con benchmarks publicados por Alibaba |
| unsloth/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face | Versión del modelo base optimizada para fine-tuning con Unsloth |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor, licencia más restrictiva |

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, hiperparámetros y evaluación: impide conocer qué comportamientos específicos introduce el fine-tune respecto al modelo base.
- Riesgo de alucinación: inherente a modelos de 1,5B parámetros, especialmente en tareas de razonamiento complejo, matemáticas o conocimiento factual.
- Sesgos: no documentados; el modelo base Qwen2.5 puede presentar sesgos de género, culturales o lingüísticos que el fine-tune no corrige necesariamente.
- Limitación de idioma: la model card declara únicamente inglés, aunque el modelo base es multilingüe; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: no se confirma la longitud de contexto efectiva tras el fine-tune; podría haberse reducido respecto a los 32.768 tokens del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la procedencia de los datos de ajuste.
- Sin descargas ni likes en el momento de la consulta: modelo sin validación por parte de la comunidad, lo que desaconseja su uso en producción sin evaluación previa.
- El nombre del modelo sugiere experimentación con técnicas no estándar; sin documentación, no es posible verificar su estabilidad o calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Surprisal-GPT-OSS
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
