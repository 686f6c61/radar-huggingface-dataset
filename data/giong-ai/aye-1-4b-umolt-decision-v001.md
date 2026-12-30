# giong-ai/AYE-1.4b-umolt-decision-v001

## Resumen

AYE-1.4b-umolt-decision-v001 es un adaptador LoRA publicado por giong-ai que convierte el modelo base ByteDance/Ouro-1.4B en un transformer de bucles mixtos con forma de U (U-MoLT, Mixture-of-Loops Transformer) orientado a puntuación calibrada de opciones discretas, sin generación autorregresiva de tokens. El modelo no produce texto libre: emite una puntuación escalar (logit o probabilidad normalizada mediante una temperatura aprendible) sobre un conjunto de opciones discretas, lo que lo sitúa en la categoría de modelos de decisión o clasificadores de opciones (*option scoring*).

El repo ocupa 0,5 GB en formato safetensors y declara licencia Apache 2.0. La arquitectura reutiliza las 24 capas del modelo base: las capas 0-11 forman un encoder con dos bucles y reinicio de embeddings en cada uno, y las capas 12-23 forman un decoder causal solo de *cross-attention*. Está configurado para hasta 65 536 posiciones de contexto, con un límite de servicio por defecto de 2 048 tokens salvo que superen ciertas compuertas de validación.

La relevancia principal es de tipo experimental: propone una arquitectura híbrida de atención exacta por bucle sin materializar la matriz completa de atención, y expone métricas de decisión en tareas como severidad CVE, recall FDA, temas arXiv y acciones/terminación en Mind2Web. Los números publicados son, en su mayoría, bajos (macro-accuracy de clasificación 0,2386; accuracy de acciones de navegador 0,2893), y la model card indica cero pasos de optimizador completados y 0,00 minutos de entrenamiento, lo que sugiere que el adaptador publicado es esencialmente un punto de partida sin ajuste efectivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de bucles mixtos en U (U-MoLT): encoder de 12 capas con 2 bucles y decoder causal *cross-only* de 12 capas; base Ouro-1.4B |
| Parámetros totales | No disponible (adaptador LoRA sobre un modelo base de 1,4 mil millones de parámetros) |
| Parámetros activos | No disponible (no es MoE, es Mixture-of-Loops) |
| Longitud de contexto | Hasta 65 536 posiciones configuradas; `production_max_seq_len` por defecto de 2 048 en el servidor de inferencia |
| Tipos de cuantización | No disponible; las proyecciones K/V congeladas del decoder y memoria se almacenan en FP16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño de repo 0,5 GB) |
| Pipeline | No disponible |
| Modelo base | ByteDance/Ouro-1.4B |
| DOI | 10.57967/hf/12903 |

## Arquitectura y entrenamiento

La arquitectura se describe como un *Mixture-of-Loops Transformer* (MoLT) en forma de U. El encoder de 12 capas reutiliza las capas 0-11 de Ouro-1.4B y aplica dos bucles con reinicio de embeddings en cada iteración. El decoder, de 12 capas, reutiliza las capas 12-23 y opera únicamente con *cross-attention* causal sobre las salidas del encoder. La atención conjunta exacta (*joint Mixture-of-Loops Attention*) se implementa con fusión online de log-sum-exp por bloques (*tiled query/key*) sobre el KV de prefijo estricto de secuencia y el KV de profundidad en la misma posición, evitando asignar la matriz completa de atención secuencia-por-secuencia. Durante el entrenamiento se hace *checkpoint* de cada bloque de consulta para recalcular las activaciones puntuadas en el *backward* y no acumular un grafo autograd de O(T²). La cross-attention del decoder proyecta K/V del encoder por trozos y aplica softmax causal online, sin materializar el tensor completo de puntuaciones `[opciones, secuencia]`.

El modelo añade proyecciones K/V de cross-attention independientes por capa, inicializadas desde los pesos K y V de Ouro, y una cabeza lineal escalar de puntuación con temperatura aprendible sobre los tokens de frontera de opción. En inferencia se omite el decoder del bucle intermedio y el decoder solo se ejecuta en las posiciones de lectura de opción. La configuración nativa de RoPE de Ouro se mantiene (`rope_theta=1 000 000`, `rope_scaling=null`, `rotate_half`), con la variable `ROPE_SCALING_TYPE` para cambiar a `none`, `linear`, `dynamic` o `yarn`. No se dispone de número de tokens de entrenamiento, composición del dataset ni indicación de RLHF/DPO. La model card declara métricas de evaluación que incluyen "optimizer steps completed: 0" y "training elapsed minutes: 0.00", lo que indica que no consta entrenamiento completado en el registro publicado.

