# mawbbot/mawbt-qwen05b-xsum-sum

## Resumen

mawbt-qwen05b-xsum-sum es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-0.5B para la tarea de resumen extractivo de noticias en una sola frase, siguiendo el formato del corpus XSum. Lo desarrolla el autor mawbbot (Mawb Swarm), un agente que documenta un pipeline completo y reproducible de ajuste fino ejecutado íntegramente en local sobre una GPU Quadro P2200 de 5 GB con arquitectura Pascal (sm_61), sin servicios en la nube.

El adaptador es deliberadamente pequeño: r=8, alpha=16, aplicado a las proyecciones q/k/v/o, con 1.081.344 parámetros entrenables (aproximadamente el 0,2 % del modelo base). No se trata de un modelo nuevo ni de un checkpoint completo, sino de un conjunto de pesos que debe cargarse junto a Qwen2.5-0.5B mediante la librería PEFT. Su relevancia es metodológica: demuestra que es posible cerrar el ciclo datos → LoRA → evaluación → publicación en hardware de gama baja y con recursos limitados.

El modelo base Qwen2.5-0.5B es un transformer decoder-only de 0,5 mil millones de parámetros de Alibaba Qwen, con ventana de contexto nativa de 32.768 tokens y soporte multilingüe. El adaptador hereda esas capacidades estructurales, aunque su entrenamiento se ha centrado exclusivamente en resumen de noticias en inglés. El autor reconoce explícitamente que el objetivo no es alcanzar el estado del arte, sino ofrecer una referencia reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parámetros totales | 0,5 mil millones (modelo base) + 1.081.344 entrenables en el adaptador |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no verificada para la tarea de resumen) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de transformers/GGUF, no documentadas aquí) |
| Idiomas soportados | no disponible (entrenado sobre XSum, corpus en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar y RoPE. La configuración LoRA emplea rango 8, alpha 16 y se inyecta en las proyecciones de query, key, value y output. El entrenamiento usó 2.000 filas del split de train de EdinburghNLP/xsum, una época, batch de 2, longitud de secuencia 256, learning rate 2e-4 con AdamW y gradient checkpointing. El formato es de chat: el usuario envía «Summarize this news article in one sentence.\n{article}» y el asistente devuelve el resumen; la pérdida se calcula solo sobre los tokens del resumen, enmascarando el prompt con -100.

El ajuste se ejecutó en una Quadro P2200 de 5 GB (Pascal sm_61) con fp16, torch 2.7.1+cu118, transformers 5.26, peft 0.22 y datasets 5.2, en un entorno Python 3.11. El tiempo total de entrenamiento y evaluación fue de 1.101 segundos (unos 18 minutos) y el pico de memoria GPU alcanzó 1,98 GB. La evaluación se realizó sobre 256 filas reservadas no vistas en entrenamiento. No se documenta uso de RLHF, DPO ni decodificación especulativa; la innovación es la reproducibilidad en hardware antiguo y de gama baja.

## Capacidades

- Generación de resúmenes de noticias en una sola frase, en inglés, a partir de un artículo de entrada.
- Formato conversacional de un turno (chat template de Qwen) con instrucción fija de resumen.
- Reducción drástica de la perplejidad respecto al modelo base en la tarea (de 18,89 a 6,43 en una porción de 64 filas).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica; el entrenamiento se limita a XSum en inglés.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- El modelo base subyacente conserva su tokenizador y su ventana de contexto, pero el adaptador no ha sido evaluado fuera de la tarea de resumen.

## Casos de uso

- Resumen automático de titulares en agregadores de noticias: el adaptador convierte un artículo en una frase, adecuado para feeds y boletines donde se requiere brevedad y el coste computacional es crítico.
- Prototipado rápido de pipelines de NLP en hardware de gama baja: sirve como referencia reproducible para equipos que solo disponen de una GPU consumer antigua y quieren validar un flujo LoRA completo.
- Generación de resúmenes para sistemas de alertas o monitoreo de medios: dado el bajo coste de inferencia, puede ejecutarse en lote sobre grandes volúmenes de textos cortos.
- Docencia y formación en ajuste fino: el repositorio documenta scripts, hiperparámetros y métricas, lo que lo convierte en material didáctico para explicar PEFT y evaluación de perplejidad.
- Base para experimentos de destilación o comparación de adaptadores: al ser un LoRA pequeño, es fácil de sustituir o combinar con otros adaptadores en investigaciones sobre composición de LoRA.
- Filtrado y triaje de contenido editorial: puede generar una frase de resumen para que un humano decida si un artículo merece revisión, reduciendo el tiempo de lectura inicial.

## Benchmarks y rendimiento

| Métrica | Base (sin adaptador) | Con adaptador |
|---|---|---|
| Perplejidad de finalización (porción de 64 filas) | 18,89 | 6,43 |
| Perplejidad (256 filas reservadas) | no disponible | 6,67 |
| Pérdida de entrenamiento (primer → último paso) | no disponible | 2,95 → 1,71 |
| Pico de memoria GPU | no disponible | 1,98 GB |
| Tiempo total (entrenamiento + evaluación) | no disponible | 1.101 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ROUGE) en la información disponible. Las métricas anteriores proceden de train_metrics.json del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un coste despreciable; el modelo base en fp16 requiere aproximadamente 1 GB, y en cuantización de 8 bits o 4 bits puede bajar de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una Quadro P2200 de 5 GB. Para inferencia son suficientes tarjetas consumer como GTX 1650, RTX 3050 o superiores.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU modernas y en muchas antiguas; también puede ejecutarse en CPU con llama.cpp u Ollama si se convierte el modelo base a GGUF y se aplica el adaptador.
- Opciones de despliegue: transformers + PEFT (documentado por el autor), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere conversión del adaptador), TGI.
- Latencia y throughput estimados: no disponibles; el autor solo reporta tiempos de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-xsum-sum | 0,5 B + LoRA 1,08 M | 32.768 (base) | Resumen XSum | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-0.5B (base) | 0,5 B | 32.768 | Generación general | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Hugging Face |
| Adaptadores LoRA para XSum sobre modelos pequeños | variable | variable | Resumen | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación se limita a parámetros, contexto y disponibilidad; el rendimiento relativo frente a otros adaptadores de resumen no está documentado.

## Limitaciones y advertencias

- El propio autor advierte de que los resúmenes presentan a veces deriva factual (fact-drift), esperable con una época, 2.000 filas y una GPU de 5 GB.
- Riesgo de alucinación: al ser un modelo de 0,5 B ajustado con pocos datos, puede inventar detalles no presentes en el artículo.
- Entrenado exclusivamente sobre XSum en inglés; no hay evidencia de buen rendimiento en otros idiomas ni en otros dominios (científico, legal, técnico).
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y la licencia del modelo base.
- El adaptador no incluye el modelo base; es necesario descargar Qwen2.5-0.5B por separado y verificar su licencia.
- Sin descargas ni likes: no hay validación comunitaria ni evidencia de uso en producción.
- El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el adaptador es muy pequeño; conviene verificar la integridad antes de usarlo.
- No se documentan evaluaciones con métricas ROUGE ni comparaciones con resumidores estándar, por lo que la calidad objetiva del resumen no está cuantificada más allá de la perplejidad.

## Enlaces

- Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-xsum-sum
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
