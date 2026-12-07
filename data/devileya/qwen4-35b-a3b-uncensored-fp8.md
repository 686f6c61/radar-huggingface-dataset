# devileya/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una cuantización en FP8 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario devileya. Se trata de una copia del modelo base Qwen4-35B-A3B (arquitectura MoE de la familia Qwen4) a la que se le ha aplicado una edición de "uncensoring" que modifica 78 tensores en las capas 8 a 33, y que posteriormente se ha recuantizado a FP8 reproduciendo exactamente el layout de ficheros del release oficial Qwen/Qwen4-35B-A3B-FP8.

El modelo conserva la arquitectura MoE del original (35B parámetros nominales en la nomenclatura, aunque el recuento real de safetensors asciende a 56.823.261.843 parámetros almacenados, incluyendo torre de visión, cabecera MTP y expertos), con atención lineal e híbrida, y se sirve mediante SGLang con decodificación especulativa NEXTN. Su relevancia actual radica en que ofrece una alternativa FP8 de aproximadamente la mitad del tamaño de los pesos BF16 (60 GB frente a 114 GB) manteniendo la clase de velocidad del release oficial FP8, lo que permite desplegarlo en una única GPU de 96 GB.

La licencia es Apache 2.0, heredada del modelo base. No se han publicado resultados de benchmarks públicos sobre esta copia FP8 concreta; las cifras de capacidad y rechazo del modelo original se midieron sobre los pesos BF16 y no se han re-evaluado aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4) con atención lineal e híbrida, torre de visión y cabecera MTP |
| Parametros totales | 56.823.261.843 (recuento real de safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible (la model card menciona prompts de 14K tokens en pruebas, sin especificar el máximo) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalas por bloque de 128x128); pesos no editados conservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout idéntico al release oficial Qwen4-35B-A3B-FP8) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento. Parte de OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen4-35B-A3B. La edición de uncensoring afecta a 78 tensores en las capas 8 a 33; en el layout FP8 esos 78 tensores se mapean a 6.708 tensores almacenados: 6.656 corresponden a `down_proj` de expertos (26 capas x 256 expertos) recuantizados desde BF16 a FP8 por bloques, y 52 corresponden a `shared_expert.down_proj`, `linear_attn.out_proj` y `self_attn.o_proj`, copiados sin cambios (el release oficial FP8 los mantiene en BF16). El resto de tensores (tabla de embeddings, torre de visión, cabecera MTP, router y demás proyecciones) son bytes idénticos al FP8 oficial.

La receta de cuantización reproduce byte a byte el release oficial: cada peso de experto se almacena como `float8_e4m3fn` con una escala por bloque de 128x128 (`weight_scale_inv`), redondeando tanto la escala como los pesos escalados a BF16 antes de convertir a FP8. El autor verificó el cuantizador sobre dos capas no editadas (capas 2 y 38, 512 tensores de expertos) obteniendo salida byte-idéntica al FP8 oficial. La arquitectura subyacente incluye atención lineal (con backends flashinfer para prefill y decode), estado SSM en bfloat16 y decodificación especulativa NEXTN con 3 pasos y 4 tokens draft.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (se desactiva con `enable_thinking: false` en `chat_template_kwargs`).
- Capacidades multimodales: la arquitectura incluye torre de visión, aunque no se han medido resultados de visión en esta copia FP8.
- Tool calling y function calling: soportado mediante el parser `qwen4` de SGLang (`--tool-call-parser qwen4`).
- Razonamiento multi-paso y uso como agente: el parser de razonamiento `qwen4` y el modo thinking están integrados en el servidor.
- Decodificación especulativa NEXTN (3 pasos, 4 tokens draft) para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento de rechazo reducido por la edición de uncensoring (los números de rechazo del modelo base se midieron en BF16, no en esta copia).

## Casos de uso

