# FoolDev/Legion-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) obtenido mediante edición directa de pesos sobre Qwen/Qwen4-35B-A3B, el checkpoint experimental de Qwen4. Lo publica el usuario FoolDev bajo licencia Apache 2.0 y su rasgo definitorio es la "abliteración": se ha eliminado la dirección de rechazo del modelo base ortogonalizándola de los tensores que escriben en el flujo residual del decodificador, sin reentrenamiento ni cambios de arquitectura. El resultado es un modelo "uncensored" que responde a peticiones que el original declinaría.

La arquitectura subyacente es singular: 40 capas con atención híbrida (10 de atención completa y 30 de atención lineal gated-DeltaNet), 256 expertos con activación de 8 enrutados más 1 compartido por token, hyper-connections de 4 flujos y una tabla de embeddings n-gram PLE que concentra buena parte del recuento de parámetros. El contexto nativo alcanza 1.048.576 tokens y el modelo conserva la torre visual del original, por lo que mantiene capacidades image-text-to-text.

Es relevante ahora porque demuestra que la abliteración se puede aplicar a modelos MoE multimodales de última generación mediante una reimplementación en Rust del flujo de heretic, y porque ofrece una vía práctica de despliegue local vía GGUF con Ollama u ogre. El recuento real de parámetros en safetensors es de 56.823.261.843, coherente con los ~57B declarados por el autor (incluida la tabla PLE), con unos 3B activos por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención completa y lineal (gated-DeltaNet), hyper-connections, vision-language (`Qwen4MoeForConditionalGeneration`) |
| Parámetros totales | 56.823.261.843 (~57B, incluida la tabla n-gram PLE) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | GGUF Q4_K_M (publicado); safetensors en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (solo el modelo de lenguaje) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B no es un decodificador estándar. Consta de 40 capas en las que solo cada cuarta capa es de atención completa (10 en total) y las otras 30 usan atención lineal gated-DeltaNet, con RoPE parcial (factor 0.25). Solo las capas de atención completa mantienen caché KV creciente, lo que abarata el contexto largo. El MoE tiene 256 expertos con 8 enrutados más 1 compartido por token, de modo que la capacidad es de clase 35B-A3B pero cada experto debe permanecer residente en memoria. Las hyper-connections (`hc_count=4`) mantienen un residual de 4 flujos de anchura 8192 que se colapsa a 2048 en el mezclador final, y las normas viven dentro de los mezcladores (no hay `input_layernorm` ni `model.norm`). La dimensión oculta es 2048, `head_dim` 256, 16 cabezas de atención y 2 de KV, y vocabulario de 248.320 tokens.

