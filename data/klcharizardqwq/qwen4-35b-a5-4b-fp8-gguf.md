# klcharizardqwq/Qwen4-35B-A5.4B-FP8-GGUF

## Resumen

Qwen4-35B-A5.4B-FP8-GGUF es una conversión al formato GGUF de un modelo Qwen4 de tipo Mixture of Experts (MoE) publicado por el usuario klcharizardqwq. Se trata de un retrofit experimental del modelo base Qwen/Qwen4-35B-A3B-FP8 en el que el núcleo central de 16 bloques se replica tres veces, de modo que el modelo pasa de 40 capas físicas a 72 capas lógicas (12 + 16x3 + 12). El resultado es un modelo con 55.526.468.737 parámetros totales según safetensors y aproximadamente 5.400 millones de parámetros activos por token (3B multiplicado por 72/40).

La innovación principal es la arquitectura "looped transformer" con estado recurrente DeltaNet y celdas KV independientes por pasada, lo que exige una versión parcheada de llama.cpp para funcionar correctamente. El modelo incorpora además una tabla n-gram ("Engram") de 20,48 mil millones de parámetros en la capa 2, almacenada en FP8 con escala por tensor, y soporte opcional de visión mediante un proyector separado con torre ViT Qwen4 de 27 bloques.

Es relevante ahora porque explora una técnica de razonamiento latente (latent reasoning) mediante repetición de capas, un enfoque distinto al de las cadenas de pensamiento explícitas. El repositorio tiene 1587 descargas y está orientado a inglés, con licencia no disponible y un tamaño en disco de aproximadamente 60 GB más 0,9 GB del proyector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (llama.cpp), transformer MoE con núcleo looped y estado recurrente DeltaNet |
| Parametros totales | 55.526.468.737 |
| Parametros activos | ~5,4B (3B x 72/40) |
| Longitud de contexto | 32768 tokens recomendado (coste de ~5 GB de caché a 128k) |
| Tipos de cuantizacion | Expertos Q8_0, tronco BF16, tabla n-gram FP8 con escala por tensor |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj opcional |

## Arquitectura y entrenamiento

El modelo se organiza en tres etapas: un preludio de 12 capas (0-11) que se ejecuta una sola vez y donde la capa 2 aloja la tabla n-gram "Engram" de 20,48B parámetros; un núcleo looped de 16 capas (12-27) que se replica tres veces con una compuerta cross-pass consciente de 4 streams y un `loop_step_emb` de 3 pasos; y una coda de 12 capas (28-39) que proyecta el estado oculto refinado a logits de vocabulario. La fórmula de actualización entre pasadas es `h_passN = prelude + tanh(gate_N) * proj(rms_norm(h_passN-1)) + step_emb_N`, con proyección y normalización por stream sobre 4 streams residuales de 2048 dimensiones aplanados a 8192, y compuertas inicializadas a cero para que en el paso 0 el retrofit reproduzca exactamente el modelo base.

