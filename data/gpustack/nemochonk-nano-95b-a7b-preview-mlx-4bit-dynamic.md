# gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit-dynamic

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-4bit-dynamic es una cuantizacion dinamica de 4 bits en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por gpustack para su ejecucion en Apple Silicon. Se trata de un checkpoint image-text-to-text (entrada de imagen y texto, salida de texto) con arquitectura de tipo mistral_large5, que combina un modelo de lenguaje de gran tamano con una torre de vision en BF16.

La cuantizacion emplea empaquetado affine de MLX con group_size 64 y metodo RTN, aplicando precisiones mixtas por modulo: MXFP4 sin perdida en determinados pesos, Q8G64 en embeddings y cabeza de salida, Q6G64 en proyecciones criticas y Q4G64 en el resto, mientras que la torre de vision, normalizaciones y routers MoE se conservan en BF16. El resultado ocupa aproximadamente 53,63 GiB de pesos repartidos en cuatro shards safetensors, con un tamano de repositorio de 57,6 GB.

Su relevancia es practica: permite desplegar localmente en equipos Apple Silicon un modelo de clase 95B con capacidad multimodal y activacion eficiente de tipo MoE (A7B en el nombre), mediante el motor Genie de gpustack, que aplica kernels Metal y cacheo de prefijos por radix. No obstante, el modelo base es una version Preview y la informacion publicada es escasa: no se documentan idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral_large5 (transformer multimodal con componentes MoE, torre de vision incluida) |
| Parametros totales | 95B indicados en el nombre del modelo; recuento no verificado |
| Parametros activos | 7B indicados en el nombre del modelo (A7B); recuento no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion dinamica de 4 bits en MLX: MXFP4 G32 en w1/w2, Q8G64 en lm_head y embed_tokens, Q6G64 en proyecciones seleccionadas, Q4G64 en el resto, BF16 en torre de vision, normas y routers |
| Idiomas soportados | no disponible |
| Licencia | other (con fichero LICENSE.md en el repositorio) |
| Formato de pesos | safetensors (MLX, group_size 64, 4 shards, ~53,63 GiB) |

## Arquitectura y entrenamiento

La ficha corresponde a un checkpoint cuantizado, no a un entrenamiento original. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, de arquitectura mistral_large5, con nombres de modulo que denotan una estructura Mixture-of-Experts (routed_expert_down_proj, routed_expert_up_proj, wqkv_gate, router_biases, mlp.gate) y un codificador de vision (vision_tower) que convierte el modelo en multimodal de entrada imagen-texto. La cuantizacion se realiza con la libreria MLX usando empaquetado affine estandar (group_size 64, metodo RTN) y cabeceras de 64 bytes alineadas en safetensors, con anulaciones de precision por modulo en config.json.

