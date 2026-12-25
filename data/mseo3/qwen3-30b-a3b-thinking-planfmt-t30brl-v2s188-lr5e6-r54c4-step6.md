# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r54c4-step6

## Resumen

Este repositorio contiene un checkpoint intermedio de un modelo MoE de 30.532.122.624 parametros totales, derivado de la familia Qwen3-30B-A3B en su variante thinking. El autor (mseo3) lo publica como una copia en bf16 de un guardado en fp32 de verl, resultado de un proceso de RL por puntos ("plan-swap") sobre un profesor previamente afinado con DPO. No es un modelo base ni un lanzamiento oficial de Qwen: es un artefacto de investigacion con un linaje de entrenamiento muy especifico y documentado en la model card.

El modelo esta orientado a razonamiento con planes explicitos: el entrenamiento fuerza planes propios, omitidos o alternativos (metodo, objetivo, estrechar o ampliar) sobre rollouts de matematicas DAPO-Math, con puntuacion por pasos y penalizacion por repeticion. Su interes practico es limitado para produccion, pero es relevante como ejemplo de receta de RL de profesor con anclaje KL y evaluacion por pasos, y como checkpoint reproducible para estudiar el efecto del RL por puntos en modelos MoE.

La informacion disponible es escasa en cuanto a licencia, idiomas y benchmarks; esta ficha refleja unicamente lo que consta en los metadatos del Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer MoE, etiqueta de arquitectura del Hub) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el nombre "a3b" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (presupuesto de respuesta de 30.463 tokens en el entrenamiento, no equivale a contexto maximo) |
| Tipos de cuantizacion | no disponible (pesos en bf16; repo de 61,1 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia qwen3_moe, una arquitectura transformer con mezcla de expertos. El checkpoint es una copia exacta en bf16 de un guardado en fp32 de verl. El linaje de entrenamiento parte de un guardado DPO del profesor (v2 s188), que actua como referencia KL y ancla de cierre, y continua con RL de lr 5e-6: pasos 1-21, luego r21c4 (pasos 1-33, con 4 de 8 muestras continuadas) y finalmente estos 6 pasos tras un fallo de watcher, con optimizador nuevo y excluyendo las filas de entrenamiento de pasos anteriores. El paso global es 6.

La receta de RL por puntos usa rollouts de entrenamiento DAPO-Math del propio profesor, con plan forzado (propio, SKIP o ALT, donde ALT es otro plan valido del mismo problema: METHOD, GOAL, NARROWER, WIDER) y sin filas FOREIGN. Cada punto genera 8 muestras, de las que 4/8 se continuan hasta el final dentro de un presupuesto de respuesta de 30.463 tokens. La puntuacion por paso combina seguimiento del plan y etiqueta de fin de paso (juez G1 con la enmienda OVER-line de v12): DONE 1, UNDER 0,5, OVER 0,5, OFF 0; se anade el resultado (finalizado mas respuesta en caja igual a ground truth DAPO) sobre los tokens de continuacion, penalizacion por repeticion y KL 0,001 respecto al inicio. Se procesan 32 puntos por paso.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredado de la familia Qwen3-30B-A3B.
- Razonamiento matematico con planes explicitos: el entrenamiento refuerza la produccion de planes con metodo, objetivo, estrechamiento o ampliacion.
- Seguimiento de instrucciones de plan forzado (plan propio, omision o alternativo) y evaluacion por pasos.
- Capacidad de continuacion larga: presupuesto de respuesta de hasta 30.463 tokens en entrenamiento.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion de RL por pasos en modelos MoE: el checkpoint permite reproducir y analizar el efecto de la receta plan-swap sobre un profesor DPO, comparando el paso 6 con el punto de partida.
- Estudio de formateo de planes en razonamiento matematico: util para medir como el modelo sigue planes forzados (propio, SKIP, ALT) y etiquetas de fin de paso.
- Evaluacion de jueces G1 y enmiendas OVER-line: el modelo sirve como sujeto de prueba para validar rubricas de puntuacion por pasos en pipelines de evaluacion.
- Analisis de degradacion por fallo de watcher y reinicio de optimizador: caso real de continuidad de entrenamiento con optimizador nuevo y filas excluidas.
- Generacion de datos sinteticos de matematicas con estructura de plan: util como profesor auxiliar para destilar planes en modelos mas pequenos, siempre que la licencia lo permita (no disponible).
- Experimentos de anclaje KL: referencia practica de como un KL de 0,001 respecto a un guardado DPO limita la deriva durante el RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 61 GB de pesos, por lo que se necesitan del orden de 64-70 GB de VRAM contando activaciones y cache KV; no confirmado en la informacion.
- GPU recomendadas: no disponible; por tamano, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bf16; requeriria cuantizacion, no documentada para este checkpoint.
- Opciones de despliegue: no disponible; al ser safetensors de arquitectura qwen3_moe, seria compatible con stacks que soporten esa arquitectura (vLLM, TGI, llama.cpp con conversion), sin confirmacion en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (mseo3, paso 6) | 30,53 B totales | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-30B-A3B (base oficial) | ~30 B totales, ~3 B activos segun nombre | no disponible en esta ficha | no disponible en esta ficha | publico en Hugging Face |
| Checkpoint de partida (mseo3, r21c4 step33) | 30,53 B totales | no disponible | no disponible | Hugging Face, referenciado en la model card |

La comparativa se limita a senalar el linaje; no hay datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso global 6), no un modelo final ni ajustado para produccion.
- Licencia no disponible: no se puede asumir uso comercial sin verificarla con el autor.
- Idiomas no disponibles; el entrenamiento documentado se centra en matematicas DAPO-Math en ingles, lo que sugiere sesgo hacia ese dominio.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- El linaje incluye un fallo de watcher, optimizador nuevo y exclusion de filas previas, lo que puede introducir inestabilidad respecto al punto de partida.
- El presupuesto de 30.463 tokens es de respuesta en entrenamiento, no una garantia de contexto maximo en inferencia.
- La puntuacion por pasos depende de un juez G1 con enmienda OVER-line, un criterio no estandar que puede no transferir a otras evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r54c4-step6
- Checkpoint de partida referenciado: mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33 (en Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
