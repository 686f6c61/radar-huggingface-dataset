# brevitech/molmo3-4b-gguf

## Resumen

Molmo3-4B es un modelo multimodal de tipo image-text-to-text desarrollado por el Allen Institute for AI (AI2). Combina un backbone de texto Qwen3-4B-Instruct-2507 con un codificador visual SigLIP 2, lo que le permite procesar imagenes y texto de forma conjunta para tareas de descripcion, respuesta visual a preguntas (VQA) y, de forma destacada, *grounding* y *pointing*: localizar objetos concretos en una imagen devolviendo coordenadas.

La distribucion que nos ocupa, `brevitech/molmo3-4b-gguf`, es una conversion a formato GGUF cuantizada en Q4_K_M preparada por Brevitech para ejecucion local tanto en CPU como en GPU (Metal, CUDA y Vulkan) mediante `llama.cpp`. Durante la cuantizacion se preservan en F16 los tensores de *grounding* y el proyector multimodal (mmproj), de modo que las capacidades de localizacion no se degradan tanto como el resto del backbone.

Su relevancia actual radica en que permite desplegar un modelo multimodal de 4.400 millones de parametros en hardware de consumo, incluyendo equipos sin GPU dedicada. El precio a pagar es que, en el momento de publicacion de esta ficha, requiere aplicar un parche a `llama.cpp` (commit `4fc4ec554`) porque el soporte nativo de Molmo3 aun no se ha integrado en el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: backbone de texto Qwen3-4B-Instruct-2507 + codificador visual SigLIP 2 + proyector multimodal |
| Parametros totales | 4.438.372.272 (aprox. 4,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (backbone de texto, con tensores de grounding en F16); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto: `molmo3-4b-text-Q4_K_M.gguf`, 2,77 GB; vision: `molmo3-4b-mmproj-f16.gguf`, 888 MB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno multimodal de dos torres conectadas por un proyector. El backbone de lenguaje es Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros ya ajustado por instrucciones. El codificador visual es SigLIP 2, que transforma la imagen en una secuencia de embeddings; el proyector multimodal los alinea con el espacio del modelo de texto. Sobre esta base, Molmo3 anade cabeceras y un mecanismo de estado para tareas de *grounding* y *pointing*: el modelo emite anotaciones del tipo `<points ...>etiqueta</points>` con coordenadas normalizadas, y opcionalmente mascaras de segmentacion.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica mas relevante de esta distribucion es la preservacion selectiva de precision: el script de cuantizacion fija los tensores de grounding en F16 (`--tensor-type grounding=f16`) y mantiene el mmproj completo en F16, lo que reduce la perdida de exactitud en las coordenadas frente a una cuantizacion uniforme de 4 bits.

## Capacidades

- Generacion de texto y razonamiento a partir de instrucciones, heredados del backbone Qwen3-4B-Instruct-2507.
- Comprension de imagenes: descripcion de escenas, respuesta a preguntas visuales (VQA) y captioning.
- *Grounding* y *pointing*: localizacion de objetos mediante coordenadas normalizadas, activable con la variable de entorno `MTMD_GROUNDING=1`.
- Segmentacion: generacion de mascaras en formato PGM mediante `MTMD_MASK_OUT=mask.pgm`.
- Conversacion multimodal multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de ejecucion en CPU (AVX/NEON), Apple Metal, NVIDIA CUDA y Vulkan.
- Capacidades de tool calling, agentes o modo *thinking*: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar captions de fotografias o capturas de pantalla sin conexion, usando `llama-mtmd-cli` con `-ngl 0` en equipos sin GPU; los 2,77 GB del GGUF de texto caben en portatiles modestos.
- Anotacion y etiquetado de datasets visuales: gracias al *pointing* con coordenadas, se puede pre-anotar bounding points de objetos en lotes de imagenes y revisar manualmente, acelerando la creacion de datasets de deteccion.
- Asistencia a personas con discapacidad visual: un pipeline que capture una imagen y pregunte "describe lo que hay delante" o "point to the door" obtiene descripcion y localizacion en un solo modelo de 4B ejecutable en un portatil.
- Automatizacion de QA sobre documentacion grafica: responder preguntas sobre diagramas, graficos o capturas tecnicas en herramientas internas, con contexto de 4096 tokens configurable en los ejemplos.
- Control de calidad en entornos industriales o retail: localizar productos o defectos concretos en imagenes de camara con el modo grounding, desplegando en GPU Vulkan/CUDA de bajo coste.
- Prototipado de agentes visuales en investigación: al ser Apache-2.0 y ejecutable en CPU, sirve como banco de pruebas para experimentos de vision-lenguaje sin depender de APIs externas ni de presupuesto de GPU.
- Integracion en aplicaciones de escritorio o moviles: el formato GGUF y el soporte Metal/Vulkan permiten empaquetar el modelo en apps nativas que funcionen sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si documenta mediciones de rendimiento de inferencia en un Apple M2 Pro con 16 GB de RAM sobre una imagen sintetica de 384x384:

| Modo | Flags | Codificacion visual (384x384) | Velocidad de decodificacion | Resultado de grounding |
|---|---|---|---|---|
| CPU (Q4_K_M) | `-ngl 0 -t 6 --no-mmproj-offload` | ~10,3 s | ~32 tok/s | `(363,1,2)` |
| GPU Metal (Q4_K_M) | `-ngl 99 -t 6 --no-mmproj-offload` | ~10,0 s | ~51 tok/s | `(363,1,2)` |
| CPU referencia (F16) | `-ngl 0 -t 6 --no-mmproj-offload` | ~10,1 s | no disponible | `(363,1,2)` (coincidencia exacta) |

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF de texto Q4_K_M ocupa 2,77 GB y el mmproj F16 888 MB; en total, unos 3,7 GB de pesos. Con overhead de contexto (4096 tokens) se recomienda al menos 5-6 GB de memoria disponible.
- Cabe en CPU sin GPU: verificado en Apple M2 Pro con 16 GB de RAM a ~32 tok/s en decodificacion.
- GPU de consumo: cualquier GPU con 6 GB o mas de VRAM deberia poder alojar el modelo completo con `-ngl 99`; el autor solo verifica Metal en M2 Pro, no hay datos de RTX 4090, RTX 3060 u otras.
- GPU profesional: A100/H100 no aportan ventaja significativa dado el tamano del modelo; el cuello de botella es la codificacion visual (~10 s por imagen de 384x384), no el backbone.
- Despliegue: exclusivamente via `llama.cpp` con el parche `patches/molmo3-port.patch` aplicado al commit `4fc4ec554`; el script `scripts/build_llamacpp.sh` automatiza la compilacion con `-DGGML_CUDA=ON`, `-DGGML_VULKAN=ON` o Metal por defecto.
- Nota critica: es obligatorio pasar `--no-mmproj-offload`; de lo contrario, con `-ngl 99` el proyector no produce embeddings en la version actual del parche.
- Latencia: ~10 s de codificacion visual por imagen y ~32-51 tok/s de decodificacion segun CPU/GPU en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Grounding | Licencia | Formato |
|---|---|---|---|---|---|---|
| Molmo3-4B (esta ficha, Q4_K_M GGUF) | 4,44 B | no disponible (ejemplos con 4096) | Si (SigLIP 2) | Si (puntos y mascaras) | Apache-2.0 | GGUF |
| Qwen2.5-VL-3B-Instruct | ~3,75 B | 32k (ampliable) | Si | Si (bounding boxes) | Apache-2.0 | safetensors, GGUF |
| PaliGemma 2 3B | ~3 B | 8k | Si | Si (segmentacion) | Gemma license (uso comercial con restricciones) | safetensors |
| SmolVLM2-2.2B | ~2,2 B | 8k | Si | Limitado | Apache-2.0 | safetensors, GGUF |

Los datos de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada; verifiquense antes de usarlos en produccion. La ventaja diferencial de esta distribucion es el *grounding* con coordenadas y mascaras preservado en F16 dentro de un GGUF de menos de 4 GB, algo poco comun en modelos de este tamano.

## Limitaciones y advertencias

- Requiere un `llama.cpp` parcheado: sin aplicar `patches/molmo3-port.patch` al commit `4fc4ec554`, el modelo no funciona. Esto complica el despliegue en produccion y la actualizacion a versiones futuras de `llama.cpp`.
- `--no-mmproj-offload` es obligatorio: omitirlo con `-ngl 99` provoca fallos en la generacion de embeddings del proyector visual.
- Precision del pointing a 4 bits: aunque los tensores de grounding se mantienen en F16, la cuantizacion Q4_K_M del backbone puede alterar empates ajustados de coordenadas frente a Q6_K, Q8_0 o F16. Para tareas de localizacion de alta precision, considerar cuantizaciones superiores.
- Logs de depuracion: el parche imprime lineas `GRDBG`/`GRDUMP` en `stderr` durante la generacion, lo que puede contaminar pipelines que capturen la salida de error.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible; como todo modelo de 4B, cabe esperar errores en imagenes complejas, texto pequeno y escenas densas.
- Idiomas: no se especifica cobertura; el backbone Qwen3 tiene buen soporte multilingue, pero no hay confirmacion para esta distribucion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `allenai/Molmo3-4B` y del codigo del parche (procedente de `mu2solutions/Molmo3-4B-GGUF`, compatible MIT/Apache-2.0).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-12; es una distribucion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brevitech/molmo3-4b-gguf
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Repositorio de origen de la conversion y el parche: https://huggingface.co/mu2solutions/Molmo3-4B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Allen Institute for AI: https://allenai.org
- Paper, blog o demo oficiales de Molmo3: no disponibles en la informacion proporcionada.
