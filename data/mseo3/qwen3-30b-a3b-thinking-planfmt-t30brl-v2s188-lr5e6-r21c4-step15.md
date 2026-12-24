# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step15

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step15` es un checkpoint intermedio de un proceso de aprendizaje por refuerzo (RL) realizado por el usuario `mseo3` sobre la familia Qwen3 MoE de 30B de parámetros totales, publicada en el Hub de Hugging Face el 24 de diciembre de 2026. Se trata de un ajuste de tipo "teacher plan-swap RL" continuación de un linaje de fine-tuning que parte de un guardado DPO (v2 s188), pasa por un run de RL con learning rate 5e-6 hasta el step 21 y que, en este repositorio, efectúa 15 pasos globales adicionales (step 15 del tramo r21c4).

El modelo resuelve un problema muy concreto: alinear la generación de planes explícitos (etiquetas tipo METHOD/GOAL/NARROWER/WIDER) con la resolución correcta de problemas matemáticos de competición del dataset DAPO-Math, penalizando planes incoherentes o incompletos y reforzando la continuación útil tras cada paso de plan. Es relevante ahora porque documenta, con detalle de receta, una técnica de RL guiada por "teacher" con comparaciones de plan forzado (propio, SKIP o alternativa válida), enfoque de contrastive preference optimization aplicado a razonamiento estructurado que aún está poco explorado en pesos abiertos.

Arquitectura Qwen3 MoE con 30.532.122.624 parámetros totales, pesos en safetensors, licencia no disponible en el repositorio. Al ser un checkpoint de investigación con 0 descargas y 0 likes, debe tratarse como una instantánea experimental, no como un modelo recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mezcla de expertos), cast bf16 desde un save fp32 de verl |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (la nomenclatura "a3b" sugiere ~3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | no disponible en el repositorio; el presupuesto de respuesta usado durante el RL fue de 30.463 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia Qwen3 MoE (campo `qwen3_moe` en metadatos), convertido explícitamente a bf16 desde un guardado fp32 producido por el framework de entrenamiento distribuido `verl`. El entrenamiento documentado no es preentrenamiento sino una etapa de RL: "teacher plan-swap point RL" ejecutada en diciembre de 2026, que continúa el run de learning rate 5e-6 iniciado en el checkpoint `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (commit `31345f2c`), el cual a su vez partía del guardado DPO v2 s188.

La receta concreta de la etapa es: filas extraídas de los rollouts de entrenamiento de DAPO-Math del modelo "teacher"; para cada fila se fuerza un plan entre cuatro posibilidades (el plan propio, SKIP, o un plan alternativo válido del mismo problema clasificado como METHOD, GOAL, NARROWER o WIDER), sin filas de tipo FOREIGN. Cada punto de entrenamiento usa 8 muestras y 4 de 8 continuaciones hasta el final dentro de un presupuesto de 30.463 tokens de respuesta. La puntuación es el producto de la adherencia al paso forzado (seguir × etiqueta de final de paso juzgada por un juez G1 con enmienda OVER-line: DONE = 1, UNDER = 0,5, OVER = 0,5, OFF = 0) por la recompensa de resultado (finalización con respuesta en caja igual al ground truth de DAPO) calculada sobre los tokens de continuación, más penalización por repetición y término KL de 0,001 respecto al checkpoint de referencia (DPO v2 s188). Optimizador nuevo, lr 5e-6, 32 puntos por paso. En esta continuación se mantienen 4 de 8 muestras (frente a 2 de 8 del run previo), de modo que el step N de este repo equivale al step global 21+N con las filas de entrenamiento de los pasos 1-21 excluidas.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking": el nombre del repositorio incluye la marca `thinking` y el entrenamiento usa rollouts de razonamiento extendido; el modelo original Qwen3 puede generar cadenas de razonamiento con etiquetas think.
- Razonamiento matematico para competicion: la etapa de RL se dirige explícitamente a problemas del dataset DAPO-Math y evalúa la corrección de la respuesta final en caja.
- Descomposicion y planificacion estructurada: genera planes etiquetados con categorías METHOD, GOAL, NARROWER y WIDER; capacidad reforzada directamente por el entrenamiento ("planfmt").
- Generacion de codigo y uso de herramientas: herencia esperable del modelo base Qwen3 MoE; no verificada en la información del repositorio (no disponible).
- Capacidades multilingues: no disponibles en la ficha del repositorio; dependen del modelo base Qwen3.
- Tool calling y function calling: no disponible (probable herencia Qwen3, no documentada aquí).
- Capacidades de agente multi-paso: no disponibles explícitamente; el propio entrenamiento refuerza una forma de planificación de varios pasos, pero sin declaración de soporte de agentes.
- Vision o audio: no disponible; el repositorio indica `qwen3_moe`, sin modalidad vision documentada.

## Casos de uso

