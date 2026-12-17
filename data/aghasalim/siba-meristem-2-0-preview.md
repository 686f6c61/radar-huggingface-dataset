# aghasalim/siba-meristem-2.0-preview

## Resumen

SIBA Meristem 2.0 preview es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-9B, desarrollado por SIBA (Baku, Azerbaiyán) para mejorar el rendimiento en tareas de comprensión en azerbaiyano. El modelo se distribuye como adaptador PEFT (rango 32, alpha 64) sobre las proyecciones de atención y MLP del modelo base, junto con una versión cuantizada en GGUF Q4_K_M para su uso en Ollama, llama.cpp y LM Studio.

La relevancia de esta versión radica en que es la primera de la familia Meristem que supera al modelo base en azbench, un conjunto de 2.148 preguntas de opción múltiple en azerbaiyano. La mejora es modesta y desigual: el mayor avance se produce en la categoría de escuela (de 59,4 % a 63,4 % en precisión completa), mientras que la comprensión lectora no mejora. El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial y de investigación.

El modelo está orientado a tareas de selección de respuesta y generación de texto en azerbaiyano, no como fuente de verdad para datos factuales. El adaptador no modifica la torre de visión del modelo base, por lo que la versión GGUF es solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; el adaptador LoRA añade parámetros adicionales no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); bf16 para el adaptador PEFT |
| Idiomas soportados | Azerbaiyano (az) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros, y aplica un adaptador LoRA de rango 32 y alpha 64 sobre las proyecciones de atención y MLP del modelo de lenguaje. La torre de visión del modelo base no se modifica. El ajuste fino supervisado se realizó durante 2 épocas, calculando la pérdida únicamente sobre la letra de la respuesta.

Los datos de entrenamiento consisten en 6.179 preguntas de opción múltiple en azerbaiyano (3.753 de comprensión lectora y 2.426 de conocimiento independiente), generadas por el propio modelo base a partir de 8.000 pasajes en azerbaiyano. Se filtraron las preguntas para conservar solo aquellas en las que el modelo, mostrando el pasaje, seleccionaba la respuesta correcta; se eliminaron duplicados y se equilibraron las letras de respuesta (A, B, C y D) para que cada una fuera correcta el 25 % de las veces. Los pasajes provienen de Wikipedia en azerbaiyano (CC BY-SA 4.0), Wikisource en azerbaiyano (CC BY-SA 3.0 / GFDL), leyes, decretos y órdenes de president.az y meclis.gov.az (documentos oficiales no sujetos a derechos de autor según la legislación de Azerbaiyán), y FinePDFs Azerbaijani (ODC-By 1.0). Se realizó una descontaminación frente a los 2.148 ítems de azbench, eliminando cualquier secuencia compartida de 13 palabras.

## Capacidades

- Generación de texto en azerbaiyano.
- Responder preguntas de opción múltiple en formato de examen, lectura y conocimiento escolar.
- Comprensión lectora en azerbaiyano.
- Ajuste específico para el formato de azbench (selección de letra de respuesta).
- No se ha verificado soporte de tool calling ni function calling.
- No se ha verificado soporte de agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al azerbaiyano (según la model card, el idioma declarado es únicamente az).
- La versión GGUF es solo de texto; el adaptador no modifica la torre de visión del modelo base.
- No se ha aplicado un ajuste de seguridad específico; hereda el comportamiento del modelo base.

## Casos de uso

- Evaluación de comprensión lectora en azerbaiyano: el modelo está ajustado para responder preguntas de opción múltiple sobre pasajes, lo que lo hace adecuado para pruebas de lectura en entornos educativos o de evaluación lingüística.
- Exámenes de conocimiento escolar en azerbaiyano: mejora del 3,9 % en la categoría de escuela respecto al modelo base (precisión completa), útil para sistemas de práctica de exámenes y simulacros.
- Generación de preguntas de opción múltiple: aunque el ajuste se centra en responder, el modelo puede utilizarse para redactar preguntas a partir de pasajes, con revisión humana posterior.
- Clasificación de respuestas en formato A/B/C/D: el ajuste específico sobre la letra de respuesta permite integrarlo en pipelines de evaluación automática de exámenes en azerbaiyano.
- Borradores de texto en azerbaiyano: el modelo puede redactar respuestas y borradores, aunque los datos factuales deben verificarse por el riesgo de alucinación.
- Despliegue local en Ollama: la versión GGUF Q4_K_M permite ejecutar el modelo en equipos con recursos limitados para tareas de texto en azerbaiyano.
- Investigación sobre ajuste fino con LoRA en lenguas de bajos recursos: el adaptador y la metodología documentada sirven como referencia reproducible para otros idiomas.

