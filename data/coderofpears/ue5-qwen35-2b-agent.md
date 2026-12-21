# coderofpears/ue5-qwen35-2b-agent

## Resumen

`coderofpears/ue5-qwen35-2b-agent` es un ajuste fino completo (full fine-tune, sin LoRA) del modelo base `Qwen/Qwen3.5-2B-Base`, orientado a tareas de agente sobre Unreal Engine 5. El modelo ha sido entrenado por el usuario `coderofpears` sobre datasets reales de Hugging Face relacionados con código y preguntas y respuestas de Unreal Engine 5, complementados con datos de conversación general (`smol-smoltalk`), y posteriormente refinado mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo.

El modelo cuenta con aproximadamente 2.213 millones de parámetros (2,2B) en formato safetensors, con un tamaño de repositorio de 4,4 GB, lo que sugiere pesos en precisión de 16 bits. Su relevancia radica en ser un ejemplo de especialización vertical de un modelo pequeño para un dominio técnico concreto (desarrollo de videojuegos en Unreal Engine 5) combinando supervisión fina con refuerzo, aunque la información pública disponible sobre el modelo es muy limitada.

No se dispone de datos publicados sobre arquitectura interna detallada, longitud de contexto, licencia explícita ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, detalles internos no disponibles) |
| Parámetros totales | 2.213.241.664 (aproximadamente 2,2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "Base licence applies", es decir, se hereda la licencia del modelo base Qwen3.5-2B-Base) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 4,4 GB |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B-Base`, un transformer de aproximadamente 2,2B de parámetros. Sobre esa base se ha realizado un ajuste fino completo (full fine-tune, sin adaptadores LoRA) utilizando varios datasets públicos de Hugging Face: `AdamCodd/unreal-engine-5-code`, `RandomSpeakingApe/UnrealEngineCodeDocument`, `HuggingFaceTB/smol-smoltalk` y, de forma opcional, `TunstallTensor/unreal-engine-5.7-qa`. Esta combinación mezcla datos de código y documentación de Unreal Engine 5 con datos de conversación general para preservar capacidades de diálogo.

Tras el ajuste supervisado, el autor aplica GRPO (Group Relative Policy Optimization), un método de aprendizaje por refuerzo que optimiza respuestas comparando grupos de generaciones, típicamente usado para mejorar razonamiento y seguimiento de instrucciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets, hiperparámetros ni la recompensa utilizada en GRPO.

## Capacidades

- Generación de texto y código, presumiblemente especializada en código y documentación de Unreal Engine 5.
- Razonamiento y respuesta a preguntas técnicas sobre Unreal Engine 5 (según el dataset de QA incluido).
- Conversación multi-turno básica gracias a la inclusión de `smol-smoltalk`.
- Capacidad de agente: el nombre del modelo (`agent`) sugiere orientación a tareas de agente, aunque no se detallan mecanismos de tool calling ni function calling.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de código para Unreal Engine 5: el modelo puede generar fragmentos de C++ o Blueprints textuales y responder dudas sobre APIs de UE5, gracias al ajuste sobre datasets de código de Unreal Engine.
- Documentación técnica automatizada: generación de explicaciones y resúmenes de clases, funciones y patrones de Unreal Engine 5 a partir de consultas en lenguaje natural.
- Soporte a desarrolladores noveles: respuesta a preguntas frecuentes sobre Unreal Engine 5 usando el dataset de QA incluido en el entrenamiento.
- Prototipado de agentes de dominio: el modelo puede servir como base para pipelines de agente en herramientas de desarrollo de videojuegos, aunque requeriría validación de sus capacidades de tool calling.
- Chat técnico multi-turno: conversaciones de soporte sobre desarrollo de juegos con contexto limitado, apoyándose en los datos de `smol-smoltalk` para mantener fluidez conversacional.
- Experimentación en investigación: caso de estudio de full fine-tune + GRPO sobre un modelo de 2,2B para un dominio vertical, útil para comparar con enfoques LoRA.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2,2B, puede ejecutarse en GPUs de consumo con cuantización, aunque no se han publicado guías oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5–5 GB en fp16/bf16 (2,2B parámetros × 2 bytes más overhead); alrededor de 1,5–2 GB en cuantización de 4 bits (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 en fp16, y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en fp16, y en GPUs de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: al estar en formato safetensors, es compatible con vLLM, TGI, transformers y, tras conversión, con llama.cpp u Ollama (no se han publicado conversiones GGUF oficiales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| coderofpears/ue5-qwen35-2b-agent | ~2,2B | no disponible | no disponible (hereda la del base) | Hugging Face, 0 descargas | Fine-tune de dominio UE5 con GRPO |
| Qwen/Qwen3.5-2B-Base | ~2,2B | no disponible en la información | no disponible en la información | Hugging Face (modelo base) | Modelo base generalista sin especializar |
| Modelos de código de ~2-3B (p. ej. familia Qwen-Coder) | ~1,5–3B | variable | variable | Hugging Face | Alternativas generalistas de código; no especializadas en UE5 |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Información muy escasa: no se publican benchmarks, contexto, idiomas ni licencia explícita, lo que dificulta evaluar su calidad real.
- Licencia: la model card indica "Base licence applies", por lo que el uso comercial dependerá de la licencia del modelo base Qwen3.5-2B-Base, que debe verificarse antes de producción.
- Riesgo de alucinación: como todo modelo de 2,2B ajustado sobre datos de dominio, puede generar APIs o funciones inexistentes de Unreal Engine 5; se recomienda validación humana.
- Especialización estrecha: el ajuste sobre datasets de UE5 puede degradar capacidades generales respecto al modelo base, aunque se incluyó `smol-smoltalk` para mitigarlo.
- Sin garantías de tool calling ni de comportamiento de agente fiable: el nombre del modelo sugiere orientación a agente, pero no hay documentación que lo respalde.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- Repositorio de 4,4 GB para 2,2B parámetros: compatible con pesos en fp16/bf16, pero sin cuantizaciones oficiales publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/coderofpears/ue5-qwen35-2b-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de código UE5: https://huggingface.co/datasets/AdamCodd/unreal-engine-5-code
- Dataset de documentación UE5: https://huggingface.co/datasets/RandomSpeakingApe/UnrealEngineCodeDocument
- Dataset de conversación: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de QA UE5 (opcional): https://huggingface.co/datasets/TunstallTensor/unreal-engine-5.7-qa
