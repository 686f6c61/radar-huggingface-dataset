# joamCriff123/zils-mini-m1117b

## Resumen

zils-mini-m1117b es un modelo derivado de Qwen/Qwen3.5-4B, publicado en Hugging Face por el usuario joamCriff123 el 19 de noviembre de 2026 y actualizado el 20 de diciembre del mismo año. El repositorio contiene alrededor de 4.539 millones de parametros en pesos completos y ocupa 9,1 GB, lo que encaja con un checkpoint de precision bf16/fp16 sin cuantizar. La model card publicada es practicamente vacia: solo declara la licencia Apache 2.0 y no aporta informacion sobre el proceso de ajuste, los datos utilizados ni capacidades especificas.

Su relevancia actual es limitada pero de interes tecnico: se trata de un ajuste comunitario sobre una arquitectura de 4B con etiqueta `feature-extraction`, lo que sugiere un uso orientado a extraccion de representaciones o embeddings en lugar de generacion conversacional. Los metadatos del Hub indican la clase de modelo `transformers` y entrenamiento en la region `us`, ademas de un volumen de descargas muy bajo (18) y cero likes, senales de un proyecto experimental o incipiente.

Dado que la model card no documenta nada mas alla de la licencia, todas las afirmaciones sobre el ajuste concreto deben considerarse no verificadas. La ficha describe la informacion disponible en el Hub y las caracteristicas heredadas del modelo base declarado, marcando explicitamente como "no disponible" cualquier dato que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (heredada de Qwen/Qwen3.5-4B; detalles especificos del ajuste no disponibles) |
| Parametros totales | 4.539.265.536 (metadatos de pesos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No publicados en el repositorio; pesables en formato safetensors (precio bf16/fp16 compatible con cuantizacion posterior a GGUF, int4, int8 mediante herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Libreria | transformers |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Region de entrenamiento | us |
| Fecha de creacion | 2026-11-19 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base declarado Qwen/Qwen3.5-4B, un transformer decoder-only denso de aproximadamente 4,5 mil millones de parametros. No se dispone de informacion en el repositorio sobre si el ajuste ha modificado la configuracion de atencion, el tokenizer o la cabecera de salida; el pipeline declarado (`feature-extraction`) sugiere que el checkpoint produce embeddings o representaciones ocultas, aunque el tamaño de los pesos coincide con el de un modelo de lenguaje completo.

No hay datos publicados sobre corpus de entrenamiento, numero de tokens procesados, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) ni hiperparametros de ajuste. Tampoco se documentan innovaciones tecnicas propias de este checkpoint. Cualquier afirmacion sobre la fase de ajuste seria especulativa y no se incluye.

## Capacidades

- Extraccion de caracteristicas y representaciones vectoriales: el pipeline declarado es `feature-extraction`, por lo que el uso esperado es generar embeddings a partir de texto.
- Generacion de texto: al derivar de un modelo de lenguaje de 4B, el checkpoint conserva previsiblemente las capacidades del base, pero no estan documentadas en la model card.
- Razonamiento, codigo y matematicas: no disponible (capacidades heredadas del modelo base, no verificadas para este ajuste).
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible, el campo de idiomas del Hub esta vacio.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible. No se declara ninguna.

## Casos de uso

- Busqueda semantica y recuperacion de informacion: al declarar `feature-extraction`, el modelo puede emplearse para generar embeddings de documentos y consultas en un indice vectorial, con la salvedad de que no se ha publicado ninguna evaluacion de calidad de recuperacion.
- Sistemas de recomendacion basados en texto: los embeddings del modelo permiten calcular similitud entre descripciones de productos, articulos o perfiles de usuario en pipelines de ranking.
- Clustering y analisis de duplicados: las representaciones de un modelo de 4B permiten agrupar textos por similitud semantica en tareas de deduplicacion de corpus o exploracion de datasets.
- Clasificacion por etiquetado de capa congelada: con los pesos en safetensors y compatibilidad `transformers`, se puede congelar el backbone y entrenar una cabeza ligera para clasificacion de sentimiento o tematica, siempre que los resultados se validen por falta de benchmarks.
- Filtrado toxicologico o de moderacion: entrenando clasificadores sobre embeddings, aunque no hay datos sobre sesgos o robustez del checkpoint.
- Prototipado de generacion local en GPU de consumo: al cargar los pesos en cuantizacion int8 o int4 mediante herramientas externas (llama.cpp, bitsandbytes), el modelo de 4B puede servir como experimento de chat o resumen en una RTX 3090/4090, con la advertencia de que la model card no documenta comportamiento generativo alguno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni de ninguna evaluacion de recuperacion o embeddings, y el repositorio no declara ninguna metrica de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original: aproximadamente 9-10 GB en bf16/fp16 (4,539 mil millones de parametros a 2 bytes por parametro, mas overhead de activaciones y cache KV).
- VRAM estimada con cuantizacion int8: en torno a 4,5-5 GB.
- VRAM estimada con cuantizacion int4 (GGUF Q4_K_M o similar): aproximadamente 2,5-3 GB, siempre que la longitud de contexto no sea muy alta.
- GPUs recomendadas: A100 40GB u H100 para lote grande y contexto extendido; RTX 4090, RTX 3090, RTX 4080 o A10G para inferencia en bf16 con lotes pequenos.
- GPU de consumo: cabe en RTX 4090/4080/3090 en bf16 sin problemas de VRAM; en GPU con 6-8 GB solo via cuantizacion int4/int8 o proceso por capas.
- Opciones de despliegue: `transformers` es la libreria declarada y el formato nativo es safetensors; vLLM y TGI para servicio en GPU; llama.cpp y Ollama mediante conversion a GGUF; bitsandbytes para carga cuantizada en memoria.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zils-mini-m1117b | 4.539 M | No disponible | Apache 2.0 | safetensors | Derivado de Qwen3.5-4B, pipeline feature-extraction |
| Qwen/Qwen3.5-4B | 4B aprox. | No disponible en esta ficha | No disponible en esta ficha | safetensors | Modelo base declarado |
| Otros modelos de 4B tipo Llama-3.2-3B o Qwen2.5-3B | 3-4B | 128K en algunos casos | Licencias variadas (Llama community, Apache 2.0) | safetensors, GGUF | Alternativas de tamano comparable en el ecosistema |

No hay datos de rendimiento comparativo en la informacion disponible, por lo que la tabla solo puede contrastar aspectos estructurales y de licencia, no calidad.

## Limitaciones y advertencias

- La model card no documenta el proceso de ajuste ni los datos empleados, por lo que no se puede verificar que el checkpoint se comporte como el modelo base.
- Riesgo alto de alucinacion en tareas generativas: no hay evaluaciones de fidelidad ni de factualidad.
- Sesgos conocidos: no disponibles. Al no publicarse composicion del dataset, no se puede evaluar la aparicion de sesgos por idioma, genero o procedencia.
- Soporte de idiomas: el campo de idiomas del Hub esta vacio; no se garantiza cobertura de castellano ni de otros idiomas.
- Contexto: la longitud de contexto del modelo es "no disponible" y puede ser distinta de la del modelo base si el ajuste cambio `max_position_embeddings`.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero la ausencia de documentacion sobre el modelo base y sus condiciones adicionales debe verificarse directamente en el repositorio de Qwen/Qwen3.5-4B antes de desplegar.
- Uso en produccion: desaconsejado sin una evaluacion interna previa, dado que el pipeline declarado (`feature-extraction`) puede indicar que el checkpoint no esta afinado para generacion instruccional.
- Volumen de adopcion minimo (18 descargas, 0 likes): no hay una comunidad que haya reportado fallos o verificado el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-mini-m1117b
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
