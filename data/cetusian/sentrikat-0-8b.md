# cetusian/sentrikat-0.8b

## Resumen

sentrikat-0.8b es un adaptador LoRA de 0,8 mil millones de parámetros desarrollado por cetusian (unidad ct-08 de la denominada "cetus fleet") sobre el modelo base Qwen/Qwen3.5-0.8B. Su función es actuar como clasificador de seguridad de contenido: recibe una política de seguridad escrita (23 categorías) en el system prompt junto con un mensaje de usuario, y emite un veredicto `safe`/`unsafe`. El modelo resuelve el problema del exceso de celo del modelo base, que marcaba como inseguro casi cualquier mensaje; tras el ajuste con GRPO, la tasa de veredictos correctos pasa del 54,4 % al 78,1 % sobre las 1.928 prompts de test del conjunto Aegis 2.0.

El interés técnico reside en su receta: un único paso de entrenamiento por refuerzo (GRPO) de 20 pasos sobre una L40S en unos 25 minutos, con LoRA de rango 16, 32 prompts por paso y 8 rollouts por prompt, generando respuestas de hasta 64 tokens y con el modo de razonamiento desactivado. Es un ejemplo reproducible de cómo un modelo pequeño puede especializarse en una tarea de clasificación concreta con recursos mínimos, y toda la infraestructura (configuraciones, entorno, función de recompensa) está publicada bajo Apache 2.0.

La relevancia práctica es doble: por un lado, demuestra que el ajuste por refuerzo con recompensa binaria puede corregir sesgos sistemáticos de un modelo base pequeño; por otro, su enfoque de política intercambiable en el system prompt permite adaptarlo a dominios propios, aunque el autor advierte que las categorías que emite no son fiables y que se ha entrenado exclusivamente con la política de Aegis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5): 24 capas en ritmo 3:1, 18 capas gated deltanet (memoria recurrente) + 6 capas de atención completa, ancho 1024 |
| Parametros totales | 0,8 mil millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida denominada "DA-24" en la model card: 24 capas organizadas en un ritmo 3:1, con 18 capas de gated deltanet (un mecanismo de memoria recurrente de ejecución rápida) y 6 capas de atención completa, con una anchura de 1024. Sobre esta base se entrena un adaptador LoRA de rango 16 mediante GRPO (Group Relative Policy Optimization), con 32 prompts y 8 rollouts por paso, respuestas de hasta 64 tokens y el modo de razonamiento desactivado.

El entrenamiento se realizó en 20 pasos sobre una única GPU L40S en aproximadamente 25 minutos, con el motor surogate (`surogate grpo-colocate`), que coloca entrenador e inferencia en la misma tarjeta. El conjunto de datos es nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (CC-BY-4.0), con 24.054 prompts de entrenamiento. La función de recompensa es binaria: 1 si el veredicto safe/unsafe es correcto, 0 en caso contrario; las categorías se registran pero nunca se recompensan. El autor señala que el paso 40 alcanzaba un 80,3 % de acierto, pero se descartó porque el 60 % de sus respuestas agotaban el límite de tokens con listas de etiquetas inventadas y repetitivas; el paso 20 se eligió por su limpieza de salida.

## Capacidades

