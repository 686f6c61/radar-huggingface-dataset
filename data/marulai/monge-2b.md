# MarulAI/Monge-2B

## Resumen

Monge-2B es un modelo de chat en turco desarrollado por Marul AI, construido como fine-tuning de `Qwen/Qwen3.5-2B-Base` (Qwen team, Apache 2.0). Su rasgo diferencial es el "Monge loop": en tiempo de inferencia, un bloque de 8 capas intermedias (capas 4-11, indexadas desde 0) puede ejecutarse más de una vez, aportando más computo por token sin anadir capas nuevas. El mecanismo anade aproximadamente 4,2 millones de parametros adicionales, alrededor del 0,2% del total del modelo.

El modelo cuenta con unos 1,886 millones de parametros de pesos y una ventana de contexto configurada de 262.144 tokens, aunque el autor advierte que no ha sido probado en contexto largo. Soporta razonamiento paso a paso (modo thinking activado por defecto), tool calling en formato OpenAI y conversacion multi-turno. El numero de bucles es configurable en inferencia (1 a 8, por defecto 3) para intercambiar velocidad por calidad.

Es relevante porque propone una via barata de escalar la capacidad de razonamiento de un modelo pequeno (en vez de aumentar profundidad o datos), y porque expone el compromiso practico: las versiones GGUF pierden el loop al no poder ejecutarlo llama.cpp, por lo que solo el port en transformers ofrece los 2 o 3 bucles efectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida, 24 capas: en cada grupo de cuatro, tres capas Gated DeltaNet (linear attention) y una capa de atencion completa; ventana de bucle en capas 4-11 (8 de 24) |
| Parametros totales | ~1,89B (1.886.027.584 en metadatos del Hub), mas ~4,2M de parametros de bucle |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens (config), no probado en contexto largo |
| Tipos de cuantizacion | bf16 en el repo principal; versiones GGUF disponibles en `MarulAI/Monge-2B-GGUF` (sin soporte de bucle) |
| Idiomas soportados | Turco (tr) |
| Licencia | `monge-model-license` (campo `license: other`, enlace a LICENSE.md) |
| Formato de pesos | safetensors; GGUF en el repo aparte |
| Tamano oculto / vocabulario | 2048 / 248.320, embeddings de entrada y salida compartidos (tied) |
| Numero de bucles | 1-8 permitidos, 3 por defecto |
| Libreria | transformers (`>= 5.20`), `trust_remote_code=True` |
| Tamano del repo | 3,8 GB (pesos bf16) |

## Arquitectura y entrenamiento

La arquitectura es hibrida: 24 capas que combinan tres capas Gated DeltaNet (atencion lineal) y una capa de atencion completa en cada grupo de cuatro, con embeddings de entrada y salida compartidos y un vocabulario de 248.320 tokens. Sobre esta base se anade el Monge loop, implementado en `modeling_monge.py`: un bloque de 8 capas (4-11) puede recorrerse varias veces en inferencia. El coste computacional es de ~1,33x con 2 bucles y ~1,67x con 3 bucles frente a 1 bucle (cada bucle adicional suma ~33% de computo, porque la ventana cubre 8 de las 24 capas). El KV cache y el estado de atencion lineal se mantienen por separado para cada bucle en las capas de la ventana, de modo que la memoria de cache crece con el numero de bucles; los pesos, en cambio, no ocupan mas.

El fine-tuning se realizo sobre `Qwen/Qwen3.5-2B-Base` con el dataset propio `MarulAI/Marul-SFT-TR` (chat multi-turno en turco, trazas de razonamiento y llamadas a herramientas) mas una cantidad pequena de texto web general, con referencias a `HuggingFaceFW/fineweb-2` y `HuggingFaceTB/smollm-corpus` (ver aviso de datos en la model card). No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. El chat template fue modificado para activar el modo thinking por defecto y la documentacion menciona etiquetas think para delimitar el razonamiento.

## Capacidades

- Generacion de texto conversacional en turco, con soporte multi-turno.
- Razonamiento paso a paso mediante modo thinking activado por defecto (desactivable con `enable_thinking=False` en el chat template).
- Tool calling y function calling en formato OpenAI (`{"type": "function", "function": {name, description, parameters}}`), pasado a `apply_chat_template`.
- Gestion de agentes y razonamiento multi-paso, apoyado en las trazas de razonamiento del dataset SFT.
- Control del coste computacional en inferencia mediante `num_loops` (1-8), configurable por llamada o globalmente con `set_num_loops`.
- Capacidad bilingue limitada: la model card declara unicamente turco como idioma soportado.
- No se documentan capacidades de vision, audio ni otros modalidades.

## Casos de uso

