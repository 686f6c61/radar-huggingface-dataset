# fatmaaygun/ftm90

## Resumen

`fatmaaygun/ftm90` es un ajuste fino (finetune) del modelo Llama 3.1 8B, publicado por el usuario fatmaaygun en Hugging Face. Se ha entrenado a partir de la versión cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.1-8B-unsloth-bnb-4bit`) utilizando la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permite un entrenamiento el doble de rápido que con el flujo estándar.

El modelo hereda la arquitectura transformer densa de Llama 3.1 8B, con 8.000 millones de parámetros y una ventana de contexto de 128.000 tokens (según las especificaciones de la familia base). Está orientado a generación de texto en inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino personal con cero descargas y cero "likes" en el momento de la consulta, sin model card detallada ni datos de entrenamiento o evaluación publicados. Debe tratarse como un artefacto de investigación no validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parámetros totales | 8.000 millones (heredados del modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B; no confirmada en la model card) |
| Tipos de cuantización | El modelo base de partida está en 4 bits (bitsandbytes); no se detallan cuantizaciones del finetune |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato estándar de transformers; no confirmado explícitamente) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Llama 3.1 8B, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, que en su versión original fue entrenado por Meta con más de 15 billones de tokens y refine con RLHF y DPO. El punto de partida concreto es `unsloth/Llama-3.1-8B-unsloth-bnb-4bit`, una versión cuantizada en 4 bits optimizada para el entrenamiento con Unsloth.

El autor indica que el entrenamiento se realizó con Unsloth y TRL, logrando una velocidad 2x superior a la del flujo estándar. No se especifican el número de tokens de entrenamiento, la composición del dataset, la técnica de ajuste (LoRA, QLoRA, full finetune), la duración ni si hubo etapas de alineación adicionales. Tampoco se documentan innovaciones técnicas propias más allá del uso de las herramientas mencionadas.

## Capacidades

- Generación de texto en inglés, heredada de Llama 3.1 8B.
- Razonamiento y respuesta a instrucciones (capacidad esperable del modelo base, no verificada en el finetune).
- Generación de código y matemáticas básicas (capacidad esperable del modelo base, no verificada).
- Soporte de tool calling y function calling: el modelo base Llama 3.1 lo incluye, pero no hay confirmación de que el finetune lo preserve.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma de la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede emplearse para experimentar con respuestas a instrucciones en un entorno de desarrollo, aprovechando la ventana de contexto de 128.000 tokens del modelo base para conversaciones largas, aunque sin garantías de calidad por la ausencia de evaluación.
- Investigación sobre ajuste fino eficiente: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre Llama 3.1 8B cuantizado en 4 bits, útil para estudiar el efecto de técnicas de cuantización en el entrenamiento.
- Generación de texto de dominio específico: si el ajuste se orientó a un corpus concreto (no documentado), podría usarse para tareas de redacción en ese dominio, previa validación manual.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en formato transformers, puede servir como punto de partida para nuevos finetunes o para aplicar LoRA adicionales.
- Evaluación comparativa de finetunes: útil como caso de estudio en experimentos que comparen el rendimiento de finetunes comunitarios frente al modelo base.
- Despliegue experimental con TGI o transformers: los tags `text-generation-inference` y `transformers` indican compatibilidad con esos entornos, aunque no hay datos de rendimiento que respalden su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 8B parámetros):
  - FP16/BF16: aproximadamente 16 GB de VRAM.
  - Cuantización 8 bits: aproximadamente 8-9 GB.
  - Cuantización 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16; en GPUs de 8-12 GB solo con cuantización 4 bits (no confirmada para este finetune).
- Opciones de despliegue: transformers, text-generation-inference (tags oficiales); vLLM, llama.cpp u Ollama son compatibles con la arquitectura Llama 3.1, pero no están confirmados para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fatmaaygun/ftm90 | 8B | 128K (heredado) | Apache 2.0 | Hugging Face, 0 descargas | Finetune comunitario sin evaluación |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| unsloth/Llama-3.1-8B-unsloth-bnb-4bit | 8B | 128K | Apache 2.0 | Hugging Face | Modelo base cuantizado del que deriva este finetune |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, hiperparámetros y evaluación: no hay forma de conocer qué sesgos o comportamientos ha adquirido el finetune.
- Riesgo de alucinación: inherente a los modelos de 8B; sin benchmarks no puede acotarse su magnitud.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria que conviene revisar si se redistribuye.
- Estado del repositorio: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia de uso ni validación por la comunidad.
- El modelo base de partida está cuantizado en 4 bits, lo que puede degradar la calidad respecto al Llama 3.1 8B original.
- No se confirma el formato de pesos ni la compatibilidad con herramientas de inferencia más allá de los tags declarados.

## Enlaces

- Hugging Face: https://huggingface.co/fatmaaygun/ftm90
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.1-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo original Llama 3.1 8B (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B
