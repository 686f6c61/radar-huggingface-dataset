# amaruzhan/tai-sft-qwen15b-topk1024-s0

## Resumen

`tai-sft-qwen15b-topk1024-s0` es un ajuste fino por supervisión (SFT) del modelo Qwen2.5-Math-1.5B, desarrollado por el usuario de Hugging Face amaruzhan. Se trata de un experimento de investigación más que de un modelo listo para producción: el repositorio acumula cero descargas y cero likes en el momento de redactar esta ficha, y la model card no documenta ni el conjunto de datos de entrenamiento ni los objetivos del ajuste.

El modelo conserva la arquitectura transformer densa de Qwen2.5-Math-1.5B, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y un tamaño de repositorio de 6,2 GB en formato safetensors. El sufijo `topk1024` del nombre sugiere algún tipo de selección o muestreo sobre las 1024 primeras entradas de un ranking, y `s0` probablemente indica una semilla o una etapa de entrenamiento, pero ninguno de estos detalles se confirma en la documentación disponible.

Su relevancia es limitada fuera del contexto del experimento concreto: al derivar de un modelo especializado en matemáticas de Qwen, hereda las capacidades de razonamiento numérico y generación de texto de la familia Qwen2.5, pero la falta de información sobre datos, hiperparámetros y evaluación impide recomendar su uso en entornos reales sin una validación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Math-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B, un transformer denso de la familia Qwen2.5 especializado en razonamiento matemático. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante la librería TRL 1.20.0, con Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. El entrenamiento se ejecutó en hardware `a100-large` a través de Hugging Face Jobs, y los registros se publicaron en un espacio de Trackio.

No se documenta el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF o DPO, ni ninguna innovación técnica adicional. El nombre `topk1024` podría referirse a una estrategia de selección de datos o de logits, pero la model card no lo aclara, por lo que cualquier interpretación al respecto es especulativa.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento matemático y resolución de problemas numéricos, heredado del modelo base Qwen2.5-Math.
- Generación de código y matemáticas aplicadas, en la medida en que lo permita el modelo base.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible en la documentación.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la documentación.

## Casos de uso

- Experimentación académica con SFT: el modelo sirve como punto de partida para reproducir o comparar recetas de ajuste fino sobre Qwen2.5-Math-1.5B, dado que se publican las versiones de framework y el hardware utilizado.
- Generación de explicaciones matemáticas paso a paso: al derivar de un modelo especializado en matemáticas, puede emplearse para producir razonamientos intermedios en problemas aritméticos o algebraicos, siempre con verificación humana.
- Prototipado de asistentes conversacionales ligeros: con 1,5 mil millones de parámetros, cabe en GPUs de consumo y permite iterar rápidamente en entornos de desarrollo.
- Evaluación de técnicas de selección de datos: el sufijo `topk1024` sugiere un experimento de filtrado o muestreo que puede reproducirse o contrastarse frente a otras variantes del mismo autor.
- Fine-tuning posterior como base: al ser un checkpoint SFT, puede servir de inicialización para experimentos de DPO, RLHF o ajuste con instrucciones específicas.
- Docencia y demostraciones de TRL: el repositorio documenta las versiones exactas del stack, lo que facilita su uso como ejemplo en cursos o talleres sobre ajuste fino con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para los pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para inferencia, aunque se usaron para el entrenamiento (`a100-large`).
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI (el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tai-sft-qwen15b-topk1024-s0 | 1,54 B | no disponible | SFT experimental sobre Qwen2.5-Math | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Math-1.5B | 1,54 B | 32.768 tokens (segun documentacion del modelo base) | Matematicas | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun documentacion del modelo base) | Instrucciones generales | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente utilizado |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32.768 tokens (segun documentacion del modelo) | Razonamiento | MIT (segun el modelo) | Hugging Face, ampliamente utilizado |

La comparativa se basa en las características públicas de los modelos alternativos; los datos del modelo objeto de esta ficha provienen únicamente de la información disponible en su repositorio.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, los hiperparámetros y los objetivos del ajuste, lo que impide evaluar su calidad y reproducibilidad.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso ni validación por parte de la comunidad.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; la model card solo indica "licence: license" sin detallar términos.
- Idiomas soportados no documentados: se desconoce si el ajuste conserva el multilingüismo del modelo base o lo ha degradado.
- Riesgo de alucinación y de errores en razonamientos matemáticos, especialmente si el SFT se realizó sobre un dataset pequeño o poco curado.
- Posible sobreajuste al dataset de SFT, con degradación de capacidades generales del modelo base.
- El nombre `topk1024` sugiere una intervención sobre los logits o sobre los datos que no está explicada; su efecto sobre el comportamiento final es desconocido.
- No apto para producción sin una evaluación independiente y sin una licencia clara.
- El modelo base Qwen2.5-Math está orientado a matemáticas; el ajuste SFT podría haber alterado ese sesgo de forma no documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amaruzhan/tai-sft-qwen15b-topk1024-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Librería TRL: https://github.com/huggingface/trl
- Panel de entrenamiento en Trackio: https://amaruzhan-tai-lean-sft-trackio.hf.space?project=tai-lean-sft&runs=amaruzhan-1796913907&sidebar=collapsed
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
