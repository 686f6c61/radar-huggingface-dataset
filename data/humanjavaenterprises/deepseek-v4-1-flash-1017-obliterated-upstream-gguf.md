# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF es una cuantización GGUF en formato IQ2_XXS mix, con matriz de importancia (imatrix) propia, del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated, un DeepSeek-V4.1-Flash de 748.494.643.824 parámetros totales con la dirección de rechazo ablacionada. Lo publica HumanjavaEnterprises y está pensado para ejecutarse con llama.cpp upstream sobre una única tarjeta de 96 GB más memoria RAM del sistema.

El modelo base es un MoE de 748B con ablación de rechazo, lo que reduce las negativas del modelo original (de 19/20 a 7/20 en la comprobación de 20 prompts del autor). La cuantización emplea un mapa de tipos por tensor GSQ-RCO de ISTA-DASLab y una imatrix calculada por el autor que cubre los 15.360 expertos. El repo ocupa 252,1 GB y la licencia es MIT.

Es relevante ahora porque demuestra que un modelo de casi 750B puede servirse con llama.cpp en hardware de gama alta pero asequible (una H100/A100 de 96 GB + RAM), con throughput medido de 63-74 tok/s en decodificación y 80-102 tok/s con decodificación especulativa DSpark en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (DeepSeek-V4.1-Flash), transformer con expertos enrutados; inferencia vía llama.cpp |
| Parametros totales | 748.494.643.824 (~748B) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (configurable con `-c`) |
| Tipos de cuantizacion | GGUF IQ2_XXS mix (~2,6 bits por peso), con mapa de tipos por tensor GSQ-RCO |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (26 shards, `00001-of-00026`), con `SHA256SUMS` |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un entrenamiento nuevo. El autor indica explícitamente que no realizó ablación, fine-tuning ni merging propios: parte de `OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated` (rev `29a9f99`), un checkpoint de 748B MoE con la dirección de rechazo ya ablacionada, y lo cuantiza a IQ2_XXS mix con su propia imatrix, que cubre los 15.360 expertos. El mapa de tipos por tensor GSQ-RCO procede de ISTA-DASLab.

