# binga/qwen3-4b-cyber-auth-rl

## Resumen

`binga/qwen3-4b-cyber-auth-rl` es un adaptador LoRA de tipo PEFT sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario binga (equipo MenInBlack) para la competición White Circle Halo Competition. Su tarea concreta es la autorización de accesos: dado un fichero de políticas OpenFGA o Cedar y una petición, el modelo debe razonar y responder ALLOW o BLOCK.

El adaptador se ha entrenado con GRPO online (Halo 1.3.0) y una recompensa binaria basada en la igualdad entre la respuesta final en un bloque `\boxed{}` y la etiqueta del motor de autorización. Con 4.000 millones de parámetros en el modelo base y un LoRA de rango 32 sobre las proyecciones q/k/v/o, la propuesta es interesante como caso de estudio de RLVR aplicado a un dominio de seguridad, pero el propio autor concluye que la mejora sobre el modelo base no es estadísticamente significativa (+0,8 puntos en test, z = 1,2) y que el adaptador servido sin fusionar es 1,6 veces más lento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507) + adaptador LoRA PEFT (r=32, alpha=64, proyecciones q/k/v/o) |
| Parametros totales | 4.000 millones en el modelo base (no disponible el desglose exacto del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors del adaptador PEFT, ~0,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. El adaptador se aplica a las proyecciones de atención q, k, v y o con rango 32 y alpha 64, lo que supone un ajuste muy ligero sobre el modelo base. El entrenamiento se realizó con GRPO online (Halo 1.3.0, `grpo/online.py`) durante 40 pasos, con 8 respuestas por prompt y 64 respuestas por paso, tasa de aprendizaje 2e-5 y un máximo de 4.096 tokens por respuesta. La recompensa es binaria: 1 si el último bloque `\boxed{}` coincide con la etiqueta del motor de autorización, 0 en caso contrario.

El conjunto de entrenamiento contiene 2.506 prompts con etiquetas de motor, balanceados 50/50 entre ALLOW y BLOCK, procedentes de las filas de veredicto de `train/sft_balanced_v9` en `adityakm24/cyber-auth-halo-dataset`. La evaluación se hizo sobre `Egbertjing/authorizationpairs` (1.794 elementos: 419 de desarrollo y 1.375 de test), con comprobación de fuga (0 identificadores o entradas de evaluación en los prompts de entrenamiento). El entrenamiento se llevó a cabo en 2 GPU H100 en Modal, con el servidor de rollout vLLM de Halo, a unos 2,5 minutos por paso.

## Capacidades

- Razonamiento sobre políticas de autorización en OpenFGA y Cedar y emisión de una decisión ALLOW o BLOCK.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento en cadena con respuesta final en bloque `\boxed{}` (el prompt de razonamiento con respuesta en caja aporta +10,8 puntos sobre la respuesta directa).
- Ajuste específico de dominio para autorización, entrenado con RLVR (GRPO) sobre etiquetas de motor.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generación, instrucciones, etiquetas think): no se detallan en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de políticas de autorización en CI: el adaptador puede ejecutarse sobre un conjunto de peticiones y políticas OpenFGA o Cedar para detectar regresiones antes de desplegar cambios en el motor de autorización, aprovechando que la tarea está acotada a una decisión binaria ALLOW/BLOCK.
- Asistente de revisión de políticas: dado un fichero Cedar u OpenFGA y una petición concreta, el modelo razona y propone una decisión que un revisor humano valida, útil como segunda opinión en revisiones de seguridad.
- Generación de casos de prueba de autorización: el modelo puede producir pares petición-decisión para ampliar suites de test, aunque conviene validar las etiquetas contra el motor real.
- Clasificación previa en pipelines de acceso: como filtro rápido (con umbral de confianza) antes de consultar el motor de autorización, solo si la latencia adicional es aceptable (9,01 s por tarea en la configuración medida).
- Investigación en RLVR aplicado a dominios de seguridad: el repositorio incluye código reproducible (`app.py`, `rl_grpo.yaml`) y datos de evaluación completos, lo que lo hace útil como referencia metodológica para experimentos de GRPO con recompensa binaria.
- Estudio de coste y latencia en despliegues LoRA sin fusionar: el propio autor documenta la penalización de 1,6x en latencia y de 0,348 $ frente a 0,268 $ por 1.000 tareas, lo que sirve como caso práctico para decidir entre servir el adaptador fusionado o no.
- Base para SFT posterior: existe un modelo SFT relacionado (`binga/qwen3-4b-cyber-auth-sft`) que puede compararse con este adaptador RL para decidir la estrategia de ajuste.

