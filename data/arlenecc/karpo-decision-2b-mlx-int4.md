# arlenecc/karpo-decision-2B-mlx-int4

## Resumen

Karpo-decision-2B-mlx-int4 es una cuantizacion en 4 bits para MLX de un modelo multimodal de la familia Qwen3.5, publicada por el usuario arlenecc en Hugging Face. El modelo procesa entradas de imagen y texto y genera respuestas conversacionales, con un total de 2.213.241.664 parametros (aproximadamente 2,2 mil millones). El repositorio ocupa 1,9 GB, coherente con una cuantizacion int4 de ese numero de parametros, e incluye pesos en formato safetensors.

La relevancia de esta ficha es acotada: se trata de una publicacion de un tercero (no del equipo de Qwen) con 72 descargas y sin likes, lo que sugiere un uso experimental mas que un modelo de referencia. La model card publicada es practicamente vacia: solo declara idioma ingles, libreria MLX y la tarea image-text-to-text, sin especificaciones de arquitectura, datos de entrenamiento ni benchmarks.

Por tanto, esta ficha recoge los datos verificables del repositorio (parametros, tamano, licencia MIT, formato) y marca explicitamente como "no disponible" todo aquello que el autor no documenta. El modelo esta pensado para inferencia en hardware Apple Silicon mediante MLX, no para despliegues en GPU CUDA convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de la familia Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aprox. 2,2 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (4 bits), formato MLX |
| Idiomas soportados | ingles (segun la model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizados para MLX) |

## Arquitectura y entrenamiento

El tag `qwen3_5` indica que el modelo base pertenece a la familia Qwen3.5, y el pipeline `image-text-to-text` confirma que se trata de un modelo multimodal con entrada de imagen y texto. Sin embargo, la model card no documenta la arquitectura concreta (composicion del encoder visual, tipo de atencion, dimensiones de capas ni numero de cabezas), por lo que no es posible detallar su estructura interna a partir de la informacion disponible.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo fases de RLHF o DPO, ni si la cuantizacion int4 se aplico mediante GPTQ, AWQ u otro esquema de cuantizacion propio de MLX. Todo ello queda como "no disponible". Lo unico verificable es que los pesos estan empaquetados en safetensors con cuantizacion de 4 bits para su ejecucion con la libreria MLX.

## Capacidades

- Generacion de texto conversacional en ingles, segun la model card.
- Procesamiento de imagenes junto con texto (image-text-to-text), lo que permite tareas de descripcion, respuesta a preguntas sobre imagenes o dialogos con soporte visual.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles; no hay confirmacion de otros idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado rapido en Mac con Apple Silicon: al estar en formato MLX int4, permite probar un modelo multimodal de 2,2 mil millones de parametros en un portatil Apple sin GPU dedicada, usando la memoria unificada del sistema.
- Asistentes de descripcion de imagenes en local: el modelo puede recibir una imagen y generar una descripcion textual, util para etiquetado preliminar o catalogacion de fotos en entornos sin conexion.
- Respuesta a preguntas sobre capturas de pantalla o documentos escaneados: en flujos de soporte interno donde la privacidad impide enviar imagenes a la nube, un modelo local de este tamano sirve para extraer informacion basica.
- Chat conversacional ligero con contexto visual: integrado en una aplicacion de escritorio para Mac, puede gestionar dialogos multi-turno donde el usuario adjunta imagenes ocasionalmente.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de int4 frente a pesos completos del modelo base Qwen3.5, dado su tamano manejable.
- Base para fine-tuning experimental: con licencia MIT y solo 1,9 GB de pesos, es un punto de partida comodo para adaptaciones con LoRA en tareas visuales especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y tampoco hay comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: al ser MLX, el modelo reside en memoria unificada. Con 1,9 GB de pesos en int4, se puede asumir un consumo en torno a 2-3 GB de memoria para pesos y estado de inferencia, aunque no hay mediciones publicadas.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) con soporte MLX. No esta pensado para GPUs NVIDIA o AMD con CUDA/ROCm en su formato actual.
- Cabe en consumer GPU: si, en cualquier Mac con al menos 8 GB de memoria unificada; es especialmente comodo en equipos con 16 GB o mas.
- Opciones de despliegue: libreria MLX (y `mlx-lm`/`mlx-vlm` segun el soporte multimodal), integrable en scripts Python. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Karpo-decision-2B-mlx-int4 | 2,2 B | no disponible | MIT | safetensors MLX int4 | Cuantizacion de terceros, solo Apple Silicon |
| Qwen2.5-VL-3B (referencia de la familia) | 3 B aprox. | no disponible en esta ficha | Apache 2.0 (tipico de Qwen, verificar) | safetensors, GGUF | Modelo multimodal oficial de Qwen; sirve como referencia de categoria |
| SmolVLM-2B (Hugging Face) | 2 B aprox. | no disponible en esta ficha | Apache 2.0 (verificar) | safetensors | Alternativa ligera multimodal para hardware modesto |

La comparacion es orientativa: los datos de los modelos alternativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards. No hay benchmarks del modelo Karpo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre arquitectura interna, contexto, datos de entrenamiento ni evaluaciones, lo que dificulta valorar su calidad antes de usarlo.
- Publicacion de terceros: no es un modelo oficial de Qwen; la cuantizacion int4 puede degradar el rendimiento respecto al modelo base, y no hay mediciones que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano, especialmente en tareas visuales complejas; no hay evaluaciones que lo acoten.
- Limitacion de idioma: solo se declara ingles; el uso en castellano no esta garantizado.
- Dependencia de plataforma: el formato MLX limita su uso a Apple Silicon; no se puede desplegar directamente en servidores con GPU NVIDIA.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base Qwen3.5 del que deriva, ya que la licencia del derivado no anula las obligaciones del original.
- Madurez: 72 descargas y 0 likes indican poca validacion por parte de la comunidad; no se recomienda para produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/karpo-decision-2B-mlx-int4
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Repositorio MLX en GitHub: https://github.com/ml-explore/mlx
- Familia Qwen (referencia del modelo base): https://huggingface.co/Qwen
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
