# Ivine111/Llama-Theorem-SFT-3B

## Resumen

Llama-Theorem-SFT-3B es un modelo de lenguaje de 3.212.749.824 parámetros publicado por el usuario Ivine111 en Hugging Face. Se trata de un ajuste fino supervisado (SFT) del modelo base meta-llama/Llama-3.2-3B-Instruct, obtenido mediante la fusión de un adaptador LoRA con los pesos del modelo original, según indican las etiquetas del repositorio (merged, lora). El modelo se distribuye en formato safetensors con la librería transformers y está orientado a generación de texto conversacional.

El propósito declarado del modelo es el ajuste sobre tareas relacionadas con teoremas y razonamiento formal, a juzgar por su nombre (Theorem-SFT) y por el repositorio GitHub asociado del autor. No obstante, la model card no documenta el conjunto de datos de entrenamiento, el número de tokens utilizados ni los hiperparámetros del ajuste, por lo que las capacidades específicas del modelo más allá de las heredadas del base no están verificadas.

Su relevancia práctica radica en ser un modelo pequeño (3B) con licencia Llama 3.2, lo que permite ejecución en hardware de consumo y despliegue local. Al derivar de Llama-3.2-3B-Instruct, hereda la plantilla de chat y el soporte de transformers, aunque no se han publicado evaluaciones propias ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión completa; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, con 3.212.749.824 parámetros, resultado de fusionar un adaptador LoRA sobre meta-llama/Llama-3.2-3B-Instruct. El proceso de entrenamiento declarado es un ajuste fino supervisado (SFT) sobre el modelo instruct, aunque la model card no especifica el número de tokens de entrenamiento, la composición del dataset, la longitud de las secuencias ni los hiperparámetros del LoRA (rango, alpha, tasa de aprendizaje). Tampoco se documenta si hubo fases posteriores de alineación como RLHF o DPO.

No se describe ninguna innovación arquitectónica propia: el modelo hereda la arquitectura estándar de Llama 3.2 (atención con RoPE, GQA en el base, activación SwiGLU) y la plantilla de chat del modelo instruct. El repositorio GitHub del autor (Ivine11/Theorem-SFT) se menciona como referencia, pero no se aporta información sobre el pipeline de datos ni sobre metodología de evaluación.

## Capacidades

- Generación de texto conversacional multi-turno mediante la plantilla de chat de Llama 3.2 (apply_chat_template).
- Razonamiento y matemáticas básicas: el modelo está orientado por nombre y ajuste a tareas de teoremas y razonamiento formal, aunque no se documenta el alcance real de esta especialización.
- Generación de código: capacidad heredada del modelo base Llama-3.2-3B-Instruct, no verificada específicamente tras el ajuste.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base lo soporta, pero no se confirma que se conserve tras el SFT.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas (el modelo base soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en una GPU de consumo gracias a sus 3B parámetros y gestionar diálogos multi-turno usando la plantilla de chat de Llama 3.2, lo que lo hace adecuado para prototipos de asistentes en local sin dependencia de la nube.
- Experimentación en razonamiento formal: dado su ajuste orientado a teoremas, sirve como punto de partida para investigar SFT sobre dominios matemáticos, comparando su comportamiento con el modelo base Instruct.
- Generación de código en entornos con recursos limitados: al derivar de Llama-3.2-3B-Instruct, puede integrarse en editores o scripts de autocompletado donde no sea viable un modelo mayor, aunque su rendimiento en código no está verificado tras el ajuste.
- Fine-tuning posterior y destilación: al ser un modelo pequeño con licencia Llama 3.2, es un candidato para servir de base en nuevos ajustes o como modelo alumno en pipelines de destilación.
- Evaluación comparativa de técnicas de fusión LoRA: el repositorio permite estudiar el efecto de fusionar un adaptador SFT sobre un instruct base, útil para investigadores que analizan pérdida de capacidades tras el ajuste.
- Despliegue en endpoints compatibles con text-generation-inference: las etiquetas del repo incluyen text-generation-inference y endpoints_compatible, por lo que puede servirse en infraestructura estándar de Hugging Face con la configuración adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos (3,21B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomiendan 8-10 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB (estimaciones teóricas, ya que el repo no publica versiones cuantizadas).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16/fp16, y en tarjetas de 4-6 GB si se cuantiza (requiere generar los pesos GGUF o AWQ manualmente, no incluidos en el repo).
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-Theorem-SFT-3B | 3,21B | no disponible (base: 128k) | Llama 3.2 Community | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community | Hugging Face, safetensors, GGUF comunitarios |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (hasta 131k en variantes) | Apache 2.0 | Hugging Face, amplio ecosistema de cuantizaciones |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | MIT | Hugging Face, GGUF, ONNX |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados para Llama-Theorem-SFT-3B que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el SFT y la calidad del ajuste.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento formal para las que el modelo parece estar orientado; no hay evaluaciones que lo cuantifiquen.
- Posible degradación de capacidades del modelo base (código, tool calling, multilingüismo) tras el ajuste SFT, sin datos que lo confirmen o descarten.
- La model card no especifica los idiomas soportados tras el ajuste; debe asumirse el comportamiento del base como referencia, no como garantía.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (límite de 700 millones de usuarios mensuales para el licenciatario y sus afiliados), obligación de atribución y de incluir el nombre "Llama" en materiales derivados, además de restricciones de uso aceptable.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado requiere conversión manual.
- El repositorio tiene 0 likes y 645 descargas, sin señales de validación por parte de la comunidad; el paper está marcado como "To be added" y no existe evidencia de revisión por pares.
- La fecha de creación del repositorio (2026-12-02) debe tratarse con cautela; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivine111/Llama-Theorem-SFT-3B
- Repositorio GitHub del autor: https://github.com/Ivine11/Theorem-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
