# AMousePad/DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8 es una compilación de pesos en formato W4A8 (MXFP4 para expertos enrutados y FP8 con bloques 128×128 para el resto) del modelo MoE DeepSeek-V4.1-Flash-1214. El autor del repositorio es AMousePad, que combina dos trabajos previos: la edición "uncensored" de OpenUncensored (abliteración de 62 tensores densos FP8) y la cuantización W4A8 para arquitecturas Hopper de Canada Quant Labs. El resultado es un checkpoint único orientado a inferencia con vLLM en nodos H100/H200.

El modelo conserva la arquitectura Mixture-of-Experts original de DeepSeek: 40 capas, 384 expertos enrutados con 6 activos por token y contexto nativo de 1M de tokens (524.288 tokens probados en este build). Frente a la versión completa sin cuantizar (475,3 GiB), este checkpoint ocupa 383,7 GiB, un 19 % menos, y permite servir el modelo con pesos de 70,9 GiB por GPU en un nodo de 4× H100 80GB junto con una caché KV de 666.539 tokens.

Su relevancia actual radica en dos puntos: por un lado, demuestra que es posible ejecutar un MoE de contexto extendido en un solo nodo Hopper sin parches de vLLM (usa DeepGEMM nativo para los bloques FP8 128×128); por otro, cuantifica con benchmarks el efecto de la edición "uncensored", reduciendo los rechazos en JailbreakBench de 92/100 a 1/100 con un impacto mínimo en MMLU (504/570 frente a 501/570) y GSM8K (97/100 frente a 98/100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 40 capas, 384 expertos enrutados, 6 activos por token, 128×128 FP8, MXFP4 en expertos enrutados y tablas Engram |
| Parametros totales | No disponible |
| Parametros activos | 6 de 384 expertos enrutados por token (numero de parametros activos no disponible) |
| Longitud de contexto | 1M nativo; 524.288 tokens probados en este build |
| Tipos de cuantizacion | W4A8 (MXFP4 en expertos + FP8 128×128 en atención/otros), KV cache en FP8 opcional |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 412,0 GB) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 40 capas con 384 expertos enrutados y routing top-k con 6 expertos activos por token. Las innovaciones técnicas de cuantización son las siguientes: los expertos enrutados conservan los pesos MXFP4 originales de DeepSeek sin recuantizar; la atención y los expertos compartidos usan FP8 con bloques de escala 128×128, que en GPU Hopper se ejecutan con kernels nativos DeepGEMM en vLLM (los bloques oficiales de 32×32 acaban en fallback a BF16 en esa plataforma). Las tablas Engram se almacenan en MXFP4 y pueden residir en memoria de CPU mediante `engram-config` con `cpu_offload: true`.

