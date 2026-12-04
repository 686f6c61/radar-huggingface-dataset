# jaydeepb/pythia-1.4b-wildchat-run2

## Resumen

pythia-1.4b-wildchat-run2 es un ajuste fino (fine-tuning) del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar como parte del articulo "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo de proposito general, sino un artefacto de investigacion disenado especificamente para estudiar la memorizacion de datos de entrenamiento: el autor lo entrena sobre una muestra de un millon de secuencias de WildChat y lo utiliza como sujeto de prueba para validar un clasificador que predice que secuencias memorizara el modelo antes de entrenarlo.

El modelo conserva la arquitectura GPT-NeoX del Pythia original, con 1.414.647.808 parametros y una ventana de contexto nativa de 2048 tokens. La relevancia actual reside en su uso como banco de pruebas para medir riesgos de privacidad y fuga de datos en LLM: si un modelo de este tipo reproduce literalmente conversaciones de WildChat, demuestra que el ajuste fino sobre datos reales de usuarios puede exponer informacion sensible. Este Run 2 se entrena sobre una muestra distinta a la del Run 1, lo que permite comprobar si el clasificador entrenado con el primero generaliza al segundo.

El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors, y esta etiquetado explicitamente con el tag "memorization". No debe confundirse con un asistente conversacional: su proposito es servir de objeto de estudio en experimentos controlados de memorizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (heredada de Pythia-1.4b); el fine-tuning se realizo con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo transformers estandar es compatible con las cuantizaciones habituales (8-bit, 4-bit) via bibliotecas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-1.4b, un transformer decoder-only de la familia GPT-NeoX con 1.400 millones de parametros, atencion causal estandar y contexto de 2048 tokens. El ajuste fino se realizo durante una sola epoca sobre una muestra de un millon de secuencias de WildChat truncadas o construidas a longitud 128, con tasa de aprendizaje 5e-5 y programacion coseno. No se menciona en la model card el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo del entrenamiento es puramente experimental, orientado a inducir memorizacion medible.

La innovacion tecnica no esta en el modelo en si, sino en el marco experimental que lo rodea: el articulo propone un clasificador que, a partir de las secuencias de entrenamiento, predice cuales seran memorizadas por el modelo resultante. Este Run 2 se entrena sobre una muestra distinta de la del Run 1 precisamente para evaluar la transferibilidad de dicho clasificador. No se documentan en la informacion disponible innovaciones como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base Pythia-1.4b.
- Reproduccion (memorizacion) de secuencias de WildChat vistas durante el ajuste fino, que es el fenomeno que el modelo esta disenado a exhibir.
- Ajuste fino sobre datos conversacionales reales de usuarios, lo que le permite imitar el estilo de las conversaciones de WildChat.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion de datos: el modelo sirve como sujeto experimental para medir que fraccion de las secuencias de entrenamiento se reproduce literalmente, comparando la salida del modelo con el corpus original.
- Validacion de clasificadores de memorizacion: al ser un Run 2 entrenado sobre una muestra distinta, permite comprobar si un clasificador entrenado con el Run 1 predice correctamente las secuencias memorizadas por este modelo.
- Estudios de privacidad y fuga de informacion: analizar si conversaciones reales de WildChat (potencialmente con datos personales) pueden extraerse del modelo mediante ataques de extraccion de datos.
- Evaluacion de mitigaciones: aplicar tecnicas de desaprendizaje (unlearning), deduplicacion o filtrado de datos y medir su efecto sobre la tasa de memorizacion de este modelo de referencia.
- Docencia en cursos de seguridad de LLM: usar un modelo pequeno (1.4B) y de licencia permisiva para demostrar empiricamente el riesgo de memorizacion en ajustes finos.
- Reproducibilidad de articulos academicos: replicar los experimentos del paper de Borkar et al. con exactamente los mismos pesos publicados, sin necesidad de reentrenar.
- Baseline en experimentos comparativos: servir como punto de referencia controlado frente a otros ajustes finos de Pythia sobre WildChat (por ejemplo, el Run 1) para aislar el efecto de la muestra de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni tasas cuantitativas de memorizacion para este modelo concreto; el articulo asociado (arXiv 2611.38437) es la fuente donde deberian consultarse dichos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2.8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para secuencias cortas.
- VRAM estimada en cuantizacion 8-bit: alrededor de 1.5 GB de pesos; en 4-bit, alrededor de 0.8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100). Cabe holgadamente en GPU de consumo.
- Despliegue: compatible con transformers, text-generation-inference (el tag endpoints_compatible lo indica), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera un throughput alto en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythia-1.4b-wildchat-run2 | 1.41B | 2048 | Estudio de memorizacion tras fine-tuning | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1.41B | 2048 | Modelo base de investigacion | Apache 2.0 | Hugging Face |
| pythia-1.4b-wildchat-run1 | no disponible | no disponible | Run 1 del mismo estudio | no disponible | Referenciado en el paper |
| Modelos de ~1.4B de proposito general (p. ej. Qwen, Llama) | ~1-2B | variable | Asistente general | variable | Hugging Face |

La comparacion relevante es con el modelo base y con el Run 1 del mismo estudio; frente a modelos de proposito general de tamano similar, este modelo no compite en calidad conversacional sino en utilidad como objeto de investigacion. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para memorizar y puede reproducir literalmente contenido de WildChat, incluyendo posibles datos personales o sensibles de usuarios reales; no debe desplegarse en produccion.
- No es un asistente alineado: no ha pasado por RLHF ni DPO, por lo que puede generar contenido inapropiado, sesgado o factualmente incorrecto.
- Riesgo elevado de alucinacion y de completar secuencias con texto memorizado fuera de contexto.
- El fine-tuning se realizo con secuencias de 128 tokens, muy por debajo del contexto nativo de 2048; el comportamiento en contextos largos no esta documentado.
- Idiomas soportados no especificados; el modelo base Pythia esta entrenado principalmente en ingles.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el contenido memorizado de WildChat puede estar sujeto a restricciones de privacidad y proteccion de datos que prevalecen sobre la licencia del modelo.
- No apto para atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion orientada a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-wildchat-run2
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Paper: https://arxiv.org/abs/2611.38437