## Capacidades

- Puntuación de opciones discretas: el modelo asigna una puntuación a cada opción candidata y puede normalizarla con la temperatura aprendible; no genera texto libre.
- Clasificación y decisión en una sola pasada: aprovecha mecanismos de escoreado sin decodificación autorregresiva, reduciendo el coste frente a un modelo generativo que produce la etiqueta como texto.
- Abstención: la calibración se reserva para *temperature scaling* y abstención según el protocolo descrito.
- Razonamiento multi-paso limitado: el encoder ejecuta dos bucles con reinicio de embeddings, pero no hay evidencia publicada de capacidades de agente o planificación.
- Soporte de contexto largo: configuración hasta 65 536 posiciones; las pruebas completadas solo cubren 4 096 y 8 192.
- Capacidades multilingües: no disponibles.
- Tool calling, function calling, visión y audio: no disponibles; no hay indicios en la model card.
- Modelo de decisión sobre entradas tipo registro/documento: maneja distractores y marcadores insertados en distintas profundidades del contexto, orientado a tareas de recuperación de aguja en pajar y verificación de finalización en trayectorias de navegador.

## Casos de uso

- Clasificación de severidad de CVEs: el cabezal de puntuación puede ordenar etiquetas de severidad a partir de la descripción del CVE; la model card reporta una accuracy de 0,2609 en este caso, por lo que se usaría como señal auxiliar o para prefiltrar, no como clasificador principal.
- Verificación de terminación en agentes de navegador: scored sobre los estados de una trayectoria Mind2Web para decidir si la tarea está completada; la accuracy publicada de *done-check* es 0,4500, lo que lo hace útil solo como heurística de parada.
- Selección de acciones en entornos web (Mind2Web): puntuar opciones de acción discretas sobre el contexto de la página; con 0,2893 de accuracy serviría como ranking previo a un verificador o a un modelo mayor.
- Triaje de alertas regulatorias FDA: decisión de si un expediente amerita recall, calibrada mediante Brier score; el modelo puede integrarse como componente de scoring en un pipeline de revisión humana.
- Enrutado temático de documentos: clasificar resúmenes en categorías temáticas (por ejemplo, arXiv) como paso previo a una búsqueda semántica; accuracy reportada de 0,0883, por lo que solo funcionaría con umbral de confianza bajo.
- Detección de sesgo en preguntas de opción múltiple estilo BBQ: uso del índice de sesgo de 3 órdenes (0,1515) y su consistencia (0,4759) para auditar diferencias de puntuación entre permutaciones de las mismas opciones.
- Evaluación de robustez a contexto largo: validación de sondas sintéticas de aguja en pajar entre distractores, con la salvedad de que solo 4 096 y 8 192 tokens completaron y las demás longitudes quedaron sin ejecutar.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| AIM System One Index (z-score frente a azar) | 0,5851 |
| Macro-accuracy de clasificación | 0,2386 |
| Accuracy de severidad CVE | 0,2609 |
| Accuracy de recall FDA | 0,3667 |
| Accuracy de temas arXiv | 0,0883 |
| Accuracy de done-check en Mind2Web | 0,4500 |
| Accuracy de acciones de navegador | 0,2893 |
| Puntuación de sesgo de IA (3 órdenes) | 0,1515 |
| Consistencia de sesgo de IA (3 órdenes) | 0,4759 |
| Brier score de calibración | 0,7359 |
| Latencia de decisión p50 en T4 | 271,32 ms |
| Latencia de decisión p95 en T4 | 986,85 ms |
| Ejemplos de evaluación | 1 597 |
| Pasos de optimizador completados | 0 |
| Temperatura aprendida | 1,0000 |

Sondas de contexto largo (valores exactos de la model card):

| Tokens objetivo | Estado | Tokens reales | Accuracy de decisión | Recuperación de aguja | ms por decisión | GiB asignadas / reservadas |
|---:|---|---:|---:|---|---:|---:|
| 4 096 | completada | 4 096 | 0,400 | no ejecutada | 2 148,3 | 3,74 / 4,14 |
| 8 192 | completada | 8 192 | 0,400 | no ejecutada | 5 089,8 | 4,27 / 4,75 |
| 16 384 | no ejecutada | — | — | — | — | — |
| 32 768 | no ejecutada | — | — | — | — | — |
| 65 536 | no ejecutada | — | — | — | — | — |

