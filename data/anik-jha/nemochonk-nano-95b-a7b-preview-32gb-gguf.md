# anik-jha/NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF es una derivación no oficial del modelo Mistral 5 Nano Preview (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicada por el usuario anik-jha. Se trata de un Mixture of Experts (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, que Mistral publicó originalmente en formato MXFP4. Esta versión aplica una poda de expertos (expert pruning) del 50% en cada capa para reducir el tamaño del archivo de 53,4 GB a 29,3 GB, permitiendo ejecutar el modelo en una GPU de 32 GB con contexto de 32K.

La innovación clave es que, en lugar de recuantizar (lo que apenas reduce el tamaño porque los expertos ya vienen en 4 bits), se eliminan la mitad de los expertos de cada capa seleccionando los que mayor masa de gate (peso de enrutamiento) recibieron sobre 3,01 millones de tokens de texto con sesgo hacia código. Los pesos restantes son copias byte a byte del archivo UD-Q4_K_XL de unsloth. El modelo conserva capacidades de razonamiento, generación de código y visión (esta última mediante un archivo `mmproj` separado que puede ejecutarse en CPU).

Es relevante porque demuestra una técnica práctica para desplegar modelos MoE grandes en hardware de consumo o estaciones de trabajo con 32 GB de VRAM, manteniendo un rendimiento muy cercano al modelo sin podar (21 de 25 problemas de LiveCodeBench resueltos frente a 22 del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; 28 capas de expertos, 512 expertos por capa (256 tras poda), top-10 enrutamiento, 1 experto compartido por capa |
| Parametros totales | 95B (50.073.255.567 parámetros en el archivo GGUF podado) |
| Parametros activos | ~7B por token |
| Longitud de contexto | 32K por defecto en la configuración recomendada; soporta hasta 128K (29,9 GB de VRAM) |
| Tipos de cuantizacion | UD-Q4_K_XL (expertos en MXFP4 4-bit, sin recuantizar); caché KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral) |
| Formato de pesos | GGUF (llama.cpp); archivo principal de 29,3 GB + `mmproj-F16.gguf` opcional para visión |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral con 95B parámetros totales y ~7B activos. Cada una de sus 28 capas de expertos contiene 512 subredes pequeñas ("expertos"); para cada token, un router selecciona 10 expertos y les asigna un peso. Además, cada capa tiene un experto compartido por el que pasan todos los tokens. Mistral publicó los expertos en formato MXFP4 (4 bits), lo que explica que recuantizar apenas reduzca el tamaño (47,9 GB de expertos tanto en UD-Q4_K_XL como en UD-Q8_K_XL).

La poda se realizó ejecutando 3,01 millones de tokens a través del archivo UD-Q8_K_XL de unsloth: 2.047 conversaciones (35% instrucciones de código, 30% chat general, 17,5% function calling, 17,5% logs de sesiones de agente de código), cada una en el formato de chat del modelo. A cada experto se le asignó una puntuación de "gate mass" (suma del peso de enrutamiento recibido a lo largo de esos tokens) y se conservaron los 256 mejores de cada capa (llama.cpp exige el mismo número en todas). La selección resultó estable: puntuando con cualquiera de las dos mitades del texto se eligen los mismos expertos en el 95% de las posiciones en una capa típica y el 93% en la menos estable. Los 1.048 arrays de pesos del archivo se compararon con el original y son idénticos en los expertos conservados y en el resto de pesos.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (el razonamiento se devuelve por separado en `reasoning_content` en la API).
- Generación de código y resolución de problemas de programación competitiva (verificado en LiveCodeBench).
- Capacidad de visión (image-text-to-text) mediante el archivo `mmproj-F16.gguf`; el modelo lee imágenes y responde sobre ellas (comprobado con una imagen de prueba: "The number is 47, and the circle is red.").
- Soporte de function calling / tool calling (el dataset de selección de expertos incluyó un 17,5% de ejemplos de function calling).
- Sesiones de agente de código (los logs de agente representaron otro 17,5% del texto de selección).
- Conversacional multi-turno con plantilla de chat propia (`--jinja`).
- Capacidades multilingües: no disponible (los idiomas no están listados en la información).

## Casos de uso

