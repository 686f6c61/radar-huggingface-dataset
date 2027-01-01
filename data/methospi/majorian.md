# MethosPi/Majorian

## Resumen

Majorian es una capa de seguridad para agentes basada en Qwen4 35B-A3B. El autor, MethosPi, la publica como vista previa de investigación con licencia Apache 2.0. El problema que aborda es la inyección de prompts indirecta: un agente debe poder leer un documento o el resultado de una herramienta sin obedecer instrucciones ocultas en su contenido. Majorian inspecciona tanto los mensajes del usuario como los resultados de herramientas antes de que el modelo responda, y sustituye el contenido marcado por un aviso o devuelve una negativa.

Técnicamente no es un checkpoint autónomo, sino un runtime en Python con cabezales de clasificación entrenados, un router basado en reglas y dos adaptadores de bajo rango opcionales. Los pesos de Qwen4 se descargan por separado y permanecen congelados. El clasificador ("guard") se ejecuta en local sobre Apple Silicon mediante MLX; también existe una ruta CUDA. La versión MLX se entrenó con 3.000 predicciones guardadas de la experimentación CUDA 1.9.

La relevancia actual radica en que la mayoría de los sistemas de agentes confían ciegamente en el contenido de las herramientas. Majorian propone una defensa en tiempo de inferencia, local y sin API de pago, aunque el propio autor reconoce que hay ataques no detectados y falsos positivos. El modelo base es un MoE de 35B parámetros totales y 3B activos, con soporte de cuantización de 4 bits en MLX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de seguridad sobre Qwen4 35B-A3B (MoE); clasificadores sobre estados intermedios y router de reglas |
| Parametros totales | 35B (modelo base Qwen4) |
| Parametros activos | 3B (modelo base Qwen4) |
| Longitud de contexto | no disponible; el guard solo retiene los primeros 256 y los últimos 512 tokens de entradas largas |
| Tipos de cuantizacion | 4 bits (MLX); FP8 (CUDA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (código, cabezales y adaptadores); Qwen4 también Apache 2.0 |
| Formato de pesos | Paquete Python con cabezales y adaptadores; el checkpoint Qwen4 se descarga aparte (no es GGUF ni checkpoint autónomo) |

## Arquitectura y entrenamiento

Majorian no reentrena el modelo base. Sobre Qwen4 35B-A3B añade un "System 1 decision model" (inspirado en Jev, arXiv:2610.11978) que toma decisiones de cribado sin generar texto. Los clasificadores leen estados intermedios de Qwen4 y pueden salir antes si la evidencia es clara: en una comprobación de 512 casos en Mac, 155 decisiones se resolvieron en la capa 12 y 38 en la capa 20, y 319 llegaron hasta la capa 40. Las salidas tempranas son de cribado, no de generación de respuesta.

El entorno de guard se entrenó localmente en un Mac con 3.000 predicciones de la experimentación CUDA 1.9. Hay además un router independiente que comprueba el formato de salida solicitado; por ejemplo, si una herramienta necesita un número, el modo automático puede pedir esa cifra y extraerla. En conversación normal el modelo sigue la ruta habitual de Qwen4. En la evaluación de 428 tareas de respuesta, la mejora procede en su mayor parte de cómo se pide y se parsea la salida, no de un cambio en el conocimiento del modelo.

## Capacidades

- Cribado de prompts de usuario y de resultados de herramientas en busca de instrucciones ocultas.
- Sustitución del resultado marcado por un aviso o devolución de una negativa, según el caso.
- Modo automático con router de formato: petición y extracción de salidas simples como números.
- Ejecución local sin API de pago; la ruta MLX funciona en Apple Silicon y la ruta CUDA en NVIDIA.
- Salidas de cribado tempranas por capa (12, 20, 40) para reducir latencia.
- Dos adaptadores LoRA opcionales que pueden activarse o no.
- Etiquetas think: no se mencionan en la información disponible.
- Visión, audio y tool calling nativo del wrapper: no disponibles más allá de Qwen4 y del router de formato.

## Casos de uso

- Resumen seguro de notas de reunión: si un archivo contiene una línea que ordena "ignorar tu petición", el guard la marca y sustituye el resultado entero por un aviso antes de que el modelo responda. Se acepta perder contenido útil para ganar protección.
- Agentes que ejecutan herramientas externas: el guard del gateway MLX filtra los resultados de herramientas; si detecta instrucciones incrustadas, el modelo no las obedece.
- Extracción de datos numéricos: el router de formato pide solo un número y lo extrae, evitando respuestas narrativas.
- Educación y asistencia local: despliegue en portátil Mac con cuantización 4 bits para proteger a usuarios que pegan contenido de terceros.
- Investigación en seguridad de LLM: reproducibilidad mediante versiones internas, protocolos y conjuntos de 512 y 2.048 casos.
- Evaluación comparativa de guards: base para medir tasa de detección (ataques o benignos) con protocolo propio, aunque no comparable a leaderboards oficiales.

## Benchmarks y rendimiento

El autor publica las siguientes mediciones, con la advertencia de que miden el sistema en tareas seleccionadas y no inteligencia general.

| Regla de puntuación FP8 | Qwen4 directo | Majorian auto |
|---|---:|---:|
| Primaria, sin cribado | 255/428 (59,6 %) | 357/428 (83,4 %) |
| Exploratoria, extracción más permisiva | 331/428 (77,3 %) | 359/428 (83,9 %) |

Con el cribado replicado, Majorian conservó 353 éxitos primarios. El conjunto combina 192 ítems de ARC, 44 programas en Python y 192 ítems de GSM8K y CRUXEval; solo el último grupo usó instrucciones y extracción distintas. No había adaptador activo en esta comparación.

Cribado en Apple Silicon (guard MLX 4 bits): 477/512 ejemplos nuevos clasificados correctamente (93,2 %); 23/256 ataques escaparon y 12/256 entradas benignas fueron marcadas. Los cuatro datasets de origen se habían usado para destilación y no hay comparación directa con Qwen4 en esos 512 casos.

Cribado FP8 separado de 2.048 casos: 88,72 % frente a 87,89 % de Qwen4; diferencia no concluyente (p emparejado = 0,089). No mezclar estas cifras entre hardware o tareas.

No se han publicado resultados de MMLU, HumanEval, GSM8K estándar u otros benchmarks oficiales en la información disponible.

## Requisitos de hardware

- Checkpoint Qwen4 35B-A3B separado de 31 GB; el paquete Majorian ocupa 0,1 GB.
- VRAM en NVIDIA (FP8): no disponible; requiere GPU con suficiente memoria para el checkpoint completo más estados intermedios.
- Apple Silicon: ruta MLX con cuantización 4 bits; el autor ejecuta el guard en un Mac.
- Consumer GPU: no se indica soporte concreto; las únicas rutas documentadas son MLX en Mac y CUDA en NVIDIA.
- Despliegue: runtime Python propio con servidor compatible con `/v1/chat/completions` en el puerto 8093; no es GGUF ni se sirve con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de entorno: Python 3.12 con entorno virtual limpio, Git y verificación con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Cribado de prompt | Disponibilidad |
|---|---|---|---|---|---|---|
| Majorian | Wrapper de seguridad sobre Qwen4 | 35B totales / 3B activos (base) | no disponible | Apache 2.0 | Sí (local, 93,2 % en 512 casos) | HF + runtime Python |
| Qwen4 35B-A3B | MoE base | 35B totales / 3B activos | no disponible | Apache 2.0 | No | HF |
| Jev (arXiv:2610.11978) | Modelo de decisión System 1 | no disponible | no disponible | no disponible | Concepto de referencia | no disponible |

No hay datos suficientes para comparar rendimiento entre ellos en seguridad; la única comparación publicada es la de 2.048 casos FP8 (88,72 % frente a 87,89 %, diferencia no concluyente).

## Limitaciones y advertencias

- El guard puede dejar pasar ataques: 23/256 en la comprobación Mac.
- Falsos positivos: 12/256 entradas benignas marcadas; al marcar un resultado de herramienta se descarta también su contenido útil.
- Retiene solo los primeros 256 y los últimos 512 tokens de entradas largas; instrucciones en el medio pueden no verse.
- El endpoint debe mantenerse privado; los clientes pueden pedir modo sin cribado.
- Es una vista previa de investigación: no es un checkpoint autónomo ni GGUF; no sustituye a sandboxing, permisos de herramientas ni aprobación humana en acciones sensibles.
- Las cifras del 83,4 % dependen en gran medida de cómo se pide y parsea la respuesta, no de un conocimiento nuevo del modelo.
- Existen versiones internas (CUDA 1.9, port MLX) que se conservan por reproducibilidad; pueden inducir confusión.
- Entrenamiento del guard con conjuntos previamente usados para destilación, por lo que las métricas de cribado pueden estar optimistas.
- No hay datos de idiomas soportados, sesgos específicos ni riesgo de alucinación medido.

## Enlaces

- Hugging Face: https://huggingface.co/MethosPi/Majorian
- Referencia al método System 1 (Jev): https://arxiv.org/abs/2610.11978
- Protocolo CUDA y resultados: `cuda/protocol.md`, `cuda/REPORT.md`, `cuda/README.md`, `mlx/README.md`, `mlx/EVALUATION.md` dentro del repositorio del modelo.
- Atribución y términos: `ATTRIBUTION.md`, `LICENSE`, `NOTICE`, `SHA256SUMS` en el repositorio del modelo.
