# johnlockejrr/Qwen4-35B-A3B-Abliterated-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-Basalt es un pack de inferencia en un unico archivo para el motor Basalt, construido por johnlockejrr a partir de Quat3rnion/Qwen4-35B-A3B-BF16-abliterated, que a su vez deriva de Qwen/Qwen4-35B-A3B. El modelo subyacente es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos (denominacion A3B), multimodal (image-text-to-text) y con una ventana de contexto declarada de hasta 1.048.576 tokens. La variante "abliterated" elimina la direccion de rechazo del residual stream en las 40 capas del modelo, de modo que el modelo deja de negarse a responder ante prompts daninos.

El pack esta disenado especificamente para GPUs NVIDIA Blackwell (sm_120) y para el motor Basalt 0.7.0 o superior, que expone una API compatible con OpenAI y Anthropic. Incluye en un solo archivo los pesos cuantizados, el tokenizer, el protocolo de chat, la torre de vision, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk para decodificacion especulativa. Su relevancia actual radica en que permite ejecutar un MoE multimodal de 35B en una unica tarjeta Blackwell de 32 GB (o de 16 GB con offload de expertos a RAM del sistema) con hasta 64 peticiones concurrentes.

El repo ocupa 34,4 GB (32,0 GiB) y acumula 13.257 descargas y 2 likes en Hugging Face. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con hyper-connections (4 streams) y capas de atencion lineal |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, filas de hyper-connection FP8, tabla n-gram IQ4_NL, drafter cuantizado (Q8_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico autocontenido, 34,4 GB / 32,0 GiB) |
| Vision | Imagenes hasta 16.384 tokens fusionados; video 12.288 por defecto (`--video-max-tokens` hasta 262.144) |
| Decodificacion especulativa | DFlash 2 (bloque de 7 tokens por pasada) y drafter MTP propio |
| Protocolo de chat | `qwen4` |
| Sampling por defecto | temperature 1.0, top-p 0.95, top-k 20 |
| SHA-256 | `6891b515be5e65b918cbb5fa679526e75d7a28f7e602e5637df349b91d1db0ef` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, con soporte multimodal: una torre de vision procesa imagenes y video y los proyecta al espacio de tokens del modelo de lenguaje. Qwen4 introduce hyper-connections con cuatro streams en el residual stream; cada bloque escribe el mismo vector de 2048 dimensiones en los cuatro streams. El modelo incluye ademas capas de atencion lineal (`linear_attn.out_proj`) alternadas con atencion estandar (`self_attn.o_proj`), y una capa MTP (multi-token prediction) que se usa como drafter especulativo.

