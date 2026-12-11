# botnick/Srida-v1-Qwen4-35B-TH-Uncensored

## Resumen

Srida v1 es un modelo de lenguaje especializado en tailandés, publicado por el desarrollador independiente botnick bajo el identificador `botnick/Srida-v1-Qwen4-35B-TH-Uncensored`. Se construye sobre la arquitectura Mixture of Experts (MoE) de Qwen4-35B-A3B, un modelo de ~56.800 millones de parámetros totales con aproximadamente 3.000 millones activos por token, y añade una capa de ajuste fino orientada a corregir errores de escritura en tailandés y a eliminar los comportamientos de rechazo de peticiones.

El modelo parte de tres piezas: los pesos de OpenUncensored/Qwen4-35B-A3B-Uncensored (sin censura), la cabeza de salida en tailandés v3.3 de centillex y un LoRA de rango 16 entrenado por el autor sobre 63 módulos de las capas 28 a 39. El objetivo declarado es reducir cinco tipos de error frecuentes en tailandés: terminaciones "ครับ/ค่ะ" mal colocadas, caracteres corruptos (U+FFFD), respuestas truncadas, palabras duplicadas y mezcla de palabras inglesas pegadas al tailandés.

Es relevante porque demuestra una estrategia de ajuste muy económica (un LoRA de ~10 MB frente a los 114 GB de pesos BF16) para mejorar la calidad de escritura en un idioma de bajos recursos, manteniendo el conocimiento del modelo base y publicando todo bajo licencia Apache-2.0. Está pensado para generación de texto y conversación en tailandés e inglés, con soporte opcional de entrada de imagen a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B por token (según model card) |
| Longitud de contexto | Hasta 32k tokens en los ejemplos de despliegue (context 32k) |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 safetensors; LoRA PEFT y LoRA GGUF |
| Idiomas soportados | Tailandés (th) e inglés (en), evaluados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 archivos, 114 GB), GGUF, LoRA (PEFT safetensors y GGUF), mmproj para visión |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos: 56,8 B de parámetros totales de los que se activan aproximadamente 3 B por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. Sobre esa base, OpenUncensored aplicó un ajuste para retirar el comportamiento de rechazo, y centillex sustituyó la cabeza de salida por una específica de tailandés (v3.3, generada con la herramienta Wisp).

La contribución propia de Srida es un LoRA de rango 16 con 63 módulos aplicados en las capas 28 a 39, es decir, solo las capas finales que gobiernan la generación de texto. El adaptador se aplica a fuerza 1,5 veces el valor entrenado. El autor reporta que este ajuste reduce la tasa de terminaciones "ครับ/ค่ะ" de 3,51 a 0,45 por cada 100 respuestas (−87%), reduce a la mitad las respuestas truncadas y logra 0 rechazos sobre 200 peticiones, sin pérdida de conocimiento. No se detalla el volumen de tokens de entrenamiento del LoRA ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Escritura en tailandés con corrección de errores frecuentes (terminaciones, caracteres corruptos, truncamientos, duplicados, mezcla con inglés).
- Comportamiento sin censura: no rechaza peticiones (0 de 200 según el autor).
- Entrada de imagen a texto mediante el archivo mmproj (pipeline image-text-to-text).
- Compatible con tool calling y function calling heredado del modelo base (según tags `endpoints_compatible`).
- Soporte de razonamiento multi-paso y uso como agente, heredado de Qwen4.
- Capacidad multilingüe limitada a tailandés e inglés evaluados.
- Despliegue en llama.cpp y ecosistema GGUF, además de transformers.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con contexto de hasta 32k tokens y produce tailandés con terminaciones correctas, adecuado para chatbots de soporte en Tailandia.
- Generación de contenido editorial en tailandés: redacción de artículos y textos donde la calidad ortográfica es crítica, gracias al LoRA que corrige los cinco errores más comunes.
- Asistentes conversacionales sin restricciones temáticas: para investigación sobre comportamiento de modelos sin censura, con la advertencia de que requiere revisión humana.
- Procesamiento de documentos con imagen: usando el mmproj, se pueden transcribir o resumir capturas y documentos escaneados en tailandés.
- Fine-tuning posterior: al publicarse en BF16 safetensors y con LoRA separable, sirve como punto de partida para ajustes específicos de dominio en tailandés.
- Despliegue en hardware limitado: las cuantizaciones Q3_K_M (~33 GB) y Q4_K_M (~40 GB) permiten ejecución en una sola GPU de 48 GB o en configuraciones con RAM+VRAM combinadas.
- Pipelines de agentes con tool calling: integrable en flujos que requieran llamadas a funciones en entornos tailandeses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas de calidad de escritura en tailandés:

| Metrica | Antes del LoRA | Despues del LoRA |
|---|---|---|
| Terminaciones "ครับ/ค่ะ" por 100 respuestas | 3,51 | 0,45 (−87%) |
| Respuestas truncadas | línea base | reducidas a la mitad |
| Rechazos sobre 200 peticiones | no disponible | 0 |

## Requisitos de hardware

- VRAM/RAM estimada (context 32k): Q3_K_M ~33 GB; Q4_K_M ~40 GB; Q5_K_M ~45 GB; Q6_K ~55 GB; Q8_0 ~63 GB; BF16 ~114 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; una GPU de 48 GB (A6000, L40S) para Q4_K_M; configuraciones con RAM+VRAM combinadas para cuantizaciones menores.
- En GPU de consumo: Q3_K_M (~33 GB) no cabe en una RTX 4090 de 24 GB; requeriría offloading a RAM o configuraciones multi-GPU. No cabe en GPUs de 16-24 GB sin offload.
- Opciones de despliegue: llama.cpp (GGUF, incluido mmproj para visión), transformers (BF16 safetensors), PEFT para el LoRA, y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Srida v1 Qwen4-35B-TH-Uncensored | ~56,8 B totales / ~3 B activos | 32k | th, en | Apache-2.0 | LoRA de corrección en tailandés, sin censura |
| Qwen4-35B-A3B (base) | ~56,8 B totales / ~3 B activos | no disponible | multilingüe | Apache-2.0 | Modelo base sin ajuste en tailandés |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56,8 B totales / ~3 B activos | no disponible | multilingüe | Apache-2.0 | Sin censura, sin cabeza tailandesa |
| centillex/Qwen4-35B-A3B-TH-GGUF v3.3 | ~56,8 B totales / ~3 B activos | no disponible | th, en | Apache-2.0 | Cabeza tailandesa sin el LoRA de Srida |

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido ofensivo, ilegal o dañino; requiere moderación externa en producción.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de veracidad.
- Idiomas evaluados solo tailandés e inglés; el rendimiento en otros idiomas no está garantizado.
- El LoRA se aplica a fuerza 1,5× el valor entrenado, lo que puede introducir comportamientos no medidos fuera del dominio de escritura.
- La cabeza tailandesa v3.3 se usa sin modificar; su calidad depende del trabajo de centillex.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado.
- No hay benchmarks estándar publicados; las métricas son internas y de un único evaluador.
- El tamaño del repo (329,4 GB) y los pesos BF16 (114 GB) exigen infraestructura considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del proyecto: https://srida.ai
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- OpenUncensored/Qwen4-35B-A3B-Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- centillex/Qwen4-35B-A3B-TH-GGUF: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp (centillex-labs): https://github.com/centillex-labs/wisp
- Versión GGUF v2: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
