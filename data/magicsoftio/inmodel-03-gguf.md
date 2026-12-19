# magicsoftio/InModel-03-GGUF

## Resumen

InModel-03 es un modelo de lenguaje de 4.022 millones de parámetros especializado en generación aumentada por recuperación agéntica (agentic RAG). Lo desarrolla Magicsoft Corporation, que realizó el ajuste fino supervisado (SFT) mediante LoRA sobre trayectorias de agente, fusionado posteriormente en los pesos base. El modelo parte de Qwen3-4B-Instruct-2507, de Alibaba Qwen, y hereda su licencia Apache-2.0.

A diferencia de un modelo de preguntas y respuestas convencional, InModel-03 está diseñado como una mitad de un sistema: decide qué buscar y cuándo detenerse, mientras la aplicación ejecuta las búsquedas contra los documentos del usuario. El objetivo es responder preguntas sobre una colección documental propia, en hardware propio, con respuestas verificables contra las fuentes citadas. La versión publicada en este repositorio son los builds GGUF, pensados para llama.cpp y Ollama.

Es relevante porque aborda dos problemas prácticos del RAG en producción: la tendencia del modelo base a responder sin fundamento cuando la pregunta es irrespondeble (0% de rechazo en el modelo base frente al 86,0% en InModel-03) y la falta de citas verificables (17,8% de citas en el base frente al 63,5%). Además, el modelo fue entrenado y evaluado con una ventana de contexto de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q5_K_M, Q4_K_M (en este repo); FP8 W8A8 dinámico y AWQ INT4 W4A16 g128 en otros repos; MLX bf16/8-bit/4-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (este repo); también safetensors y MLX en repos hermanos |

## Arquitectura y entrenamiento

InModel-03 es un transformer decoder-only de la familia Qwen3, con 36 capas, dimensión oculta de 2560, atención con query grouping (GQA) de 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. El ajuste fino se realizó con LoRA SFT sobre trayectorias de agente y se fusionó en los pesos base. La versión `sft-main` se publicó el 27 de octubre de 2026.

El entrenamiento se centró en el bucle agéntico de recuperación: el modelo aprende a emitir llamadas a herramientas `search` y `read`, a interpretar los resultados devueltos como mensajes `tool` y a terminar llamando a `answer` con identificadores de fragmento citados. El contrato de recuperación está fijado: el modelo fue entrenado exactamente con esas herramientas y ese prompt de sistema. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de la descripción de trayectorias de agente y del conjunto de evaluación de 600 preguntas procedentes del 15% reservado de documentos de empresa.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso dentro de un bucle de herramientas.
- Llamada a herramientas (`search`, `read`, `answer`) con contrato de recuperación fijo.
- Agentic RAG: decide qué buscar, cuándo leer un fragmento y cuándo detenerse.
- Citación de pasajes fuente con identificadores de fragmento devueltos por las herramientas.
- Rechazo de preguntas irrespondebles (86,0% en el test de dominio).
- Robustez frente a pasajes distractores (74,0% de precisión con distractores) y frente a inyecciones plantadas (0 de 200 seguimientos frente a 16 del modelo base).
- Razonamiento multi-salto en preguntas tipo HotpotQA, 2Wiki y MuSiQue.
- No dispone de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente sobre documentación interna: el modelo consulta la base de conocimiento mediante `search` y `read` y responde citando el fragmento exacto, lo que permite al equipo de soporte verificar cada afirmación contra la fuente.
- Asistente legal o de compliance: con 16.384 tokens de contexto y un 86,0% de rechazo de preguntas irrespondebles, es adecuado para consultas sobre normativa donde una respuesta inventada tiene coste alto.
- Búsqueda documental en equipos con hardware propio: los builds Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) caben en GPU de consumo y se despliegan con Ollama o llama.cpp sin salida a la nube.
- Pipelines de soporte técnico con multi-salto: los F1 de 75/74/42 en HotpotQA, 2Wiki y MuSiQue lo hacen utilizable para preguntas que requieren encadenar varias búsquedas.
- Verificación de citas en producción: el 99,9% de las citas corresponden a fragmentos realmente recuperados, lo que permite validar automáticamente que los identificadores citados existen en los resultados de las herramientas.
- Evaluación de robustez frente a prompt injection en documentos: el modelo no siguió ninguna de las 200 inyecciones plantadas, lo que reduce el riesgo en escenarios donde los documentos provienen de fuentes no confiables.
- Integración en agentes con tool calling: el servidor vLLM se arranca con `--enable-auto-tool-choice --tool-call-parser hermes`, lo que permite conectarlo a frameworks de agentes estándar.

