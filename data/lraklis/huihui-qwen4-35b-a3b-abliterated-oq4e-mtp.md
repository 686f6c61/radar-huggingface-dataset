# lraklis/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, una variante MoE (Mixture of Experts) de la familia Qwen con 35.038B de parametros logicos en el modelo de lenguaje y 3B activos por token (segun la nomenclatura A3B del nombre). El checkpoint ha sido publicado por el usuario lraklis y combina tres modificaciones sobre el modelo original: una version "abliterated" (sin mecanismos de rechazo), una cuantizacion mixta de precision variable generada con oQ (oMLX v0.8.6rc2) y una cabeza MTP (multi-token prediction) incluida en el paquete.

El checkpoint ocupa 35.215 GB en disco (32.797 GiB) e incluye, ademas del modelo de lenguaje, una tabla de embeddings N-gram de 20.480B de parametros logicos, un modulo de vision de 0.447B y la cabeza MTP de 0.859B. La cuantizacion emplea un esquema mixto con capas en 4, 6 y 8 bits (grupos de 64 y 128) mas BF16 para componentes sensibles, con una media efectiva de 4.958 bits por peso en el checkpoint completo (4.934 excluyendo la tabla N-gram).

Es relevante porque muestra el estado actual de las tecnicas de cuantizacion mixta para modelos MoE grandes en Apple Silicon via MLX, donde la precision por capa se ajusta para preservar calidad mientras se reduce el peso en memoria. No obstante, se trata de un checkpoint derivado de terceros, sin model card tecnica detallada, sin licencia declarada y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabeza MTP y modulo de vision |
| Parametros totales | 56.823B logicos en el checkpoint (35.038B en el modelo de lenguaje, 20.480B en embeddings N-gram, 0.447B en vision, 0.859B en cabeza MTP) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), affine 6-bit (grupo 64), affine 8-bit (grupos 64 y 128), BF16, I64, N-gram affine 4-bit (grupo 32); media efectiva 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (safetensors), cuantizado |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts de la familia Qwen4, con 35.038B de parametros en el modelo de lenguaje y una cabeza MTP (multi-token prediction) que permite predecir varios tokens por paso, tecnica habitual para acelerar la decodificacion especulativa. El checkpoint tambien incorpora un modulo de vision de 0.447B de parametros, lo que indica capacidad multimodal, y una tabla de embeddings N-gram de 20.480B parametros logicos almacenada en 4 bits con grupo 32.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc2), un esquema de precision mixta que asigna bits por capa: el 58,1% de los pesos logicos quedan en 4 bits (grupo 64), el 36,0% corresponde a la tabla N-gram en 4 bits (grupo 32), el 3,9% en 8 bits (grupo 64), el 0,9% en 6 bits (grupo 64), el 0,2% en 8 bits (grupo 128) y el 0,8% restante en BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre procesos de RLHF o DPO del modelo original. La variante "abliterated" implica que se han eliminado o atenuado los mecanismos de rechazo del modelo base, sin que se documente el metodo empleado.

## Capacidades

- Generacion de texto en el modelo de lenguaje subyacente (Qwen4-35B-A3B).
- Capacidad multimodal: el checkpoint incluye un modulo de vision de 0.447B de parametros.
- Decodificacion acelerada mediante la cabeza MTP (multi-token prediction), orientada a decodificacion especulativa.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, no verificadas en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Comportamiento sin rechazo (abliterated): el modelo no aplica los filtros de seguridad habituales del modelo base.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 32.797 GiB permiten ejecutar el modelo en equipos Mac con memoria unificada de 64 GB o superior usando la libreria MLX, sin necesidad de GPU dedicada.
- Decodificacion especulativa con MTP: la cabeza MTP incluida permite implementar decodificacion multi-token para reducir la latencia por token en generacion autoregresiva, especialmente en tareas de generacion larga.
- Procesamiento de documentos con vision: el modulo de vision de 0.447B permite tareas de comprension de imagenes y documentos escaneados combinadas con el modelo de lenguaje, aunque no hay datos de calidad disponibles.
- Investigacion sobre cuantizacion mixta: el checkpoint es un caso de estudio de oQ/oMLX con distribucion de bits documentada por capa, util para comparar calidad frente a cuantizaciones uniformes de 4 bits.
- Evaluacion de modelos "abliterated": util en investigacion sobre seguridad y alineamiento para medir el efecto de eliminar los mecanismos de rechazo en un MoE de 35B.
- Prototipado de asistentes conversacionales sin filtros: en entornos controlados de investigacion donde se requiere un modelo que no rechace peticiones, con las advertencias legales y eticas correspondientes.
- Experimentos de recuperacion aumentada con embeddings N-gram: la tabla N-gram de 20.480B parametros logicos puede estudiarse como componente de memoria o recuperacion dentro de la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 32.797 GiB en disco; en inferencia con MLX se necesita al menos esa cantidad mas el espacio para KV cache y overhead, por lo que se recomienda un minimo de 48-64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No es un formato para GPU NVIDIA/AMD sin conversion previa.
- Cabe en consumer GPU: no en GPUs consumer de 24 GB; requiere equipos Apple de gama alta o conversion a otro formato para GPUs con 40-80 GB.
- Opciones de despliegue: MLX (libreria nativa del formato), mlx-lm; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp | 56.823B logicos (35.038B LM) | no disponible | no disponible | MLX cuantizado | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | ~35B LM, ~3B activos | no disponible | no disponible | safetensors | no disponible en la informacion |
| Cuantizaciones GGUF de Qwen4-35B-A3B | ~35B LM | no disponible | no disponible | GGUF | no disponible en la informacion |
| Otros checkpoints abliterated de Qwen | no disponible | no disponible | no disponible | safetensors/MLX | no disponible en la informacion |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; los datos de la fila base y GGUF son referencias genericas sin confirmar.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base, lo que impide confirmar si el uso comercial esta permitido.
- Variante abliterated: la eliminacion de mecanismos de rechazo implica que el modelo puede generar contenido danino o inapropiado; requiere filtros externos en cualquier despliegue en produccion.
- Sin benchmarks: no hay datos de calidad, MMLU, HumanEval ni evaluaciones multilingues para este checkpoint cuantizado.
- Cuantizacion agresiva: 4.958 bits/peso de media puede degradar tareas sensibles a precision (matematicas, codigo, razonamiento largo) frente al modelo en BF16.
- Formato MLX exclusivo: no se puede usar directamente en ecosistemas NVIDIA/CUDA; requiere conversion para vLLM, llama.cpp o TGI.
- Contexto e idiomas desconocidos: no se documenta la longitud de contexto ni los idiomas soportados.
- Checkpoint de terceros: publicado por un usuario individual (lraklis) con 0 descargas y 0 likes; no hay validacion de la comunidad ni del equipo de Qwen.
- Fecha de creacion inusual (2026-12-14): el checkpoint indica una actualizacion en esa fecha; conviene verificar la integridad de los pesos antes de usarlo.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/lraklis/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
