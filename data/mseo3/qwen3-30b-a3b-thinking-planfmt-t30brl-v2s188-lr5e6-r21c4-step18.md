# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step18

## Resumen

Checkpoint intermedio de un experimento de aprendizaje por refuerzo sobre la familia Qwen3 MoE, publicado por el usuario mseo3 en Hugging Face. El modelo parte de una ruta de entrenamiento en cascada (DPO con contraste de planes, seguido de RL con recompensa por puntos) y corresponde al paso global 18 de un ciclo de RL cuyo profesor es un guardado DPO de la misma familia. El identificador del repositorio codifica los hiperparámetros del experimento: formato de plan (planfmt), 30B con 3B activos (30b-a3b), modo thinking, lr 5e-6, 21 ciclos y paso 18.

El modelo no es un lanzamiento oficial de Qwen, sino un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, sin tarjeta de modelo con licencia ni idiomas declarados. Su interés es documental: permite reproducir o auditar una receta concreta de RL con presupuesto de respuesta de 30.463 tokens, 8 muestras por punto, 32 puntos por paso y penalización KL de 0,001 respecto al ancla DPO. La arquitectura subyacente es Qwen3 MoE con 30.532.122.624 parámetros totales según los metadatos del Hub.

Al tratarse de un guardado bf16 de un entrenamiento en fp32 (conversión exacta mediante `.to(bf16)`), el repositorio ocupa 61,1 GB y está pensado para continuar experimentos o para servir como profesor, no para despliegue en producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (`qwen3_moe`), transformer con mezcla de expertos |
| Parametros totales | 30.532.122.624 (metadatos del Hub) |
| Parametros activos | no disponible en la informacion proporcionada (el identificador indica "a3b", ~3B, sin confirmacion en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), con MANIFEST.md5 que lista el resto de ficheros |

## Arquitectura y entrenamiento

Arquitectura Qwen3 MoE (`qwen3_moe`), con 30.532.122.624 parámetros totales y pesos en bf16 obtenidos mediante una conversión exacta `.to(bf16)` desde un guardado en fp32 de verl. El contexto máximo, la composición del dataset base y los detalles de atención no se especifican en la información disponible.