## Benchmarks y rendimiento

Los resultados de azbench (2.148 preguntas de opción múltiple en azerbaiyano, puntuación exacta de letra, temperatura 0, modo de razonamiento desactivado) son los siguientes:

**Precisión completa (transformers, bf16, mismo harness y GPU para ambos modelos):**

| Modelo | Lectura | Exámenes | Escuela | Promedio |
|---|---|---|---|---|
| Modelo base | 80,4 % | 63,1 % | 59,4 % | 67,7 % |
| Meristem 2.0 preview | 80,4 % | 65,1 % | 63,4 % | 69,7 % |

Comparación por pregunta frente al base: escuela 74 nuevas correctas y 46 nuevas incorrectas (McNemar p = 0,014); exámenes 46 y 35 (p = 0,27, no significativo); lectura 27 y 27.

**Ollama, Q4_K_M (GGUF del repositorio, mismo setup que la tabla pública de azbench: NVIDIA L4, Ollama, modo de razonamiento desactivado; ambos modelos en la misma máquina):**

| Modelo | Lectura | Exámenes | Escuela | Promedio |
|---|---|---|---|---|
| Modelo base | 79,9 % | 58,9 % | 55,6 % | 64,8 % |
| Meristem 2.0 preview | 78,7 % | 61,5 % | 63,3 % | 67,8 % |

Comparación por pregunta frente al base: escuela 96 nuevas correctas y 42 nuevas incorrectas (McNemar p < 0,0001); exámenes 62 y 48 (p = 0,22); lectura 36 y 47 (p = 0,27). El modelo base reprodujo exactamente su puntuación de la tabla pública en esta ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 5,9 GB y el GGUF Q4_K_M está pensado para Ollama, llama.cpp y LM Studio.
- GPU recomendadas: no disponible. La model card menciona que los benchmarks en Ollama se ejecutaron en una NVIDIA L4.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el formato Q4_K_M sugiere que puede ejecutarse en equipos con recursos moderados, pero no se especifican modelos concretos.
- Opciones de despliegue: Ollama (`ollama run aghasalim/siba-meristem-2.0-preview`), llama.cpp, LM Studio y transformers + PEFT sobre el modelo base Qwen/Qwen3.5-9B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | azbench (promedio, precisión completa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 67,7 % | Apache 2.0 | Hugging Face |
| SIBA Meristem 2.0 preview | 9B + LoRA | No disponible | 69,7 % | Apache 2.0 | Hugging Face, Ollama |
| SIBA Meristem 1.x | No disponible | No disponible | No disponible | Solo investigación | Hugging Face (aghasalim/siba-meristem-1.0) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Parte de la mejora se debe al formato de examen: el modelo fue entrenado con preguntas de opción múltiple en el mismo formato que usa azbench. La mejora en escuela es la mayor y la única estadísticamente sólida; la lectura no mejora en absoluto.
- Las preguntas de entrenamiento son sintéticas y de calidad mixta: algunas respuestas correctas repiten palabras de la pregunta y algunas preguntas de leyes son trivia (números de decreto y fechas).
- Los datos factuales en texto libre pueden ser incorrectos: el modelo fue entrenado para elegir respuestas, no para escribirlas. Como ejemplo, la model card indica que al preguntar por el año de adopción de la Constitución de Azerbaiyán respondió 1993 y 1998 (el correcto es 1995). Deben verificarse los hechos; usarlo para opción múltiple, lectura y borradores, no como fuente de verdad.
- No tiene ajuste de seguridad específico; hereda el comportamiento del modelo base.
- La versión GGUF es solo de texto; el adaptador no modifica la torre de visión del modelo base.
- Licencia Apache 2.0: permite uso comercial y de investigación, igual que el modelo base.
- El idioma declarado es únicamente azerbaiyano; no se ha verificado su rendimiento en otros idiomas.
- La longitud de contexto no está especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aghasalim/siba-meristem-2.0-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior (Meristem 1.0): https://huggingface.co/aghasalim/siba-meristem-1.0
- SIBA: https://siba.az
- azbench: https://siba.az/en/azbench/
- Contacto: info@siba.az