- Investigacion sobre RL para razonamiento estructurado: reproducir y analizar la receta "teacher plan-swap" comparando el paso 15 con su punto de partida (step 21 del run previo) y con el guardado DPO v2 s188 para medir el efecto del KL y del formato de plan forzado.
- Generacion de planes explicativos para tutores matematicos: el modelo produce planes paso a paso con etiquetas METHOD/GOAL/NARROWER/WIDER que un sistema educativo puede mostrar como justificación de una solución.
- Evaluacion comparativa de checkpoints intermedios: usar este step 15 como punto de una curva de aprendizaje en RL para estudiar degradación o ganancia de seguimiento de plan frente a la exactitud final.
- Filtrado y verificación de soluciones en pipelines de investigacion sobre DAPO-Math: aprovechar la recompensa de "finalización con respuesta en caja" aprendida para puntuar o descartar continuaciones.
- Estudio de casting de precisión: el repositorio es un cast exacto a bf16 de un guardado fp32 de verl, útil para medir la pérdida de calidad al pasar de fp32 a bf16 en inferencia.
- Base para ablaciones de learning rate (5e-6) y tamaño de batch (32 puntos por paso): comparar con ramas hermanas publicadas por el mismo autor.
- Docencia o divulgación sobre fine-tuning con DPO + RL: el linaje (DPO v2 s188 → RL lr 5e-6 step 21 → r21c4 step 15) sirve de ejemplo reproducible con todos los hiperparámetros documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K, AIME ni ninguna métrica de evaluación aparte de las recompensas internas del entrenamiento (DONE/UNDER/OVER/OFF por paso, recompensa de resultado DAPO, penalización por repetición y KL 0,001 frente al checkpoint de referencia).

## Requisitos de hardware

- VRAM estimada para inferencia: con 30.532.122.624 parámetros en bf16, los pesos ocupan aproximadamente 61,1 GB (tamaño del repo, que coincide con 2 bytes por parámetro); a fp16/bf16 se necesita holgadamente más de 64 GB de VRAM incluyendo caché KV. Las cuantizaciones tipo GGUF de 4 bits no están presentes en el repositorio, pero a título orientativo un modelo de 30B activando ~3B en 4 bits suele moverse en torno a 17-20 GB, dato no confirmado para este checkpoint.
- GPU recomendadas: multi-GPU clase A100 80 GB o H100 (2 tarjetas para bf16 con margen); H200/L40S 48 GB requiere tensor parallelism o cuantización.
- Cabe en GPU de consumo: en bf16 no cabe en RTX 4090 (24 GB). Con cuantización agresiva (4 bits) sería plausible en RTX 4090 o incluso 32 GB, pero no está documentado en el repositorio.
- Opciones de despliegue: vLLM y TGI para safetensors Qwen3 MoE; llama.cpp/Ollama requieren conversión a GGUF, no proporcionada. `transformers` con `Qwen3MoeForCausalLM` es la vía más directa.
- Latencia y throughput: no disponibles; el único dato de escala es el presupuesto de respuesta de 30.463 tokens usado durante el entrenamiento.
- Nota: el tamaño de repo de 61,1 GB indica que los pesos ocupan la mayor parte del almacenamiento; prever disco local equivalente antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step15 | 30.532.122.624 (MoE) | no disponible | no disponible | repo HF público, 0 descargas |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 | no disponible en la información | no disponible | no disponible | citado como punto de partida del linaje |
| Qwen3-30B-A3B (modelo base de Qwen) | ~30B (MoE) | ~32K-128K según variante (dato no confirmado en esta ficha) | Apache 2.0 (variante estándar; debe verificarse) | público en el Hub de Qwen |

Los datos de benchmarks del modelo frente a alternativas no están disponibles. La comparación sobre rendimiento está limitada a la información de la model card revisada; no se han publicado números que permitan situarlo frente a Qwen3-30B-A3B oficial ni frente a otros MoE de 30B como DeepSeek-V2-Lite o Mixtral-8x7B sin verificación adicional.

## Limitaciones y advertencias

- Checkpoint de investigación con 0 descargas y 0 likes, publicado hace minutos (creado y actualizado el 24 de diciembre de 2026): no hay evidencia de estabilidad fuera del pipeline de entrenamiento del autor.
- Licencia no disponible en el repositorio: a efectos prácticos, no hay autorización explícita de uso comercial; la licencia del modelo base Qwen3 debe verificarse aparte antes de cualquier uso, pero no se puede asumir que herede la del base.
- Es un cast bf16 de un guardado fp32 de verl: no hay garantía de equivalencia funcional exacta con el fp32 original más allá del cast; la pérdida de precisión en los parámetros MoE no está documentada.
- El formato de plan forzado durante el RL (METHOD/GOAL/NARROWER/WIDER, comando SKIP, planes "FOREIGN") puede inducir al modelo a generar redundancia estructural en contextos de razonamiento no matemático, dado que la recompensa se centró únicamente en problemas de DAPO-Math.
- Riesgo de alucinación: no hay benchmarks de alucinación; la recompensa condiciona la exactitud de la respuesta en caja, pero no la veracidad de pasos intermedios no verificados.
- Idiomas no declarados: no se garantiza comportamiento no inglés del modelo resultante.
- Contexto: la etapa de RL se entrenó con presupuesto de 30.463 tokens de respuesta; no se documenta si la ventana efectiva se amplió o si el modelo empeora a longitudes mayores.
- El repositorio incluye un `MANIFEST.md5` para integridad de ficheros; no hay hashes verificados ni firma del autor, por lo que conviene comprobar el manifiesto antes de usar los pesos.
- Sesgos: no documentados; dependen del modelo base y del dataset DAPO-Math, centrado en competición matemática y no en dominios generales.
- No hay pipeline declarado ni idiomas declarados en los metadatos del Hub, por lo que la integración automática con `pipeline()` de `transformers` requiere especificar el tipo de modelo manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step15
- Checkpoint de partida citado en la model card: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (commit `31345f2c`)
- Paper de Qwen3: no disponible en la información de la búsqueda
- Blog o repositorio del autor (mseo3): no disponible
- Dataset DAPO-Math (referenciado en la receta): no disponible como enlace en la ficha
- Framework de entrenamiento verl (referenciado): no disponible como enlace en la ficha
- Demo: no disponible