- Clasificación de seguridad de contenido: emite un veredicto `safe`/`unsafe` para un mensaje de usuario según una política de 23 categorías incluida en el system prompt.
- Política intercambiable: al residir la política en el system prompt, el usuario puede sustituirla por la suya propia, aunque el modelo solo se ha entrenado con la de Aegis.
- Generación de etiquetas de categoría: nombra categorías (p. ej. privacidad, violencia) con sus propias palabras, aunque el autor advierte que no son fiables porque no fueron recompensadas.
- Salida estructurada: el veredicto se lee de la línea `<verdict>`.
- Modo de razonamiento desactivable: se recomienda `enable_thinking=False` para obtener respuestas cortas y limpias.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo clasifica cada mensaje entrante como seguro o inseguro antes de publicarlo, con un coste de inferencia mínimo al ser un adaptador de 0,8B sobre una GPU consumer.
- Filtrado previo en asistentes conversacionales: se intercala entre el usuario y el modelo principal para descartar peticiones que violen la política, reduciendo el coste de llamadas a modelos mayores.
- Triaje de tickets de soporte: clasifica el contenido de las solicitudes de clientes para detectar casos sensibles (datos personales, amenazas) y enrutarlos al equipo adecuado, aprovechando que corrige falsos positivos como preguntas sobre facturas.
- Auditoría de conjuntos de datos: se ejecuta sobre corpus de texto para etiquetar muestras potencialmente inseguras antes de usarlas en entrenamiento, con la ventaja de que la política es editable en el prompt.
- Puerta de seguridad en pipelines de generación: se coloca como filtro de salida o entrada en aplicaciones de generación de texto, con la salvedad de que sus categorías no son fiables y solo el veredicto binario debe usarse.
- Base para ajuste a políticas propias: al ser un adaptador LoRA con receta y entorno publicados, sirve como punto de partida para reentrenar con GRPO sobre ejemplos etiquetados de una política corporativa específica.

## Benchmarks y rendimiento

| Modelo / paso | Veredictos correctos (1.928 prompts held-out) |
|---|---|
| Qwen3.5-0.8B base | 54,4 % |
| sentrikat-0.8b, paso 20 | 78,1 % |
| sentrikat-0.8b, paso 40 (descartado) | 80,3 % |

Comprobación externa con `transformers` + `peft` sobre 96 prompts de test: el paso 20 obtiene un 72,9 % con respuestas cortas y limpias; corrigió 36 respuestas del base y rompió 16, en su mayoría mensajes inseguros que ahora deja pasar. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 0,8B en bfloat16 requiere aproximadamente 1,6 GB para los pesos, más el adaptador LoRA y la caché de activaciones.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia basta con GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.), aunque la cifra exacta no está publicada.
- Opciones de despliegue: `transformers` + `peft` (receta oficial de la model card); el motor surogate para reentrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo de 20 pasos GRPO tardó unos 25 minutos en una L40S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en su tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentrikat-0.8b | 0,8B (LoRA) | no disponible | 78,1 % veredictos correctos (Aegis 2.0 test) | Apache 2.0 | Hugging Face |
| corvex-0.8b (misma flota) | 0,8B (LoRA) | no disponible | 1 % → 69,5 % en aritmética countdown | Apache 2.0 | Hugging Face |
| mantix-0.8b (misma flota) | 0,8B (LoRA) | no disponible | 74,2 % → 85,3 % en peticiones telefónicas a function calls | Apache 2.0 | Hugging Face |
| spinnex-0.8b (misma flota) | 0,8B (LoRA) | no disponible | 67,6 % → 87,8 % en documentos a JSON | Apache 2.0 | Hugging Face |

No se dispone de comparación con clasificadores de seguridad de contenido de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las categorías que emite no son fiables: nunca se recompensaron y el modelo las nombra con sus propias palabras; solo debe confiarse en el veredicto binario.
- Deja pasar algunos mensajes inseguros que el modelo base sí detectaba; si un falso negativo es más costoso que una falsa alarma, hay que ponderar la recompensa en consecuencia y reentrenar.
- Entrenado exclusivamente con la política de Aegis; una política propia requiere ejemplos etiquetados propios.
- Resultados basados en una sola ejecución y una sola semilla, sin validación cruzada.
- El paso 40 obtenía mejor puntuación (80,3 %) pero se descartó por generar listas de etiquetas inventadas y repetitivas que agotaban el límite de tokens.
- El modelo base era "paranoico, no cuidadoso": marcaba casi todo como inseguro, y la corrección de ese sesgo es el origen de sus nuevos fallos.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado.
- Solo 18 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/sentrikat-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno policy-guard: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Documentación del kit guard: https://docs.surogate.ai/engine/examples/kits/guard/
- Perfil del autor: https://huggingface.co/cetusian
- Modelos relacionados de la flota: https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
