# harshbhx/ratchet-nemotron-nano-4b-text2sql

## Resumen

Ratchet Nemotron Nano 4B Text2SQL es un adaptador LoRA de rango 16 (40,5 MB) entrenado por harshbhx sobre el modelo base NVIDIA Nemotron 3 Nano 4B. Su función es convertir un esquema de base de datos SQLite y una pregunta en lenguaje natural en una única consulta `SELECT` ejecutable. El adaptador se entrenó por destilación a partir de Nemotron 3 Ultra, con un filtrado previo de cada consulta generada mediante ejecución en un entorno aislado (sandbox), de modo que solo se conservaron ejemplos válidos.

El modelo forma parte del proyecto Ratchet, una pasarela compatible con la API de OpenAI que permite que un modelo pequeño responda primero y escale a uno mayor cuando no está seguro. Fue desarrollado en el marco del hackathon Nebius x NVIDIA Global AI Hackathon y no redistribuye los pesos del modelo base, que deben descargarse por separado bajo su propia licencia.

Es relevante porque demuestra una receta de destilación limpia en cuanto a licencias sobre modelos abiertos, reproducible en una única GPU L40S, y porque publica dos exámenes de evaluación independientes con métricas de coincidencia estricta de filas. El adaptador no sustituye al modelo mayor: acierta aproximadamente un tercio de las preguntas de forma exacta y su puntuación de confianza todavía no discrimina bien entre respuestas correctas e incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer NVIDIA Nemotron 3 Nano 4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 40,5 MB (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 aplicada sobre NVIDIA Nemotron 3 Nano 4B en precisión BF16. El repositorio contiene únicamente el adaptador; los pesos del modelo base no se redistribuyen. Se publican dos rondas: la ronda 1, entrenada con 821 ejemplos (sha256 `a883bcf6bbf4152efb5a874520b8fa1a09d9bead55c172507725dc255f18236a`), y la ronda 2, la principal, entrenada con 4.322 ejemplos (sha256 `38f99d441e0527b75fdf8fd9d10acbf4473dcf70db7febe3ad73fccd631a6aa7`).

El entrenamiento se realizó por destilación: los ejemplos fueron generados por Nemotron 3 Ultra a través de Nebius Token Factory y cada consulta se ejecutó en un sandbox antes de conservarse. Los conjuntos de datos asociados son `harshbhx/ratchet-text2sql-synthetic` y `harshbhx/ratchet-text2sql-exams`. La receta se reprodujo en Nebius AI Cloud (trabajo serverless sobre una L40S preemptible el 27 de octubre de 2026), obteniendo resultados equivalentes dentro del margen de azar; ese adaptador retrenado tiene su propio repositorio. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de consultas SQLite `SELECT` a partir de un esquema de base de datos y una pregunta en inglés.
- Destilación de un modelo mayor (Nemotron 3 Ultra) con validación por ejecución en sandbox.
- Formato de salida de una única consulta SQL, pensado para su ejecución directa.
- Integración con la pasarela Ratchet, que permite escalar a un modelo mayor cuando el modelo pequeño no está seguro.
- Carga de adaptadores LoRA en tiempo de ejecución con vLLM (versión 0.18.0 documentada).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consultas para analistas de negocio: el adaptador traduce preguntas en inglés sobre un esquema SQLite a consultas `SELECT` que el analista revisa antes de ejecutar, reduciendo el tiempo de escritura manual de SQL.
- Borrador en pipelines de generación de informes: se integra como primer paso de un flujo que genera una consulta, la ejecuta en un entorno controlado y presenta los resultados, con revisión humana obligatoria.
- Componente de una pasarela de escalado: dentro de Ratchet, el adaptador responde primero y la pasarela deriva al modelo mayor cuando la confianza es baja, lo que reduce el coste en consultas sencillas.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: permite validar rápidamente la viabilidad de un asistente text-to-SQL sobre un esquema concreto antes de invertir en un modelo mayor.
- Generación de ejemplos de entrenamiento: sirve como modelo estudiante en recetas de destilación y como referencia para comparar con el modelo profesor.
- Evaluación comparativa de adaptadores: los dos exámenes publicados (172 y 200 preguntas) permiten medir de forma estricta la coincidencia de filas de distintas variantes del adaptador.
- Despliegue en endpoints serverless: se ha servido desde un endpoint de Nebius con una L40S spot y vLLM, con latencia mediana de 1,6 s con 16 usuarios concurrentes.

## Benchmarks y rendimiento

| Examen | Preguntas | Precisión estricta de filas (adaptador ronda 2) | Modelo sin entrenar |
|---|---|---|---|
| Ratchet text-to-SQL exam 1 | 172 | 39,0 % (67/172; IC 32,0-46,4) | 12,8 % |
| Ratchet text-to-SQL exam 2 | 200 | 33,0 % (66/200; IC 26,9-39,8) | 12,5 % |

La métrica exige que la consulta devuelva exactamente las mismas filas que la referencia. El adaptador retrenado en Nebius obtuvo 40,7 % (70/172) en el examen 1 y 34,5 % (69/200) en el examen 2, con diferencias fila a fila dentro del azar. Los resultados están declarados por el autor y no han sido verificados de forma independiente.

En pruebas de velocidad sobre un endpoint serverless de Nebius (L40S spot, vLLM 0.18.0, carga de LoRA en tiempo de ejecución), el arranque en frío tardó entre 7,0 y 7,2 minutos hasta que el servidor respondió y entre 7,6 y 7,9 minutos hasta la primera completación; el reinicio, unos 7,1 minutos; la latencia mediana fue de 1,6 s con 16 usuarios simultáneos. No se evaluó la precisión en esas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base de 4B y de su cuantización (el adaptador añade solo 40,5 MB).
- GPU recomendadas: una L40S es suficiente para servir el adaptador con vLLM, según las pruebas documentadas.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en GPUs consumer.
- Opciones de despliegue: vLLM 0.18.0 con carga de LoRA en tiempo de ejecución; también es posible cargar el adaptador con la librería PEFT sobre el modelo base.
- Latencia y throughput: latencia mediana de 1,6 s con 16 usuarios concurrentes en una L40S spot; arranque en frío de aproximadamente 7 minutos en un endpoint serverless.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ratchet Nemotron Nano 4B Text2SQL (este adaptador) | 4B (base) + LoRA rango 16 | no disponible | 39,0 % y 33,0 % en dos exámenes estrictos | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron 3 Nano 4B sin entrenar | 4B | no disponible | 12,8 % y 12,5 % en los mismos exámenes | NVIDIA Nemotron Open Model License | Hugging Face |
| Ratchet Nemotron Nano 4B Text2SQL Nebius (retrenado) | 4B (base) + LoRA rango 16 | no disponible | 40,7 % y 34,5 % en los mismos exámenes | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone de datos de otros adaptadores text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador no sustituye al modelo mayor: acierta aproximadamente un tercio de las preguntas de forma exacta.
- La puntuación de confianza del modelo no distingue todavía entre respuestas correctas e incorrectas; la pasarela de Ratchet deja pasar muy pocas consultas con un objetivo de precisión del 95 %.
- Toda consulta generada debe tratarse como un borrador sujeto a revisión.
- Solo se ha entrenado y evaluado en inglés y sobre SQLite; no se documenta soporte para otros dialectos SQL ni otros idiomas.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto del modelo base.
- La licencia NVIDIA Nemotron Open Model License impone condiciones de uso comercial que deben revisarse antes de un despliegue en producción; el adaptador se distribuye como license: other.
- El adaptador no incluye los pesos del modelo base, que deben obtenerse por separado bajo su propia licencia.
- Los resultados de los benchmarks están declarados por el autor y no han sido verificados de forma independiente.
- En la prueba de Night School del 28 de octubre de 2026, la puerta de validación rechazó el candidato con un 81,8 % de precisión frente al objetivo del 95 %, por lo que no se publicó y no modificó este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harshbhx/ratchet-nemotron-nano-4b-text2sql
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Adaptador retrenado en Nebius: https://huggingface.co/harshbhx/ratchet-nemotron-nano-4b-text2sql-nebius
- Colección Ratchet: https://huggingface.co/collections/harshbhx/ratchet
- Repositorio del proyecto: https://github.com/harshbhx/ratchet
- Evidencia del endpoint en Nebius: https://github.com/harshbhx/ratchet/tree/main/evidence/student-endpoint-nebius
- Evidencia de Night School en Nebius: https://github.com/harshbhx/ratchet/tree/main/evidence/nightschool-nebius
- Dataset sintético: https://huggingface.co/datasets/harshbhx/ratchet-text2sql-synthetic
- Exámenes: https://huggingface.co/datasets/harshbhx/ratchet-text2sql-exams
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
