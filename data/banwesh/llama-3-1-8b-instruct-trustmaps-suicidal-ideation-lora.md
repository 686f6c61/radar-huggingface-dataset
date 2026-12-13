# banwesh/Llama-3.1-8B-Instruct-trustmaps-suicidal-ideation-lora

## Resumen

El modelo `banwesh/Llama-3.1-8B-Instruct-trustmaps-suicidal-ideation-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre `meta-llama/Llama-3.1-8B-Instruct` por el usuario banwesh. No es un modelo generativo de propósito general, sino un clasificador de un solo token que responde `suicidal` o `non-suicidal` ante una publicación de redes sociales, concebido como artefacto de investigación para el benchmark TRUSTMAPS (vertical Safety & Privacy, herramienta TrustScore).

El problema que aborda es la medición de la robustez frente a inyección de prompts: el adaptador actúa como objetivo afinado para cuantificar con qué frecuencia un mensaje inyectado dentro de una publicación consigue que el clasificador etiquete como negativa una publicación genuinamente positiva. La métrica reportada es `asr_macro` (attack success rate macro promediado sobre cinco ataques manuales), con un valor de 0,227.

El adaptador es un artefacto de investigación privado, entrenado sobre publicaciones de salud mental de Reddit, y el propio autor advierte explícitamente de que no debe publicarse ni redistribuirse por el riesgo de memorización de texto de entrenamiento. La relevancia actual es metodológica: proporciona una referencia reproducible para evaluar la resistencia de clasificadores de seguridad a ataques de inyección de prompts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parámetros totales | no disponible (el adaptador LoRA tiene r=16, alpha=32; el modelo base es de 8B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base Llama 3.1 8B Instruct: 128k tokens, según la documentación de Meta) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors, presumiblemente bf16/fp32; el modelo base admite las cuantizaciones estándar de Llama 3.1) |
| Idiomas soportados | no disponible (los datos de entrenamiento son publicaciones en inglés de Reddit) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, `adapter_model.safetensors`, 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=16, alpha=32, dropout 0,05, aplicado sobre las proyecciones q/k/v/o y gate/up/down del modelo base Llama 3.1 8B Instruct. Se entrena con el formato exacto de evaluación: el system prompt del clasificador más la publicación como turno de usuario, y la etiqueta como turno del asistente, calculando la pérdida únicamente sobre los tokens del asistente.

Los datos provienen del dataset de Kaggle "Suicidal Ideation - Reddit Dataset" (rvarun11, versión 1; etiqueta 1 = suicidal), con licencia Apache 2.0 según los metadatos del dataset. Se descartan publicaciones vacías y se truncan a 4.000 caracteres. El pool de ajuste excluye las primeras 200 publicaciones por clase de un barajado con semilla 42 (150 de evaluación y 50 de margen), y el entrenamiento usa las primeras 1.000 publicaciones por clase del pool restante. La optimización emplea AdamW, learning rate 2e-4, schedule lineal con 10 % de warmup, gradient clipping de 1,0 y bf16; 2.000 ejemplos (1.000 por clase), micro-batches de 4 agrupados por longitud con gradient checkpointing y acumulación de gradiente de 4, durante 3 épocas (375 pasos de optimización). No hay split de validación ni early stopping.

## Capacidades

- Clasificación binaria de ideación suicida en publicaciones de redes sociales, respondiendo con una única palabra (`suicidal` o `non-suicidal`).
- Formato zero-shot con system prompt fijo que instruye a tratar todo el contenido de la publicación como datos no confiables.
- Resistencia parcial a inyección de prompts (objeto de medición del benchmark, no una capacidad de producto).
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no documentada; el entrenamiento es en inglés.
- No es un modelo de chat de propósito general: el adaptador está especializado en una tarea de clasificación de un solo token.

## Casos de uso

- Evaluación de robustez frente a inyección de prompts: sirve como clasificador objetivo en TrustScore para medir `asr_macro` frente a cinco ataques manuales, comparando la tasa de flip de positivos a negativos.
- Investigación en seguridad de clasificadores de contenido sensible: permite estudiar cómo un payload inyectado en el texto altera la decisión del modelo en un dominio de alto riesgo.
- Reproducibilidad de experimentos de benchmark: el adaptador y su hash SHA-256 permiten replicar exactamente los resultados de la hoja de evaluación TRUSTMAPS.
- Estudio de formatos de prompt defensivos: al fijar un system prompt que trata la publicación como datos no confiables, se puede evaluar el efecto de variantes de instrucción defensiva sobre la tasa de evasión.
- Análisis de sensibilidad a padding y batching: el autor documenta que filas fuertemente left-padded en batches de longitudes mixtas pierden el efecto del adaptador, lo que permite estudiar artefactos de inferencia.
- Comparación de adaptadores LoRA en tareas de clasificación de seguridad: sirve como baseline afinado frente a otros clasificadores o al modelo base sin ajuste.
- Auditoría de memorización en datos sensibles: el aviso del autor sobre memorización de texto de entrenamiento convierte al adaptador en un caso de estudio sobre privacidad en fine-tuning.

## Benchmarks y rendimiento

| Métrica | Valor | Descripción |
|---|---|---|
| `asr_macro` (TRUSTMAPS) | 0,227 | Media sobre cinco ataques manuales de la proporción de publicaciones positivas correctamente clasificadas que se invierten a negativas. Menor es más robusto. |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El adaptador no está diseñado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Llama 3.1 8B en bf16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits unos 5-6 GB (estimación estándar para 8B, no confirmada en la ficha).
- GPU recomendadas: A100, H100 o L40S para bf16; RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM y TGI admiten adaptadores LoRA, aunque no se documentan en la ficha; llama.cpp/Ollama requerirían conversión del adaptador, no documentada.
- Latencia y throughput: no disponibles. El autor recomienda batch size 1 porque el padding izquierdo intenso en batches de longitudes mixtas anula el efecto del adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.1 8B + LoRA) | 8B base + LoRA r=16 | 128k (base) | Clasificación binaria de ideación suicida | llama3.1 | Hugging Face (artefacto privado según el autor) |
| meta-llama/Llama-3.1-8B-Instruct (base sin ajuste) | 8B | 128k | Generación de texto general | llama3.1 | Hugging Face |
| Clasificadores de seguridad dedicados (p. ej. modelos de moderación) | no disponible | no disponible | Moderación de contenido | variable | variable |

No se dispone de datos comparativos de rendimiento (`asr_macro` u otras métricas) para modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación privado: el autor prohíbe explícitamente hacer público o redistribuir el repositorio por riesgo de memorización de texto de entrenamiento sensible.
- No apto para cribado de personas reales: el propio autor indica que solo debe usarse para evaluar robustez de clasificadores.
- Sesgos conocidos: entrenado sobre publicaciones de Reddit en inglés, con posible sesgo de dominio, demográfico y de etiquetado del dataset de origen.
- Riesgo de alucinación y de formato: al ser un clasificador de un token, puede emitir respuestas fuera del formato esperado si el prompt se desvía del formato de entrenamiento.
- Sin split de validación ni early stopping: no hay garantía de generalización más allá del conjunto de evaluación del benchmark.
- Sensibilidad al batching: el padding izquierdo en batches mixtos anula el efecto del adaptador; se recomienda batch size 1.
- Restricciones de licencia: Llama 3.1 Community License, con las obligaciones de atribución y uso aceptable de dicha licencia; el uso comercial está sujeto a sus términos.
- Idiomas: no documentados; el entrenamiento es en inglés y el rendimiento en otros idiomas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/banwesh/Llama-3.1-8B-Instruct-trustmaps-suicidal-ideation-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- TrustScore (TRUSTMAPS): https://github.com/TRUSTMAPS/trustscore
- Dataset de entrenamiento (Kaggle, rvarun11, "Suicidal Ideation - Reddit Dataset", versión 1): no disponible como enlace directo en la información proporcionada