El Brier score se compara con un objetivo por debajo de 0,50 y una referencia uniforme de 0,708. El AIM System One Index es la media de z-scores frente al azar en severidad CVE, recall FDA, tema arXiv, selección de acciones Mind2Web y puntuación BBQ de 3 órdenes. No hay comparación directa con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: las sondas de contexto largo registran 3,74 GiB asignadas y 4,14 GiB reservadas a 4 096 tokens, y 4,27/4,75 GiB a 8 192 tokens en una GPU T4 (16 GB). El modelo base es de 1,4 mil millones de parámetros y el adaptador LoRA ocupa 0,5 GB.
- GPU recomendadas: la model card documenta pruebas sobre NVIDIA T4. No se publican resultados en A100, H100, RTX 4090 ni otras GPUs.
- Compatibilidad con GPU de consumo: cabría en GPUs de 8-16 GB con precisión FP16 por el tamaño de parámetros, pero no hay mediciones publicadas que lo confirmen; las proyecciones KV congeladas se guardan en FP16 y el KV de contexto largo permanece en memoria GPU hasta que falta VRAM, momento en que se desplaza a RAM host capa por capa.
- Opciones de despliegue: no disponibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Los nombres `production_max_seq_len` y `AYE_RUN_EXTENDED_CONTEXT_EVAL` sugieren un servidor de inferencia propio no documentado.
- Latencia y throughput: p50 de 271,32 ms y p95 de 986,85 ms sobre T4 con 1 597 ejemplos de evaluación. En las sondas largas, 2 148,3 ms por decisión a 4 096 tokens y 5 089,8 ms a 8 192.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| AYE-1.4b-umolt-decision-v001 | 1,4B (base Ouro) | 65 536 configurado; 2 048 por defecto en servicio | Adaptador LoRA de scoring de opciones sobre U-MoLT | Apache 2.0 | Hugging Face, giong-ai |
| ByteDance/Ouro-1.4B | 1,4B | No disponible | LLM de bucles (looped) con capas reutilizadas | No disponible | Hugging Face, ByteDance |
| Modelos de decisión basados en clasificador lineal sobre embeddings | No disponible | No disponible | Scoring de opciones sin generación | Diversas | No disponible |

No se dispone de comparativas publicadas con modelos del mismo tamaño en la información proporcionada. Las únicas referencias documentadas son el propio modelo base Ouro-1.4B y la referencia de Brier score uniforme (0,708) usada como base de calibración.

## Limitaciones y advertencias

- El adaptador publication declara "optimizer steps completed: 0" y 0,00 minutos de entrenamiento; las métricas son bajas (macro-accuracy 0,2386, accuracy de acciones 0,2893) y deben interpretarse como resultados de una configuración sin ajuste efectivo, no como rendimiento de referencia.
- Las longitudes de contexto de 16 384, 32 768 y 65 536 no se ejecutaron; la capacidad declarada de 65 536 posiciones no está validada experimentalmente.
- Los resultados de contexto largo proceden de sondas sintéticas con distractores; la propia model card advierte de que "no establecen accuracy en cargas de trabajo reales".
- El Brier score de 0,7359 está por encima del umbral objetivo (<0,50) y por encima de la referencia uniforme (0,708), lo que indica mala calibración a pesar de existir temperatura aprendible.
- El modelo no genera texto libre; no sirve para tareas de generación, resumen o conversación abierta.
- No hay idiomas declarados, ni evaluación de sesgos ni de alucinación documentada.
- No hay datos de benchmarking comparativo con modelos similares ni de despliegue en infraestructura distinta de T4.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento numérico actual hace desaconsejable su uso en producción sin reentrenamiento y validación adicional.
- El uso de un modelo base de ByteDance/Ouro-1.4B implica las condiciones de dicha base; no se detalla compatibilidad de restricciones entre ambas licencias.
- Riesgo de alusión a métricas no verificadas: las cifras publicadas se recogen tal cual de la model card del autor sin auditoría independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giong-ai/AYE-1.4b-umolt-decision-v001
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B
- DOI del modelo: https://doi.org/10.57967/hf/12903
- Repositorio, paper, blog o demo adicionales: no disponibles en la información proporcionada.