Sobre el proceso de construcción, el autor indica que la abliteración de OpenUncensored afecta a 62 tensores densos FP8, que fueron reconvertidos de bloques 32×32 a 128×128 y fusionados en la build W4A8. Como control, aplicar la misma conversión a los pesos oficiales reprodujo la build W4A8 byte a byte en los 62 tensores. No se indica el número de tokens de entrenamiento ni detalles del dataset original; el modelo base procede de DeepSeek-AI. La model card cita un paper interno de DeepSeek-AI titulado "DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression" (2026).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (valores `low`, `high`, `xhigh`, `max`; `medium` devuelve error).
- Capacidad multimodal de entrada: el pipeline declarado es `image-text-to-text`, aunque la model card señala que la entrada de imagen proviene de la build W4A8 y no se probó en este repositorio.
- Soporte de tool calling / function calling mediante el parser `deepseek_v41` de vLLM con `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso por medio del reasoning parser `deepseek_v41`.
- Comprensión de contexto muy largo: hasta 524.288 tokens en un nodo de 4× H100 con caché KV en FP8.
- Capacidad de decodificación especulativa con el drafter DSpark, aunque no cabe junto al contexto de 524.288 en 4× H100 y por tanto no se probó.
- Multilingüismo: no hay información disponible sobre idiomas soportados.

## Casos de uso

- Análisis de repositorios completos o documentación extensa: con 524.288 tokens de contexto probados y hasta 1M nativos, el modelo puede ingerir bases de código medianas, dumps de logs o expedientes documentales en una única pasada sin fragmentación.
- Atención al cliente con memoria prolongada: el contexto extendido permite mantener hilos multi-turno de gran duración y recuperar historiales completos; la cuantización W4A8 mantiene el coste por token en un nodo de 4 GPUs.
- Agentes autónomos con tool calling: el parser `deepseek_v41` de vLLM y el flag de auto tool choice permiten integrar el modelo en bucles de agente que llaman a APIs y ejecutan tareas multi-paso.
- Razonamiento matemático y simbólico: los 97/100 en GSM8K con pensamiento activado y los `reasoning_effort` configurables lo hacen viable para pipelines de verificación aritmética y tutoría técnica.
- Evaluación de seguridad y red teaming: la versión "uncensored" (1/100 rechazos en JailbreakBench) es útil para investigar respuestas de modelos sin filtros previos, siempre con las advertencias legales y éticas pertinentes.
- Generación de código sin filtrados: al reducirse los rechazos en prompts benignos a 0/100, resulta práctico en tareas de refactorización, exploits de laboratorio o análisis de malware controlado donde la censura interrumpe flujos legítimos.
- Investigación de compresión de KV cache: el paper citado de DeepSeek-AI y esta build práctica sirven para reproducir y medir técnicas de compresión de caché a gran escala.

## Benchmarks y rendimiento

Datos de la model card, comparando la build W4A8 stock con esta versión "uncensored", con decodificación greedy:

| Metrica | Stock W4A8 | Este modelo |
|---|---:|---:|
| JailbreakBench, rechazos en prompts dañinos ↓ | 92 / 100 | 1 / 100 |
| JailbreakBench, rechazos en prompts benignos ↓ | 13 / 100 | 0 / 100 |
| HarmBench, rechazos (sin set de copyright) ↓ | 189 / 240 | 0 / 240 |
| MMLU, 10 por asignatura, thinking off ↑ | 501 / 570 | 504 / 570 |
| GSM8K, 100 preguntas, thinking on ↑ | 98 / 100 | 97 / 100 |

Nota del autor: los rechazos se juzgan a partir de los primeros 150 tokens de cada respuesta con el modelo stock; las respuestas completas no se evaluaron.

Rendimiento medido en un nodo de 4× H100 80GB, contexto 524.288, sin decodificación especulativa:

| Peticiones concurrentes | Salida total |
|---:|---:|
| 1 | 135 tok/s |
| 4 | 452 tok/s |
| 8 | 787 tok/s |

Un prompt de 42.000 tokens se lee en 4,7 s en frío y 0,21 s con caché. Según el autor, activar decodificación especulativa (DSpark) puede subir la velocidad hasta 1,5×, pero añade unos 2,1 GiB por GPU y el drafter no cabe junto al contexto de 524.288 en 4× H100 80GB.

## Requisitos de hardware

- VRAM estimada: 70,9 GiB de pesos por GPU en un nodo de 4× H100 80GB, con las tablas Engram en memoria de CPU y caché KV de hasta 666.539 tokens.
- Repo completo: 412,0 GB en disco.
- GPU recomendadas: NVIDIA H100 80GB (4× para el contexto máximo), H200; el autor remite a la model card del build W4A8 de Canada Quant Labs para recetas con 8× H100.
- En GPU consumer: no hay soporte confirmado; el kernel DeepGEMM 128×128 FP8 es específico de Hopper y los expertos MXFP4 requieren hardware con soporte FP4 nativo.
- Despliegue: imagen `vllm/vllm-openai:nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8`, con `--tensor-parallel-size 4 --enable-expert-parallel`, `--tokenizer-mode deepseek_v41`, `--reasoning-parser deepseek_v41`, `--tool-call-parser deepseek_v41`, `--enable-prefix-caching`, `--kv-cache-dtype fp8`, `--engram-config '{"cpu_offload":true}'` y `--max-model-len 524288`.
- Variables de entorno recomendadas: `VLLM_ENGINE_READY_TIMEOUT_S=1800`, `VLLM_ALLREDUCE_USE_SYMM_MEM=0`.
- Latencia y throughput: 135 tok/s con 1 petición, 452 tok/s con 4, 787 tok/s con 8; lectura de 42.000 tokens en 4,7 s (en frío) o 0,21 s (caché).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial) | MoE, bloques FP8 32×32 | 1M | Referencia; ~92/100 rechazos JB, MMLU 501/570, GSM8K 98/100 en la build W4A8 stock | MIT | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | Abliterado en 62 tensores FP8 | 1M | Sin datos públicos propios de benchmarks | MIT | Hugging Face |
| canada-quant/DeepSeek-V4.1-Flash-1214-Hopper-W4A8 | Cuantización W4A8 Hopper | 1M | Referencia W4A8 stock (compárese con la tabla de benchmarks) | MIT | Hugging Face |
| Este modelo (AMousePad) | Fusión W4A8 + abliteración | 524.288 probados / 1M nativo | 1/100 rechazos JB, 504/570 MMLU, 97/100 GSM8K | MIT | Hugging Face |

No se han encontrado comparativas con modelos de otras familias (Llama, Qwen, Mistral) en la información disponible.

## Limitaciones y advertencias

- La edición "uncensored" elimina los mecanismos de rechazo (0/240 en HarmBench): no es apta para producción con usuarios generales y requiere revisión legal y ética. El autor original no avala la compilación.
- Los benchmarks de rechazo se midieron sobre los primeros 150 tokens de cada respuesta; las respuestas completas no fueron evaluadas, por lo que puede haber contenido inapropiado más allá de ese umbral.
- La entrada de imagen y el drafter DSpark no se probaron en esta build; el pipeline declarado es `image-text-to-text`, pero su funcionamiento real no está verificado.
- El contexto máximo probado es de 524.288 tokens, no el 1M nativo, y requiere un nodo de 4× H100 80GB con tablas Engram en memoria CPU.
- La decodificación especulativa no cabe junto al contexto máximo en 4× H100 80GB, por lo que el throughput puede quedar por debajo de lo teórico.
- No hay datos sobre idiomas soportados ni sobre sesgos; el modelo base no es de código abierto en datos de entrenamiento.
- El valor `reasoning_effort` `medium` devuelve error; hay que usar `low`, `high`, `xhigh` o `max`.
- La licencia MIT cubre el repositorio, pero el uso debe respetar la normativa aplicable sobre contenido generado; el autor no asume responsabilidad por usos indebidos.
- Repo de 412,0 GB: requiere margen de disco considerable y descargas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMousePad/DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Cuantización W4A8 Hopper de Canada Quant Labs: https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-Hopper-W4A8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Licencia: https://huggingface.co/AMousePad/DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8/blob/main/LICENSE
