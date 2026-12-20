# mhseo2/Qwen3-8B-Base-OT3Math-SFT-step750

## Resumen

Qwen3-8B-Base-OT3Math-SFT-step750 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-8B-Base, publicado por el usuario mhseo2 en Hugging Face. El ajuste se ha realizado sobre el conjunto de datos knowledge-distillation/openthoughts3_math, compuesto por 103.760 conversaciones de dos turnos orientadas a razonamiento matemático, con trazas de razonamiento etiquetas think que terminan en una respuesta en formato \boxed{}.

El modelo tiene 8.190.735.360 parámetros y se distribuye únicamente en pesos bf16 (sin cuantizaciones publicadas), con una longitud de secuencia de entrenamiento de 32.768 tokens. Se trata de un step 750 de un plan de 2000, sin evaluación publicada, por lo que debe considerarse un artefacto experimental de investigación más que un modelo listo para producción.

Su relevancia radica en que ilustra un patrón de ajuste especializado en matemáticas y razonamiento sobre la familia Qwen3, con una plantilla ChatML modificada para preservar las trazas de razonamiento en todos los turnos del asistente, un detalle técnico poco habitual que afecta directamente a cómo debe desplegarse el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modelo base Qwen/Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud de secuencia de entrenamiento; media 13,8k, p99 16,8k, max 16,8k) |
| Tipos de cuantizacion | no disponible (solo pesos bf16 publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer denso de 8,19 mil millones de parámetros. El ajuste se realizó mediante SFT con el framework verl (FSDP sobre 3 GPU) en precisión bf16, con AdamW, learning rate 5e-6, scheduler coseno con 3% de warmup, weight decay 0.01 y grad clip 1.0. El batch global fue de 255 y la longitud de secuencia de 32.768 tokens, suficiente para no truncar ningún ejemplo del dataset (máximo 16,8k tokens).

El dataset knowledge-distillation/openthoughts3_math contiene 103.760 conversaciones de dos turnos. Cada mensaje del asistente incluye una traza de razonamiento etiquetas think que finaliza en una respuesta \boxed{}, y el modelo se entrena para reproducir ese formato. Un detalle técnico destacable: se usa una plantilla ChatML simple sin lógica de pensamiento, porque la plantilla nativa de Qwen3 elimina las etiquetas think de todos los turnos del asistente salvo el último, lo que habría borrado el razonamiento de los objetivos de entrenamiento. No existe flag enable_thinking aplicable. El turno termina con el token <|im_end|> (151645), declarado tanto en config.json como en generation_config.json; el generation_config.json original de Qwen3-8B-Base indica 151643, lo que produce un modelo que nunca termina bajo vLLM. Se recomienda generar con max_new_tokens en torno a 16384.

## Capacidades

- Generación de texto con trazas de razonamiento explícitas en etiquetas think seguidas de respuesta final en \boxed{}.
- Razonamiento matemático y resolución de problemas paso a paso, especialidad principal del ajuste.
- Conversación multi-turno (formato de dos turnos en el dataset de entrenamiento).
- Generación de código y matemáticas heredada del modelo base Qwen3-8B-Base (no verificada en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, mediante las trazas de razonamiento entrenadas, sin evaluación publicada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento: implícito en la plantilla ChatML personalizada, sin flag enable_thinking.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en ajuste fino matemático: el checkpoint sirve como referencia reproducible de un pipeline SFT con verl sobre openthoughts3_math, útil para estudiar cómo evoluciona el rendimiento a lo largo de los pasos de entrenamiento (step 750 de 2000).
- Generación de soluciones matemáticas con traza: el modelo produce razonamiento etiquetas think y respuesta \boxed{}, adecuado para experimentos de destilación de conocimiento o generación de datos sintéticos de matemáticas.
- Evaluación comparativa de checkpoints intermedios: al ser un step intermedio, permite analizar curvas de aprendizaje frente al modelo base y frente a checkpoints posteriores.
- Prototipado de asistentes matemáticos en entornos de investigación: con 32.768 tokens de contexto, puede manejar problemas largos con enunciados extensos y múltiples pasos.
- Base para posteriores ajustes (RLHF/DPO): al estar en bf16 y con licencia Apache 2.0, puede utilizarse como punto de partida para etapas adicionales de alineamiento.
- Despliegue experimental con vLLM o TGI: el modelo es compatible con text-generation-inference y endpoints_compatible, siempre que se ajuste el token de parada a 151645 y max_new_tokens a ~16384.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint "not yet evaluated".

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo de pesos (tamaño del repo), más overhead de KV cache; con contexto de 32.768 tokens la KV cache añade varios GB adicionales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para bf16 con contexto completo; en consumer GPU, una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado, pero el contexto de 32k requiere cuantización o GPUs de mayor memoria.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) con contexto reducido; para contexto completo conviene cuantizar (no hay cuantizaciones publicadas, habría que generarlas).
- Opciones de despliegue: vLLM (con el caveat del token de parada 151645 y max_new_tokens ~16384), TGI (text-generation-inference), transformers con la plantilla ChatML personalizada. No se indica soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-OT3Math-SFT-step750 | 8,19B | 32.768 | no evaluado | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible en esta ficha | benchmarks oficiales de Qwen3 | Apache 2.0 | Hugging Face |
| Qwen3-8B (instrucción) | ~8B | no disponible en esta ficha | benchmarks oficiales de Qwen3 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del checkpoint ajustado para comparar numéricamente con los modelos base o instruct de Qwen3; la comparación se limita a parámetros, contexto de entrenamiento y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio (step 750 de 2000) sin evaluación: no hay garantía de calidad ni de convergencia.
- Riesgo de alucinación en razonamiento matemático no cuantificado; el formato \boxed{} puede producirse aunque la respuesta sea incorrecta.
- La plantilla ChatML personalizada no soporta el flag enable_thinking de Qwen3; usar la plantilla nativa de Qwen3 eliminaría las trazas de razonamiento.
- El token de parada debe ser 151645 (<|im_end|>); con el valor por defecto del base (151643) el modelo no termina bajo vLLM.
- Idiomas soportados no disponibles; el dataset de entrenamiento es de matemáticas en inglés presumiblemente, sin confirmación.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja producción sin evaluación previa.
- Solo se publican pesos bf16; no hay cuantizaciones GGUF/AWQ/GPTQ, lo que limita el despliegue en hardware con poca VRAM.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mhseo2/Qwen3-8B-Base-OT3Math-SFT-step750
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset: https://huggingface.co/datasets/knowledge-distillation/openthoughts3_math
- Framework de entrenamiento verl: https://github.com/volcengine/verl
