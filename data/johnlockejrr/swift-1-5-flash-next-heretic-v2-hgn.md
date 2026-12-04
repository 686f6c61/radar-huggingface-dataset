# johnlockejrr/Swift-1.5-Flash-Next-Heretic-V2-HGN

## Resumen

Swift 1.5 Flash-Next Heretic V2 HGN es una conversión comunitaria de pesos del modelo Swift 1.5 Flash-Next, una variante post-entrenada de Qwen3.8-Flash-Next, en su versión "Heretic V2" (pesos abliterados, sin comportamiento de rechazo) y especializada en código e ingeniería inversa. El autor de la conversión es johnlockejrr, que parte del GGUF IQ4_XS-plus publicado por trubisky y lo reencoda al formato propietario HGN v2 mediante la herramienta bf16-to-hgn. El resultado está pensado exclusivamente para el servidor halogen-flash-server sobre hardware AMD Strix Halo (gfx1151), no para transformers, vLLM ni llama.cpp.

El modelo conserva la arquitectura MoE de Qwen3.8-Flash-Next con atención híbrida (componentes SSM y transformer), e incorpora una cabeza MTP para decodificación especulativa, una torre de visión opcional y una tabla de n-gramas de 51.000 millones de parámetros en FP8. El checkpoint principal pesa 62,1 GiB y el conjunto completo del repositorio ronda los 111 GiB, con un total de 118,8 GB en el Hub.

