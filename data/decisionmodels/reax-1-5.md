# decisionmodels/REAX-1.5

## Resumen

REAX 1.5 es un modelo de decisión de pesos abiertos publicado por decisionmodels bajo licencia Apache-2.0. No es un modelo generativo de propósito general: su tarea es responder cuestionarios estructurados de decisión (campos con opciones tipo `choice`, con instrucciones y criterios) sobre un estado de entrada, devolviendo probabilidades calibradas por opción. Se construye a partir de las entradas ganadoras de la competición de modelos abiertos de Bittensor Subnet 92 y está etiquetado como compatible con el formato de API Jev.

Técnicamente es un sistema en cascada de tres etapas (`PF3`, per-field confidence cascade) que combina dos modelos de 31B en NVFP4 calibrado (`part-k78` y `part-soup`, de linaje Gemma 4) y un modelo de 27B en FP8 de linaje Qwen (`part-d3u`), los tres cargados simultáneamente en una única GPU de 96 GB. La innovación principal es que solo se ejecutan las etapas 2 y 3 sobre los campos donde la etapa anterior muestra incertidumbre, lo que reduce latencia y coste computacional sin sacrificar precisión en los casos difíciles.

El modelo es relevante porque propone un patrón distinto al de los LLM generalistas: en lugar de generar texto libre, resuelve campos de decisión con una ventana de contexto de hasta 131.072 tokens (32.768 en las etapas 1 y 2) y con latencias medidas de 56,7 ms de mediana por petición en una RTX PRO 6000.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada de tres etapas sobre transformers (dos modelos de 31B de linaje Gemma 4 y uno de 27B de linaje Qwen3.8); no se detalla la arquitectura interna de cada parte |
| Parámetros totales | No disponible como cifra única; el sistema combina 31B + 31B + 27B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en la etapa 3; 32.768 tokens en las etapas 1 y 2 (las peticiones que exceden 32.768 se enrutan directamente a la etapa 3 con `coverage: partial`) |
| Tipos de cuantización | NVFP4 calibrado (etapas 1 y 2), FP8 (etapa 3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 89,6 GB) |

## Arquitectura y entrenamiento

REAX 1.5 es un sistema de inferencia en cascada, no un único modelo. La etapa 1 (`part-k78`, 31B en NVFP4 calibrado) evalúa todos los campos de decisión soportados, con una mediana de unos 35 ms. Si la diferencia entre las dos probabilidades de opción más altas es decisiva (incertidumbre `1 - margin ≤ 0,30`), el campo se cierra sin más cómputo. La etapa 2 (`part-soup`, 31B en NVFP4 calibrado) se ejecuta solo sobre los campos inciertos de la etapa 1 y promedia sus probabilidades con las de esta; si la media de dos etapas resulta confiable (incertidumbre ≤ 0,55), el campo termina ahí. La etapa 3 (`part-d3u`, 27B en FP8, linaje Qwen3.8) se ejecuta únicamente sobre los campos más difíciles restantes —el 18,1 % de los campos de decisión y el 25,7 % de las peticiones en el benchmark de 1.000 peticiones del autor— y promedia las tres etapas. Al proceder de una familia de modelos distinta (Qwen frente a Gemma), la etapa 3 aporta diversidad entre arquitecturas justo donde las dos primeras dudan.

El modelo se construye a partir de las entradas ganadoras de la competición de modelos abiertos de Bittensor Subnet 92, y la model card lista cinco modelos base: `MachinePulseAI/karpo-decision-31B`, `perfectdev/rustic-tundra`, `hogwarts-lab/hogwarts-r2-w3-v1`, `utopia-lab/utopia-r2-v3` y `vllm-sr/d3-ultra`. No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card tampoco describe innovaciones de decodificación especulativa ni de atención lineal; la única optimización declarada es la cascada por confianza y el uso de cuantización NVFP4 calibrada y FP8.

## Capacidades