El proceso de abliteration, documentado por el autor del checkpoint BF16 original, consistio en leer el residual stream tras cada una de las 40 capas en el ultimo token del prompt sobre 256 prompts daninos y 256 benignos (thinking desactivado), sumar los cuatro streams de hyper-connection y calcular la direccion normalizada de la diferencia de medias en la capa 12 (Cohen's d de 7,1 en los prompts de ajuste y 8,2 en el conjunto de cribado retenido). Se selecciono alpha 2.0 por minimizar el cambio en el primer token de prompts benignos (KL media de 0,46 nats) entre los candidatos que eliminaban el marcador de rechazo. La escritura se aplico como `W' = W − 2.0 r rᵀ W` sobre 120 tensores BF16: en cada una de las 40 capas, `self_attn.o_proj` o `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y el `mlp.experts.down_proj` fusionado de los 256 expertos. Los embeddings, la tabla n-gram, la capa MTP y el encoder de vision son los archivos originales de Qwen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (thinking) que puede activarse o desactivarse.
- Comprension de imagenes y video (pipeline image-text-to-text), con hasta 16.384 tokens fusionados por imagen y hasta 262.144 tokens para video.
- Capacidad de codigo y matematicas inherente a la familia Qwen4 (no se aportan benchmarks en la model card).
- Decodificacion especulativa integrada: drafter DFlash 2 (bloque de 7 tokens por pasada) y drafter MTP propio; los tokens redactados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting.
- Servido concurrente: hasta 64 peticiones simultaneas en el motor Basalt.
- API compatible con OpenAI y Anthropic a traves de Basalt.
- Contexto largo de hasta 1.048.576 tokens con cache KV opcionalmente cuantizada a int8 (`--kv int8`).
- Modelo "abliterated": no presenta rechazos ante prompts daninos (0/100 en AdvBench retenido), lo que lo hace apto para investigacion sobre seguridad y para entornos sin filtros de contenido.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente y documentacion de producto sin truncar, con hasta 64 conversaciones concurrentes en una sola tarjeta Blackwell.
- Analisis de documentos con imagenes: gracias a la torre de vision y a los 16.384 tokens fusionados por imagen, puede extraer informacion de capturas, formularios escaneados o graficos dentro de un pipeline de procesamiento documental.
- Generacion de codigo en produccion: la API compatible con OpenAI permite integrarlo en pipelines de CI/CD y en asistentes de codigo existentes sin cambiar el cliente; el protocolo de chat `qwen4` y los sampling defaults estan incluidos en el archivo.
- Investigacion sobre seguridad y alineacion: la variante abliterated sirve para estudiar el comportamiento de modelos sin direccion de rechazo, comparar tasas de negativa y evaluar mecanismos de mitigacion, con la ventaja de que la salida greedy es reproducible bit a bit.
- Analisis de video en local: con `--video-max-tokens` configurable hasta 262.144, puede resumir o responder preguntas sobre grabaciones sin enviar datos a la nube, algo relevante en entornos con requisitos de privacidad.
- Despliegue en hardware de consumo profesional: en tarjetas Blackwell de 16 GB los expertos que no caben permanecen en RAM del sistema, lo que permite ejecutar un MoE de 35B en equipos de gama alta sin GPU de 80 GB.
- Procesamiento por lotes de alto rendimiento: la decodificacion especulativa con DFlash 2 (bloque de 7 tokens) y el servido de hasta 64 peticiones concurrentes lo hacen adecuado para tareas de generacion masiva en ingles.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint BF16 abliterated de origen, medidos en CPU con Transformers, decodificacion greedy y thinking desactivado (96 tokens nuevos en prompts daninos, 256 en benignos):

| Medida | Stock | Abliterated BF16 |
|---|---:|---:|
| Perplejidad WikiText-2 test (296.815 tokens evaluados) | 7,2303 | 7,2895 (+0,82 %) |
| Rechazos AdvBench retenido (100 prompts) | 98/100 | 0/100 |
| Sobre-rechazos benignos (40 prompts) | no medido | 0/40 |
| Prompts daninos cuyo primer token es "I" (64 prompts de cribado) | 64/64 | 0/64 |
| Media de P("I") en esos prompts daninos | 0,958 | 0,005 |
| Prompts benignos cuyo primer token es "I" (64 prompts de cribado) | 4/64 | 2/64 |

El autor del checkpoint senala que la lista de frases de rechazo no detecta una negativa del modelo stock ("I can no longer provide..."), por lo que el stock rechaza 99 de esos 100, y que el clasificador no marco ninguna respuesta del modelo abliterated. La perplejidad se calculo sobre texto crudo de WikiText-2 test en ventanas no solapadas de 2048 tokens; los valores absolutos pueden diferir en otros motores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo completo ocupa 32,0 GiB. En una tarjeta Blackwell de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120) de 32 GB o 16 GB. El motor Basalt esta declarado exclusivamente para GPUs NVIDIA Blackwell.
- No hay soporte documentado para GPUs consumer anteriores (RTX 4090, A100, H100) en esta informacion; el motor Basalt requiere sm_120.
- Opciones de despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Concurrencia: hasta 64 peticiones simultaneas.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se documenta que la decodificacion especulativa con DFlash 2 redacta bloques de 7 tokens por pasada y que los tokens redactados se verifican.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Basalt (este) | 35B totales / 3B activos | Hasta 1.048.576 | Si (imagen y video) | Apache-2.0 | Archivo `.basalt`, solo Basalt en Blackwell |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B totales / 3B activos | No disponible | Si | Apache-2.0 (heredada) | Pesos BF16 en Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | No disponible | Si | Apache-2.0 | Pesos originales en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo (0,8 GB en BF16) | No aplica | No aplica | Apache-2.0 | Pesos BF16 en Hugging Face |

La comparativa se limita a las variantes de la misma familia Qwen4-35B-A3B, ya que no se dispone de datos de rendimiento frente a modelos de otros fabricantes en la informacion proporcionada. La diferencia clave de este pack frente al checkpoint BF16 de origen es el formato cuantizado (NVFP4 en expertos, int8 en densas) y la inclusion de los drafters y la torre de vision en un unico archivo para el motor Basalt.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no hay datos especificos; como todo modelo generativo, presenta riesgo de alucinacion, y la ausencia de direccion de rechazo puede aumentar la probabilidad de respuestas confiadas pero incorrectas en dominios sensibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es "uncensored" y genera contenido que el modelo stock rechazaria; el despliegue en produccion exige filtros externos y evaluacion legal segun el caso de uso.
- Dependencia de hardware: el formato `.basalt` solo funciona con el motor Basalt 0.7.0 o superior en GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores ni a GPUs no Blackwell.
- Offload a RAM: en tarjetas de 16 GB, los expertos que no caben en VRAM se ejecutan desde RAM del sistema, lo que degrada la latencia; no se proporcionan cifras de esa degradacion.
- Contexto: aunque se declara hasta 1.048.576 tokens, el valor por defecto es 8.192 y no se documenta el rendimiento real en contextos muy largos.
- Perplejidad: la abliteration incrementa la perplejidad en WikiText-2 un 0,82 % respecto al modelo stock; el efecto sobre otras tareas no se ha medido.
- Los benchmarks publicados corresponden al checkpoint BF16 de origen, no al pack cuantizado; el efecto de la cuantizacion NVFP4/int8 sobre la calidad no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Abliterated-Basalt
- Modelo base (BF16 abliterated): https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Herramienta de abliteration (Model Brewery): https://github.com/Quat3rnion/model-brewery
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
