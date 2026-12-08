# Leon-Zhao408/Victoria-594M-Base

## Resumen

Victoria-594M-Base es un modelo de lenguaje base de 594 millones de parametros, bilingue ingles/chino, desarrollado por Leon-Zhao408 y entrenado desde cero sobre 10.110 millones de tokens. Se enmarca en la familia de modelos "Modern-GPT" del autor y emplea una arquitectura transformer con innovaciones de preentrenamiento contemporaneas: precision mixta FP8, entropia cruzada lineal fusionada (Liger) y un calendario de learning rate Warmup-Stable-Decay (WSD) en dos fases con descontaminacion de datos.

El modelo resuelve el problema de disponer de una base reproducible y de bajo coste computacional para investigacion en modelado de lenguaje bilingue: fue entrenado en una unica GPU NVIDIA RTX 6000D, lo que lo convierte en un caso de estudio practico sobre entrenamiento eficiente. Su relevancia actual radica en que combina tecnicas de vanguardia (FP8, WSD, decodificacion estable sin NaN en 19.291 pasos) con un tamano que cabe en hardware de consumo, y sirve como punto de partida para ajuste fino, incluida una variante alineada para tareas encarnadas (Embodied-DPO) publicada por el mismo autor.

La ventana de contexto no esta especificada en la informacion disponible. La licencia MIT y el formato safetensors con codigo personalizado facilitan su reutilizacion tanto en investigacion como en prototipos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Modern-GPT (decoder-only), codigo personalizado (`custom_code`) |
| Parametros totales | 593.838.080 (594M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en FP8 mixto; pesos publicados en safetensors) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de estilo GPT moderno, con atencion causal y sin mezcla de expertos. El preentrenamiento se realizo desde cero sobre 10.110 millones de tokens en una unica GPU NVIDIA RTX 6000D, empleando precision mixta FP8 y la implementacion Liger para la entropia cruzada lineal fusionada, lo que reduce el coste de memoria y acelera el calculo en hardware con soporte FP8.

El calendario de learning rate sigue un esquema Warmup-Stable-Decay (WSD) en dos fases con descontaminacion de datos, con una relacion tokens/parametros no embebidos de D / N_non_emb = 19,05. El entrenamiento completo consto de 19.291 pasos sin ningun valor NaN, un indicador de estabilidad numerica relevante dado el uso de FP8. No se especifica en la informacion disponible si hubo fases de RLHF o DPO en esta variante base; el autor publica una version alineada independiente (Victoria-594M-Embodied-DPO) para tareas encarnadas.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modelado de lenguaje bilingue con buen rendimiento en bits-per-byte (BPB) en ambos idiomas.
- Razonamiento basico y respuesta a preguntas de sentido comun (evaluado en HellaSwag, PIQA, ARC).
- Base para ajuste fino supervisado y alineacion (existe una variante DPO del mismo autor).
- Capacidad de servir como modelo de partida para tareas encarnadas (embodied) mediante la variante alineada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en entrenamiento eficiente: sirve como referencia reproducible para estudiar FP8, WSD y Liger en una sola GPU; el repositorio de codigo permite replicar el pipeline completo.
- Generacion de texto bilingue en prototipos: adecuado para tareas de continuacion de texto y redaccion asistida en ingles y chino con un coste de inferencia muy bajo.
- Punto de partida para ajuste fino supervisado: su tamano de 594M permite hacer fine-tuning en una GPU de consumo para dominios especificos (legal, medico, soporte tecnico).
- Clasificacion y etiquetado de texto: al ser un modelo base, puede adaptarse como extractor de caracteristicas o mediante cabezas de clasificacion para moderacion de contenido o analisis de sentimiento.
- Experimentacion con alineacion DPO: la variante Embodied-DPO publicada por el autor demuestra el flujo de alineacion sobre esta base, util para investigar preferencias y comportamiento encarnado.
- Entornos con recursos limitados: su huella de memoria permite desplegarlo en estaciones de trabajo o GPUs de consumo para demos interactivas y pruebas de concepto.
- Educacion y docencia: ejemplo didactico de un LLM entrenado desde cero con tecnicas modernas, util para cursos de aprendizaje automatico.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion offline):

| Modelo | Tokens preentrenamiento | EN BPB ↓ | ZH BPB ↓ | WikiText-2 PPL ↓ | HellaSwag | PIQA | ARC-Easy | ARC-Challenge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gpt2-medium (355M) | ~40B | 0,915 | 2,493 | 27,08 | 39,59% | 66,00% | 43,73% | 25,77% |
| pythia-410m (405M) | 300B | 0,867 | 1,660 | 20,78 | 40,48% | 66,65% | 45,50% | 24,49% |
| gpt2-large (774M) | ~40B | 0,868 | 2,372 | 22,60 | 45,40% | 69,26% | 46,80% | 25,26% |
| Victoria-594M-Base | 10,11B | 0,852 | 1,004 | 25,76 | 39,43% | 65,40% | 56,23% | 30,03% |

Victoria-594M-Base obtiene el mejor BPB en ingles (0,852) y una ventaja muy amplia en chino (1,004 frente a 1,660 de pythia-410m), asi como los mejores resultados en ARC-Easy (56,23%) y ARC-Challenge (30,03%) de la comparativa. En cambio, queda por detras en WikiText-2 PPL, HellaSwag y PIQA respecto a gpt2-large y pythia-410m.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 (594M parametros x 2 bytes) mas overhead de activaciones y cache KV; en FP8 o cuantizacion de 8 bits, en torno a 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; NVIDIA RTX 3060/4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo fue entrenado en una RTX 6000D.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo con 4 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado); vLLM, llama.cpp, Ollama y TGI no estan confirmados como compatibles en la informacion disponible, dado el uso de `custom_code`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EN BPB | ZH BPB | ARC-Easy | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Victoria-594M-Base | 594M | no disponible | 0,852 | 1,004 | 56,23% | MIT | Hugging Face |
| gpt2-large | 774M | 1024 | 0,868 | 2,372 | 46,80% | MIT | Hugging Face |
| pythia-410m | 405M | 2048 | 0,867 | 1,660 | 45,50% | Apache 2.0 | Hugging Face |
| gpt2-medium | 355M | 1024 | 0,915 | 2,493 | 43,73% | MIT | Hugging Face |

Frente a estos modelos, Victoria-594M-Base destaca en eficiencia bilingue (especialmente en chino) y en tareas de razonamiento tipo ARC, con un coste de preentrenamiento mucho menor en tokens que pythia-410m (10,11B frente a 300B). La longitud de contexto de Victoria no esta documentada, por lo que la comparacion en ese eje queda incompleta.

## Limitaciones y advertencias

- Es un modelo base sin alineacion: no esta instruido para seguir ordenes ni para conversar de forma segura; puede generar contenido sesgado, ofensivo o factualmente incorrecto.
- Riesgo elevado de alucinacion en tareas de conocimiento factual, dado su tamano reducido y su volumen de entrenamiento (10,11B tokens).
- Cobertura limitada a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera bajo.
- Longitud de contexto no especificada: no se recomienda su uso en tareas que requieran ventanas largas sin verificacion previa.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- Aunque la licencia MIT permite uso comercial, la ausencia de alineacion y de garantias de calidad hace necesario un ajuste fino y evaluacion propios antes de cualquier despliegue productivo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Leon-Zhao408/Victoria-594M-Base
- Repositorio de codigo: https://github.com/0C5A2Z8H/Victoria
- Variante alineada (Embodied-DPO): https://huggingface.co/Leon-Zhao408/Victoria-594M-Embodied-DPO