El checkpoint incluye el modelo multimodal completo: 333 tensores `model.visual.*` de la torre de visión, 1101 tensores `model.language_model.*` y la cabeza MTP auxiliar (1466 tensores, ~113,6 GB en bf16). La abliteración se aplicó únicamente a los escritores del residual del modelo de lenguaje: se estimó la dirección de rechazo como la diferencia de activación media normalizada en la capa 20 (la más separadora) sobre prompts dañinos y benignos contrastivos, y se ortogonalizó de 121 tensores (embedding de entrada, `o_proj` de atención completa, `out_proj` de atención lineal, `down_proj` de expertos compartidos y `down_proj` fusionado de cada experto enrutado). No hubo fine-tuning ni se añadieron pesos; la torre visual y la cabeza MTP quedan sin abliterar por diseño. El procedimiento sigue el enfoque de projected-abliteration y se ejecutó con monk, una reimplementación en Rust del flujo de heretic. No se dispone de información sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Procesamiento de imagen y vídeo como entrada (image-text-to-text), heredado de la torre visual del modelo base, que no fue abliterada.
- Modo de respuesta sin rechazo: al haberse eliminado la dirección de rechazo, responde a prompts que el modelo base declinaría.
- Capacidades de código y matemáticas heredadas del modelo base Qwen4 (sin datos de benchmark publicados en esta ficha).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles (el autor no declara lista de idiomas).
- Cabeza MTP (multi-token prediction) auxiliar presente en el checkpoint, útil para decodificación especulativa.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de gran memoria: cargar el GGUF Q4_K_M con Ollama (`ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`) u ogre para servir un asistente de texto sin dependencia de la nube; encaja por su formato GGUF listo y su compatibilidad con llama.cpp reciente.
- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto y solo 10 capas con caché KV creciente, es adecuado para resumir o consultar corpus largos (contratos, informes, bases de código) en una sola pasada.
- Investigación sobre alineación y seguridad: sirve como sujeto de estudio para medir qué cambia al eliminar la dirección de rechazo en un MoE multimodal, comparando respuestas con el Qwen4-35B-A3B original.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material que el modelo base rechazaría por sus políticas de seguridad; el modo uncensored es el propósito declarado del checkpoint.
- Análisis de imágenes con texto asociado: al conservar la torre visual, se puede emparejar con el procesador del modelo base (`AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")`) para tareas de descripción, extracción de información o VQA.
- Evaluación de pipelines de inferencia MoE: útil para probar servidores compatibles con la arquitectura `qwen4exp` (llama.cpp, ogre, vLLM si añade soporte) y medir el coste de mantener 256 expertos residentes.
- Fine-tuning posterior sobre dominio propio: al ser una edición de pesos sin reentrenamiento y con licencia Apache 2.0, se puede partir de él para ajustes específicos manteniendo el comportamiento sin rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo en bf16 ocupa ~113,6 GB, por lo que requiere al menos 120-140 GB de VRAM o descarga a CPU. El GGUF Q4_K_M reduce el modelo de lenguaje a una fracción de ese tamaño, pero al no incluir la torre visual no permite inferencia multimodal.
- GPU recomendadas: para bf16 completo, 2× H100 80 GB o 2× A100 80 GB; una sola H100 80 GB no basta para el checkpoint íntegro.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; con Q4_K_M del modelo de lenguaje es viable en una RTX 4090 o RTX 3090, aunque el requisito de mantener los 256 expertos residentes limita el margen.
- Opciones de despliegue: llama.cpp (build reciente con soporte `qwen4`), Ollama (versión con runtime qwen4; las ≤ 0.40.x fallan con `unknown pre-tokenizer type: 'qwen4'`), ogre (servidor compatible con Ollama que orquesta `llama-server`), transformers para el checkpoint safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Legion-35B-A3B-MONK | ~57B | ~3B | 1.048.576 | Apache 2.0 | Abliterado, multimodal, GGUF disponible |
| Qwen/Qwen4-35B-A3B (base) | ~57B | ~3B | 1.048.576 | Apache 2.0 | Modelo original con rechazo intacto; referencia directa |
| FoolDev/Janus-35B-HERETIC | no disponible | no disponible | no disponible | no disponible | Hermano del mismo autor, abliterado con heretic |
| FoolDev/Thanatos-27B-HERETIC | no disponible | no disponible | no disponible | no disponible | Hermano del mismo autor, abliterado con heretic |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, pero no garantiza corrección: aumenta el riesgo de contenido dañino, sesgado o factualmente erróneo sin aviso.
- Riesgo de alucinación inherente al modelo base; no hay benchmarks publicados que permitan cuantificarlo en esta variante.
- La torre visual y la cabeza MTP no fueron abliteradas, por lo que el comportamiento multimodal puede diferir del textual en cuanto a filtros de seguridad.
- El repositorio no incluye preprocesador de imágenes: para entrada visual hay que emparejarlo con el procesador del modelo base.
- El GGUF publicado contiene solo el modelo de lenguaje; no sirve para tareas de visión.
- El runtime debe soportar la arquitectura `qwen4`; Ollama ≤ 0.40.x y builds antiguos de `llama-server` fallan al cargarlo.
- No se declara lista de idiomas soportados, lo que impide garantizar calidad multilingüe.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo puede acarrear obligaciones legales o de política de contenido según la jurisdicción y la plataforma.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria ni reportes de calidad.

## Enlaces

- [Hugging Face: FoolDev/Legion-35B-A3B-MONK](https://huggingface.co/FoolDev/Legion-35B-A3B-MONK)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [monk (herramienta de abliteración en Rust)](https://github.com/foolish-dev/monk)
- [heretic (flujo original)](https://github.com/p-e-w/heretic)
- [ogre (servidor compatible con Ollama)](https://github.com/foolish-dev/ogre)
- [Blog: projected-abliteration](https://huggingface.co/blog/grimjim/projected-abliteration)
- [Modelo hermano: FoolDev/Janus-35B-HERETIC](https://huggingface.co/FoolDev/Janus-35B-HERETIC)
- [Modelo hermano: FoolDev/Thanatos-27B-HERETIC](https://huggingface.co/FoolDev/Thanatos-27B-HERETIC)