El modelo base usa una tabla Engram de 105 GB que se lee de forma perezosa desde disco. En inferencia, todos los expertos enrutados residen en RAM del host (126 GiB residentes con `-lm none`) y `--moe-cache-mib` mantiene en VRAM los más usados mediante una LRU (PR #29887 de llama.cpp). No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de entrenamiento en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline: no disponible, tags: conversational).
- Razonamiento y matemáticas: el autor midió GSM8K sin diferencias estadísticamente significativas frente a la cuantización base.
- Conocimiento general: MMLU equivalente a la cuantización base según el autor.
- Generación de código: se reporta throughput específico en código con DSpark (80-102 tok/s).
- Modo thinking opcional: los comandos de ejemplo lo desactivan con `enable_thinking: false`.
- Funcionamiento sin censura parcial: rechazos reducidos de 19/20 a 7/20 en el test de 20 prompts del autor.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Visión, audio: no disponibles.
- Decodificación especulativa con borrador DSpark (MIT, 8 GB) para acelerar código.

## Casos de uso

- Servicio de código asistido en local: con una tarjeta de 96 GB y el borrador DSpark se obtienen 80-102 tok/s en código (+30-45 % sobre decodificación normal, ~78-84 % de borradores aceptados), lo que hace viable un asistente de programación autocontenido.
- Inferencia sin conexión de un modelo de 748B: el flujo con llama-server y una H100/A100 de 96 GB + ~130 GB de RAM libre permite servir el modelo sin depender de APIs externas.
- Investigación sobre ablación de rechazo: el modelo sirve para estudiar hasta qué punto la cuantización a ~2,6 bits reintroduce comportamiento que la ablación eliminó; el autor planea comprobar rechazos en cuantizaciones de mayor precisión.
- Evaluación de cuantizaciones GGUF: la imatrix propia y el mapa GSQ-RCO por tensor lo convierten en un caso de estudio para medir el impacto de la cuantización en modelos MoE grandes (el autor reporta GSM8K/MMLU sin diferencias significativas frente a la cuantización base en las mismas preguntas).
- Despliegue en dos tarjetas de 96 GB: con todos los expertos en VRAM se alcanzan ≈160 tok/s en código y ≈104 en prosa con DSpark, adecuado para entornos de laboratorio con dos GPU de 96 GB.
- Aplicaciones conversacionales sin filtrado de seguridad: el autor advierte que el modelo no tiene tuning de seguridad y produce contenido que un modelo estándar rechaza, por lo que solo es apto en entornos controlados y bajo responsabilidad del usuario.
- Reproducción del pipeline de cuantización: el repositorio `deepseek-v41-upstream` documenta la receta y herramientas para que otros construyan sus propias cuantizaciones desde cualquier checkpoint DeepSeek-V4.1-Flash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta dos evaluaciones parciales: en 20 prompts en inglés, los rechazos bajan de 19/20 (cuantización base de ISTA) a 7/20, y GSM8K y MMLU coinciden con la cuantización base sin diferencia estadísticamente significativa. El autor califica explícitamente estos datos como no representativos de un benchmark (20 prompts, temperatura 0, thinking apagado, heurística de palabras clave revisada a mano, fecha 2026-12-25).

## Requisitos de hardware

- VRAM estimada: una tarjeta de 96 GB con ~130 GB de RAM libre del host; con dos tarjetas de 96 GB se usa ≈75 + ≈74 GiB de VRAM y prácticamente ninguna RAM del sistema.
- GPU recomendadas: H100/A100 de 96 GB (una o dos unidadades). El autor no menciona GPUs consumer.
- ¿Cabe en consumer GPU? No, según la información disponible: el modelo requiere al menos una tarjeta de 96 GB.
- Opciones de despliegue: llama.cpp upstream (build posterior al 2026-11-03, el autor usa `de5122d8`, `ca8daad1` y `29bf7a1b`), con llama-server, `--moe-cache-mib`, `-ot '_exps=CPU'`, `-fa on`, `-lm none` y decodificación especulativa DSpark.
- Latencia y throughput medidos:
  - Una tarjeta de 96 GB + ~130 GB de RAM: 63-74 tok/s decodificación, ~500-580 tok/s prefill (en caliente).
  - Con DSpark: código 80-102 tok/s, prosa 68-74 tok/s (medido el 2026-11-03).
  - Dos tarjetas de 96 GB con DSpark: código ≈160 tok/s, prosa ≈104 tok/s; con `--spec-draft-n-max 4` se alcanzan 172 tok/s en código, bajando a 92 en prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF | ~748B MoE | GGUF IQ2_XXS mix | 32.768 tokens en ejemplos | MIT | GGUF | 63-74 tok/s decode, 80-102 en código con DSpark (1×96 GB) |
| OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated | ~748B MoE | BF16, sin cuantizar | no disponible | no disponible | no disponible | 19/20 prompts aún con rechazo suave, según el autor del GGUF |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF (HumanjavaEnterprises) | ~748B MoE | GGUF GSQ-RCO de ISTA | no disponible | MIT | GGUF | Cuantización de referencia citada por el autor, usada como base de comparación |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF (solo borrador DSpark Q8_0) | no disponible | GGUF Q8_0 (borrador) | no disponible | MIT | GGUF | Drafter de 8 GB; ~78-84 % de aceptación con DSpark |

No se dispone de resultados de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está sometido a tuning de seguridad, filtrado ni moderación; produce contenido que un modelo estándar rechaza y el usuario es responsable de su uso.
- La ablación reduce los rechazos pero no los elimina: 7 de 20 prompts de prueba siguen produciendo rechazo suave.
- La cuantización a ~2,6 bits por peso puede reintroducir parcialmente comportamiento que la ablación eliminó; el autor no lo ha medido frente a los pesos BF16 de OBLITERATUS (no caben en su hardware).
- La evaluación de rechazos se hizo solo con 20 prompts en inglés, temperatura 0 y thinking apagado; otros temas, idiomas, conversaciones largas o thinking mode pueden comportarse distinto.
- Solo se midieron matemáticas (GSM8K), conocimiento (MMLU) y perplejidad; no hay datos de otras capacidades.
- La salida con decodificación especulativa a temperatura 0 no es idéntica bit a bit a la decodificación normal (issue #31472 de llama.cpp); el autor recomienda desactivarla para evaluaciones.
- Requiere llama.cpp posterior al 2026-11-03 para incluir la corrección de caché de prompts del issue #30944.
- La tabla Engram de 105 GB se lee de forma perezosa desde disco, por lo que el almacenamiento debe ser rápido.
- Idiomas soportados no disponibles; licencia MIT permitiría uso comercial, pero la información no detalla restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Cuantización hermana (GSQ-RCO de ISTA): https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Borrador DSpark: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Repositorio de receta y herramientas: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Documentación de build: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Paper relacionado: https://arxiv.org/abs/2406.11717
- Issues citados de llama.cpp: https://github.com/ggml-org/llama.cpp/issues/30944 y https://github.com/ggml-org/llama.cpp/issues/31472