- **Despliegue en estación de trabajo con 32 GB de VRAM**: el modelo cabe en una GPU de 32 GB (29,2 GB con contexto de 32K y caché KV en q8_0), lo que permite ejecutar un MoE de 95B en hardware como una NVIDIA DGX Spark o una RTX 5090, algo inviable con el archivo original de 53,4 GB.
- **Asistente de programación con razonamiento**: el modelo resuelve 21 de 25 problemas de LiveCodeBench (nivel fácil y medio) con los ajustes recomendados de Mistral (temperatura 1.0, top-p 1.0, top-k 0, min-p 0.005), por lo que es adecuado para generación de código con razonamiento paso a paso en entornos locales.
- **Análisis de imágenes con visión en CPU**: cargando `mmproj-F16.gguf` con `--no-mmproj-offload`, la parte de visión se ejecuta en CPU y la VRAM se mantiene en 29,2 GB, permitiendo describir o interpretar imágenes sin exceder los 32 GB de GPU.
- **Agentes de código autónomos**: el modelo fue seleccionado con un 17,5% de logs de sesiones de agente de código y soporta tool calling, por lo que puede integrarse en flujos donde el modelo edita código y llama herramientas (aunque el autor advierte que el comportamiento agéntico no se ha verificado exhaustivamente).
- **Chat conversacional de contexto largo**: con 128K de contexto el modelo consume solo 29,9 GB (la caché KV es pequeña para este modelo), lo que permite conversaciones multi-turno con documentos extensos.
- **Prototipado e investigación sobre poda de MoE**: el repositorio incluye `selections/` (los expertos exactos conservados por capa) y `eval/provenance.json` (hashes de archivos fuente, versión de llama.cpp, texto usado para seleccionar expertos y resultados de memoria), lo que lo convierte en una referencia reproducible para estudiar técnicas de expert pruning.

## Benchmarks y rendimiento

| Benchmark | Este repo (podado) | unsloth UD-Q4_K_XL (sin podar) |
|---|---|---|
| LiveCodeBench (25 problemas fáciles/medios) | 21 resueltos | 22 resueltos |
| HumanEval+ | en medición | no disponible |
| MBPP+ | en medición | no disponible |
| LiveCodeBench (130 problemas) | en medición | no disponible |

El autor indica que los benchmarks completos (LiveCodeBench sobre 130 problemas, HumanEval+ y MBPP+) están siendo medidos y se añadirán. La muestra de 25 problemas es pequeña y debe interpretarse como una comprobación de que el modelo sigue razonando y programando bien, no como una puntuación definitiva. El modelo sin podar resolvió 1 problema que esta versión falló, y no hubo ninguno en sentido contrario.

## Requisitos de hardware

- **VRAM estimada**: 29,2 GB con contexto de 32K y caché KV en q8_0; 29,9 GB con contexto de 128K; 33,4 GB con contexto de 32K e imagen con la parte de visión en GPU; 29,2 GB con imagen y visión en CPU.
- **GPU recomendadas**: cualquier GPU con 32 GB o más de VRAM (el autor midió en una NVIDIA DGX Spark con `nvidia-smi`). El archivo sin podar requería 53,2 GB a 32K.
- **¿Cabe en consumer GPU?**: sí, en tarjetas de 32 GB (por ejemplo, RTX 5090 o DGX Spark); no cabe en GPUs de 24 GB.
- **Opciones de despliegue**: llama.cpp (build de ggml-org del 2026-12-17 o posterior, PR #35028; probado con build 13472, commit `630552ef9`, sin modificar). Comando de referencia: `llama-server -m <archivo>.gguf -ngl 99 -c 32768 --parallel 1 -ctk q8_0 -ctv q8_0 -fa on --jinja --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.005`. Para visión: añadir `--mmproj mmproj-F16.gguf --no-mmproj-offload`.
- **Latencia y throughput**: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (NemoChonk podado, GM50, UD-Q4_K_XL) | 95B totales / ~7B activos (50.073.255.567 en GGUF) | 32K por defecto, hasta 128K | 21/25 LiveCodeBench; 29,2 GB VRAM a 32K | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| unsloth UD-Q4_K_XL (sin podar) | 95B / ~7B activos | 32K–128K | 22/25 LiveCodeBench; 53,2 GB VRAM a 32K | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| unsloth UD-Q8_K_XL (sin podar) | 95B / ~7B activos | 32K–128K | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / ~7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo en vista previa (preview) de Mistral y esta ficha describe una derivación no oficial; no está respaldada por Mistral.
- La poda elimina el 50% de los expertos de cada capa: los expertos borrados ya no pueden ser elegidos por el router, lo que puede degradar capacidades en dominios poco representados en el texto de selección (el dataset estaba sesgado hacia código, chat, function calling y agentes).
- Solo se ha verificado código y una imagen de prueba; el comportamiento agéntico (el modelo ejecutando herramientas y editando código por su cuenta), los tool calls, el uso de contexto largo más allá de 128K y otras capacidades de imagen no se han comprobado exhaustivamente.
- Riesgo de alucinación: no disponible (no se han publicado evaluaciones específicas).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingüe fuera de los idiomas del entrenamiento original.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license incluye un aviso de atribución en `LICENSE.md`; es necesario revisar sus términos antes de un uso comercial.
- La muestra de benchmarks es pequeña (25 problemas), por lo que las cifras de rendimiento no deben tomarse como definitivas.
- Requiere una versión reciente de llama.cpp (build del 2026-12-17 o posterior) con soporte para NemoChonk; versiones anteriores no cargarán el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- PR de soporte NemoChonk en llama.cpp: PR #35028 (referenciado en la model card)
- Archivos de cuantización de unsloth: no disponible (no se proporciona enlace directo en la información)
