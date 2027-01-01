# KASINC/norklar-tiny-litert-lm

## Resumen

Norklar Tiny es un paquete `.litertlm` en formato LiteRT-LM, cuantizado a INT4 dinámico, derivado mediante destilación por tarea (task distillation) del modelo Instruct `google/gemma-3-270m-it` de Google. Lo publica el usuario KASINC en Hugging Face y está pensado específicamente para ejecución en dispositivo (on-device) dentro de Norklar, con funciones acotadas: generación de pasos de "pensamiento" (thinking), selección de frameworks y resúmenes de sesión.

El modelo hereda la arquitectura y el tamaño del Gemma 3 270M Instruct original, es decir, 270 millones de parámetros, con una ventana de contexto limitada a 2048 tokens mediante la configuración `kv_cache_max_len=2048` del bundle. Su relevancia radica en que proporciona un artefacto de despliegue local muy pequeño (el repositorio ocupa aproximadamente 0.2 GB) listo para integrarse en aplicaciones de escritorio o móviles mediante el runtime LiteRT-LM, sin necesidad de servir el modelo en infraestructura cloud.

La información pública del modelo es escasa: no se detallan idiomas soportados, datos de entrenamiento ni benchmarks. La licencia es la Gemma Terms of Use, lo que condiciona el uso comercial y la redistribución del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 3 270M Instruct) |
| Parametros totales | 270 millones (modelo base: `google/gemma-3-270m-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`kv_cache_max_len=2048`) |
| Tipos de cuantizacion | INT4 dinamico (bundle `.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | `.litertlm` (formato LiteRT-LM, runtime litert-lm) |

## Arquitectura y entrenamiento

La arquitectura corresponde al transformer denso de Gemma 3 270M Instruct publicado por Google, con 270 millones de parámetros. Sobre esa base, el autor ha aplicado lo que describe en la model card como "task-distilled": un ajuste orientado a tareas concretas de Norklar (pasos de razonamiento cortos, elección de frameworks y resúmenes de sesión), seguido de una cuantización dinámica a INT4 y empaquetado en el formato `.litertlm`.

No se han facilitado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO en el ajuste posterior. Tampoco se detalla la metodología exacta de la destilación por tarea (por ejemplo, si se generaron trazas sintéticas de "thinking steps" o etiquetas supervisadas). El bundle impone una longitud máxima de caché KV de 2048 tokens, lo que delimita el contexto operativo real durante la inferencia.

## Capacidades

- Generación de texto breve y orientada a tareas específicas: pasos de razonamiento ("thinking steps"), selección de frameworks y resúmenes de sesión.
- Razonamiento de múltiples pasos de ámbito corto, limitado por el contexto de 2048 tokens.
- Capacidades conversacionales heredadas del modelo Instruct base `google/gemma-3-270m-it`.
- Ejecución en dispositivo mediante el runtime LiteRT-LM (on-device), sin servidor.
- Cuantización INT4 dinámica para reducir huella de memoria.
- Soporte de tool calling / function calling: no disponible en la model card.
- Visión, audio u otras modalidades: no disponible (el modelo base es de texto).
- Idiomas: no disponibles en la model card.

## Casos de uso

- Generación de pasos de razonamiento local: el modelo produce "thinking steps" internos que Norklar puede mostrar o usar como trazas de decisión, explotando su tamaño reducido y el formato `.litertlm` para ejecutarse dentro de la aplicación sin red.
- Selección de frameworks en herramientas de desarrollo: dado un problema corto, el modelo elige entre frameworks candidatos; la destilación por tarea lo especializa en esta decisión con latencia muy baja.
- Resúmenes de sesión: comprimir una conversación o sesión de trabajo a menos de 2048 tokens, apto para mantener memoria de contexto en agentes locales.
- Asistentes de escritorio o móviles con privacidad por diseño: al ejecutarse en dispositivo con LiteRT-LM, los datos no salen del equipo, útil en entornos regulados o sin conectividad.
- Generación de texto corto y clasificación ligera en pipelines embebidos: respuestas, etiquetas o enrutado de peticiones dentro de una app, aprovechando la huella de ~0.2 GB del repositorio.
- Prototipado y evaluación rápida de un pipeline de "thinking" en local: permite validar la lógica de Norklar antes de escalar a modelos mayores, gracias a la licencia y al formato listo para LiteRT-LM.
- Preprocesado de prompts para un modelo mayor en el mismo dispositivo: el modelo pequeño puede estructurar o resumir la entrada antes de invocar un LLM de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no ofrece métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de las tareas destiladas, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el bundle INT4 de un modelo de 270 millones de parámetros ocupa del orden de 0.2 GB (tamaño del repositorio); el pico de memoria dependerá del runtime LiteRT-LM y de la caché KV con `kv_cache_max_len=2048`.
- GPU recomendadas: no se especifican; el objetivo declarado es on-device (CPU/GPU/NPU de dispositivos móviles o de escritorio).
- Cabe en GPU de consumo: sí, con margen amplio, al tratarse de un modelo de 270M en INT4 (las cifras exactas de VRAM con runtime no están publicadas).
- Opciones de despliegue: runtime LiteRT-LM (`.litertlm`); vLLM, llama.cpp, Ollama o TGI no se mencionan como compatibles en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Norklar Tiny (este) | 270M | 2048 tokens | `.litertlm` (INT4) | Gemma Terms of Use | Hugging Face, repo ~0.2 GB |
| google/gemma-3-270m-it | 270M | no disponible en esta ficha | safetensors (original) | Gemma Terms of Use | Hugging Face (modelo base) |
| Otros paquetes `.litertlm` de la familia Gemma 3 | no disponible | no disponible | `.litertlm` | Gemma Terms of Use | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento ni de otros artefactos comparables en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 270 millones de parámetros, su capacidad de razonamiento y de conocimiento factual es muy limitada; el riesgo de alucinación es alto en consultas abiertas.
- La destilación por tarea restringe su comportamiento a los casos para los que fue entrenado; fuera de ellos el rendimiento es impredecible.
- Contexto operativo acotado a 2048 tokens (`kv_cache_max_len=2048`), insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados; el uso en castellano no está verificado en la información disponible.
- La licencia Gemma Terms of Use impone obligaciones de uso comercial, atribución y redistribución que deben revisarse antes de producción.
- No se han publicado benchmarks ni evaluaciones de seguridad; no se recomienda su uso en decisiones críticas sin validación propia.
- La cuantización INT4 dinámica puede degradar la calidad frente al modelo base en tareas sensibles a precisión numérica.
- No consta soporte documentado de tool calling, visión ni audio.
- El autor no documenta el dataset de destilación, lo que dificulta auditar sesgos o posibles contaminaciones.

## Enlaces

- Hugging Face: https://huggingface.co/KASINC/norklar-tiny-litert-lm
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
