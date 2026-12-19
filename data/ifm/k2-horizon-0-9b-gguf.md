# IFM/K2-Horizon-0.9B-GGUF

## Resumen

K2-Horizon-0.9B-GGUF es la version cuantizada en formato GGUF del modelo K2-Horizon-0.9B, un modelo de lenguaje denso de tipo decoder-only desarrollado por IFM. Con aproximadamente 0,9B de parametros (1,1B incluyendo capas de embedding de entrada y LM head), esta disenado como el miembro compacto de la familia K2-Horizon y esta orientado a tareas de razonamiento, matematicas, codigo y uso de herramientas.

El modelo destaca por combinar un tamano reducido con una ventana de contexto de 128K tokens (131.072 tokens con escalado YaRN RoPE) y un entrenamiento basado en destilacion multi-profesor con profesores especializados en matematicas, codigo, STEM y seguimiento de instrucciones. Esta publicado bajo licencia Apache 2.0, con datos de entrenamiento, receta y codigo de entrenamiento abiertos.

La relevancia de esta publicacion radica en que ofrece una alternativa abierta y ligera para despliegue en hardware modesto mediante llama.cpp, con soporte multi-idioma limitado a ingles y chino, y con cuantizaciones que van desde BF16 hasta Q4_K_M para adaptarse a distintos presupuestos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 0,9B (sin embedding ni LM head); 1,1B con ellos; 1.078.285.824 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) con YaRN RoPE scaling |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

K2-Horizon-0.9B es un modelo transformer decoder-only de arquitectura densa. El conteo de parametros indicado en el nombre (0,9B) excluye las capas de embedding de entrada y la LM head; incluyendolas, el modelo alcanza 1,1B de parametros. Soporta un contexto de 131.072 tokens mediante escalado YaRN RoPE.

El entrenamiento se basa en destilacion multi-profesor: se emplearon profesores de dominio para matematicas y codigo, STEM y seguimiento de instrucciones. Los datasets asociados son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors. La model card indica que los datos de entrenamiento, la receta y el codigo de entrenamiento son publicos, con una coleccion de datos de entrenamiento y la herramienta DATA_NAVIGATOR disponibles. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con llama.cpp.
- Razonamiento en dominios de matematicas, ciencias y codigo, segun los benchmarks evaluados en la model card.
- Soporte de tool calling y uso de herramientas (evaluado en benchmarks de tool-use).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues limitadas a ingles y chino.
- Ventana de contexto larga de hasta 128K tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Modo de razonamiento (reasoning) como parte del diseno del modelo.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y explicar fragmentos de codigo en un portatil o estacion de trabajo sin GPU dedicada, gracias a las cuantizaciones Q4_K_M y Q5_K_M que reducen el peso a unos pocos cientos de MB.
- Atencion al cliente automatizada: con 128K tokens de contexto, puede gestionar conversaciones multi-turno extensas y mantener el historial completo de la interaccion sin truncar.
- Razonamiento matematico asistido: util para resolver problemas paso a paso en entornos educativos o de analisis, aprovechando su entrenamiento con profesores de matematicas.
- Agentes ligeros con tool calling: integrable en pipelines de automatizacion donde el modelo decide que herramienta invocar y encadena varias llamadas en un flujo multi-paso.
- Procesamiento de documentos largos en chino o ingles: resumen y extraccion de informacion sobre textos de hasta 128K tokens en aplicaciones de analisis documental.
- Prototipado rapido y evaluacion de ideas: al ser un modelo abierto con receta y datos publicos, sirve para experimentar con tecnicas de destilacion y ajuste fino en entornos de investigacion.
- Despliegue en entornos con restricciones de memoria: su tamano permite ejecutarlo en dispositivos edge o contenedores con poca RAM mediante llama.cpp.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos de referencia Qwen3.5-0.8B, OpenBMB-1B y Qwen3.5-2B, pero en la informacion proporcionada solo se muestran las filas de parametros, parametros activos y arquitectura, sin los valores numericos de los benchmarks (matematicas, codigo, ciencias, tool-use). Por tanto:

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 (1,1B parametros a 2 bytes), unos 1 GB en Q8_0, y entre 0,6 y 0,8 GB en Q4_K_M, mas el espacio de la cache KV para el contexto.
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter como A100 o H100, aunque estas ultimas estan sobredimensionadas para un modelo de este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp (requiere una version con soporte para la arquitectura K2 Horizon; el soporte en mainline se fusiono en la release b11454), y por extension cualquier runtime basado en GGUF como Ollama o LM Studio. No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-0.9B | 0,9B (1,1B con embedding y LM head) | 128K | Apache 2.0 | Abierto, GGUF y pesos originales |
| Qwen3.5-0.8B | 0,8B | No disponible | No disponible | Referencia en la model card |
| OpenBMB-1B | 1B | No disponible | No disponible | Referencia en la model card |
| Qwen3.5-2B | 2B | No disponible | No disponible | Referencia en la model card |

Los tres modelos de referencia aparecen en la tabla comparativa de la model card como modelos de comparacion, pero no se dispone de sus especificaciones completas (contexto, licencia) ni de los resultados numericos de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos en ingles y chino, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: como todo modelo de 0,9B, la probabilidad de generar contenido incorrecto o inventado es mayor que en modelos de mayor tamano, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; el contexto de 128K requiere escalado YaRN RoPE y el rendimiento puede degradarse en los extremos de la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; aun asi, conviene revisar las condiciones de los datasets de entrenamiento.
- Caveat de despliegue: esta variante GGUF requiere una version de llama.cpp con soporte para la arquitectura K2 Horizon (soporte mainline desde la release b11454); versiones anteriores no cargaran el modelo.
- El conteo de parametros mostrado en la barra lateral de Hugging Face (1.078.285.824) corresponde a los tensores almacenados del repo cuantizado y no al numero de parametros del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IFM/K2-Horizon-0.9B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Coleccion de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Herramienta DATA_NAVIGATOR: https://github.com/ifm-ai/DATA_NAVIGATOR
- Release de llama.cpp con soporte K2 Horizon (b11454): https://github.com/ggml-org/llama.cpp/releases?page=5#release-b11454
- Paper de referencia (arxiv:2611.21003): https://arxiv.org/abs/2611.21003