- Resolución de campos de decisión estructurados: recibe un estado en texto y un conjunto de preguntas con tipo (`choice`), instrucciones y criterios, y devuelve probabilidades por opción.
- Calibración de confianza por campo, con umbrales de incertidumbre (`1 - margin`) que gobiernan el enrutado entre etapas.
- Decisión en cascada multi-etapa con agregación de probabilidades entre modelos de distinta familia.
- Procesamiento de contexto largo: hasta 32.768 tokens en las etapas 1 y 2 y hasta 131.072 tokens enrutando a la etapa 3.
- Compatibilidad con el formato de petición y respuesta de la API Jev (solo formato; no implica respaldo ni salidas idénticas).
- Despliegue mediante API alojada en la UE (`S1-Region: eu`) o autoalojado en una sola GPU.
- No se declaran capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en agente; el modelo está especializado en decisión estructurada.

## Casos de uso

- Enrutado de tickets de soporte: a partir de un estado textual (por ejemplo, un cliente reporta un paquete dañado con foto y un pedido de 42 dólares) y un campo `choice` con criterios como `refund`, `replace` o `escalate`, el modelo devuelve la probabilidad de cada acción y permite automatizar la clasificación con umbrales de confianza.
- Revisión antifraude en pagos: el modelo evalúa campos de decisión sobre transacciones descritas en texto y marca las que superan un umbral de incertidumbre para revisión humana, aprovechando que la cascada solo activa las etapas 2 y 3 en los casos dudosos.
- Clasificación de documentos largos: con hasta 131.072 tokens de contexto en la etapa 3, puede decidir sobre contratos, informes o expedientes extensos que no caben en la ventana de 32.768 tokens de las etapas iniciales.
- Moderación de contenido con criterios múltiples: cada campo de decisión puede tener sus propios criterios e instrucciones, lo que permite evaluar varias dimensiones (gravedad, categoría, acción) en una misma petición.
- Triage clínico o administrativo asistido: decisiones de derivación con opciones explícitas y probabilidades calibradas, donde la incertidumbre sirve para escalar a un revisor humano.
- Automatización de flujos de aprobación: aprobar, rechazar o escalar solicitudes descritas en texto, con coste medido de 0,055 dólares de tiempo de GPU por cada 1.000 campos de decisión en una RTX PRO 6000 dedicada.
- Evaluación comparativa de sistemas de decisión: el propio modelo se publica con un índice congelado (Decision Index) y una suite pública, por lo que puede usarse como referencia en experimentos de evaluación de modelos de decisión.

## Benchmarks y rendimiento

Los datos siguientes son mediciones propias del autor, no puntuaciones oficiales de leaderboard.

| Métrica | REAX 1.5 | Comparación | Base de medición |
|---|---|---|---|
| Frozen Decision Index | 74,80 ± 0,24 | +0,67 frente a REAX 1.4 (IC 95 % [+0,41, +0,94]); +1,92 frente a Duumvir Decider (IC 95 % [+1,53, +2,31]) | Evaluación interna congelada sobre 13.440 ítems emparejados (dos extracciones disjuntas, 166 celdas cada una, 10.000 remuestreos bootstrap emparejados por celda) |
| Public Decision Index 0.3 (ejecución propia) | 75,48 | REAX 1.4: 75,63 en el Hugging Face Decision Index (leído el 14 de diciembre de 2026) | Ejecución propia sobre la suite pública 0.3 sin tocar, 140.178 peticiones |
| Latencia en una GPU | 56,7 ms mediana · 325,0 ms media · 688,4 ms p95 | 2,47× más rápido en mediana y 2,23× en media frente a REAX 1.4 (140,0 / 723,2 / 1.043,0 ms) | Muestra uniforme de 1.000 peticiones de la suite pública Decision Index 0.3 (1.000/1.000 respondidas, 2.503 campos de decisión), una NVIDIA RTX PRO 6000 de 96 GB, secuencial, sin carga ni calentamiento |
| Coste de cómputo en una GPU | 0,055 USD por 1.000 campos de decisión | 55 % menos coste de GPU que REAX 1.4 (0,122 USD/1k) | Mismo benchmark de 1.000 peticiones: 129,9 segundos de GPU por 1.000 campos (frente a 289,0 de REAX 1.4) a 1,51 USD/h de RTX PRO 6000 dedicada (0,079 USD/1k a 2,19 USD/h en tarifa cloud on-demand) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte explícitamente de que el Hugging Face Decision Index lo ejecuta Hugging Face de forma independiente y puntúa por su Full score, que incluye conjuntos de test privados no medibles por el autor, por lo que no garantiza una posición oficial en el ranking.

