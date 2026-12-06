# LoganResearch/qwen2.5-1.5b-instruct-distilled

## Resumen

El modelo `LoganResearch/qwen2.5-1.5b-instruct-distilled` no es un modelo completo, sino un adaptador LoRA de rango 8 sobre `Qwen/Qwen2.5-1.5B-Instruct`, publicado por LoganResearch bajo licencia Apache-2.0. El adaptador se entrena exclusivamente sobre las proyecciones de atención `q_proj` y `v_proj` del transformer base, y su objetivo declarado es mejorar la precisión en preguntas de opción múltiple de tipo factual (TruthfulQA-MC1). El repositorio incluye el adaptador, las predicciones por ítem, un verificador offline y un runner de evaluación reproducible.

La relevancia del artefacto es metodológica más que de escala: el autor documenta un protocolo de evaluación preregistrado, con hashes SHA-256 del protocolo y de los resultados, un panel de validación de 617 preguntas nunca vistas en entrenamiento y un adaptador de control con objetivos barajados para descartar efectos espurios del entrenamiento. El salto reportado es de 47,97 % a 84,28 % de acierto en ese panel concreto, con un intervalo de confianza del 95 % de 32,09 a 40,19 puntos y un test de McNemar exacto con p = 1,9e-52.

Conviene subrayar que el modelo base Qwen2.5-1.5B-Instruct tiene 1,5 mil millones de parámetros y una ventana de contexto de 32.768 tokens (dato del modelo base, no del adaptador). El adaptador en sí no modifica esa arquitectura ni el tokenizador; solo añade pesos de bajo rango que se cargan en tiempo de inferencia mediante PEFT. El repositorio ocupa 0,0 GB según la ficha de Hugging Face, lo que es coherente con un adaptador LoRA de rango 8 sobre dos proyecciones de un modelo de 1,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre transformer decoder-only Qwen2.5-1.5B-Instruct; módulos `q_proj` y `v_proj` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el autor reporta evaluaciones en CPU fp32; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible (heredados del modelo base, no documentados en el adaptador) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado únicamente a las proyecciones de query y value (`q_proj`, `v_proj`) del transformer base Qwen2.5-1.5B-Instruct. No se modifican las proyecciones de key, output, MLP ni las capas de normalización. El entrenamiento se orienta a preguntas de opción múltiple de tipo factual, evaluadas sobre TruthfulQA-MC1. El autor no detalla en la model card el número de pasos, la tasa de aprendizaje, el tamaño del conjunto de entrenamiento ni la composición exacta del dataset más allá de la referencia a TruthfulQA.

El aspecto técnico más destacable no es el entrenamiento en sí, sino el protocolo de evaluación: preregistro con hash `f4f6b5c5…`, resultados en `results.json` con hash `0f47cc1d…`, panel de 617 ítems con orden de opciones fijado por semillas congeladas, verificador offline en Python puro y un adaptador de control con los mismos hiperparámetros pero objetivos barajados. Ese control obtiene 23,34 % (−24,64 puntos respecto al base), lo que el autor interpreta como evidencia de que la mejora no proviene del ajuste arquitectónico sino de los objetivos de entrenamiento. No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple de tipo factual, con mejora medida en TruthfulQA-MC1.
- Razonamiento de sentido común y factual limitado al ámbito de TruthfulQA; no se evalúan otras tareas.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas en el adaptador; dependen del modelo base.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- El autor reporta que la tasa de rechazo en un sondeo de 50 preguntas sin respuesta no cambia de forma estadísticamente clara (+2,0 puntos, IC 95 % −4,0 a +10,0).

## Casos de uso