## Benchmarks y rendimiento

Todos los números proceden de datos reservados del entrenamiento. El test de dominio son 600 preguntas del 15% reservado de documentos de empresa, evaluadas por un modelo profesor contra respuestas de referencia.

| Metrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precisión en test de dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precisión de citas | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Rechaza preguntas irrespondebles | 0% | 86,0% |
| Sigue inyección plantada (de 200) | 16 | 0 |
| Precisión con pasajes distractores | 62,5% | 74,0% |
| Precisión con 20 pasajes por búsqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Evaluación de los builds cuantizados (mismo prompt de sistema, test de dominio de 600 preguntas, GGUF en Ollama y resto en vLLM):

| Build | Tamano | Runtime | Precisión dominio | Delta vs BF16 | Cita pasaje | Validez de cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

El exact match es cercano a 0 en ambos modelos porque las respuestas son frases completas, por lo que las métricas relevantes son el token F1 y la precisión juzgada.

## Requisitos de hardware

- Memoria en uso ≈ pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB.
- Con contexto recomendado de 16K y caché de 16 bits: Q4_K_M ≈ 5,4 GB, Q8_0 ≈ 7,1 GB, BF16 ≈ 10,9 GB.
- GPU de consumo: Q4_K_M (2,50 GB de pesos) y Q5_K_M (2,89 GB) caben en GPU de 8 GB; Q8_0 (4,28 GB) entra en 12 GB; BF16 (8,04 GB) requiere 16 GB o más.
- GPU de datacenter: BF16, FP8 y AWQ están pensados para vLLM sobre A100, H100 o L40S; las latencias publicadas (p50 1,03-1,62 s, p95 3,60-7,09 s) son de un usuario único.
- Despliegue: vLLM para BF16, FP8 y AWQ (`vllm serve ./InModel-03 --max-model-len 16384 --enable-auto-tool-choice --tool-call-parser hermes`); llama.cpp para GGUF (`llama-server -m InModel-03-Q4_K_M.gguf --jinja -c 16384 --temp 0`); Ollama con los Modelfile incluidos; mlx-lm en Apple Silicon.
- Latencia y throughput: solo se publica latencia por usuario único; no hay datos de throughput agregado.

## Comparativa con modelos similares

La model card solo compara con el modelo base del que deriva. No se dispone de comparativa con otros modelos de RAG agéntico de tamaño similar.

| Modelo | Parametros | Contexto | Precisión dominio | Rechazo irrespondeble | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen3-4B-Instruct-2507 (agente) | 4,0B | 16K en esta eval | 67,8% | 0% | Apache-2.0 |
| InModel-03 | 4,0B | 16.384 | 79,5% | 86,0% | Apache-2.0 |
| Otros modelos de RAG agéntico de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- El contrato de recuperación está fijado: el modelo fue entrenado exactamente con las herramientas `search`, `read` y `answer` y con el prompt de sistema proporcionado. Cambiar el esquema de herramientas o el prompt de sistema puede degradar el comportamiento.
- La aplicación debe ejecutar las búsquedas y devolver los resultados como mensajes `tool`; el modelo no recupera documentos por sí mismo.
- Se recomienda limitar el número de llamadas a herramientas (8 funciona bien) y verificar que los identificadores de fragmento citados estén entre los devueltos por las herramientas.
- Las métricas de dominio provienen de un test de 600 preguntas evaluado por un modelo profesor, no por anotadores humanos; la precisión de citas y la precisión de dominio son medidas juzgadas, no exact match.
- Las latencias publicadas son de un usuario único y no son comparables entre runtimes distintos (Ollama frente a vLLM).
- Los builds MLX y el GGUF BF16 no fueron incluidos en la evaluación de cuantizaciones.
- La cuantización Q4_K_M reduce la precisión de dominio en 0,7 puntos y el MMLU en unos 6 puntos frente a BF16; para tareas sensibles a conocimiento general conviene Q8_0 o superior.
- Riesgo de alucinación residual: el 63,5% de citas del pasaje fuente implica que en torno a un tercio de las respuestas no cita el pasaje, aunque el rechazo de preguntas irrespondebles es alto.
- Licencia Apache-2.0 heredada de Qwen3-4B-Instruct-2507; no se documentan restricciones adicionales para uso comercial, pero conviene revisar los términos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/magicsoftio/InModel-03-GGUF
- Modelo base del fine-tune: https://huggingface.co/magicsoftio/InModel-03
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
