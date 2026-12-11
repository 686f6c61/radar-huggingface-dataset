# MatiasCaamano/loldle-d4-selector-lora

## Resumen

El modelo `MatiasCaamano/loldle-d4-selector-lora` es un adaptador LoRA entrenado sobre el modelo base `mlx-community/Ministral-3-3B-Instruct-2512-4bit`, una versión cuantizada a 4 bits de Ministral-3-3B-Instruct. Lo desarrolla MatiasCaamano en el contexto del curso de Inteligencia Artificial Generativa (580694) y su función es muy específica: actúa como el agente Selector dentro de un sistema de tres agentes (Memoria, Selector y Verificador) que juega a LoLdle Classic, un juego de adivinación de campeones de League of Legends.

El adaptador resuelve un problema concreto detectado en la entrega anterior del proyecto: el Selector descartaba en repetidas pasadas al campeón secreto cuando el estado de Memoria contenía restricciones amarillas de un solo valor (por ejemplo, `positions [["Middle"]]` o `regions [["Ionia"]]`). El nuevo adaptador mejora la retención de filas compatibles y reduce los paros prematuros del sistema.

Técnicamente es un LoRA de rango 16 sobre pesos de 4 bits, con 0,1 GB de tamaño de repositorio, entrenado con mlx-lm y orientado a ejecución en hardware Apple Silicon. No es un modelo generalista: está especializado en un formato de entrada, un roster fijo de 173 campeones y una tarea de filtrado lógico con salida JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Ministral-3-3B-Instruct), pesos base en 4 bits |
| Parametros totales | No disponible para el adaptador; modelo base de 3B (aproximado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador es safetensors en precision nativa de entrenamiento |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapters.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con escala 20, dropout 0,05 y aplicación en 12 capas del modelo base Ministral-3-3B-Instruct en 4 bits. Se entrenó con `mask_prompt` (la pérdida solo se calcula sobre la respuesta), lote 1 con acumulación 4, usando mlx-lm 0.31.3 sobre un Apple M5 Pro con 64 GB de memoria unificada.

El entrenamiento se realizó en dos rondas. La ronda 1 partió del adaptador común `d3_paginas_cot3`, con lr 2e-5, detenida en la iteración 1050 y usando el paso 1000. La ronda 2 partió de ese paso con lr 1e-5, scheduler cosine, 1340 iteraciones (1 h 52 min) y semilla 4042; este archivo es el final de la ronda 2, elegido únicamente con validación. Los datos se generaron con el motor del juego: 2503 ejemplos en la ronda 1 (128 secretos de entrenamiento) y 1340 en la ronda 2 (mismos secretos, concentrados en amarillos difíciles de `positions` y `regions`). Las etiquetas se calcularon con las reglas del juego sobre el feedback público, sin intervención de ningún modelo de lenguaje, y se sobrerrepresentan páginas con amarillos de un solo valor y filas que son subconjunto estricto de la cláusula. Ningún secreto de validación o prueba aparece en entrenamiento.

## Capacidades

- Filtrado lógico de filas del roster de LoLdle a partir de un estado de restricciones (verdes, grises, amarillos, año y usados).
- Emisión de un veredicto por fila en formato «Nombre ok» o «Nombre x campo».
- Generación de la lista de filas compatibles como JSON que continúa el prefijo `{"action":"listar","revision":`.
- Manejo de restricciones amarillas de un solo valor en `positions`, `regions` y `species`.
- Comprensión de páginas de 25 filas del roster fijo de 173 campeones.
- Soporte bilingüe es/en en el prompt y la salida.
- No incluye tool calling, agentes multi-paso ni capacidades de visión o audio; su función es exclusivamente la tarea del Selector.

## Casos de uso

- Agente Selector en el sistema de tres agentes de LoLdle Classic: recibe el estado de Memoria y una página del roster, y devuelve los veredictos por fila y las filas compatibles para que el Verificador continúe la partida.
- Reducción de paros prematuros en partidas automatizadas: al retener mejor las filas compatibles con amarillos de un solo valor, evita que el sistema descarte al secreto antes de tiempo.
- Filtrado de candidatos bajo restricciones parciales: cualquier pipeline que necesite descartar filas de un catálogo fijo según un conjunto de restricciones lógicas puede reutilizar el formato de entrada y salida del Selector.
- Evaluación de agentes en entornos de juego con feedback público: sirve como componente reproducible en experimentos académicos sobre razonamiento restringido y planificación.
- Despliegue local en Apple Silicon: al ser un LoRA MLX sobre un modelo de 3B en 4 bits, se puede servir con `mlx_lm.server` en un portátil con memoria unificada suficiente.
- Generación de JSON estructurado condicionado a un prefijo: el adaptador demuestra un patrón de continuación de prefijo JSON útil para tareas de extracción y clasificación con salida restringida.
- Docencia y reproducción de experimentos: el proyecto incluye scripts de evaluación (`agents_d4.evaluate`) y datos de entrenamiento para replicar los resultados.

## Benchmarks y rendimiento

Resultados sobre los 30 secretos de prueba del proyecto:

| Sistema | Resueltas | Intentos incompatibles | Paros |
|---|---:|---:|---:|
| D3 · Selector con el adaptador común | 25/30 | 15,4 % (10/65) | 5 |
| D4 · Selector con este adaptador | 29/30 | 12,7 % (9/71) | 1 |

Prueba de McNemar exacta D3 → D4: 4 a 0, p = 0,125 (no significativo con 30 secretos).

Selector aislado sobre 280 entradas reales con amarillo de la prueba del D3: conserva 57/62 filas compatibles (D3: 40/62) y descarta al secreto en 5/40 páginas (D3: 18/40).

Regresiones conocidas: estado vacío del turno 1 en algunas páginas, límites de año y `species [["Human"]]`.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en 4 bits ocupa aproximadamente 1,5-2 GB; el adaptador añade un tamaño despreciable (repositorio de 0,1 GB).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4/M5) con memoria unificada; el entrenamiento se realizó en un M5 Pro de 64 GB.
- Cabe en GPU de consumo: sí, en cualquier equipo Apple Silicon con al menos 8 GB de memoria unificada; en GPU NVIDIA requiere un runtime MLX compatible, que no es el caso estándar.
- Opciones de despliegue: `mlx_lm.server` (versión 0.31.3) con el parámetro `adapters` por petición; también `mlx-lm` en scripts locales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loldle-d4-selector-lora (este) | LoRA sobre 3B | No disponible | Selector de LoLdle | apache-2.0 | Hugging Face, MLX |
| Ministral-3-3B-Instruct-2512-4bit (base) | 3B | No disponible | Generación general | No disponible | Hugging Face, MLX |
| d3_paginas_cot3 (adaptador común D3) | LoRA sobre el mismo base | No disponible | Selector D3 | No disponible | Proyecto del curso |
| Otros adaptadores LoRA para agentes de juego | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializado en un formato y un roster fijos de 173 campeones; no generaliza a otros juegos ni a otros formatos de entrada.
- No mejora a los agentes Memoria ni Verificador; su alcance es exclusivamente el Selector.
- Regresiones conocidas en estado vacío del turno 1, límites de año y `species [["Human"]]`.
- La mejora D3 → D4 no es estadísticamente significativa con 30 secretos (p = 0,125); los resultados deben interpretarse con cautela.
- Riesgo de alucinación en la generación de veredictos por fila si el estado de restricciones es ambiguo o incompleto.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el adaptador común de los que depende pueden tener condiciones propias que conviene revisar.
- Requiere mlx-lm 0.31.3 y hardware Apple Silicon para su ejecución prevista; no hay soporte documentado para vLLM, llama.cpp o TGI.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MatiasCaamano/loldle-d4-selector-lora
- Modelo base: https://huggingface.co/mlx-community/Ministral-3-3B-Instruct-2512-4bit
- Repositorio del proyecto (referenciado en la model card, ruta `agents_d4.evaluate` y `results/d4/`): no disponible como URL directa en la información proporcionada.
- Paper, blog o demo adicionales: no disponibles.