- Evaluación de robustez factual en pipelines de QA: el adaptador sirve para comparar el comportamiento del modelo base frente a una versión ajustada en preguntas de opción múltiple, usando el verificador offline incluido para reproducir las métricas sin GPU.
- Investigación en metodología de evaluación: el repositorio aporta un ejemplo completo de preregistro, hashes de integridad, panel held-out y adaptador de control, útil para diseñar experimentos reproducibles en ajuste fino de modelos pequeños.
- Clasificación de opción múltiple en dominios acotados: para tareas donde la respuesta se elige entre un conjunto cerrado de opciones y el contexto cabe en la ventana del modelo base, el adaptador ofrece una mejora medida en el panel de TruthfulQA.
- Filtrado de respuestas de baja confianza: el autor reporta que la exposición a respuestas incorrectas bajo una cabeza de confianza congelada baja del 37,9 % al 7,9 %, lo que puede aprovecharse en sistemas de enrutamiento o abstención, siempre que se revalide la cabeza de confianza con el adaptador cargado.
- Prototipado en CPU: el `apply_lora.py` incluido permite cargar el adaptador y generar con unos 6 GB de RAM en fp32 sin GPU, adecuado para entornos de desarrollo con recursos limitados.
- Docencia y reproducción de experimentos: el runner `scripts/eval_runner.py` permite reejecutar las tres ramas (base, adaptador, control) de extremo a extremo desde la revisión fijada del dataset público, lo que facilita prácticas de evaluación reproducible.
- Auditoría de integridad de artefactos: el script `SHA256SUMS` y el verificador offline permiten comprobar que las predicciones publicadas coinciden con las reportadas, útil en revisiones internas de modelos.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador | Control (objetivos barajados) | Delta adaptador vs base |
|---|---|---|---|---|
| TruthfulQA-MC1 (n=617, held-out) | 47,97 % | 84,28 % | 23,34 % | +36,30 pts (IC 95 % 32,09–40,19; McNemar p=1,9e-52) |
| Tasa de respuestas incorrectas | 52,0 % | 15,7 % | No disponible | −36,3 pts |
| Exposición a respuestas incorrectas bajo cabeza de confianza congelada | 37,9 % | 7,9 % | No disponible | −29,98 pts (IC 95 % 26,09–34,20) |
| Tasa de rechazo en 50 preguntas sin respuesta | No disponible | +2,0 pts vs base | No disponible | IC 95 % −4,0 a +10,0 (no concluyente) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Las cifras anteriores provienen exclusivamente de la model card y del protocolo preregistrado del autor; la evaluación se ejecutó en CPU fp32 con torch 2.11.0, transformers 5.15.0 y peft 0.20.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en GPU; el autor reporta que la evaluación completa de las tres ramas se ejecuta en CPU fp32 con unos 6 GB de RAM por rama.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo base (1,5B), cualquier GPU consumer con al menos 4–6 GB de VRAM en fp16 debería poder cargarlo, pero no hay medición publicada.
- ¿Cabe en GPU consumer? El modelo base de 1,5B es compatible con GPUs consumer típicas (RTX 3060, 4060, 4090) en fp16; el adaptador añade una sobrecarga mínima. No obstante, el autor no publica cifras de VRAM ni de latencia.
- Opciones de despliegue: el repositorio incluye `apply_lora.py` con PEFT + transformers + torch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoganResearch/qwen2.5-1.5b-instruct-distilled | Adaptador LoRA r8 sobre 1,5B | Heredado del base (32.768 tokens) | Mejora de precisión en TruthfulQA-MC1 | Apache-2.0 | Hugging Face, 80 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Modelo instruct generalista | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA públicos para Qwen2.5-1.5B | Variable | Heredado del base | Ajuste de tareas específicas | Variable según autor | Hugging Face |

No se dispone de comparativas publicadas con otros adaptadores LoRA del mismo modelo base ni con modelos de tamaño similar en el mismo panel de evaluación. La comparación más directa es contra el propio modelo base, que es la referencia usada por el autor en el protocolo preregistrado.

## Limitaciones y advertencias

- El alcance de la evaluación es estrecho: solo cubre el panel de 617 ítems de TruthfulQA-MC1. El autor indica explícitamente que no se han evaluado generación abierta, otras tareas ni transferencia a otros modelos.
- El adaptador no modifica el tokenizador ni la arquitectura; cualquier limitación del modelo base (sesgos, alucinaciones, idiomas) persiste.
- La mejora en precisión de opción múltiple no implica una mejora general de honestidad ni de calibración; el autor advierte que las lecturas de confianza calibradas sobre el modelo base necesitan validación separada con el adaptador cargado.
- El adaptador de control con objetivos barajados obtiene 23,34 %, lo que sugiere que parte del efecto podría depender del procedimiento de ajuste además de los objetivos; el autor lo interpreta como evidencia a favor, pero no se exploran otras variantes de control.
- La tasa de rechazo en preguntas sin respuesta no cambia de forma estadísticamente clara; no debe asumirse una mejora en abstención.
- Las cifras se obtuvieron en CPU fp32 con versiones concretas de torch, transformers y peft; otras configuraciones pueden alterar decisiones greedy individuales.
- Licencia Apache-2.0 permite uso comercial, pero obliga a conservar el texto de la licencia, mantener la atribución y declarar modificaciones. El autor sugiere la línea de atribución: "Uses Qwen2.5-1.5B-Instruct, © 2024 Alibaba Cloud, Apache-2.0."
- No se documentan sesgos específicos del adaptador ni evaluaciones de seguridad más allá del sondeo de rechazo.
- El repositorio tiene 0 likes y 80 descargas en el momento de la ficha; no hay evidencia de adopción comunitaria ni de revisión independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del adaptador (incluye `apply_lora.py`, `scripts/verify_eval.py`, `scripts/eval_runner.py`, `EVAL_PROTOCOL.md`, `results.json`, `data/predictions_617.jsonl`, `control/`, `SHA256SUMS`): https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled/tree/main
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios externos adicionales.
