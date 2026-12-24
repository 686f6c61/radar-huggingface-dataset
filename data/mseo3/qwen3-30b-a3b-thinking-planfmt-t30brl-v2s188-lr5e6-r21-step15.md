# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step15

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step15` es un punto de control experimental derivado de la familia Qwen3-30B-A3B, concretamente un ajuste con refuerzo (RL) sobre un modelo profesor especializado en formato de planes de razonamiento ("planfmt"). Lo publica el usuario `mseo3` en Hugging Face, con arquitectura registrada `qwen3_moe` y 30.532.122.624 parámetros almacenados en safetensors.

El checkpoint corresponde al paso global 15 de una continuación de entrenamiento con RL guiado por profesor, en el que se fuerzan planes alternativos (propio, SKIP o ALT) sobre rollouts de entrenamiento del profesor DAPO-Math y se puntúa el cuerpo del paso con un juez G1 modificado. No es un modelo listo para producción: es un artefacto de investigación reproducido a partir de un guardado `verl` en fp32 y convertido a bf16, sin model card con evaluación, benchmarks, licencia ni idiomas declarados.

Su relevancia es metodológica: documenta una receta concreta de RL para mejorar el seguimiento del plan en tareas matemáticas con presupuesto de respuesta de 30.463 tokens y ancla KL de 0,001 respecto al checkpoint DPO de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (`qwen3_moe` en los metadatos del Hub) |
| Parametros totales | 30.532.122.624 (metadatos de pesos del Hub) |
| Parametros activos | No disponible (la nomenclatura `a3b` del Qwen3-30B-A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible (se citan respuestas de hasta 30.463 tokens como presupuesto de entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo se publica en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16, copia exacta de un guardado fp32 de verl); tamano del repo 61,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen3_moe` de la familia Qwen3: transformer con mezcla de expertos (MoE), con 30,53 mil millones de parametros totales. El checkpoint publicado es una copia bf16 exacta (`.to(bf16)`) de un guardado fp32 de verl.

