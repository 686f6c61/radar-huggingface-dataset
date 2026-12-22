# mlboydaisuke/MiniCPM5-2B-MLX-w4e8

## Resumen

MiniCPM5-2B-MLX-w4e8 es una version cuantizada en formato MLX del modelo openbmb/MiniCPM5-2B, publicada por el usuario mlboydaisuke. Se trata de un modelo de generacion de texto de 2B parametros convertido mediante mlx-lm 0.32.2 con cuantizacion afin de 4 bits en el cuerpo y 8 bits en los embeddings, pensado para ejecutarse en Apple Silicon (y tambien en CPU Linux x86_64) con el runtime MLX.

Su relevancia es practica: forma parte del proyecto edge-llm-bench, que compara runtimes de inferencia en el borde solo cuando cada runtime almacena el cuerpo, los embeddings y la cabeza de salida con los mismos anchos de cuantizacion. Esta version replica exactamente los anchos de MiniCPM5-2B_int4.litertlm y del GGUF Q4_0-emb-Q8_0, lo que permite comparaciones justas entre MLX, LiteRT-LM y llama.cpp.

El modelo esta orientado a generacion de texto conversacional en entornos con recursos limitados, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-2B; detalles internos no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en capas lineales del cuerpo (group_size 32), 8 bits en token embedding (group_size 32), 4 bits en output head, bfloat16 en tensores pequenos (85, como normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a openbmb/MiniCPM5-2B, un transformer de aproximadamente 2B parametros. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El repositorio base se encuentra en la revision d51d4c66ed6602a87bb6db31e61f0517e04cac22.

La innovacion tecnica de esta ficha concreta es la cuantizacion afin de MLX: cada capa lineal del cuerpo se cuantiza a 4 bits con group_size 32, el token embedding a 8 bits con group_size 32, la cabeza de salida a 4 bits y los tensores pequenos (85, como las normas) se mantienen en bfloat16. Esta configuracion se eligio para igualar los anchos de cuantizacion de las versiones LiteRT-LM y GGUF del mismo modelo, permitiendo benchmarks comparables entre runtimes.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento y respuesta a preguntas basicas: segun la model card, respondio correctamente cuatro preguntas cortas en una comprobacion funcional con mlx-lm 0.32.2 en CPU Linux x86_64.
- Ejecucion en Apple Silicon mediante MLX y en CPU Linux x86_64.
- Compatibilidad con mlx-lm (comando mlx_lm.generate).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Benchmarking de runtimes en el borde: el modelo existe especificamente para edge-llm-bench, que compara MLX, LiteRT-LM y llama.cpp con anchos de cuantizacion identicos; se usaria como sujeto de prueba para medir latencia y throughput entre runtimes.
- Inferencia local en Mac con Apple Silicon: con mlx-lm instalado, se puede ejecutar generacion de texto directamente en un Mac sin GPU dedicada, aprovechando la aceleracion Metal de MLX.
- Prototipado de aplicaciones conversacionales ligeras: al ser un modelo de 2B en 4 bits (repo de 1,7 GB), cabe en memoria unificada de equipos consumer y sirve para validar prompts y flujos conversacionales antes de pasar a modelos mayores.
- Pruebas de regresion de cuantizacion: comparar las salidas de esta version MLX w4e8 con las versiones LiteRT-LM int4 y GGUF Q4_0-emb-Q8_0 permite detectar divergencias introducidas por cada runtime.
- Educacion e investigacion sobre cuantizacion: el script de conversion con quant_predicate documentado en la model card sirve como ejemplo reproducible de cuantizacion selectiva por modulo (embeddings a 8 bits, resto a 4 bits).
- Despliegue en entornos sin GPU: la comprobacion funcional en CPU Linux x86_64 indica que puede usarse en servidores sin acelerador para tareas de generacion de texto de baja exigencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion funcional cualitativa (cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 en CPU Linux x86_64) y su inclusion en el proyecto edge-llm-bench, sin cifras publicadas.

## Requisitos de hardware

- Tamano del repositorio: 1,7 GB, lo que da una cota superior del espacio en disco y de la memoria necesaria para cargar los pesos.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el tamano del repo (1,7 GB) es la referencia practica.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con Metal, que es el objetivo de MLX; no se documentan GPUs NVIDIA.
- Cabe en consumer GPU: si, por tamano (1,7 GB de pesos), aunque el runtime MLX esta orientado a Apple Silicon y CPU; en GPU NVIDIA requeriria conversion a otro formato.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate); en CPU Linux x86_64 funciona con mlx-lm segun la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto (existen versiones GGUF y LiteRT-LM separadas del mismo modelo base).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| mlboydaisuke/MiniCPM5-2B-MLX-w4e8 | 2B (no verificado) | no disponible | 4 bits cuerpo / 8 bits embedding | Apache-2.0 | MLX |
| litert-community/MiniCPM5-2B (int4.litertlm) | 2B (no verificado) | no disponible | 4 bits cuerpo / 8 bits embedding | no disponible en la informacion | LiteRT-LM |
| mlboydaisuke/edge-llm-bench-files (Q4_0-emb-Q8_0.gguf) | 2B (no verificado) | no disponible | 4 bits cuerpo / 8 bits embedding | no disponible en la informacion | llama.cpp |
| openbmb/MiniCPM5-2B (base) | 2B (no verificado) | no disponible | pesos originales | Apache-2.0 | MLX / otros |

Las tres versiones cuantizadas comparten exactamente los mismos anchos de cuantizacion, por lo que la comparativa relevante es de runtime (MLX frente a LiteRT-LM frente a llama.cpp) y no de calidad del modelo. No hay datos de rendimiento publicados para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B, la fiabilidad en tareas de conocimiento factual es limitada, aunque no hay datos publicados que lo confirmen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial. La model card advierte que el repositorio fuente no tenia archivo de licencia y que la declaracion Apache-2.0 proviene del README del modelo base; el archivo LICENSE incluido es el texto estandar de Apache 2.0.
- El modelo difiere del original unicamente en la cuantizacion descrita; cualquier evaluacion de calidad debe tener en cuenta la perdida introducida por la cuantizacion a 4 bits.
- El recuento de parametros (2B) proviene del nombre del modelo base y no esta verificado.
- Repositorio con muy poca traccion (42 descargas, 0 likes) y creado recientemente; no hay garantia de mantenimiento.
- El runtime MLX esta orientado a Apple Silicon; el soporte en Linux x86_64 se documento solo con una comprobacion funcional basica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-MLX-w4e8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT-LM: https://huggingface.co/litert-community/MiniCPM5-2B
- Ficheros GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
