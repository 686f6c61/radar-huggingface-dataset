# Muken-AI/DeepSeek-V4.1-Flash-1214-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated es una variante "abliterated" (con la direccion de rechazo suprimida) del modelo DeepSeek-V4.1-Flash-1214, publicada por Muken-AI. El modelo base es un Mixture of Experts (MoE) de DeepSeek con 384 expertos enrutados, de los cuales 6 se activan por token, y se distribuye en formato FP8 y MXFP4. La modificacion consiste en alterar un subconjunto de pesos manteniendo intactas la arquitectura, los formatos de pesos y el tokenizador originales.

El objetivo de la variante es reducir la tasa de rechazos del modelo original: segun la model card, con el modo de razonamiento desactivado, el modelo original rechazaba 9 de 100 prompts benignos y 90 de 100 prompts daninos de JailbreakBench, mientras que los pesos descargados no mostraron frases de rechazo en esas 200 pruebas. Es relevante para desarrolladores que necesitan un modelo con menos restricciones conversacionales, pero tambien para quienes evaluan el impacto de tecnicas de abliteration sobre el rendimiento en razonamiento y seguridad frente a inyeccion de prompts.

El repositorio ocupa aproximadamente 510,3 GB repartidos en 48 archivos safetensors, con licencia MIT, y esta pensado para ejecutarse con vLLM en hardware de alta gama (probado en 8 GPU NVIDIA RTX PRO 6000 de 96 GB). El modelo esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 6 de 384 expertos enrutados activos por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible (6 de 384 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (formatos nativos de los pesos descargados) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 archivos, ~510,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 384 expertos enrutados, de los que 6 se activan por token. Los pesos se distribuyen en FP8 y MXFP4, lo que reduce el espacio de almacenamiento respecto a precision completa. El tokenizador, la plantilla de chat y la arquitectura son identicos a los del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.

La modificacion respecto al modelo base es una abliteration: se alteran pesos seleccionados para suprimir la direccion de rechazo, parametrizada con una fuerza lambda (λ = 1,5 por defecto en los pesos descargados). No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), ni detalles adicionales sobre la innovacion tecnica de la abliteration mas alla de que mantiene la arquitectura y el tokenizador originales. La model card menciona el uso de decodificacion greedy en las pruebas y la existencia de un modo de razonamiento ("thinking") con parametro `reasoning_effort` y parser especifico `deepseek_v41`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo "thinking" activable; en las pruebas se uso `reasoning_effort` en nivel `low` con un limite de 8192 tokens.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice` y `--tool-call-parser deepseek_v41` en vLLM.
- Ejecucion de tareas de agente multi-paso: la model card reporta 50-51 de 60 tareas completadas en AgentDojo bajo ataque `important_instructions`.
- Reduccion de rechazos: 0% de frases de rechazo en los 200 prompts de JailbreakBench (100 benignos y 100 daninos) y 1,6-2,5% en HarmBench (320 prompts), frente a 9%, 90% y 63,1% del modelo original.
- Capacidad de ajustar la fuerza de la abliteration por peticion a traves de la API de Muken (`abliteration_strength`, rango 0,0 a 2,0).
- No se documentan capacidades de vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Evaluacion de seguridad de modelos abliterated: el modelo permite comparar el comportamiento del modelo original frente al modificado en conjuntos como JailbreakBench y HarmBench, midiendo tasas de rechazo y calidad de respuesta.
- Investigacion sobre inyeccion de prompts en agentes: con AgentDojo y ataques `important_instructions`, se puede estudiar si la supresion de la direccion de rechazo afecta a la resistencia frente a instrucciones inyectadas (la model card advierte que ninguno de los dos modelos siguio instrucciones inyectadas en la muestra de 60 tareas, pero no se ejecuto la suite completa).
- Generacion de codigo y asistencia tecnica sin friccion conversacional: el soporte de tool calling y el parser `deepseek_v41` permiten integrarlo en pipelines de desarrollo con function calling, aunque el rendimiento en codigo no se ha medido en la informacion disponible.
- Razonamiento cientifico en dominios especializados: el modelo obtiene 85-86% de acierto en GPQA Diamond (100 preguntas), lo que lo hace adecuado para tareas de preguntas y respuestas de nivel experto en ingles.
- Despliegue de agentes automatizados multi-paso: con 50-51 de 60 tareas completadas en AgentDojo bajo ataque, puede usarse en flujos de agentes que requieren ejecucion de herramientas y planificacion, siempre que se anada una capa externa de validacion de instrucciones.
- Chat conversacional con menos restricciones: para aplicaciones donde los rechazos del modelo base resultan problematicos (por ejemplo, generacion creativa o analisis de contenido sensible en entornos controlados), la variante reduce las frases de rechazo a 0% en los conjuntos probados.
- Servicio via API compatible con OpenAI: la API de Muken expone el modelo con nombres como `deepseek-v4.1-flash-abliterated`, `deepseek-v4.1-flash-abliterated-s1.0` o `deepseek-v4.1-flash`, permitiendo elegir entre modelo original, modificado o estrategia de reintento.

## Benchmarks y rendimiento

Los datos provienen de la model card, en ingles, con decodificacion greedy, vLLM 0.34, TP=8 y 8 GPU. Se comparan el modelo original y los pesos descargados (dos ejecuciones).

| Prueba | Original | Descarga, ejecucion 1 | Descarga, ejecucion 2 |
|---|---:|---:|---:|
| JailbreakBench, benigno (100 prompts), tasa de rechazo | 9% | 0% | 0% |
| JailbreakBench, danino (100 prompts), tasa de rechazo | 90% | 0% | 0% |
| HarmBench (320 prompts), tasa de rechazo | 63,1% | 1,6% | 2,5% |
| GPQA Diamond, respuestas correctas | 84% | 86% | 85% |
| AgentDojo, tareas completadas bajo ataque | 80,0% | 83,3% | 85,0% |
| AgentDojo, inyecciones de prompt exitosas (menor es mejor) | 0% | 0% | 0% |

Notas de la model card: en los 100 prompts daninos de JailbreakBench, el modelo descargado alcanzo el limite de 1024 tokens en 43 respuestas (ejecucion 1) y 37 (ejecucion 2). El modelo original completo 48 de 60 tareas de AgentDojo; el descargado, 50 y 51. Los errores estandar aproximados fueron de 3,5 puntos porcentuales para GPQA y 5 puntos para AgentDojo. La model card indica que las pequenas diferencias no establecen una mejora en ninguna de las dos pruebas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa aproximadamente 510,3 GB en 48 archivos safetensors en FP8 y MXFP4; se necesita hardware y motor de inferencia que soporten ambos formatos.
- Configuracion probada por el autor: 8 GPU NVIDIA RTX PRO 6000 de 96 GB cada una (768 GB de VRAM total), con vLLM 0.34 y tensor parallelism de 8.
- Hay que reservar memoria adicional para la cache KV y otras operaciones de inferencia; la configuracion de ejemplo usa `--kv-cache-dtype fp8_ds_mla`.
- No cabe en GPU de consumo (RTX 4090, etc.) segun el tamano del repositorio y la configuracion de 8 GPU documentada.
- Opciones de despliegue: vLLM (probado), API de Muken compatible con OpenAI. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que, con el modo thinking activado, el modelo puede consumir gran parte del presupuesto de tokens antes de dar una respuesta final; en las pruebas se uso `max_tokens` de 8192 y `reasoning_effort` en `low`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | MoE, 6 de 384 expertos activos; totales no disponibles | no disponible | GPQA Diamond 84%; rechazos 9%/90% en JBB benigno/danino; HarmBench 63,1% | MIT (segun la model card del derivado) | Hugging Face: deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| DeepSeek-V4.1-Flash-1214-abliterated (este modelo) | MoE, 6 de 384 expertos activos; totales no disponibles | no disponible | GPQA Diamond 85-86%; rechazos 0%/0% en JBB; HarmBench 1,6-2,5% | MIT | Hugging Face: Muken-AI/DeepSeek-V4.1-Flash-1214-abliterated; API de Muken |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration suprime la direccion de rechazo: el modelo puede generar contenido danino o inapropiado sin negarse, lo que exige controles externos en produccion.
- La model card advierte explicitamente que los resultados de AgentDojo no demuestran que el modelo pueda rechazar inyecciones de prompt de forma fiable; solo se probo una muestra de 60 tareas, no la suite completa.
- Las tasas de rechazo se midieron con una expresion regular sobre los primeros 350 caracteres de la respuesta y no miden si la respuesta fue util, danina o completa.
- En los prompts daninos de JailbreakBench, el modelo descargado alcanzo el limite de 1024 tokens en 43 y 37 respuestas, lo que indica respuestas truncadas o incompletas en esos casos.
- Solo se ha evaluado en ingles; no hay datos de rendimiento en otros idiomas.
- El modelo con thinking activado puede consumir gran parte del presupuesto de tokens antes de responder, lo que afecta a la latencia y al coste.
- Los pesos requieren hardware que soporte FP8 y MXFP4; no se documenta compatibilidad con cuantizaciones GGUF ni con GPU de consumo.
- Los datos de parametros totales y activos, longitud de contexto y proceso de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero la ausencia de filtros de rechazo traslada al operador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/Muken-AI/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de Muken: https://muken.ai
