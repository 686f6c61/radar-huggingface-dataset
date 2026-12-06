# Kausp11/standard-dclm-1.4b

## Resumen

Standard 1.4B (DCLM-Edu) es un modelo de lenguaje base de tipo decoder-only desarrollado por Kausp11 (Kaustubh Ponkshe y colaboradores, con la participacion de Colin Raffel y Martin Jaggi en la publicacion asociada). Se trata del modelo de control del proyecto QueryLM: un artefacto de investigacion disenado para medir, por comparacion, que aporta el preentrenamiento con bloques de busqueda integrados en el texto. Este modelo se entrena exclusivamente con texto plano de DCLM-Edu, sin bloques de busqueda, consumiendo el mismo presupuesto de computo que su gemelo QueryLM.

La arquitectura sigue el estilo de nanochat: 24 capas, anchura de 2.048, 16 cabezas de atencion, feed-forward de 8.192 y una ventana de contexto de 4.095 tokens. El modelo reporta 1.409,6 millones de parametros, aunque el repositorio almacena 2.619,1 millones en safetensors al incluir embeddings de valor adicionales. Se entreno desde cero durante 41.936 actualizaciones, equivalentes a 44.000 millones de tokens y 4,51e20 FLOPs en bf16.

Su relevancia es metodologica: sirve como linea base para estudiar el preentrenamiento aumentado con busqueda, una linea de investigacion que busca integrar la recuperacion de informacion en el propio preentrenamiento en lugar de anadirla como modulo externo. No es un modelo orientado a producto, sino una pieza de comparacion experimental con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanochat (24 capas, anchura 2.048, 16 cabezas, FFN 8.192, head dim 128) |
| Parametros totales | 1.409,6 M reportados; 2.619,1 M almacenados (incluye embeddings de valor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion multi-cabeza convencional, sin mecanismos de atencion lineal ni arquitecturas hibridas. La innovacion arquitectonica mas destacable respecto a un transformer estandar es la inclusion de embeddings de valor (value embeddings), que explican la diferencia entre los parametros reportados y los realmente almacenados en disco. El codigo de modelado (`modeling_nanochat.py`) esta adaptado del proyecto nanochat de Andrej Karpathy (commit upstream `92d63d4`) y requiere `trust_remote_code=True` para cargarse con transformers.

El entrenamiento se realizo desde cero sobre DCLM-Edu como texto plano, sin bloques de busqueda ni anotacion alguna. Se usaron 41.936 actualizaciones con batches de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualizacion), sumando 44.000 millones de tokens y 4,51e20 FLOPs en bf16. El optimizador combina Muon para los pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con 40 pasos de warmup, fase constante y decaimiento lineal hasta el 5% del pico. El tokenizador es el de SmolLM2 ampliado con cuatro tokens de busqueda (vocabulario de 49.156), aunque este modelo nunca los vio durante el entrenamiento.

## Capacidades

- Generacion de texto por continuacion: el modelo completa secuencias de texto plano sin formato de chat.
- Razonamiento basico y respuesta a preguntas en formato few-shot: la model card demuestra que con ejemplos previos responde correctamente a preguntas factuales (por ejemplo, capital de Australia).
- Capacidad de seguir el formato de ejemplos proporcionados en el prompt (in-context learning basico).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna; no dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Linea base experimental para investigacion en preentrenamiento aumentado con busqueda: se usa junto a QueryLM para cuantificar el efecto de los bloques de busqueda en el preentrenamiento, ya que ambos comparten arquitectura y presupuesto de computo.
- Evaluacion de tecnicas de recuperacion en LLM: sirve como control en experimentos que comparan preentrenamiento con y sin recuperacion integrada.
- Reproduccion de experimentos academicos: los hashes SHA-256 de los dos shards y la provenance detallada permiten reproducir exactamente el checkpoint publicado.
- Estudio de arquitecturas nanochat: util para analizar el comportamiento de los embeddings de valor y su impacto en el rendimiento frente a transformers convencionales del mismo tamano.
- Generacion de texto de continuacion en investigacion linguistica: para analizar distribuciones de texto en ingles sobre dominios de DCLM-Edu.
- Pruebas de infraestructura de inferencia: modelo pequeno (5,2 GB en bf16) adecuado para validar pipelines de carga con `trust_remote_code`, cuantizacion y despliegue en entornos de investigacion.
- Docencia y formacion: ejemplo de modelo base de 1.4B con documentacion completa de entrenamiento para ilustrar el ciclo completo de preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion se anadiran mas adelante.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,2 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de secuencia).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,6-3 GB; en 4 bits, alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutarlo en bf16; para despliegue en produccion, A100 o H100 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); llama.cpp, Ollama, vLLM y TGI no estan confirmados para esta arquitectura custom.
- Latencia y throughput estimados: no disponibles. La model card incluye una ejecucion en CPU en bf16 que genera 16 tokens, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Standard 1.4B (DCLM-Edu) | 1.409,6 M (2.619,1 M almacenados) | 4.095 | Apache-2.0 | Modelo de control, solo ingles, sin benchmarks publicados |
| Kausp11/querylm-dclm-1.4b | misma arquitectura y computo | 4.095 | no disponible en la informacion | Modelo gemelo con preentrenamiento en bloques de busqueda |
| SmolLM2 (referencia de tokenizador) | no disponible en la informacion | no disponible | no disponible | Solo se cita como base del tokenizador |
| nanochat (referencia de codigo) | no disponible en la informacion | no disponible | MIT (codigo) | Proyecto upstream del que se adapta `modeling_nanochat.py` |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un producto: no ha recibido entrenamiento de seguridad ni de rechazo, y puede afirmar falsedades con fluidez.
- Modelo base sin formato de chat: solo continua texto; no responde a instrucciones conversacionales sin ejemplos few-shot.
- Solo entrenado en ingles (texto web de DCLM-Edu); el rendimiento en otros idiomas no esta garantizado.
- Ventana de contexto limitada a 4.095 tokens, muy inferior a la de modelos contemporaneos.
- No se han publicado resultados de benchmarks, por lo que su calidad real es desconocida mas alla de los ejemplos de la model card.
- La carga requiere `trust_remote_code=True`, lo que ejecuta Python del repositorio (`modeling_nanochat.py`); se recomienda fijar una revision concreta y revisar el codigo antes de cargarlo.
- Riesgo de alucinacion elevado por tratarse de un modelo base pequeno entrenado solo con 44.000 millones de tokens.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta disenado ni validado para produccion; el texto de entrenamiento DCLM-Edu es CC-BY-4.0 y el codigo adaptado de nanochat es MIT.
- Sesgos: no documentados en la informacion disponible, pero esperables en un modelo entrenado sobre texto web en ingles sin filtrado adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/standard-dclm-1.4b
- Modelo gemelo QueryLM: https://huggingface.co/Kausp11/querylm-dclm-1.4b
- Version con fine-tuning conversacional: https://huggingface.co/Kausp11/standard-dclm-1.4b-sft-search
- Publicacion anterior con los mismos pesos: https://huggingface.co/Kausp11/searchlm-dclm_nc-baseline_d24_cm44
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Paper: https://arxiv.org/abs/2611.26809
- Pagina del proyecto: https://kaustubhp11.github.io/querylm/
