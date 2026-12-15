# HYU-VAIL/Qwen3-8B-DUET-Commonsense

## Resumen

Qwen3-8B-DUET-Commonsense es un modelo derivado de Qwen/Qwen3-8B en el que todas las capas lineales de atención y MLP se han cuantizado a pesos ternarios (−1, 0, +1) y se han ajustado mediante DUET (Discrete Weight Updates for Extreme Low-Bit Training without Master Weights), un método de entrenamiento en precision extremadamente baja que actualiza directamente los pesos ternarios sin mantener copias maestras en precision completa. Lo publica el grupo HYU-VAIL y se distribuye bajo licencia Apache 2.0.

El modelo no es un asistente conversacional de propósito general: está entrenado específicamente para responder preguntas de sentido común en formato de elección múltiple, usando el conjunto Commonsense170K durante una época. Su interés radica en que demuestra que un modelo de 8 mil millones de parámetros puede ajustarse a una tarea concreta manteniendo los pesos en formato ternario empaquetado, reduciendo el repositorio a 4,0 GB frente a los 16,4 GB de la versión en bf16.

La relevancia actual es doble: por un lado, valida experimentalmente el método DUET sobre un modelo base moderno (Qwen3-8B); por otro, ofrece una referencia reproducible de ajuste fino a muy bajo bit para tareas de razonamiento de sentido común, con resultados publicados en ocho benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) con pesos ternarios en capas lineales de atencion y MLP |
| Parametros totales | 8 mil millones (heredados de Qwen3-8B; no se indica recuento exacto tras cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria empaquetada (−1, 0, +1) con una escala por cada 128 pesos; embeddings, normalizaciones y cabeza de salida en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato ternario empaquetado propio (carga con codigo DUET); conversion a bf16 para transformers mediante `unpack.py` |

## Arquitectura y entrenamiento

El modelo parte de la version ternaria CAT-Q de Qwen3-8B (IntelLabsChina/CAT-Q). Sobre esa base, DUET actualiza directamente los pesos ternarios de todas las capas lineales de atención y MLP, sin mantener pesos maestros en precision completa. Cada bloque de 128 pesos comparte una única escala de cuantizacion, mientras que los embeddings, las capas de normalizacion y la cabeza de salida permanecen en bf16.

El ajuste fino se realizo durante una época sobre Commonsense170K, un conjunto de preguntas de sentido común en formato de elección múltiple. El objetivo declarado es que el modelo genere la respuesta correcta a una pregunta de sentido común, no mantener capacidades generales de conversacion. La generacion en la evaluacion publicada usa busqueda por haces con 4 haces y un maximo de 32 tokens nuevos.

## Capacidades

- Generacion de texto orientada a responder preguntas de sentido común en formato de eleccion multiple.
- Seleccion de respuesta entre opciones mediante generacion con beam search (4 haces, hasta 32 tokens nuevos).
- Razonamiento de sentido comun sobre dominios cubiertos por BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-c, ARC-e y OBQA.
- No esta disenado como modelo de chat general; la model card lo indica explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de metodos de cuantizacion ternaria: el modelo sirve como referencia reproducible para comparar DUET frente a otras tecnicas de ajuste en muy bajo bit sobre un mismo modelo base (Qwen3-8B) y un mismo conjunto de datos (Commonsense170K).
- Investigacion en entrenamiento sin pesos maestros: permite reproducir el flujo de entrenamiento y evaluacion de DUET, que actualiza directamente los pesos ternarios y elimina la necesidad de copias en precision completa.
- Clasificacion de sentido comun en pipelines de investigacion: puede integrarse como componente de respuesta a preguntas de eleccion multiple en experimentos academicos sobre razonamiento de sentido comun.
- Banco de pruebas de inferencia de bajo consumo de memoria: al ocupar 4,0 GB en formato empaquetado, resulta util para medir latencia y throughput de kernels ternarios en comparacion con la version bf16 de 16,4 GB.
- Generacion de respuestas cortas en entornos con restricciones de disco o memoria: la version empaquetada permite desplegar el modelo en maquinas donde la version bf16 no cabria, siempre que se use el codigo DUET.
- Estudio de degradacion de capacidades tras cuantizacion: comparando sus resultados en los ocho benchmarks de sentido comun con Qwen3-8B en bf16 se puede cuantificar la perdida asociada a la representacion ternaria.

## Benchmarks y rendimiento

Precision (%) en los conjuntos de prueba de sentido comun, generando la respuesta con beam search de 4 haces y hasta 32 tokens nuevos:

| BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-c | ARC-e | OBQA | Media |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 68,59 | 85,26 | 79,43 | 90,67 | 84,29 | 81,14 | 90,66 | 87,40 | 83,43 |

No se han publicado en la informacion disponible resultados comparativos frente a Qwen3-8B en bf16 ni frente a otros modelos ternarios.

## Requisitos de hardware

- Repositorio en formato ternario empaquetado: 4,0 GB en disco.
- Conversion a bf16 para transformers: requiere 16 GB de disco y se ejecuta en CPU mediante `unpack.py`.
- VRAM estimada para inferencia en bf16: aproximadamente 16 GB o mas, segun el recuento exacto de parametros de Qwen3-8B y el overhead de activaciones; no se proporciona una cifra oficial.
- VRAM estimada en formato ternario empaquetado: no disponible; depende de la implementacion de los kernels de DUET.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; la version bf16 de 16,4 GB queda fuera de GPUs de consumo con menos de 24 GB de VRAM, mientras que la version empaquetada de 4,0 GB podria caber, pero no se detallan requisitos de ejecucion.
- Opciones de despliegue: carga directa con el codigo DUET (`duet.inference.load`) o conversion a bf16 y uso con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-DUET-Commonsense | 8B (ternario empaquetado) | no disponible | Ajuste fino ternario con DUET sobre Commonsense170K | Apache 2.0 | Hugging Face (HYU-VAIL) |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Modelo base en bf16, proposito general | Apache 2.0 | Hugging Face (Qwen) |
| IntelLabsChina/CAT-Q (Qwen3-8B) | 8B (ternario) | no disponible en esta ficha | Cuantizacion ternaria CAT-Q, punto de partida del ajuste | no disponible en esta ficha | Hugging Face (IntelLabsChina) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se incluye comparacion numerica.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para responder preguntas de sentido comun en formato de eleccion multiple; no es un modelo de chat general y su uso fuera de esa tarea no esta respaldado por la model card.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint ternario de partida (CAT-Q) deben cumplir sus propias condiciones, que no se detallan en la informacion disponible.
- Los pesos estan en un formato ternario empaquetado propio: para usar `transformers` es obligatorio convertirlos a bf16, lo que multiplica el espacio en disco hasta 16 GB y elimina la ventaja de memoria del formato original.
- No se proporcionan requisitos de hardware, latencia ni throughput, por lo que cualquier estimacion de despliegue en produccion debe validarse empiricamente.
- El repositorio registra 1 descarga y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/HYU-VAIL/Qwen3-8B-DUET-Commonsense
- Paper DUET: https://arxiv.org/abs/2612.18371
- Codigo DUET: https://github.com/HYU-VAIL/DUET
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint ternario de partida (CAT-Q): https://huggingface.co/IntelLabsChina/CAT-Q
