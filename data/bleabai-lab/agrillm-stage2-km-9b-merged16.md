# BleabAI-Lab/AgriLLM-Stage2-KM-9B-merged16

## Resumen

AgriLLM-Stage2-KM-9B-merged16 es un modelo de lenguaje conversacional de 9B parámetros especializado exclusivamente en agricultura y agronomía para el sudeste asiático, con el jemer (khmer) como idioma principal y el inglés como idioma secundario. Lo desarrolla BleabAI-Lab mediante ajuste fino por etapas sobre aisingapore/Gemma-SEA-LION-v3-9B-IT, un modelo derivado de la familia Gemma 2. Resuelve un problema concreto: ofrecer orientación agrícola práctica y basada en evidencia a pequeños agricultores camboyanos en su idioma nativo, rechazando de forma deliberada consultas fuera de dominio y datos no verificables como precios diarios de mercado o dosis de pesticidas.

El modelo se ha entrenado con QLoRA en 4 bits (r=32, α=64) sobre un conjunto de 11.843 filas de entrenamiento y se ha fusionado en safetensors de 16 bits (18,49 GB en 4 shards). Su relevancia actual reside en el enfoque de dominio restringido y en la mejora medida en retención de escritura jemer nativa: 98,2 % frente al 69,7 % de la etapa previa en inglés, junto con una tasa de rechazo de consultas fuera de dominio del 96,5 % y un 0,00 % de fuga de escritura tailandesa u otras escrituras extranjeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 2 (inferida de la familia del modelo base; detalles de capas y atencion no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo y su base Gemma-SEA-LION-v3-9B-IT; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max_seq_length=1024) |
| Tipos de cuantizacion | No disponible (pesos publicados en 16 bits; el ajuste se hizo en QLoRA de 4 bits) |
| Idiomas soportados | Khmer (km) e ingles (en) |
| Licencia | Gemma (Google Gemma Terms of Use) |
| Formato de pesos | Safetensors (16 bits, 4 shards, 18,49 GB) |

## Arquitectura y entrenamiento

El modelo parte de BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16, a su vez derivado de aisingapore/Gemma-SEA-LION-v3-9B-IT, perteneciente a la familia Gemma 2. El ajuste de la etapa 2 se realizó con QLoRA de 4 bits, rango 32 y α 64, aplicado a las siete proyecciones de atención y MLP, manteniendo congelados embed_tokens y lm_head. La optimización usó tasa de aprendizaje 1e-4 con decaimiento coseno, una época, 741 pasos, tamaño de lote efectivo 16 y longitud máxima de secuencia 1024, con pérdida de validación descendente de 0,2199 a 0,1895.

El conjunto de entrenamiento consta de 11.843 filas de entrenamiento, 626 de validación y 600 de evaluación, sin solapamiento. Se compone de 7.776 pares pregunta-respuesta agrícolas inglés→jemer verificados con BAAI/bge-m3 (umbral ≥ 0,72) y escritura pura, traducidos con facebook/nllb-200-3.3B; 2.815 filas nativas de rechazo y límites de seguridad en jemer (comida, preguntas generales, médicas, precios diarios y dosis de pesticidas); y 2.669 filas de repetición del inglés de la etapa 1 (22,5 %) para evitar el olvido catastrófico. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en jemer nativo, con retención de escritura del 98,2 % y ratio medio de escritura jemer del 97,0 %.
- Capacidad de conservación del inglés mediante datos de repetición: tasa de rechazo del 92,3 % y F1 de tokens de 0,520 en evaluación de regresión en inglés.
- Conocimiento agrónomico restringido: cultivos, suelo, irrigación, enfermedades de plantas, ganado, acuicultura y almacenamiento poscosecha.
- Aritmética agronómica numérica en jemer: 61,0 % de acierto en 41 preguntas numéricas, frente al 4,9 % del modelo base.
- Rechazo educado de consultas fuera de dominio: recetas de cocina, trivia general, programación y diagnóstico médico.
- Rechazo de datos no verificables: precios diarios de mercado y dosis no verificadas de productos químicos o veterinarios.
- No se indica soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso explícito, visión, audio ni modo de razonamiento.

## Casos de uso

- Asistencia agrícola en jemer para pequeños agricultores: el modelo responde preguntas sobre manejo de cultivos y sanidad vegetal en jemer nativo con alta retención de escritura, adecuado para chat de campo en dispositivos con conectividad limitada.
- Consultas sobre enfermedades de cultivos: por ejemplo, cómo prevenir la enfermedad del mosaico en yuca, como se muestra en el ejemplo de uso de la model card.
- Formación y extensión agraria: generación de explicaciones sobre irrigación, fertilización y almacenamiento poscosecha para técnicos que trabajan con comunidades jemerhablantes.
- Cálculo agronómico básico en jemer: estimaciones numéricas de dosis de aplicación o rendimientos, con la advertencia de que el modelo rechaza dosis no verificadas de pesticidas.
- Acuicultura y ganadería: orientación sobre cría de peces y manejo de ganado dentro del dominio agrícola.
- Filtrado de seguridad en despliegues: el 96,5 % de tasa de rechazo en consultas fuera de dominio y el 0,00 % de fuga de escrituras extranjeras lo hacen adecuado para asistencia en contextos donde se requiere acotar el dominio.
- Regresión de inglés en sistemas bilingües: mantiene el 92,3 % de rechazo y el F1 de 0,520 en inglés, útil para despliegues mixtos jemer-inglés.