Cada pasada mantiene su propio conjunto de celdas KV y estado recurrente DeltaNet, por lo que el caché necesita 72 slots en lugar de 40. Los límites del bucle, las compuertas y los embeddings de paso residen en metadatos GGUF y en cuatro tensores (`loop_step_emb`, `loop_gate_norm`, `loop_gate_scale`, `loop_gate_proj`). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con `llama cli` configurado como conversacional por defecto.
- Razonamiento latente mediante repetición de capas (3 pasadas sobre el núcleo central), lo que incrementa la profundidad efectiva a 72 capas lógicas.
- Soporte de visión opcional mediante el proyector `mmproj-Qwen4-35B-A5.4B-FP8.gguf` (torre ViT Qwen4 de 27 bloques, tipo de proyector `qwen3vl_merger`), con imágenes en formato OpenAI (`data:` URL o base64 en `image_url`).
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) a través de `llama serve`.
- Aplicación de la plantilla de chat del tokenizer con `--jinja` por defecto.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Razonamiento latente en tareas de lógica y matemáticas: el bucle de 3 pasadas sobre el núcleo permite refinar el estado oculto sin generar cadenas de pensamiento explícitas, útil en escenarios donde se quiere reducir la longitud de salida manteniendo profundidad de cómputo.
- Despliegue local en estaciones de trabajo con GPU de gran VRAM: al ser GGUF y ejecutarse con llama.cpp, permite servir el modelo en hardware propio sin depender de APIs externas, con un tamaño de ~60 GB en disco.
- Experimentación en investigación sobre arquitecturas looped: el parche `qwen4exp-3pass-loop.patch` y la rama de llama.cpp permiten reproducir y modificar el comportamiento del bucle, útil para estudiar latent reasoning y recurrencia.
- Asistentes conversacionales en inglés con contexto medio: con `-c 32768` recomendado, el modelo puede mantener conversaciones multi-turno con contexto amplio, aunque con mayor coste de caché por las 18 capas de atención con KV.
- Análisis de imágenes con el proyector opcional: tareas de descripción, VQA o extracción de información de imágenes en inglés, siempre que se compile llama-server con soporte `mtmd`.
- Evaluación comparativa de cuantizaciones: la mezcla de expertos Q8_0, tronco BF16 y tabla n-gram FP8 permite estudiar el impacto de distintas precisiones por componente en un mismo fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~60 GB en disco (expertos Q8_0, tronco BF16, tabla n-gram FP8); a 32768 tokens de contexto se añade caché KV. A 128k el caché cuesta aproximadamente 5 GB adicionales por las 18 capas de atención con KV (frente a 10 en el modelo plano).
- GPU recomendadas: no se especifican en la información disponible; por el tamaño de pesos se requiere al menos una GPU con 80 GB (A100, H100) o configuración multi-GPU.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) sin particionado y descarga parcial a CPU.
- Opciones de despliegue: llama.cpp parcheado (rama `qwen4exp-3pass-loop`), con `llama cli` y `llama serve` para endpoint OpenAI-compatible. Requiere compilación con `-DGGML_CUDA=ON` y `-DLLAMA_BUILD_SERVER=ON` para visión.
- Latencia y throughput: la generación es más lenta que el modelo plano, con un coste aproximado de 1,6-1,8x al ejecutar el núcleo 3 veces (72 capas activas frente a 40).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A5.4B-FP8-GGUF (este) | 55,5B | ~5,4B | 32k recomendado | no disponible | GGUF |
| Qwen/Qwen4-35B-A3B-FP8 (base) | no disponible | 3B | no disponible | no disponible | safetensors/FP8 |
| Modelos MoE de ~35B con ~3-5B activos de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere una versión parcheada de llama.cpp: la versión estándar carga el fichero y devuelve resultados incorrectos sin emitir error, al ejecutar los 40 bloques una sola vez en lugar de replicar los 16 centrales tres veces.
- El modelo base omite los ficheros del tokenizer, por lo que la conversión falla o produce un GGUF sin merges BPE si no se descargan previamente desde `Qwen/Qwen4-35B-A3B-FP8` con el patrón `tokenizer-compat/*`.
- `--outtype auto` no es suficiente: los expertos usan FP8 con escala por bloque de 128x128, y es necesario `--fp8-as-q8` para escribir los expertos como Q8_0.
- El soporte de visión requiere compilar con `-DLLAMA_BUILD_SERVER=ON`; de lo contrario se reporta "image input is not supported".
- Idiomas soportados limitados al inglés según la model card.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- El retrofit es experimental (etiquetas "looped-transformer" y "latent-reasoning"), con 0 likes y sin benchmarks publicados, lo que limita la validación de su calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8-GGUF
- Modelo base (FP8): https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Rama parcheada de llama.cpp: https://github.com/kl-charizard/llama.cpp/tree/qwen4exp-3pass-loop
- Parche: `qwen4exp-3pass-loop.patch` (incluido en el repositorio)