Su relevancia es acotada pero concreta: demuestra el pipeline de conversión GGUF a HGN v2 para aceleradores AMD Strix Halo, con verificación de errores por familia de tensores y métricas de rendimiento preliminares (~56 tok/s por usuario, ~93 tok/s agregados a 4 concurrentes). No es un modelo de propósito general desplegable en infraestructura estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (transformer + SSM) derivada de Qwen3.8-Flash-Next, con cabeza MTP |
| Parametros totales | no disponible (el checkpoint principal ocupa 62,1 GiB; la tabla n-gram suma 51B parámetros adicionales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (origen IQ4_XS-plus), formatos HGN v2: I4R, HT4, Q6G64, FP8, BF16 |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | .hgn (HGN v2, spec 1.1.0); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.8-Flash-Next, un modelo MoE con atención híbrida que combina capas transformer con componentes de espacio de estados (SSM). Sobre esa base, ukisai aplicó el post-entrenamiento Swift 1.5, jeffpeng3 generó los pesos abliterados Heretic V2 y trubisky publicó un GGUF IQ4_XS-plus de 94,7 GB. Esta conversión decodifica ese GGUF y lo reencoda en los formatos HGN v2, añadiendo una segunda etapa de redondeo sobre la cuantización original.

La conversión usó el perfil v2 de bf16-to-hgn con la política `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, `--ht-beam 128`, semilla 0, y backend CUDA sobre una RTX 3090 (sm_86), en 35 minutos y 35 segundos. Se transformaron 1.658 tensores de origen en 2.349 de salida. La cabeza MTP (31 tensores `mtp.*`) se copió byte a byte desde el checkpoint publicado por peonist-ai, y la torre de visión (333 tensores BF16) se tomó del mismo repositorio. No hay datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO de las etapas originales.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código, con ajuste específico para ingeniería inversa según la model card.
- Sin comportamiento de rechazo (pesos abliterados): no aplica filtros de seguridad en las respuestas.
- Decodificación especulativa mediante cabeza MTP incluida en el checkpoint.
- Procesamiento de visión si se monta la torre de visión opcional (`qwen38-flash-next-vision.hgn`); sin ella el motor es solo texto.
- Tabla de n-gramas de 51B parámetros para recuperación y predicción de secuencias.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües más allá de en/zh: no disponible.

## Casos de uso

- Investigación en ingeniería inversa de binarios: el ajuste Heretic V2 está orientado explícitamente a esta tarea, por lo que puede emplearse para analizar y explicar fragmentos de código desensamblado o estructuras de bajo nivel en un entorno controlado.
- Evaluación de formatos de pesos propietarios: sirve como caso de referencia para estudiar el pipeline GGUF a HGN v2, la verificación de errores por familia de tensores y la reproducibilidad del conversor.
- Despliegue en estaciones AMD Strix Halo: es uno de los pocos checkpoints disponibles para halogen-flash-server sobre gfx1151, útil para validar el rendimiento del motor en ese hardware concreto.
- Generación de código sin restricciones en entornos de investigación cerrados: al carecer de comportamiento de rechazo, permite estudiar respuestas del modelo ante solicitudes que otros modelos filtran, siempre dentro de un marco legal.
- Procesamiento multimodal texto-imagen en local: montando la torre de visión opcional, puede describir o razonar sobre imágenes en inglés y chino sin depender de servicios en la nube.
- Benchmarking de cuantización: la tabla de errores de conversión (0,94% en expertos enrutados, 0,6-1,1% en proyecciones densas, 0,06% en mezcladores de hiperconexión) permite comparar la fidelidad de distintos esquemas de cuantización de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. La model card indica explícitamente "quality benchmarks pending". Solo hay métricas de velocidad del motor:

| Metrica | Valor |
|---|---|
| Throughput por usuario (512 tokens, MTP activo) | ~56 tok/s |
| Throughput agregado a 4 concurrentes | ~93 tok/s |
| Prefill a 6,1K tokens | ~1.800 tok/s |
| Tiempo de arranque | 12,5 s |

## Requisitos de hardware

- VRAM/residente: unos 62 GiB para el checkpoint principal, más la tabla de n-gramas mapeada en memoria (47,7 GiB) y 0,84 GiB adicionales si se usa la torre de visión.
- Hardware objetivo: AMD Strix Halo con 124 GiB de memoria unificada (gfx1151). La conversión se generó en una RTX 3090 (sm_86) con backend CUDA.
- GPU de consumo: no cabe en GPUs de consumo convencionales; requiere un sistema con memoria unificada grande como Strix Halo.
- Despliegue: exclusivamente mediante halogen-flash-server (versión 0.18.22 probada). No funciona en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: ver tabla de benchmarks; no hay mediciones con prompts largos ni con visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Flash-Next Heretic V2 HGN (este) | no disponible (62,1 GiB checkpoint) | no disponible | .hgn | swift-open-license-1.0 | Solo halogen-flash-server |
| Swift-1.5-Flash-Next-Heretic-ReverseEngineer (base) | no disponible | no disponible | GGUF IQ4_XS-plus (94,7 GB) | no disponible | GGUF, cargable en llama.cpp |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible | no disponible | .hgn | no disponible | halogen-flash-server |
| Qwen3.8-Flash-Next (arquitectura base) | no disponible | no disponible | safetensors/GGUF | no disponible | Ecosistema estándar |

## Limitaciones y advertencias

- Modelo sin censura: el comportamiento de rechazo se ha eliminado deliberadamente; la responsabilidad legal del uso recae en el usuario.
- Conversión no cualificada por los autores de los proyectos upstream; es una aportación comunitaria sin validación oficial.
- Doble redondeo: parte de un GGUF ya cuantizado a 4 bits, por lo que el error acumulado respecto a los pesos BF16 originales no está medido.
- La comparación byte a byte entre backend CUDA y CPU no se realizó; el conversor solo está cualificado en sm_89 y esta ejecución usó sm_86.
- La cabeza MTP es la original, entrenada contra el tronco estándar y no contra los pesos Heretic, lo que puede degradar la calidad de la decodificación especulativa.
- Formato propietario: no hay portabilidad a otras herramientas de inferencia, lo que limita su uso en producción fuera de halogen-flash-server.
- Solo inglés y chino; sin datos sobre contexto máximo ni sobre tool calling.
- Licencia swift-open-license-1.0: conviene revisar sus términos antes de cualquier uso comercial, ya que está etiquetada como "other".
- Riesgo de alucinación y sesgos: no hay evaluación publicada, por lo que no puede descartarse ninguno de los dos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Swift-1.5-Flash-Next-Heretic-V2-HGN
- Modelo base (GGUF): https://huggingface.co/trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer
- Checkpoint HGN de referencia: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Conversor: https://github.com/Quat3rnion/bf16-to-hgn
- Servidor de inferencia: https://github.com/peonist-ai/halogen-flash-server
- Especificación HGN: https://github.com/jtsylve/hgn-spec
