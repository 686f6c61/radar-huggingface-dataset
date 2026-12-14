# Amperaofficialgoup-26/AOGIx-3B-v1

## Resumen

AOGIx-3B-v1 es un adaptador LoRA (PEFT) publicado por el usuario Amperaofficialgoup-26 sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, es decir, una versión cuantizada en 4 bits de Qwen2.5-3B-Instruct de Alibaba. El repositorio contiene únicamente los pesos del adaptador en formato safetensors, no un modelo completo, y está etiquetado como resultado de un ajuste supervisado (SFT) realizado con las librerías `trl` y `unsloth` sobre el modelo base.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B, con aproximadamente 3.000 millones de parámetros y una ventana de contexto de 32.768 tokens en la versión original de Qwen2.5-3B-Instruct. Al tratarse de un adaptador LoRA sobre una base cuantizada en 4 bits, su interés práctico reside en la posibilidad de aplicar un ajuste específico de dominio sobre un modelo pequeño y desplegable en hardware de consumo, aunque la información pública del repositorio es mínima.

El repositorio no incluye model card descriptiva, licencia declarada, idiomas soportados ni detalles del dataset de entrenamiento, por lo que la evaluación de su calidad y adecuación a producción queda limitada a lo que se puede inferir del modelo base y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) con adaptador LoRA/PEFT |
| Parametros totales | ~3B en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según Qwen2.5-3B-Instruct; no confirmado en el adaptador) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta múltiples idiomas, pero el adaptador no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, una versión del modelo Qwen2.5-3B-Instruct cuantizada en 4 bits mediante bitsandbytes. La arquitectura subyacente es un transformer decoder-only con atención completa, RoPE y las mejoras habituales de la familia Qwen2.5 (atención con GQA en el modelo base, tokenizador multilingüe). El adaptador en sí es un conjunto de matrices LoRA de bajo rango inyectadas en las capas lineales del transformer.

Las etiquetas del repositorio indican que el entrenamiento se realizó mediante SFT (supervised fine-tuning) con `trl` y `unsloth`, lo que sugiere un pipeline de ajuste supervisado sobre pares instrucción-respuesta. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del adaptador (rango, alpha, módulos objetivo). Tampoco se documenta ninguna innovación técnica específica más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto conversacional en formato instrucción, heredada de Qwen2.5-3B-Instruct.
- Razonamiento básico y respuesta a preguntas generales, limitado por el tamaño de 3B parámetros.
- Generación de código y matemáticas a nivel de modelo pequeño, sin datos específicos del adaptador.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto de 32.768 tokens del modelo base.
- Capacidad multilingüe potencial heredada de Qwen2.5 (no confirmada para el adaptador).
- No se documenta soporte de tool calling, function calling, modo thinking, visión ni audio en el adaptador.

## Casos de uso

- Asistente conversacional de dominio específico: el adaptador puede desplegarse sobre el modelo base para responder consultas dentro del nicho para el que fue ajustado, con la ventaja de que el modelo completo cabe en GPUs de consumo gracias a la cuantización en 4 bits.
- Prototipado rápido de chatbots: al ser un adaptador LoRA, se puede cargar sobre el modelo base con `peft` en pocos minutos y probar el comportamiento ajustado sin necesidad de reentrenar.
- Experimentación académica con SFT: útil como ejemplo reproducible de un pipeline `unsloth` + `trl` para investigadores que quieran replicar el ajuste o comparar técnicas de fine-tuning.
- Despliegue en entornos con recursos limitados: el modelo base en 4 bits ocupa aproximadamente 2-3 GB de VRAM, lo que permite ejecutarlo en GPUs consumer como RTX 3060 o superiores.
- Generación de texto en pipelines de texto a texto: integrable vía `transformers` con `PeftModel` para tareas de resumen, reescritura o clasificación generativa dentro del dominio ajustado.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia para medir el impacto de un ajuste SFT sobre una base pequeña frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para el modelo base en 4 bits más el adaptador LoRA (estimación basada en el tamaño de Qwen2.5-3B en bnb-4bit; no confirmada en el repositorio).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM efectiva.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF, paso no documentado en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AOGIx-3B-v1 (este) | ~3B + LoRA | 32.768 (heredado) | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 (según Qwen2.5) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | Hugging Face, Meta |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face, Microsoft |

El adaptador no aporta datos de rendimiento propios, por lo que la comparación se limita a parámetros y contexto heredados del modelo base. Frente a Qwen2.5-3B-Instruct original, la única diferencia documentada es el ajuste SFT, cuyo efecto no está cuantificado.

## Limitaciones y advertencias

- Ausencia de model card: no hay información sobre el dataset de entrenamiento, lo que impide evaluar sesgos, dominios cubiertos y riesgos de alucinación específicos.
- Licencia no declarada: no se puede asumir uso comercial permitido; la licencia del adaptador es desconocida y la del modelo base (Qwen2.5) debe verificarse por separado.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- El adaptador está entrenado sobre una base cuantizada en 4 bits; fusionarlo con el modelo en precisión completa puede degradar o alterar su comportamiento.
- Sin datos de evaluación: no hay benchmarks que respalden mejoras frente al modelo base.
- Repositorio con 0 descargas y 0 likes, sin señales de mantenimiento ni soporte.
- Idiomas soportados no declarados; el comportamiento multilingüe depende enteramente del modelo base.
- No se documenta soporte de tool calling ni capacidades de agente, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Amperaofficialgoup-26/AOGIx-3B-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Qwen2.5-3B-Instruct (original): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper de referencia citado en tags (LoRA): https://arxiv.org/abs/1910.09700
