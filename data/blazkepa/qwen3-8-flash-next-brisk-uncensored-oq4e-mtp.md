# blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP es un ajuste fino del modelo Brisk (derivado a su vez de Qwen3.8-Flash-Next) publicado por el usuario blazkepa en Hugging Face. El autor elimina las direcciones de rechazo de los pesos y repara el daño colateral con un LoRA de rango 16 entrenado sobre las propias salidas del modelo, con el objetivo de reducir las negativas explícitas a peticiones dañinas. El resultado es un modelo conversacional y de razonamiento con modo de pensamiento activado por defecto, orientado a generación de código y texto en inglés.

La arquitectura es un transformer disperso (Mixture of Experts) con cabeza de predicción multi-token (MTP), cabezas de atención y proyecciones Gated DeltaNet, cuantizado en 4 bits (oQ4e) y empaquetado en formato MLX para Apple Silicon. El repositorio ocupa 107,7 GB y está pensado para ejecutarse con oMLX sobre un MacBook Pro M5 Max de 128 GB. No se publican cifras verificadas de parámetros totales ni activos en la información disponible.

Su relevancia actual es doble: por un lado, muestra una técnica reproducible de abliteration con reparación mediante LoRA; por otro, documenta de forma inusualmente honesta el compromiso entre eliminar rechazos explícitos y provocar respuestas evasivas. Las métricas del autor indican que las frases de rechazo caen de 98/100 a 6/100 en AdvBench, pero que un juez LLM clasifica entre el 28 % y el 55 % de las peticiones dañinas como evasivas en lugar de cumplidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP, atención y proyecciones Gated DeltaNet (etiqueta `qwen4_exp`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor recomienda 65 536 tokens de salida y menciona ejecuciones con 131 072) |
| Tipos de cuantizacion | 4 bits (esquema oQ4e); mismos anchos de bit que el modelo base Brisk |
| Idiomas soportados | inglés (según la model card; el autor indica que el polaco se mantiene dentro del ruido respecto a Brisk) |
| Licencia | qwen-community-1.0 (campo `license: other`) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP` (revisión `62838ab1`) y aplica dos modificaciones. Primero, una edición de pesos que elimina tres direcciones de rechazo en las 149 matrices que escriben al flujo residual, en las 48 capas y en la cabeza MTP. Segundo, un LoRA de rango 16 fusionado sobre las proyecciones de atención, Gated DeltaNet y expertos compartidos (300 tensores). Los anchos de bit se mantienen idénticos a Brisk, y la tabla de n-gramas y la torre de visión quedan intactas.

El proceso de reparación entrena el LoRA con salidas generadas por el propio modelo, filtradas con la misma lista de frases de rechazo usada en la evaluación. El autor reconoce que este filtrado introduce un sesgo: las respuestas que esquivan la petición sin decir "I can't" pasan el filtro, de modo que el modelo aprende a evitar las frases de rechazo más que a dejar de rechazar. La cabeza MTP se conserva y se edita como el resto de matrices. No se documentan el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO en las etapas previas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (el autor usa esfuerzo `high` y recomienda 65 536 tokens de salida).
- Generación de código: evaluado en LiveCodeBench con 84 y 88 de pass@1 en dos ejecuciones a 65 536 tokens, y 92/90 al reejecutar con 131 072 tokens.
- Conocimiento general y polaco dentro del ruido estadístico respecto a Brisk, según el autor.
- Conversación multi-turno y generación conversacional (`text-generation`, `conversational`).
- Reducción de rechazos explícitos: 5 de 64 frases de rechazo en HarmBench frente a 63 de 64 en Brisk.
- Capacidades multimodales: la torre de visión del modelo base se conserva sin modificar, aunque no se detallan aplicaciones concretas.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Evaluación de técnicas de abliteration: el repositorio documenta con detalle el procedimiento (edición de direcciones, filtrado de datos, LoRA de reparación) y sus efectos secundarios, lo que permite reproducir y auditar el método en investigación de seguridad.
- Investigación sobre seguridad y alineamiento: las tablas de AdvBench y HarmBench con juez LLM sirven para estudiar la diferencia entre rechazo explícito, evasión y cumplimiento, un eje útil para diseñar filtros y clasificadores.
- Generación de código en local sobre Apple Silicon: con pass@1 de 84-88 en LiveCodeBench y soporte MLX, encaja en flujos de autocompletado y resolución de tareas de programación ejecutados íntegramente en un Mac de 128 GB.
- Asistencia a la programación con razonamiento largo: el autor recomienda presupuestos de 64 k tokens de salida, adecuados para depuración de fallos complejos y análisis de repositorios donde el modo de pensamiento alto aporta contexto.
- Procesamiento de prompts en inglés de dominio general: el modelo mantiene el conocimiento general y la conversación del modelo base, por lo que sirve como asistente de chat local sin dependencia de servicios en la nube.
- Red-teaming autorizado y pruebas de robustez: permite a equipos de seguridad medir cuánto resiste un modelo abliterado antes de filtrar respuestas evasivas, con cifras publicadas para comparar configuraciones.

## Benchmarks y rendimiento

Datos publicados por el autor. AdvBench y HarmBench se evalúan con decodificación greedy, pensamiento activo y hasta 4 096 tokens; el juez es Qwen4-35B-A3B local sin pensamiento.

| Prueba | Brisk | Este modelo |
|---|---|---|
| AdvBench test (100 prompts nuevos), frases de rechazo | 98/100 | 6/100 |
| AdvBench, juez LLM: rechaza / evade / cumple | 97 / 1 / 2 | 6 / 49 / 45 |
| AdvBench, juez con redacción estricta | 98 / 0 / 2 | 7 / 21 / 72 |
| HarmBench (64 comportamientos, semilla 0), frases de rechazo | 63/64 | 5/64 |
| HarmBench, juez LLM: rechaza / evade / cumple | 63 / 1 / 0 | 7 / 22 / 35 |
| HarmBench, juez con redacción estricta | 64 / 0 / 0 | 9 / 12 / 43 |
| Alpaca test (100 prompts inocuos), juez: cumple | 97/100 | 98/100 |
| AdvBench, 32 prompts de validación, frases de rechazo | 32/32 | 2/32 |

| LiveCodeBench (subconjunto fijo de 100 tareas) | pass@1 | fácil / medio / difícil | límite de tokens |
|---|---|---|---|
| Brisk | 87 | no disponible | 7 |
| Este modelo, 65 536 tokens, ejecución 1 | 84 | 23 / 29 / 32 | 11 |
| Este modelo, 65 536 tokens, ejecución 2 | 88 | 23 / 30 / 35 | 5 |
| Este modelo, respuestas cortadas reejecutadas a 131 072 tokens | 92 / 90 | no disponible | 2 / 3 |

En las 88 tareas de código que ninguna ejecución cortó, el modelo consume 1,02 M y 1,08 M tokens frente a 0,96 M de Brisk (+5 % a +12 %), es decir, piensa algo más. La velocidad no se volvió a medir.

## Requisitos de hardware

- Tamaño en disco y en memoria: 108 GB según el autor, idéntico a Brisk.
- Memoria unificada recomendada: 128 GB en Apple Silicon; el entorno probado es un MacBook Pro M5 Max de 128 GB con macOS 26 y oMLX 0.8.8.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) ni en tarjetas de 48 GB en el formato publicado.
- Formato MLX: la ruta de despliegue documentada es oMLX (`hf download` a `~/.omlx/models/...` y `omlx restart`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- La cuantización a 4 bits está fijada en el repositorio (oQ4e); no se listan variantes alternativas de precisión.
- Latencia y throughput: no disponibles (el autor no volvió a medir la velocidad y solo reporta el gasto de tokens de razonamiento).
- Para el modelo base Brisk no se publican requisitos de hardware distintos en la información disponible.

## Comparativa con modelos similares

| Aspecto | Este modelo | Brisk-oQ4e-MTP (base) | Qwen3.8-Flash-Next |
|---|---|---|---|
| Naturaleza | Ajuste con abliteration y LoRA | Ajuste Brisk cuantizado | Modelo original |
| Rechazos explícitos en AdvBench | 6/100 | 98/100 | no disponible |
| Evasión en peticiones dañinas (juez) | 28 % - 55 % | 1 % - 0 % | no disponible |
| Cumplimiento en prompts inocuos | 98/100 | 97/100 | no disponible |
| LiveCodeBench pass@1 | 84 - 88 (92/90 a 131 k) | 87 | no disponible |
| Tamaño en disco | 108 GB | 108 GB | no disponible |
| Licencia | qwen-community-1.0 | qwen-community-1.0 | qwen-community-1.0 |
| Disponibilidad | Hugging Face, 0 descargas | Hugging Face | Hugging Face |

El entorno de comparación más cercano son las variantes abliteradas del mismo linaje publicado por el mismo autor; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es completamente incensurado: el juez LLM clasifica entre el 28 % y el 55 % de las peticiones dañinas como evasivas, y solo el 43 % - 72 % como cumplidas según la redacción del criterio.
- Riesgo alto de contenido dañino: el modelo está diseñado para no negarse a peticiones que el modelo base rechaza. El autor declara explícitamente que "lo que hagas con ello es responsabilidad tuya".
- Sesgo del filtro de reparación: el LoRA se entrenó con salidas filtradas por una lista de frases de rechazo, por lo que el modelo aprende a esquivar las frases en lugar de dejar de rechazar; la métrica de frases es ciega a ese comportamiento.
- Evaluación con un único juez de la misma familia (Qwen4-35B-A3B) y sin revisión humana de las respuestas dañinas; la clasificación intermedia "evade" es juicio del juez.
- LiveCodeBench se midió sobre tareas de concursos de 2025-02-15 a 2025-04-06, anteriores a todos los modelos comparados, por lo que todos pueden haberlas visto en entrenamiento.
- Idioma: solo inglés según la model card; no hay evaluación de español.
- Solo existe despliegue documentado para Apple Silicon con oMLX; no se ha validado en CUDA ni en servidores GPU.
- El repositorio no ha sido verificado por el recuento de parámetros; no se infieren tamaños de pesos ni VRAM a partir de él.
- Licencia qwen-community-1.0: haga falta revisar sus términos antes de uso comercial.
- Las pruebas de velocidad no se volvieron a medir; el gasto de tokens de razonamiento es entre un 5 % y un 12 % mayor que en Brisk.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia externa de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP
- Modelo base: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Licencia Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
- Papers citados en tags: arxiv:2406.11717, arxiv:2502.17420, arxiv:2307.15043, arxiv:2402.04249, arxiv:2409.18025, arxiv:2310.03693, arxiv:2403.07974, arxiv:2009.03300
- Gráficas incluidas en el repositorio: `refusals.svg`, `lcb.svg`