El entrenamiento descrito en la model card es un RL de "teacher plan-swap": se parte de `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (revision `31345f2c`), que a su vez proviene de un guardado DPO "v2 s188". El paso N de este repo corresponde al paso global 21+N. Se usan filas de rollouts de entrenamiento DAPO-Math del propio profesor, con planes forzados a propio / SKIP / ALT (método, objetivo, estrechamiento o ampliación); no se incluyen filas "FOREIGN". Cada punto genera 8 muestras, de las cuales 2 de cada 8 continuaron hasta el final dentro de un presupuesto de 30.463 tokens. La puntuación del cuerpo del paso combina seguimiento del plan y etiqueta de fin de paso (juez G1 con enmienda OVER-line: DONE=1, UNDER=0,5, OVER=0,5, OFF=0), más el resultado (respuesta final en caja que coincida con el ground truth de DAPO) sobre los tokens de continuación. Se aplica penalización por repetición, KL de 0,001 respecto al inicio, tasa de aprendizaje 5e-6, 32 puntos por paso y optimizador fresco. Este repo contiene el paso global 15.

## Capacidades

- Generacion de texto y razonamiento de tipo "thinking", con seguimiento explicito de un plan estructurado (metodo y objetivo) dentro de la cadena de razonamiento.
- Razonamiento matematico: la receta de RL utiliza rollouts de entrenamiento de DAPO-Math y premia respuestas finales correctas en caja.
- Autoevaluacion de fin de paso en cuatro estados (DONE, UNDER, OVER, OFF) durante el entrenamiento.
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponible.
- Capacidad de agentes multi-paso: no verificada; el formato de plan sugiere planificacion estructurada, pero no hay evaluacion publicada.

## Casos de uso

- Investigacion en RL para LLM: comparar el paso global 15 de esta receta con el punto de partida (paso 21 del run anterior) para medir el efecto del plan-swap con KL 0,001 y lr 5e-6.
- Estudio del seguimiento de plan en razonamiento matematico: analizar como evoluciona la adherencia al plan forzado (propio/SKIP/ALT) usando el juez G1 con la enmienda OVER-line descrita.
- Reproduccion de recetas: sirve como referencia intermedia de una cadena documentada (DPO v2 s188 -> RL lr 5e-6 step 21 -> esta continuacion step 15) para validar el pipeline de verl y la conversion fp32 a bf16.
- Analisis de verbosidad y presupuestos de respuesta: el entrenamiento usa respuestas de hasta 30.463 tokens, util para estudiar el equilibrio entre presupuesto de contexto y finalizacion en tareas de razonamiento largo.
- Base para ajuste posterior controlado: puede servir de inicializacion en experimentos de SFT o DPO sobre datos matematicos con formato de plan, siempre que se verifique el rendimiento antes.
- Evaluacion de tecnicas de puntuacion de pasos: la combinacion de juez de paso y verificacion de outcome permite estudiar reward shaping en modelos MoE de 30 mil millones de parametros.
- No es apto para uso en produccion de atencion al cliente, generacion de codigo ni agentes sin una evaluacion independiente, dado que no hay benchmarks ni licencia publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 61,1 GB en bf16 (30,53 mil millones de parametros). La inferencia en bf16 requiere aproximadamente 61 GB solo para pesos, más memoria para activaciones y caché KV; en una GPU de 80 GB (A100 80GB, H100 80GB) debe planificarse con cuidado y en varias GPU para batches grandes.
- Consumer GPU: una RTX 4090 (24 GB) no puede cargar los pesos en bf16; es imprescindible cuantización (no disponible en el repo, habría que generarla con las herramientas de la familia Qwen3-MoE/llama.cpp o vLLM).
- Despliegue: vLLM soporta arquitecturas `qwen3_moe`; llama.cpp y Ollama requieren conversión a GGUF (no proporcionada). TGI: no confirmado.
- Latencia y throughput: no disponible.
- Al ser un checkpoint experimental de investigación, no se recomienda servir sin evaluar estabilidad, repetición y finalización de respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step15` | 30,53 B (MoE) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (punto de partida) | 30,53 B (MoE, inferido por el nombre) | No disponible | No disponible | Hugging Face |
| Familia Qwen3-30B-A3B original | 30,5 B (MoE, ~3 B activos) | 32.768 tokens (referencia de la familia; no confirmado aquí) | Licencia de Qwen3 (no confirmada en este repo) | Hugging Face |
| Otros checkpoints de RL tipo DAPO sobre Qwen3-30B-A3B | No disponible | No disponible | No disponible | No disponible |

No hay resultados de rendimiento publicados para comparar. La comparación se limita a disponibilidad y procedencia.

## Limitaciones y advertencias

- Checkpoint experimental en un paso intermedio de RL (paso global 15); no es un modelo final ni ha sido evaluado con benchmarks públicos.
- Sin licencia declarada en el Hub: no hay permiso explicito para uso comercial; hay que contactar con el autor antes de produccion.
- Idiomas no declarados; no se puede garantizar calidad fuera del ámbito de entrenamiento (matematicas en inglés/formatos de DAPO-Math).
- Riesgo de alucinacion no medido; el entrenamiento premia respuestas finales correctas, pero no se reportan tasas de fallo.
- Metadatos incompletos: pipeline, contexto, cuantizaciones e idiomas figuran como no disponibles.
- La model card menciona etiquetas think dentro del modo de razonamiento; los consumidores deben parsearlas correctamente para no exponer el razonamiento interno.
- 0 descargas y 0 likes: sin evidencia de uso comunitario ni pruebas de terceros.
- El entrenamiento usa respuestas de hasta 30.463 tokens, lo que puede implicar costes altos de cómputo y memoria en inferencia.
- El pipeline de puntuacion incluye un juez G1 con una enmienda propia; los resultados solo son comparables dentro de esa configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21-step15
- Modelo de partida: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Revision citada del modelo de partida: `31345f2c`
- Repositorio de referencia de verl (mencionado en la model card, sin URL proporcionada): no disponible
- Paper o blog del autor: no disponible