- Atencion al cliente en turco: conversaciones multi-turno con gestion de herramientas (consultas de pedidos, estado de envios) gracias al soporte de tool calling y a la ventana configurada de 262.144 tokens; el bucle se puede bajar a 1 o 2 para reducir latencia en picos de trafico.
- Asistentes con razonamiento visible: el modo thinking por defecto permite auditar el razonamiento del modelo antes de mostrar la respuesta, util en dominios regulados donde se exige trazabilidad.
- Agentes internos de automatizacion: el formato OpenAI de herramientas facilita la integracion con orquestadores existentes (LangChain, frameworks de function calling) sin adaptadores personalizados.
- Generacion de respuestas largas con calidad ajustable: en tareas de redaccion o resumen en turco se puede fijar `num_loops=3` para maxima calidad y bajar a 2 cuando la latencia es critica, con una perdida de calidad casi nula segun el autor.
- Prototipado en GPU de consumo: los pesos bf16 ocupan ~3,8 GB, por lo que cabe en tarjetas de 8 GB o mas, lo que permite experimentar con el mecanismo de bucle en equipos locales.
- Evaluacion e investigacion sobre arquitecturas recurrentes: el modelo es un caso de estudio practico de looped transformers sobre una base hibrida de atencion lineal, util para quienes investigan eficiencia computacional.
- Despliegue en entornos sin GPU o con llama.cpp: las versiones GGUF (con 1 bucle) permiten servir el modelo en CPU o en hardware modesto, aceptando la perdida del bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece la tabla de coste computacional por numero de bucles, sin metricas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

| `num_loops` | Computo vs. 1 bucle | Notas |
|---|---|---|
| 1 | 1,00x | Sin bucle; mismo comportamiento que los GGUF |
| 2 | ~1,33x | Mas rapido que 3, calidad casi igual |
| 3 (por defecto) | ~1,67x | Mejores resultados |
| 4-8 | +~33% por bucle extra | Funciona, pero el modelo nunca se entreno con mas de 3 bucles; las ganancias quedan dentro del ruido |

## Requisitos de hardware

- VRAM estimada: ~3,8 GB en bf16 para los pesos; a eso se suma el KV cache y el estado de atencion lineal, que crecen con la longitud del contexto y con el numero de bucles (cada bucle mantiene cache separada en las 8 capas de la ventana).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM sirve para bf16 en contexto corto; para contexto largo o varios bucles conviene 16-24 GB. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, con ~3,8 GB de pesos bf16 entra en tarjetas de 8 GB (por ejemplo, gama RTX xx60/xx70).
- Opciones de despliegue: transformers (`>= 5.20`) con `trust_remote_code=True` para 2 o 3 bucles; llama.cpp, Ollama o cualquier runtime GGUF para la version en 1 bucle. Para atencion lineal rapida se recomienda `flash-linear-attention` y `causal-conv1d`; sin ellos funciona un fallback en PyTorch, pero lento. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; solo se cuantifica el coste relativo por bucle (1,33x con 2 bucles y 1,67x con 3 frente a 1 bucle).
- `generation_config.json` fija `max_new_tokens` a 2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monge-2B | ~1,9B + 4,2M de bucle | 262.144 (config, no probado) | Hibrida con bucle configurable | `monge-model-license` (other) | Hugging Face (transformers, GGUF) |
| Qwen/Qwen3.5-2B-Base | ~2B | 262.144 (config, no probado) | Hibrida Qwen3.5 | Apache 2.0 | Hugging Face |
| Alternativas de ~2B en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de benchmark que permitan comparar rendimiento entre Monge-2B y sus alternativas. El modelo base Qwen3.5-2B-Base es el comparable mas directo en tamano y arquitectura, aunque Monge-2B es un fine-tuning en turco con bucle anadido.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset incluye texto web general de fineweb-2 y smollm-corpus, con los sesgos propios de esos corpus.
- Riesgo de alucinacion: inherente a un modelo de ~2B; el modo thinking no garantiza respuestas correctas.
- Idioma: unicamente turco declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la ventana de 262.144 tokens es solo configuracion y no ha sido probada en contexto largo.
- Licencia: `monge-model-license` (other), no es Apache 2.0 aunque la base si lo sea; revisar LICENSE.md antes de uso comercial.
- El modelo nunca se entreno con mas de 3 bucles, por lo que `num_loops` > 3 no ofrece ganancias fiables.
- Las versiones GGUF no ejecutan el bucle: su calidad corresponde a 1 bucle (medido en bf16 antes de cuantizar).
- Con thinking activado, si se fija un `max_new_tokens` bajo y la generacion se corta antes de la etiqueta think de cierre, la salida contiene razonamiento incompleto y no debe presentarse como respuesta.
- Requiere `transformers >= 5.20` y `trust_remote_code=True`, lo que implica ejecutar codigo custom del autor (`modeling_monge.py`).
- La memoria de cache crece con el numero de bucles y la longitud del contexto.

## Enlaces

- Hugging Face: https://huggingface.co/MarulAI/Monge-2B
- Version GGUF: https://huggingface.co/MarulAI/Monge-2B-GGUF
- Licencia: LICENSE.md en el repositorio del modelo
- README en turco: README_TR.md en el repositorio del modelo
- Dataset SFT: MarulAI/Marul-SFT-TR
- Dataset web: HuggingFaceFW/fineweb-2
- Dataset web: HuggingFaceTB/smollm-corpus
- Modelo base: Qwen/Qwen3.5-2B-Base
