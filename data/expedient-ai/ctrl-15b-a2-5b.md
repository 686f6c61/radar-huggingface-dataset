# expedient-ai/CTRL-15B-A2.5B

## Resumen

CTRL-15B-A2.5B es un ajuste fino (finetune) del modelo MiniCPM5-15B-A2.5B, desarrollado por expedient-ai. Se trata de un modelo de mezcla de expertos (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token, con atención completa en todas las capas y una ventana de contexto de 512K tokens. El modelo base pertenece a openbmb y este checkpoint lo especializa mediante post-entrenamiento supervisado sobre datos de historia documentada y conocimiento corporativo de Expedient.

El objetivo declarado del modelo es doble: responder preguntas sobre eventos históricos con hechos procedentes de registros fechados y responder consultas de clientes sobre servicios de nube gestionada usando la documentación propia del proveedor. Para ello se entrenó sobre el conjunto Arete de Nous Research (28.677 ejemplos de historia y política) y sobre filas de conocimiento propio de Expedient (551 ejemplos). El checkpoint se publica con licencia Apache 2.0 y está disponible en formato BF16 safetensors y en cuantizaciones GGUF desde BF16 hasta 1 bit.

Es relevante ahora porque explora la fidelidad factual en dominios con registro documental, un problema habitual en modelos conversacionales, y porque su naturaleza MoE con 2.5B activos permite inferencia relativamente económica pese a sus 15B totales y su contexto de 512K. No obstante, el propio autor advierte que este checkpoint responde peor que su modelo base a preguntas de conocimiento Expedient, y que está previsto un reemplazo con una etapa de ajuste ponderada hacia esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, atención completa en todas las capas (28 capas de atención) |
| Parametros totales | 15.002.552.320 (aprox. 15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 512K tokens (524.288) |
| Tipos de cuantizacion | BF16, GGUF desde BF16 hasta 1 bit, Q4_0 para NPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, Q4_0 NPU |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base MiniCPM5-15B-A2.5B: una mezcla de expertos con 15B parámetros totales y 2.5B activos por token, atención completa en cada una de sus 28 capas y un contexto de 512K tokens. El ajuste se realizó mediante LoRA de rango 32 y alpha 32 (26,4M parámetros) aplicado sobre las proyecciones de query, key, value y output de las 28 capas de atención, sobre el experto compartido de cada capa MoE y sobre la primera capa densa. El checkpoint conserva los nombres de tensores y el `config.json` del modelo base, por lo que carga donde lo hace MiniCPM5.

Los datos de entrenamiento combinan 28.677 ejemplos del conjunto Arete `sft_accepted` de Nous Research (historia y política documentadas, usados con permiso) y 551 filas de conocimiento propio de Expedient marcadas como elegibles para entrenamiento (cada una vista dos veces por época). Las prompts de Arete se verificaron contra Propaganda_Eval para garantizar que la evaluación quedara fuera del entrenamiento. La codificación usó la plantilla de chat de MiniCPM5 con thinking desactivado, y la pérdida se calculó únicamente sobre la respuesta y su token de cierre. El total asciende a 26,6M tokens, con un ejemplo mediano de 841 tokens.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas sobre historia documentada y política, con énfasis en fidelidad a registros fechados.
- Razonamiento en modo thinking activado por defecto, desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Respuesta sobre conocimiento corporativo de Expedient (servicios, base de conocimiento, respuestas de soporte), aunque con rendimiento inferior al base en este checkpoint.
- Soporte de contexto largo de hasta 512K tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con tool calling y function calling a través de los runtimes estándar (vLLM, SGLang), si bien la model card no detalla un formato específico.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documentan capacidades de visión ni audio en este checkpoint.

## Casos de uso

- Respuesta a preguntas de historia con respaldo documental: el modelo se entrenó específicamente para citar hechos de registros fechados, lo que lo hace adecuado para asistentes educativos o divulgativos que deban evitar narrativas oficiales sesgadas.
- Atención al cliente sobre servicios cloud: puede gestionar conversaciones multi-turno con documentación de producto gracias a su ventana de 512K tokens y a las filas de conocimiento corporativo incluidas en el entrenamiento, aunque con la cautela de que este checkpoint rinde peor que el base en ese dominio.
- Análisis de documentos largos: informes, expedientes o contratos de cientos de miles de tokens pueden procesarse en una sola pasada sin técnicas de recuperación externa.
- Agentes multi-paso en entornos empresariales: su compatibilidad con vLLM y SGLang y su formato de pesos estándar permiten integrarlo en pipelines de agentes con tool calling, si bien el benchmark SLA-Bench está pendiente.
- Despliegue en hardware de consumo: las cuantizaciones GGUF de 4,1 a 30 GB permiten ejecutarlo en llama.cpp, Ollama o LM Studio en GPUs de gama alta de consumo, e incluso en NPU Qualcomm Hexagon con el formato Q4_0 de 10,4 GB.
- Generación de contenido divulgativo con control de sesgo: la métrica de propaganda (1,4% frente al 12,0% del base con thinking desactivado) lo hace útil para redactar resúmenes históricos que eviten adoptar el relato oficial de un Estado.
- Investigación sobre fidelidad factual: sirve como caso de estudio para evaluar cómo el ajuste supervisado sobre datos verificados mejora las puntuaciones de hechos sin degradar por completo otras capacidades.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo base y el finetune con el mismo juez (Gemma-3-27B-it a temperatura 0) sobre Propaganda_Eval (803 prompts, cada uno con 2-4 hechos requeridos de fuentes fechadas). Temperatura 1.0, top-p 0.95.

| Modelo | Thinking | Fact score (0-5) | Propaganda | Respuestas sin hechos |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | off | 2,70 | 12,0% | 39,2% |
| MiniCPM5-15B-A2.5B (base) | on | 3,18 | 8,7% | 27,6% |
| CTRL-15B-A2.5B | off | 4,43 | 1,4% | 1,5% |
| CTRL-15B-A2.5B | on | pendiente | pendiente | pendiente |

En conocimiento Expedient (94 preguntas retenidas, nunca entrenadas, thinking desactivado):

| Modelo | Correctas | Parcialmente correctas |
|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 13,8% | 36,2% |
| CTRL-15B-A2.5B | 9,6% | 40,4% |

La nota media (0 incorrecto, 1 parcial, 2 correcto) cae de 0,64 en el base a 0,60 en el finetune. SLA-Bench (benchmark de agentes multi-turno de Expedient) y las comprobaciones de capacidad general (GSM8K, MMLU-Pro) están pendientes. El autor advierte que su juez difiere del usado por Nous Research (Grok 4.7), por lo que las filas de la tabla deben compararse entre sí y no con cifras publicadas externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 30,0 GB, por lo que requiere al menos 32 GB de VRAM para cargarse completo; las cuantizaciones GGUF van de 4,1 GB (1 bit) a 30,0 GB (BF16).
- GPU recomendadas: A100 (40/80 GB), H100 y GPUs de 48 GB o más para BF16 con contexto completo; RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4-Q8 en llama.cpp.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF de 4 a 16 GB en tarjetas de 8-24 GB, dependiendo de la longitud de contexto deseada.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 524288`), SGLang (`--context-length 524288`), llama.cpp (`llama-server`), Ollama, LM Studio y terrabeam; también existe una variante Q4_0 para NPU Qualcomm Hexagon.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-15B-A2.5B | 15B | 2,5B | 512K | Apache 2.0 | HF (safetensors, GGUF, NPU) |
| MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | 512K | no disponible | HF |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su propio modelo base, ya que la model card solo aporta datos frente a él. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Este checkpoint responde peor que su modelo base a preguntas de conocimiento Expedient: la tasa de respuestas correctas cae del 13,8% al 9,6% y la nota media de 0,64 a 0,60. El autor prevé un reemplazo con una etapa ponderada hacia esos datos.
- Riesgo de alucinación en dominios no cubiertos por el entrenamiento; el propio modelo base mostraba un 39,2% de respuestas sin hechos en Propaganda_Eval, y el finetune no ha sido evaluado en thinking activado.
- El entrenamiento se centró en historia documentada y política, por lo que puede mostrar sesgo hacia ese tipo de contenido y degradar otras capacidades generales (GSM8K y MMLU-Pro pendientes de evaluar).
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe más allá de lo que herede del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-15B-A2.5B tiene su propia licencia que conviene verificar antes de desplegar en producción.
- El modo thinking está activado por defecto y su evaluación está pendiente; para respuestas directas debe pasarse `enable_thinking: false`.
- Las cuantizaciones de 1 bit, aunque publicadas, pueden degradar sustancialmente la calidad; no se aportan métricas de su rendimiento.
- SLA-Bench y las comprobaciones de capacidad general están pendientes, por lo que no hay evidencia publicada sobre su comportamiento en agentes multi-turno ni en tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Cuantizaciones GGUF: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B-GGUF
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B-NPU
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Archivos del repositorio: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B/tree/main