- Despliegue en una única GPU de 96 GB: el modelo ocupa 60 GB en FP8, por lo que cabe en una RTX PRO 6000 Blackwell (96 GB) o una H100/H200/A100 de 80-96 GB con margen para caché KV, permitiendo servir el modelo sin sharding.
- Servicio de chat multi-turno con thinking: el modo thinking por defecto y el parser de razonamiento de SGLang permiten construir asistentes que razonan antes de responder, con throughput de hasta 2.832 tokens/s agregados a 64 peticiones paralelas.
- Pipelines de agentes con tool calling: la integración del parser `qwen4` en SGLang facilita conectar el modelo a herramientas externas y flujos multi-paso en producción.
- Procesamiento de prompts largos: las pruebas muestran manejo de prompts de 14K tokens con latencias de 2,7 s (una petición) y 17,1 s (16 peticiones paralelas), adecuado para resumen y análisis de documentos extensos.
- Generación de código y matemáticas: aunque no se han medido benchmarks específicos en esta copia, el modelo base Qwen4-35B-A3B está orientado a tareas de código y razonamiento; el despliegue FP8 mantiene la clase de velocidad del release oficial.
- Investigación sobre alineación y seguridad: al ser una variante uncensored, sirve para estudiar comportamientos de rechazo y sesgo en modelos abiertos, siempre con las salvaguardas adecuadas.
- Evaluación comparativa de cuantizaciones: el layout byte-idéntico al FP8 oficial permite comparar el efecto de la edición de uncensoring frente al modelo original con la misma infraestructura de serving.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con SGLang, MTP NEXTN (3 pasos, 4 tokens draft) y thinking desactivado:

| Peticiones paralelas | Tokens/s totales | Tokens/s por petición | TTFT mediano |
|---|---|---|---|
| 1 | 217 | 229 | 0,12 s |
| 4 | 602 | 165 | 0,23 s |
| 8 | 1.149 | 156 | 0,24 s |
| 16 | 1.931 | 130 | 0,26 s |
| 32 | 2.773 | 94 | 0,37 s |
| 64 | 2.832 | 86 | 0,38 s |

Comparativa de latencia con prompts largos frente al FP8 oficial en el mismo servidor y GPU:

| Carga | FP8 oficial | Este repositorio |
|---|---|---|
| Un prompt de 14K tokens | 2,7 s | 2,7 s |
| 16 prompts paralelos de 3,6K tokens | 7,7 s | 6,4 s |
| 16 prompts paralelos de 14K tokens | 18,1 s | 17,1 s |

No se han ejecutado benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) sobre esta copia FP8. Tampoco se han medido visión, tool calling, contexto largo, modo thinking ni la tasa de aceptación de MTP como número.

## Requisitos de hardware

- VRAM estimada: 60 GB de pesos FP8; con caché KV y overhead de SGLang, se recomienda al menos 80 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, configuración medida por el autor), H100/H200 (80-141 GB), A100 80 GB.
- Cabe en GPU consumer: no en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere al menos una GPU de 80 GB.
- Opciones de despliegue: SGLang con soporte Qwen4 (build con el PR de soporte), flags `--tp 1 --mem-fraction-static 0.85 --qsa-indexer-dtype fp8_e4m3 --linear-attn-prefill-backend flashinfer --linear-attn-decode-backend flashinfer --mamba-ssm-dtype bfloat16 --speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4 --reasoning-parser qwen4 --tool-call-parser qwen4`.
- Throughput: hasta 2.832 tokens/s agregados a 64 peticiones paralelas; el rendimiento se estabiliza a partir de 32 peticiones en esta configuración.
- TTFT: 0,12 s con una petición, 0,38 s con 64 peticiones paralelas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8 (este) | 56,8B almacenados | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | no disponible en la información | no disponible | FP8 | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | no disponible en la información | no disponible | BF16 (114 GB) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos alternativos de otras familias. Frente al FP8 oficial, este repositorio difiere solo en los 78 tensores editados y presenta latencias equivalentes o ligeramente mejores en las pruebas del autor. Frente al BF16 uncensored, reduce el tamaño a la mitad (60 GB frente a 114 GB) manteniendo la clase de velocidad del FP8 oficial.

## Limitaciones y advertencias

- Comportamiento de seguridad reducido por la edición de uncensoring; el usuario es responsable del uso que haga del modelo.
- Hereda los sesgos y limitaciones de Qwen4-35B-A3B y de la edición de uncensoring; no se han medido específicamente en esta copia FP8.
- Riesgo de alucinación: no evaluado en esta cuantización; los benchmarks del modelo base se midieron en BF16.
- No se han medido visión, tool calling, contexto largo ni modo thinking en esta copia FP8, por lo que su comportamiento en esas capacidades es desconocido.
- No se ha medido la tasa de aceptación de MTP como número; las cifras de velocidad se obtuvieron con MTP activado.
- El contexto máximo no está especificado en la información disponible; las pruebas usan prompts de hasta 14K tokens.
- Idiomas soportados no especificados.
- Requiere un build de SGLang con soporte Qwen4 (PR específico); no funciona con versiones estándar sin ese soporte.
- Licencia Apache 2.0 permite uso comercial, pero la reducción de salvaguardas puede implicar obligaciones adicionales según la jurisdicción y el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devileya/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base (uncensored, BF16): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Scripts de construcción: https://github.com/Catlyn-Lab/qwen4-uncensored-fp8
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
