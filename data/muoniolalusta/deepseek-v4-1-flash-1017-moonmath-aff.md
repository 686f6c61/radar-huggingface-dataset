# Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff

## Resumen
DeepSeek-V4.1-Flash-1017-MoonMath-aff es un contenedor cuantizado en formato `affinity` (2,875 bits por peso) derivado del checkpoint comunitario MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, a su vez basado en la release DeepSeek-V4.1-Flash del 17 de octubre. Lo publica el usuario Muoniolalusta y no es una release oficial de DeepSeek, sino una cuantizacion personal de una edicion de pesos "uncensored" de la comunidad.

El modelo subyacente es un transformer MoE con 40 capas, 384 expertos enrutados, dimension oculta de 5120 y dimension intermedia de 2304. El contenedor ocupa 440,5 GB en el Hub, repartido en cinco partes de 40 GiB (191,32 GiB en total) para respetar el limite de 50 GiB por fichero, e incorpora tablas Engram y ficheros de vision ViT.

Su relevancia es acotada y muy especifica: esta disenado exclusivamente para ejecutarse en dos GPU AMD Radeon AI PRO R9700 (gfx1201, RDNA 4) con tensor parallelism 2, mediante un fork del motor `affinity` con motor Rust y kernels HIP de ROCm. No carga en llama.cpp, vLLM ni SGLang, lo que lo convierte en una pieza de nicho para experimentacion en hardware AMD, no en una opcion de despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q2p875q4` (2,875 bpw, imatrix) y `mxfp4mix` |
| Idiomas soportados | no disponible |
| Licencia | `other` / `deepseek-license` |
| Formato de pesos | Contenedor `.aff` (affinity) + `vision.safetensors` opcional; shards base FP8 (`model-00047`, `model-00048`) y tablas Engram |
| Dimension oculta | 5120 |
| Dimension intermedia | 2304 |
| Tamano del repositorio | 440,5 GB (5 partes de 40 GiB; 191,32 GiB totales) |
| Libreria | affinity |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 40 capas, 384 expertos enrutados, dimension oculta de 5120 y dimension intermedia de 2304. La cuantizacion se aplica sobre los expertos enrutados con ponderacion imatrix a 2,875 bpw, cubriendo los 15.360 hashes de experto unicos contra un codebook de 2 x 1024. El contenedor anade tablas Engram (shards `model-00047` y `model-00048`) y ficheros de vision ViT (`00001` y `00002`, o `vision.safetensors` de 925,6 MiB en las versiones mas recientes del motor).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card menciona que la release 1017 incorpora tokens nativos de "numeric reasoning-effort" y tool calling DSML. La edicion MoonMath es una modificacion de pesos "closed-form" de la comunidad, no un reentrenamiento documentado. Como innovacion tecnica del contenedor destacan la cuantizacion selectiva `mxfp4mix` (desde el motor v6.6.0) y una cache LRU de ViT con hash SHA-256 en el motor v6.12.0.

## Capacidades
- Generacion de texto en modo base, con soporte de tool calling mediante DSML.
- Tokens nativos de razonamiento numerico con esfuerzo ajustable ("numeric reasoning-effort").
- Capacidades de vision mediante ficheros ViT, incluyendo multiples imagenes con `role == "tool"` en el motor v6.11.1 o superior.
- Razonamiento matematico reforzado por la edicion MoonMath (sin datos cuantitativos publicados).
- Edicion "uncensored": pesos modificados para reducir rechazos, sin garantia de comportamiento.
- Soporte multilingue: no disponible.
- Modo de pensamiento explicito: no disponible como etiqueta documentada; la model card solo menciona los tokens de esfuerzo numerico.

## Casos de uso
- Experimentacion con cuantizacion extrema en AMD RDNA 4: el contenedor permite ejecutar un MoE de gran tamano a 2,875 bpw en dos R9700 con TP=2, un escenario que no cubren las herramientas habituales. Es adecuado para investigar el impacto de la cuantizacion imatrix en calidad.
- Evaluacion de kernels HIP y del motor `affinity`: util para desarrolladores que trabajan en el fork Rust de drwolfen, ya que permite validar compatibilidad entre versiones del motor (v5.0.0 a v6.12.0) y formatos `q2p875q4` frente a `mxfp4mix`.
- Pruebas de tool calling en pipelines agenticos: el soporte DSML permite integrar el modelo en flujos de llamadas a funciones, aunque solo dentro del ecosistema `affinity`.
- Investigacion sobre ediciones "uncensored": util para estudiar como las modificaciones de pesos afectan a la tasa de rechazo y a la calidad en tareas abiertas, siempre con supervision humana.
- Benchmarking de vision multi-imagen: con el motor v6.11.1 o superior y los shards ViT, se pueden probar cargas de imagenes en mensajes de herramienta y medir el efecto de la cache LRU.
- Analisis de razonamiento numerico: los tokens de esfuerzo permiten comparar calidad frente a coste computacional en tareas matematicas dentro del entorno R9700.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica citada es una perplejidad de 1,9636 para el checkpoint hermano 1214-UNCENSORED (`q2p875q4`), no para este contenedor.

## Requisitos de hardware
- VRAM estimada: el contenedor ocupa 191,32 GiB en disco; se disena para dos Radeon AI PRO R9700 (32 GB cada una, 64 GB en total) con TP=2, por lo que el modelo no cabe en una sola GPU consumer.
- GPU recomendadas: exclusivamente AMD Radeon AI PRO R9700 (gfx1201, RDNA 4). No hay soporte documentado para A100, H100 ni RTX 4090.
- Compatibilidad consumer: no cabe en GPU consumer convencionales; requiere el par de R9700.
- Despliegue: solo mediante el fork `drwolfen/deepseek-v4.1-flash-r9700-affinity` del motor `affinity` (v6.12.0 recomendado). No funciona en llama.cpp, vLLM, Ollama ni TGI.
- Dependencias: ROCm 10.1.0-full con HIP C ABI, motor Rust de 19 crates, `--host-pool-mib 240000` para `mxfp4mix`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-MoonMath-aff (este) | MoE 40 capas, 384 expertos | no disponible | 2,875 bpw affinity | deepseek-license | Solo motor affinity en RDNA 4 |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-aff | MoE, misma familia | no disponible | `q2p875q4` + `vision.safetensors` | deepseek-license | Motor affinity v6.11.0+ |
| DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw | MoE, misma familia | no disponible | 2,875 bpw | deepseek-license | Motor affinity v5.0.0+ |
| DeepSeek-V4.1-Flash-0925 (contenedor affinity) | MoE, misma familia | no disponible | 2,875 bpw | deepseek-license | Motor affinity v5.0.0+ |

Las alternativas comparables son otros contenedores de la misma familia publicados por el mismo autor; no hay datos publicados para comparar con modelos de otros ecosistemas.

## Limitaciones y advertencias
- Licencia `deepseek-license` con restricciones comerciales; revisar los terminos antes de cualquier uso en produccion.
- Es una cuantizacion personal de una edicion "uncensored" de la comunidad, no una release oficial de DeepSeek; la calidad y la seguridad no estan garantizadas.
- Dependencia total del motor `affinity` y del fork de drwolfen: no hay soporte en llama.cpp, vLLM ni SGLang, lo que limita la portabilidad.
- Regla estricta de emparejamiento: no mezclar `.aff`, `.dspark.aff`, tablas Engram ni shards ViT entre revisiones (1214, 1017-MoonMath, 1017-UNCENSORED, 0925).
- La cuantizacion a 2,875 bpw implica perdida de precision frente a FP8; el impacto en calidad no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas; el caracter "uncensored" agrava el riesgo de contenido inapropiado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Hardware muy restringido: solo dos R9700 con ROCm 10.1.0-full; no hay soporte para NVIDIA.
- La model card recomienda la release 1214 sobre esta 1017 para nuevos despliegues.

## Enlaces
- Hugging Face: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Release recomendada 1214: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff
- Contenedor hermano 1017-UNCENSORED: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw
- Contenedor 0925: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw
- Motor affinity (fork R9700): https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity
- Release v6.12.0: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.12.0
- Proyecto affinity original: https://codeberg.org/StillDeadcode/affinity
