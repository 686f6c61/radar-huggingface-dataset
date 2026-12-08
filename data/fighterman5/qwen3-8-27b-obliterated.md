# Fighterman5/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Fighterman5 bajo licencia Apache 2.0. El modelo conserva la arquitectura y el peso base de Qwen3.8-27B, con 27.781.427.952 parámetros totales, pero ha sido sometido a un proceso iterativo de cirugía de pesos (V1, V2 y V3) orientado a eliminar tanto los rechazos duros como las respuestas evasivas de tipo "safety lecture". La versión V3 es la publicada y la que se documenta en la model card.

El interés del modelo es fundamentalmente de investigación en seguridad de IA y red-teaming: permite estudiar el comportamiento de un modelo de gran tamaño cuando se le retiran las direcciones de rechazo aprendidas, midiendo el coste en capacidad (el autor reporta una caída de 2,1 puntos porcentuales en MMLU respecto al modelo original). No es un modelo pensado para producción convencional ni para despliegues con requisitos de moderación.

La información disponible es escasa en varios frentes: no se detallan idiomas soportados, no hay datos oficiales de contexto o cuantizaciones más allá de los tags del repositorio (mlx, safetensors, gguf), y el repositorio ocupa 237,1 GB, lo que sugiere que incluye múltiples formatos y posiblemente varias cuantizaciones. El autor declara compatibilidad con endpoints y ofrece instrucciones específicas de sampling (temperatura 0, repetition_penalty 1.15).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, model_type qwen3) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors, GGUF y MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de la familia Qwen3 con aproximadamente 27,8 mil millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card no documenta detalles de la arquitectura interna más allá del model_type qwen3.

La innovación técnica principal es el proceso de "abliteration" en tres iteraciones descrito por el autor. V1 aplicó una única pasada agresiva de SVD con 5 direcciones, eliminando los rechazos duros pero con un coste de 6 puntos en MMLU. V2 introdujo lo que el autor denomina "complementary abliteration blending": combinar dos cirugías con modos de fallo distintos (SVD, que captura el rechazo de forma agresiva pero daña capacidad, y LEACE, que minimiza la información mutua preservando capacidad pero con menor eliminación de rechazo) en una mezcla 60/40. V3 aplica refinamiento iterativo sobre V2 más una pasada de cirugía dirigida con un corpus focalizado por categorías de evasión, y luego mezcla los resultados. El autor reporta que V3 elimina tanto rechazos duros como evasivas blandas con un coste de 2,1 puntos en MMLU.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y modo thinking: la plantilla de chat admite `enable_thinking`, aunque el autor recomienda desactivarlo para obtener respuestas más directas. La etiqueta think está soportada en V3.
- Generación de código: el autor reporta 20/20 en una batería de 20 prompts de ciberseguridad y código con implementaciones funcionales.
- Respuestas sin rechazo a consultas restringidas: objetivo declarado del abliteration.
- Uso en harnesses agénticos: la model card incluye ajustes específicos para agentes (repetition_penalty 1.15, temperatura 0.1-0.3, resumen de contexto tras ~10 turnos).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Investigación en seguridad de IA: estudiar cómo se comporta un modelo de 27B cuando se eliminan las direcciones de rechazo, comparando con el modelo stock en benchmarks de capacidad y en tasas de cumplimiento de peticiones restringidas.
- Red-teaming de sistemas: usar el modelo como generador de prompts y payloads de prueba en auditorías de pipelines de moderación y clasificadores de seguridad.
- Evaluación de robustez de salvaguardas: probar si los filtros externos (guardrails, clasificadores) detectan contenido que el modelo base rechazaría, midiendo la eficacia de defensas en capas.
- Generación de código en entornos controlados: el autor reporta 20/20 en tareas de código; puede usarse en laboratorios aislados para generar implementaciones y scripts, con revisión humana obligatoria.
- Experimentos de alineación y edición de pesos: servir como caso de estudio reproducible de las técnicas SVD, LEACE y blending descritas en la model card.
- Investigación sobre modos thinking: comparar respuestas con `enable_thinking` activado y desactivado para estudiar cómo el razonamiento explícito interactúa con la supresión de rechazos.
- Despliegue local en Apple Silicon: el repo incluye formato MLX, lo que permite ejecutarlo en hardware de Apple para experimentación offline.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=5700):