## Requisitos de hardware

- VRAM estimada: el sistema completo (31B NVFP4 + 31B NVFP4 + 27B FP8) está pensado para cargarse junto en una única GPU de 96 GB. No se detalla el desglose de VRAM por etapa.
- GPU de referencia del autor: una NVIDIA RTX PRO 6000 de 96 GB, en ejecución secuencial.
- No cabe en GPU de consumo: con tres modelos de 27B a 31B cargados simultáneamente, el requisito de 96 GB queda fuera de cualquier tarjeta consumer actual.
- Opciones de despliegue: API alojada en la UE de decisionmodels.io (compatible con Jev, `S1-Region: eu`) o autoalojado en una sola GPU de 96 GB. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: mediana de 56,7 ms, media de 325,0 ms y p95 de 688,4 ms por petición en la RTX PRO 6000; 129,9 segundos de GPU por cada 1.000 campos de decisión. El throughput no se publica como cifra explícita.
- Precio de la API alojada: 0,041 USD por millón de tokens de entrada antes de impuestos; los tokens de salida son gratuitos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Decision Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.5 | 31B + 31B + 27B en cascada | 131.072 tokens (etapa 3); 32.768 en etapas 1 y 2 | 74,80 ± 0,24 en el índice congelado del autor; 75,48 en su ejecución del índice público 0.3 | Apache-2.0 | Pesos en Hugging Face (89,6 GB) y API alojada en la UE |
| REAX 1.4 | No disponible | No disponible | 74,13 implícito (74,80 − 0,67) en el índice congelado del autor; 75,63 en el Hugging Face Decision Index (14 dic 2026) | No disponible | Modelo anterior de la misma familia |
| Duumvir Decider | No disponible | No disponible | 72,88 implícito (74,80 − 1,92) en el índice congelado del autor; mejor modelo externo en el Hugging Face Decision Index (13 dic 2026) | No disponible | Modelo externo de referencia |

No se dispone de datos de parámetros, contexto ni licencia de REAX 1.4 ni de Duumvir Decider en la información proporcionada. La comparación se limita a las puntuaciones del índice congelado del autor y a la referencia al Hugging Face Decision Index.

## Limitaciones y advertencias

- El modelo está especializado en decisión estructurada: no se declaran capacidades de generación de texto, código, matemáticas ni visión, por lo que no debe usarse como LLM generalista.
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- Las métricas de rendimiento son mediciones propias del autor, no puntuaciones oficiales de leaderboard; el propio autor advierte de que el Hugging Face Decision Index incluye conjuntos privados que no puede medir y no garantiza una posición oficial.
- La compatibilidad con Jev describe únicamente el formato de petición y respuesta; no implica respaldo ni salidas idénticas a otros sistemas compatibles.
- Las peticiones que superan los 32.768 tokens se enrutan directamente a la etapa 3 y se marcan con `coverage: partial`, lo que implica que no reciben el consenso de las tres etapas.
- La etapa 3 se ejecuta solo sobre el 18,1 % de los campos de decisión (25,7 % de las peticiones) en el benchmark del autor; el comportamiento fuera de esa distribución no está documentado.
- No se publican datos sobre sesgos, tasas de alucinación ni evaluación de robustez fuera de la suite Decision Index.
- La API alojada exige los Términos 1.7.0 y el precio indicado es antes de impuestos aplicables.
- El repositorio ocupa 89,6 GB y requiere una GPU de 96 GB para el despliegue autoalojado completo; no hay información sobre cuantizaciones alternativas para reducir ese requisito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.5
- Página del modelo en decisionmodels.io: https://decisionmodels.io/models/reax-1.5
- Precios de la API: https://decisionmodels.io/pricing
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base: https://huggingface.co/perfectdev/rustic-tundra
- Modelo base: https://huggingface.co/hogwarts-lab/hogwarts-r2-w3-v1
- Modelo base: https://huggingface.co/utopia-lab/utopia-r2-v3
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
