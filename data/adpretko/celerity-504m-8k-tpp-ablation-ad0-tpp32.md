# adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp32

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de 504 millones de parametros con una ventana de contexto maxima de 8192 tokens, pensado para experimentacion en entornos de entrenamiento de alta eficiencia sobre hardware Cerebras (CSX). El identificador del repositorio indica que forma parte de una ablacion sobre tokens por parametro (TPP), en concreto el experimento `ad0_ild_tpp32`.

El modelo emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que condiciona su comportamiento en secuencias largas. El entrenamiento consumio aproximadamente 16.097 millones de tokens sobre un pool de CommonPile aumentado y barajado globalmente de 103.000 millones de tokens. La tasa de aprendizaje pico fue de 0.15 con un batch global de 80 y 24.563 pasos de entrenamiento distribuidos en 2 sistemas CSX.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion derivado de una ablacion, no de un modelo orientado a produccion. El repositorio no declara licencia, idiomas soportados ni pipeline, y no cuenta con descargas ni interacciones. Su interes principal radica en reproducir o comparar resultados de la ablacion de TPP y en estudiar el efecto del dropout de atencion con programacion lineal por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (familia Celerity, Cerebras) |
| Parametros totales | 504 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), requiere `trust_remote_code=True` y codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 504 millones de parametros con embeddings posicionales de tipo ALiBi y longitud maxima de secuencia de 8192 tokens. El entrenamiento se realizo sobre 2 sistemas CSX de Cerebras con el runtime `cbcore 2.6.0`, acumulando 24.563 pasos y 16.097.607.680 tokens. La configuracion incluye weight decay de 0.001967396492316799, un valor de tau_ema de 0.13795436292484553 y una tasa de aprendizaje pico de 0.15 con batch global de 80.

El experimento `ad0_ild_tpp32` corresponde a una ablacion de tokens por parametro nominal de 32, con un endpoint de dropout de atencion de 0. El autor aclara de forma explicita que las tasas de dropout de atencion distintas de cero en esta familia son extremos de una programacion de dropout lineal dependiente de la capa, no probabilidades uniformes. El dropout se desactiva durante la evaluacion ordinaria con `model.eval()`. El dataset de entrenamiento es CommonPile, aumentado con un pool TPP de 103.000 millones de tokens barajado globalmente, con posible repeticion limitada para Pressbooks. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva sobre secuencias de hasta 8192 tokens.
- Modelado de lenguaje de proposito general entrenado sobre CommonPile (corpus diverso de contenido publico).
- Capacidad multilingue: no documentada; no disponible.
- Tool calling o function calling: no documentado; no disponible.
- Soporte de agentes o razonamiento multi-paso: no documentado; no disponible.
- Modo thinking, vision o audio: no disponible.
- Uso previsto como checkpoint de investigacion para ablaciones de TPP y estudios de dropout de atencion.

## Casos de uso

- Reproduccion de ablaciones de tokens por parametro: el checkpoint permite comparar el efecto de TPP=32 frente a otros valores del mismo barrido experimental, cargandolo con `trust_remote_code=True` y evaluando sobre un conjunto fijo de validacion.
- Estudio del dropout de atencion por capas: al ser el endpoint `ad0` de una programacion lineal, sirve como referencia base para medir el impacto de tasas de dropout no uniformes en la calidad del modelo.
- Investigacion sobre embeddings ALiBi: util para analizar el comportamiento de la atencion en secuencias cercanas a los 8192 tokens frente a modelos con RoPE, en tareas de perplexity por posicion.
- Generacion de texto de dominio general en entornos de laboratorio: con 504 millones de parametros cabe en GPUs de consumo para prototipos de generacion y completado, siempre que se asuma la ausencia de garantias de calidad de produccion.
- Baseline en pipelines de evaluacion interna: sirve como punto de comparacion de bajo coste para modelos mas grandes en tareas de lenguaje estandar (perplexity, clasificacion por embedding, etc.).
- Experimentos de eficiencia de entrenamiento en Cerebras: el checkpoint documenta la procedencia exacta (runtime, pasos, batch, LR), lo que facilita replicar configuraciones en CSX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2 GB solo para pesos, mas memoria de activaciones y cache KV para 8192 tokens.
- VRAM estimada en bf16/fp16: alrededor de 1 GB para pesos; el repositorio ocupa 1.0 GB, coherente con este orden de magnitud.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en bf16 con contexto moderado; A100 o H100 no son necesarias por tamano, pero pueden emplearse para evaluaciones por lotes.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 12 GB, RTX 4070 o superiores, con margen para contexto largo.
- Opciones de despliegue: al requerir `trust_remote_code=True` y `custom_code`, la carga directa con vLLM, llama.cpp u Ollama no esta garantizada; el camino documentado es PyTorch con el codigo personalizado del repositorio. La conversion a GGUF no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | 504 M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` | Checkpoint de ablacion, sin benchmarks publicados |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | Amplia, con versiones de entrenamiento intermedias | Suite de investigacion con evaluaciones publicadas |
| GPT-2 0.5B (large) | 774 M | 1024 | MIT | Muy extendida | Referencia historica, sin ALiBi |
| Cerebras GPT-2 590M | 590 M | 1024 | no disponible en la informacion | Hugging Face | Familia Cerebras previa, sin contexto de 8K |

La comparacion con benchmarks no es posible porque el modelo no publica resultados; las alternativas se incluyen por rango de parametros y proposito de investigacion.

## Limitaciones y advertencias

- Modelo de investigacion derivado de una ablacion: no hay evidencia de evaluacion de calidad, seguridad ni alineacion.
- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue.
- Sin datos de benchmarks, idiomas ni sesgos: no es posible caracterizar su comportamiento fuera del corpus CommonPile.
- Riesgo de alucinacion inherente a un modelo de 504 M entrenado con 16.000 millones de tokens; la calidad esperada es la de un modelo pequeno de proposito general.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.
- El dropout de atencion esta desactivado en evaluacion con `model.eval()`; usar el modelo en modo entrenamiento por error alteraria las salidas.
- Contexto maximo de 8192 tokens con ALiBi: el rendimiento mas alla de esa longitud no esta soportado.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp32
- Repositorio del autor en Hugging Face: https://huggingface.co/adpretko
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