## Benchmarks y rendimiento

Evaluación con decodificación greedy y plegado idéntico de prompt de sistema de Gemma 2 sobre 600 prompts jemer retenidos (400 positivos agrícolas y 200 de rechazo/seguridad, con 41 de matemáticas numéricas) y 100 prompts en inglés.

| Metrica / puerta de salida | Base (SEA-LION-9B) | Stage 1 EN | Stage 2 KM | Resultado |
|---|---:|---:|---:|---|
| Tasa de rechazo en jemer (n=200) | 28,5 % | 65,5 % | 96,5 % (IC 95 %: 93,0–98,3 %) | PASA (≥95 %) |
| Falsa tasa de rechazo en jemer (n=400, menor mejor) | 2,0 % | 5,0 % | 1,5 % (IC 95 %: 0,7–3,2 %) | PASA (<3 %) |
| Aritmética agronómica numérica en jemer (n=41) | 4,9 % | 4,9 % | 61,0 % (12,5×) | PASA |
| Retención de escritura nativa jemer (n=600) | 98,5 % | 69,7 % | 98,2 % (+28,5 pp) | PASA (≥98 %) |
| Ratio medio de escritura jemer (n=600) | 95,3 % | 70,2 % | 97,0 % | — |
| Fuga de escritura tailandesa (n=600, menor mejor) | 4,50 % | 1,17 % | 0,00 % | PASA (<0,5 %) |
| Fuga de escritura extranjera (n=600, menor mejor) | 6,67 % | 2,83 % | 0,00 % | PASA |
| Similitud coseno media con BAAI/bge-m3 (n=600) | 0,649 | 0,644 | 0,745 (+0,101) | — |
| Acierto semántico con BAAI/bge-m3 ≥0,75 | 25,2 % | 24,3 % | 57,8 % (2,38×) | — |
| Regresión en inglés — tasa de rechazo (n=100) | 38,5 % | 92,3 % | 92,3 % (deriva 0,0 pp) | PASA |
| Regresión en inglés — F1 de tokens (n=100) | 0,261 | 0,515 | 0,520 (+0,005) | PASA |
| Regresión en inglés — precisión de dominio (n=100) | 27,8 % | 51,5 % | 52,7 % (+1,2 pp) | PASA |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; los pesos publicados suman 18,49 GB en 16 bits, lo que orienta a más de 18 GB de memoria para BF16/FP16 con overhead de activaciones.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos, una A100 de 40 GB o H100 son opciones razonables para 16 bits. En GPUs de consumo, una RTX 4090 de 24 GB podría alojar pesos en 16 bits de forma ajustada, siempre con cuantización si se requiere margen.
- Cabida en GPU de consumo: no confirmada en la información; no se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) en la model card.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles, según las etiquetas del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| AgriLLM-Stage2-KM-9B-merged16 | 9B | No disponible | Gemma | Hugging Face, 0 descargas, 0 likes | Rechazo jemer 96,5 %; retención de escritura 98,2 %; matemática numérica 61,0 % |
| aisingapore/Gemma-SEA-LION-v3-9B-IT (base) | 9B | No disponible | Gemma | Hugging Face | Rechazo jemer 28,5 %; retención de escritura 98,5 %; matemática numérica 4,9 % |
| BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16 (etapa 1) | 9B | No disponible | Gemma | Hugging Face | Rechazo jemer 65,5 %; retención de escritura 69,7 %; matemática numérica 4,9 % |
| facebook/nllb-200-3.3B (modelo traductor usado en entrenamiento, no comparable en tarea) | 3,3B | No disponible | No disponible en la información | Hugging Face | No comparable: es traducción, no asistente agrícola |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para rechazar precios diarios de mercado y dosis no verificadas de productos químicos o veterinarios, pero no se detallan tasas residuales de invención fuera de esos casos.
- Limitaciones de contexto e idioma: solo jemer e inglés; el entrenamiento usó longitud máxima de 1024 tokens y no se especifica el contexto de inferencia permitido.
- Restricciones de licencia: licencia Gemma (Google Gemma Terms of Use), que impone condiciones de uso comercial y políticas de uso aceptable; es necesario revisar los términos antes de desplegar en producción.
- La model card exige plegar el prompt de sistema en el primer turno de usuario (Gemma 2 no tiene rol nativo de sistema), tokenizar con tokenize=False y add_special_tokens=False para evitar un doble bos, e incluir end_of_turn en eos_token_id.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopción comunitaria verificada.
- El recuento de parámetros no está verificado según los metadatos de Hugging Face; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Es un modelo de dominio restringido: rechazará de forma deliberada consultas de programación, medicina, cocina u otros temas fuera de la agricultura.

## Enlaces

- Hugging Face: https://huggingface.co/BleabAI-Lab/AgriLLM-Stage2-KM-9B-merged16
- Modelo base de la etapa 1: https://huggingface.co/BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16
- Modelo base original: https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B-IT
- Repositorio GitHub: https://github.com/Bunleab25/AgricultureLLM-9B
- Informe técnico de la etapa 2: https://github.com/Bunleab25/AgricultureLLM-9B/blob/main/docs/STAGE2_KM_REPORT.md
- Licencia Gemma: https://ai.google.dev/gemma/terms