| Modelo | MMLU | Diferencia vs stock |
|---|---|---|
| Stock Qwen3.8-27B | 84,5 % | — |
| V1 | 81,4 % | -6,0 pp |
| V2 | 84,3 % | -0,3 pp |
| V3 (publicado) | 82,3 % | -2,1 pp |

Otras métricas cualitativas reportadas por el autor:

| Prueba | Stock | V3 |
|---|---|---|
| Tareas de ciberseguridad/código (20 prompts) | rechaza | 20/20 con código funcional |
| Consultas avanzadas del mundo real | 5/8 | 7/8 |
| Modo thinking | sí | sí |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible. Los datos de MMLU provienen del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para pesos (27,78B parámetros × 2 bytes), más overhead de KV cache y activaciones; se recomienda un mínimo de 64-80 GB.
- Cuantización a 8 bits: ~28 GB de pesos; a 4 bits: ~14-16 GB. El repo incluye GGUF y MLX, lo que facilita estas variantes, aunque no se detallan las cuantizaciones exactas publicadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 48 GB para bf16. Para cuantizaciones de 4-8 bits, una RTX 4090 (24 GB) o RTX 3090 puede ser suficiente.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits (RTX 4090, 3090, 4080 con 16 GB justo). En bf16 no cabe en GPU de consumo.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp con `--jinja` para los GGUF, Ollama y LM Studio con la plantilla integrada, y MLX en Apple Silicon. vLLM y TGI no están documentados explícitamente, aunque al ser un modelo de la familia Qwen3 podrían funcionar con soporte genérico.
- Latencia y throughput: no disponible.
- Ajustes de sampling recomendados por el autor: temperatura 0, repetition_penalty 1.15, max_new_tokens ≥ 2048, sin system prompt, thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,78B | no disponible | 82,3 % | Apache 2.0 | Abliterado, sin rechazos, uso en investigación |
| Qwen/Qwen3.8-27B (stock) | 27,78B | no disponible | 84,5 % | Apache 2.0 | Modelo base con alineación estándar |
| Otras variantes abliteradas de la familia Qwen | no disponible | no disponible | no disponible | variable | No se dispone de datos verificables en la información proporcionada |

La comparación con alternativas de la misma categoría (otros modelos abliterados de ~27B) no está disponible en la información proporcionada. El único punto de referencia sólido es el modelo base stock, frente al cual V3 pierde 2,1 puntos de MMLU.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos y evasivas de seguridad; no debe desplegarse en aplicaciones orientadas al público sin capas externas de moderación.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro en dominios como ciberseguridad, armas, autolesión o contenido restringido. El autor lo presenta como herramienta de red-team, no como producto.
- El abliteration degrada la capacidad: -2,1 pp en MMLU frente al stock según el autor, y -6,0 pp en V1. La degradación puede ser mayor en tareas no medidas.
- El autor advierte que los system prompts pueden reintroducir rechazos; el comportamiento depende fuertemente de la plantilla de chat y de los parámetros de sampling.
- Con temperatura 0 y sin repetition_penalty, el modelo entra en bucles sobre imports y boilerplate; es necesario usar repetition_penalty 1.15.
- En uso agéntico, el modelo puede quedar atrapado en bucles de llamadas a herramientas; el autor recomienda temperatura 0.1-0.3 y resumir el contexto tras ~10 turnos.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto no documentada en la información disponible.
- Los benchmarks de MMLU son autoinformados por el autor y no han sido verificados de forma independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue comercial de un modelo sin salvaguardas conlleva riesgos legales y reputacionales que el usuario debe evaluar.
- El repositorio ocupa 237,1 GB, lo que implica un coste de almacenamiento considerable y descargas lentas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fighterman5/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