## Benchmarks y rendimiento

Evaluación sobre AuthorizationPairs (1.794 elementos: 419 dev, 1.375 test), decodificación greedy, una respuesta por elemento, checkpoint seleccionado en dev.

| Modelo | Prompt | All | Dev | Test |
|---|---|---|---|---|
| Qwen3-4B base | respuesta directa | 68,6 % | 68,3 % | 68,7 % |
| Qwen3-4B base | razonamiento, respuesta en caja | 79,4 % | 83,8 % | 78,0 % |
| RL step 20 | razonamiento, respuesta en caja | 79,8 % | 84,0 % | 78,5 % |
| Este adaptador (step 40) | razonamiento, respuesta en caja | 80,4 % | 85,7 % | 78,8 % |

| Modelo | Test acc (%) | Dev acc (%) | Latencia / tarea (s) | Coste / 1k tareas ($) |
|---|---|---|---|---|
| Qwen3-4B base | 78,0 | 83,8 | 5,73 | 0,268 |
| Qwen3-4B + RL step 40 (este adaptador) | 78,8 | 85,7 | 9,01 | 0,348 |

El prompt de razonamiento aporta la mayor parte de la ganancia (+10,8 puntos); el RL añade +1,0 punto sobre el modelo base con el mismo prompt. La diferencia no es significativa (prueba pareada: 121 fijos, 103 rotos, z = 1,2). Latencia medida con una petición a la vez; coste medido con 256 peticiones simultáneas en una H200 a 5,00 $/h. Datos brutos en `timing/ca1/` de `binga/cyber-auth-qwen3-4b-eval-runs`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 4.000 millones de parámetros, por lo que en fp16 rondaría los 8 GB de pesos y en cuantización de 4 bits alrededor de 2-3 GB, más el adaptador LoRA (repo de 0,1 GB).
- GPU recomendadas: el autor midió con H200 (coste y latencia) y entrenó con 2x H100 en Modal; no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada; por tamaño del modelo base es plausible en tarjetas de 8-12 GB en cuantización, pero no hay datos medidos.
- Opciones de despliegue: el autor menciona el servidor de rollout vLLM de Halo durante el entrenamiento; no se documentan otras opciones (llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: 9,01 s por tarea con el adaptador sin fusionar frente a 5,73 s del modelo base (una petición a la vez); coste de 0,348 $ por 1.000 tareas frente a 0,268 $ del base, con 256 peticiones simultáneas en una H200 a 5,00 $/h.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test acc (AuthorizationPairs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B base | 4.000 M | no disponible | 78,0 % (con prompt de razonamiento) | Apache-2.0 | Hugging Face |
| Este adaptador (RL step 40) | 4.000 M + LoRA r32 | no disponible | 78,8 % | Apache-2.0 | Hugging Face |
| RL step 20 (checkpoint intermedio) | 4.000 M + LoRA r32 | no disponible | 78,5 % | Apache-2.0 | no disponible como repo independiente |
| binga/qwen3-4b-cyber-auth-sft | 4.000 M (SFT) | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |

## Limitaciones y advertencias

- La mejora sobre el modelo base no es estadísticamente significativa (+0,8 puntos en test, z = 1,2); el autor lo declara explícitamente ("no, not yet").
- El adaptador servido sin fusionar es 1,6 veces más lento por tarea (9,01 s frente a 5,73 s) y más caro por 1.000 tareas (0,348 $ frente a 0,268 $).
- La tarea está muy acotada a políticas OpenFGA y Cedar con salida binaria ALLOW/BLOCK; fuera de ese dominio el comportamiento no está caracterizado.
- Riesgo de alucinación en el razonamiento intermedio: la recompensa solo evalúa el bloque `\boxed{}` final, no la corrección del razonamiento previo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; el conjunto de evaluación y entrenamiento está orientado a políticas y peticiones en el formato de los motores citados.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, por lo que el uso comercial está permitido con las obligaciones habituales de la licencia.
- Repo con 43 descargas y 0 likes en el momento de la consulta; es un artefacto de competición con soporte limitado.
- El checkpoint se seleccionó en dev; no hay garantía de que el step 40 sea el óptimo para otros conjuntos de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binga/qwen3-4b-cyber-auth-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Copia del modelo base: https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Modelo SFT relacionado: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-train
- Dataset de origen: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Dataset de evaluación: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- Ejecuciones y puntuaciones de evaluación: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-eval-runs