El entrenamiento es un ciclo de RL por puntos ("plan-swap") con un profesor de la misma familia. Punto de partida: `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (paso 21 de la ejecución con lr 5e-6 iniciada desde el guardado DPO v2 s188). Este repositorio continúa esa ejecución con 4 de 8 muestras continuadas en lugar de 2, de modo que su paso N equivale al paso global 21+N; las filas de entrenamiento de los pasos 1 a 21 quedan excluidas. La referencia de KL y de anclaje cercano sigue siendo el guardado DPO v2 s188, no el punto de partida, y el optimizador se reinicia.

Los datos son los rollouts de entrenamiento de DAPO-Math del propio profesor, con plan forzado a propia / SKIP / ALT (otro plan válido del mismo problema: METHOD / GOAL / NARROWER / WIDER) y sin filas FOREIGN. Cada punto usa 8 muestras, con 4 de 8 continuadas hasta el final dentro de un presupuesto de respuesta de 30.463 tokens. La puntuación del paso se calcula sobre el cuerpo del paso forzado como follow × etiqueta de fin de paso (juez G1 con la enmienda OVER-line de la v12): DONE 1, UNDER 0,5, OVER 0,5, OFF 0; el resultado (finalizado + respuesta en caja = ground truth de DAPO) se evalúa sobre los tokens de continuación, junto con penalización por repetición. Ajustes: KL 0,001 respecto al inicio, lr 5e-6, 32 puntos por paso, paso global 18.

## Capacidades

- Generación de texto en modo thinking (el identificador y la receta indican "thinking"; la tarjeta menciona etiquetas think sin detallar el formato exacto de plantilla).
- Razonamiento matemático: los rollouts de entrenamiento provienen de DAPO-Math, por lo que el dominio principal es la resolución de problemas de matemáticas con respuesta en caja.
- Razonamiento estructurado en pasos con formato de plan: producción de un plan (METHOD / GOAL / NARROWER / WIDER) y ejecución paso a paso con etiquetas de fin de paso.
- Capacidad de seguir, omitir o sustituir un plan forzado (comportamiento entrenado explícitamente con muestras propia / SKIP / ALT).
- Generación de código, tool calling, function calling, uso de agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada; no consta que se hayan entrenado ni evaluado en esta receta.

## Casos de uso

- Evaluación de recetas de RL: servir como profesor o como referencia de paso 18 para medir cómo evoluciona el rendimiento de los estudiantes en el mismo ciclo, reproduciendo las condiciones exactas (presupuesto de 30.463 tokens, 8 muestras por punto, 32 puntos por paso).
- Investigación en control de planes: estudiar si un modelo entrenado con contraste de planes sigue su plan propio cuando no se le fuerza, y cómo responde cuando se le pide omitir o cambiar a un plan alternativo, útil para trabajos sobre fidelidad y verificabilidad del razonamiento.
- Generación de soluciones matemáticas paso a paso: el modelo está ajustado con datos de DAPO-Math y juez G1, por lo que se puede usar para comparar la calidad de cadenas con etiquetas de fin de paso frente a respuestas sin estructura.
- Auditoría de artefactos de entrenamiento: al publicarse con MANIFEST.md5 y como conversión exacta bf16 de un guardado fp32 de verl, es adecuado para verificar trazabilidad entre checkpoints publicados y originales.
- Experimentos de destilación con plan forzado: usar el modelo como profesor que genera planes alternativos (NARROWER / WIDER) sobre problemas matemáticos para construir datasets de contraste.
- Estudio de penalización por repetición y deriva respecto a anclas KL: con un KL de 0,001 frente al guardado DPO, el checkpoint permite analizar qué cambios produce un anclaje muy débil en los primeros pasos de RL.
- Base de partida para continuar el ciclo: heredar los pesos para seguir entrenando desde el paso 18 con el optimizador reiniciado, replicando la configuración de lr 5e-6 y 32 puntos por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta solo describe la receta de entrenamiento y el formato de las recompensas, sin cifras de MMLU, HumanEval, GSM8K, DAPO-Math ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explícita; con 30.532.122.624 parámetros, la carga en bf16 ronda los 61 GB de pesos, a los que hay que sumar KV cache y activaciones (estimación propia, no confirmada por el autor).
- Cuantizaciones GGUF/AWQ/GPTQ: no disponibles en el repositorio; no se han publicado variantes cuantizadas de este checkpoint.
- GPU recomendadas: no indicadas por el autor. Por tamaño de pesos, un despliegue sin cuantizar requiere GPUs de 80 GB o reparto multi-GPU; en GPUs de consumo (por ejemplo, 24 GB) solo sería viable con cuantizaciones de 4 bits no publicadas y, aun así, los parámetros activos de la arquitectura MoE serían el factor decisivo para el rendimiento.
- Opciones de despliegue: no documentadas en la información disponible; la arquitectura `qwen3_moe` y el formato safetensors son compatibles con servidores de inferencia que soporten modelos MoE de la familia Qwen3 (vLLM, TGI, llama.cpp convertido), pero no hay configuración publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`mseo3/qwen3-30b-a3b-thinking-planfmt-...-step18`) | 30.532.122.624 totales | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas, 0 likes |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (punto de partida) | misma arquitectura y tamaño | no disponible | sin benchmarks publicados | no disponible | Hugging Face, citado en la tarjeta |
| Guardado DPO v2 s188 (ancla KL y referencia de anclaje cercano) | misma arquitectura y tamaño | no disponible | sin benchmarks publicados | no disponible | citado en la tarjeta; localización no detallada |
| Qwen3 MoE 30B-A3B oficial | ~30B totales, ~3B activos | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada | no verificado en esta búsqueda |

La comparación se limita a los artefactos de la misma cadena de entrenamiento descritos en la tarjeta; no hay datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Es un checkpoint de paso intermedio (paso global 18) de un experimento, no un modelo afinado para uso general; no se ha validado su calidad fuera de la tarea de DAPO-Math.
- No se declara licencia en el repositorio, por lo que no hay autorización explícita para uso comercial ni para redistribución de derivados; conviene consultar la licencia del modelo base Qwen3 antes de cualquier uso en producción.
- No se declaran idiomas soportados; la receta de entrenamiento está centrada en problemas de matemáticas y en un juez estadounidense (G1), lo que sesga el dominio hacia el inglés matemático.
- Riesgo de alucinación y de formatos incorrectos: la tarjeta indica que 4 de 8 muestras no se completan hasta el final dentro del presupuesto de 30.463 tokens, además de existir penalización por repetición, lo que sugiere tendencias a la repetición y a respuestas truncadas.
- El anclaje KL se fija a 0,001 respecto al guardado DPO, un valor muy débil, por lo que la deriva respecto al modelo base puede ser considerable y debe comprobarse caso por caso.
- El repositorio ocupa 61,1 GB en bf16; el despliegue exige hardware de gran memoria y no hay versiones cuantizadas publicadas.
- Los pasos de entrenamiento 1 a 21 de este ciclo excluyen las filas correspondientes, lo que complica la reproducibilidad exacta del historial de datos.
- El identificador menciona el formato "planfmt" y etiquetas think, pero la tarjeta no documenta la plantilla de conversación ni el formato de salida esperado; es necesario recuperar la configuración del experimento antes de usarlo.
- El autor publica con 0 descargas y 0 likes; no existe comunidad que haya auditado el artefacto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step18
- Checkpoint de partida (paso 21): https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Guardado DPO v2 s188 (ancla KL): citado en la tarjeta sin ruta ni URL completa; no disponible
- Dataset DAPO-Math (referido en la tarjeta): no disponible en la información proporcionada
- `MANIFEST.md5`: listado dentro del propio repositorio de Hugging Face, no disponible como enlace directo