El detalle de precisiones mixtas es el siguiente: 58 modulos w1 y w2 pasan a MXFP4 (G32, descrito como sin perdida en la model card); 2 modulos (lm_head y embed_tokens) pasan a 8 bits (Q8G64); 215 modulos entre w1, w2, o_proj, wqkv_gate, routed_expert_down_proj, routed_expert_up_proj y otros dos tipos se mantienen en 6 bits (Q6G64); el resto de proyecciones cuantizadas usa Q4G64. Se conservan en BF16 la torre de vision, las normalizaciones, A_log, dt_bias, conv1d, parametros de residual ancho y los routers MoE. No hay informacion publicada sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (entrada conjunta de imagen y texto).
- Comprension de imagenes mediante torre de vision conservada en BF16.
- Razonamiento multi-turno dentro del pipeline conversacional declarado.
- Ejecucion optimizada en Apple Silicon con MLX y el motor Genie (kernels Metal/Metal 4, cacheo de prefijos radix, dimensionado automatico de contexto sobre memoria unificada).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible; no se listan idiomas en la ficha de Hugging Face.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: mediante `genie serve` o `genie start` el modelo queda expuesto como servicio en la maquina, aprovechando los kernels Metal y la memoria unificada para inferencia sin GPU dedicada.
- Analisis de capturas e imagenes en escritorio: con el pipeline image-text-to-text y la torre de vision en BF16, puede procesar capturas de pantalla o fotografias junto a instrucciones de texto para extraer informacion o resumir contenido visual.
- Prototipado de aplicaciones conversacionales multimodales: el checkpoint sirve como backend local para desarrolladores que integren generacion de texto sobre imagenes mediante el CLI de Genie (`genie generate`) o su endpoint en segundo plano.
- Evaluacion de tecnicas de cuantizacion dinamica: al combinar MXFP4, Q8G64, Q6G64 y Q4G64 por modulo, es un caso de estudio para comparar calidad frente a cuantizaciones uniformes de 4 bits en Apple Silicon.
- Flujos de trabajo con conversaciones de varios turnos: el cacheo de prefijos por radix de Genie reduce el coste de reutilizar contexto en entornos interactivos con peticiones repetidas.
- Uso offline en portatiles Apple: el despliegue no requiere conexion externa ni servidores remotos una vez descargado el modelo, lo que encaja con tareas de asistencia local sobre documentos mixtos texto-imagen.
- Integracion en pipelines internos de desarrollo: llamando a `genie generate` desde scripts o tareas programadas se pueden automatizar tareas de generacion textual local sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint esta publicado para Apple Silicon (macOS 14.0+, recomendado macOS 26.0+), con la libreria MLX y el motor Genie.
- Peso de los pesos cuantizados: aproximadamente 53,63 GiB en 4 shards safetensors (tamano de repositorio 57,6 GB).
- Memoria unificada estimada: debe ser al menos igual al tamano de los pesos mas el contexto y los buffers de ejecucion; Genie aplica dimensionado automatico de contexto sobre memoria unificada, pero no se especifican cifras concretas.
- GPU recomendadas: no disponible; el formato MLX apunta a chips Apple M-series, pero no se detalla que modelos concretos (M1, M2, M3, M4 y variantes Pro/Max/Ultra) son compatibles ni recomendados.
- Cabe en GPU consumer (RTX 4090, etc.): no disponible; el checkpoint es de MLX y no se indica soporte para CUDA.
- Opciones de despliegue: Genie de gpustack (`genie serve`, `genie start`, `genie generate`) sobre Apple Silicon; no se documentan otros motores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado alternativas comparables documentadas en la informacion proporcionada. Se incluye la referencia al modelo base del que deriva esta cuantizacion.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-4bit-dynamic (este checkpoint) | 95B totales / 7B activos (indicado en el nombre, no verificado) | no disponible | 4-bit dinamica MLX con precisiones mixtas | other (LICENSE.md) | Apple Silicon / MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos (indicado en el nombre, no verificado) | no disponible | Sin cuantizar | other | no disponible |

## Limitaciones y advertencias

- Modelo en fase Preview: el propio nombre del modelo indica que es una version preliminar; no debe asumirse estabilidad de comportamiento ni de la API.
- Licencia "other": hay un fichero LICENSE.md en el repositorio, pero los terminos exactos no se detallan en la informacion disponible; es necesario revisar las condiciones de uso comercial antes de desplegarlo en produccion.
- Sin datos publicados de benchmarks: no hay evidencia cuantitativa de calidad (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantizacion.
- Idiomas no disponibles: la ficha de Hugging Face no lista idiomas; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: como en todo modelo generativo de lenguaje, no se documentan medidas de mitigacion; no hay informacion publicada sobre RLHF o alineamiento.
- Cuantizacion agresiva de 4 bits: aunque usa precisiones mixtas y conserva la torre de vision en BF16, las proyecciones en Q4G64 y MXFP4 implican degradacion potencial frente al modelo sin cuantizar; no se aportan evaluaciones comparativas.
- Limitaciones de contexto: no se documenta la longitud de contexto del modelo base, por lo que no se puede planificar el uso en tareas de contexto largo.
- Restriccion de plataforma: el checkpoint es MLX y esta pensado para Apple Silicon; no se indica viabilidad en GPUs NVIDIA u otros aceleradores.
- Repositorio reciente y con pocas senales sociales: cero descargas y cero "likes" en el momento de la consulta, creado el 2026-12-25; esto no implica calidad, pero reduce las referencias de uso en produccion.
- El recuento de parametros (95B/7B) proviene del nombre del modelo y esta marcado como no verificado por Hugging Face; no deben inferirse tamanos de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia Genie de gpustack: https://github.com/gpustack/genie
- Licencia del modelo (LICENSE.md): https://huggingface.co/gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit-dynamic/blob/main/LICENSE.md
