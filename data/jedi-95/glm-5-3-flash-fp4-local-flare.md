# jedi-95/GLM-5.3-Flash-FP4-Local-FLARE

## Resumen

GLM-5.3-Flash-FP4-Local-FLARE es un núcleo de ejecución preparado para el runtime Flare de NVIDIA (proyecto `hyperflare-inference`), derivado del checkpoint cuantizado `nvidia/GLM-5.3-Flash-FP4-Local` y, en última instancia, del modelo base `zai-org/GLM-5.3-Flash` de Z.ai. No es un modelo entrenado desde cero, sino un artefacto de despliegue: contiene kernels compilados, grafos de ejecución capturados, estado inicial y los pesos del checkpoint fuente redistribuidos por rango para ejecutarse en paralelo de tensor 4 (TP=4) sobre cuatro nodos NVIDIA DGX Spark (GB10, SM 121) interconectados mediante ConnectX-7 RoCEv2.

El objetivo del artefacto es servir el decodificador NVFP4/MXFP8/FP8 de NVIDIA —con la torre de visión BF16 restaurada— en un clúster de cuatro DGX Spark con una ventana de contexto de 1.048.576 tokens, caché KV de 59,2 GiB y decodificación especulativa MTP de profundidad 3. Su relevancia radica en que permite ejecutar un modelo de contexto largo y multimodal en hardware de escritorio para IA (GB10) sin GPU de centro de datos, a costa de depender exclusivamente del runtime Flare.

La ficha se basa en la model card pública del repositorio; los datos de arquitectura interna, número de parámetros y entrenamiento del modelo base no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido NVFP4/MXFP8/FP8 (`modelopt`) con torre de visión BF16; arquitectura interna del modelo base no disponible |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | NVFP4, MXFP8, FP8 (decodificador); BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (pesos del decodificador) y MIT (torre de visión y modelo base GLM-5.3-Flash); etiqueta `license: other` |
| Formato de pesos | safetensors, con kernels compilados y grafos de ejecución capturados propios del runtime Flare |
| Tamaño del repositorio | 389,8 GB |
| Paralelismo | Tensor-parallel 4 (TP=4) sobre 4× DGX Spark (GB10, SM 121) con ConnectX-7 RoCEv2 |
| Caché KV | 9.345.792 tokens (36.507 páginas × 256 tokens/página), 59,2 GiB |
| Decodificación especulativa | MTP, profundidad 3, capacidad de 64 tokens, cabeza de borrador y proyección en NVFP4 |
| Concurrencia máxima | 16 |
| Chunk de prefill | 16.384 tokens |
| Contexto paralelo | desactivado; prefill y atención con sharding por filas, colectivos en anillo cerrado RoCE |
| Visión | preservada, torre BF16, concurrencia de imagen 4 |
| Runtime requerido | Flare (`hyperflare-inference`); incompatible con Transformers, vLLM, SGLang y llama.cpp |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino un "prepared core" para Flare: kernels compilados, grafos de ejecución capturados, estado inicial y la partición de pesos por rango del checkpoint `jedi-95/GLM-5.3-Flash-FP4-Local`, que a su vez deriva de `nvidia/GLM-5.3-Flash-FP4-Local` y del modelo base `zai-org/GLM-5.3-Flash`. El decodificador usa cuantización NVFP4/MXFP8/FP8 generada con `modelopt` de NVIDIA, mientras que la torre de visión se mantiene en BF16. La arquitectura interna del modelo base (tipo de transformer, atención, número de capas) no está disponible en la información proporcionada.

El núcleo se preparó con `hyperflare-inference` 80efef5b, `hyperflare-recipes` c585da83 y `flashinfer` ffba06be4 (identidad de fuente `572d0083`). La ejecución usa colectivos en anillo cerrado sobre RoCEv2 (`--roce-ring --roce-proxy` en el rango 0), prefill y atención con sharding por filas, y decodificación especulativa MTP de profundidad 3 con cabeza de borrador en NVFP4. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles.

## Capacidades

- Generación de texto y razonamiento en ventanas de hasta 1.048.576 tokens.
- Procesamiento multimodal de imágenes mediante torre de visión BF16 preservada, con concurrencia de imagen 4.
- Decodificación especulativa MTP (profundidad 3) para reducir latencia de generación.
- Servicio concurrente de hasta 16 peticiones simultáneas con caché KV de 9,3 millones de tokens.
- Prefill de alta velocidad en contextos largos (hasta 128k tokens medidos).
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código en una sola petición sin troceado, y responder preguntas sobre ellos con la caché KV de 59,2 GiB residente en el clúster.
- Asistencia sobre repositorios de código: el contexto de un millón de tokens permite cargar un repositorio entero y hacer preguntas de arquitectura o refactorización en una única sesión, siempre que se sirva a través de Flare en el clúster TP=4.
- Procesamiento multimodal por lotes: la torre de visión BF16 con concurrencia de imagen 4 permite clasificar, describir o extraer información de imágenes en flujos de trabajo internos, por ejemplo revisión de documentos escaneados.
- Servicio de chat interno con concurrencia moderada: con hasta 16 peticiones simultáneas y un rendimiento agregado de decodificación de 293,9 tok/s a concurrencia 16, es adecuado para equipos pequeños o uso departamental en lugar de servicio público masivo.
- Evaluación de modelos de contexto largo en investigación: el artefacto permite medir degradación de calidad y latencia a 128k tokens o más en hardware GB10, con datos de prefill y decode ya publicados como línea base.
- Despliegue en entornos con restricciones de centro de datos: al ejecutarse en 4× DGX Spark, ofrece una alternativa de bajo consumo frente a nodos con GPU de centro de datos para inferencia confidencial o en el borde.
- Prototipado de agentes con memoria extensa: la ventana de un millón de tokens facilita mantener historiales largos de conversación y estado de tareas multi-paso, aunque el soporte explícito de tool calling no está documentado.

## Benchmarks y rendimiento

Datos publicados en la model card para 4× DGX Spark, TP=4 sobre CX7 RoCEv2, `llm-inference-bench` v0.9.2, `max_tokens` 8192, celdas de 25 s, cliente en un host externo, mediana de dos pasadas.

Prefill (tok/s de servidor):

| 8k | 16k | 64k | 128k |
|---|---|---|---|
| 4.072 | 4.176 | 4.971 | 4.932 |

Decode (tok/s agregados) según contexto y concurrencia:

| ctx \ C | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| 0 | 73,4 | 110,6 | 154,3 | 220,0 | 293,9 |
| 16k | 73,5 | 106,5 | 157,3 | 226,7 | 312,9 |
| 128k | 78,3 | 108,4 | 155,0 | 220,8 | 301,1 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 4× NVIDIA DGX Spark (GB10, SM 121) en TP=4, interconectados por ConnectX-7 RoCEv2.
- VRAM: no disponible como cifra agregada; el repositorio ocupa 389,8 GB y la caché KV configurada consume 59,2 GiB.
- No cabe en una GPU de consumo individual (RTX 4090, etc.); requiere el clúster de cuatro nodos GB10.
- Despliegue: exclusivamente mediante el runtime Flare (`flare run`), con rango 0 como cabeza de API y rangos 1 a 3 como pares que reciben sus particiones por CX7 durante la carga.
- Opciones como vLLM, llama.cpp, Ollama, TGI, Transformers o SGLang no son compatibles con este núcleo preparado.
- Latencia y throughput: prefill de 4.072 a 4.971 tok/s entre 8k y 128k; decodificación de 73,4 tok/s con concurrencia 1 hasta 312,9 tok/s agregados con concurrencia 16.
- La primera carga solicita aceptar la clave del publicador `jedi-95` (huella `05324db1e0954017842ab178823b816d687b5750f492a4a8aaa83e475c148067`) y la licencia; en hosts sin prompt interactivo se usan `--dangerously-approve-key` y `--dangerously-accept-publisher`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio ecosistema del repositorio incluye el checkpoint fuente `jedi-95/GLM-5.3-Flash-FP4-Local` (pesos sin preparar para Flare) y el decodificador upstream `nvidia/GLM-5.3-Flash-FP4-Local`, pero no se han publicado cifras comparativas de parámetros, contexto o rendimiento frente a alternativas.

| Modelo | Relación | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `jedi-95/GLM-5.3-Flash-FP4-Local` | Checkpoint fuente de pesos | no disponible | NVIDIA Open Model Agreement / MIT | No preparado para TP=4 en Flare |
| `nvidia/GLM-5.3-Flash-FP4-Local` | Decodificador upstream | no disponible | NVIDIA Open Model Agreement | Cuantización NVFP4/MXFP8/FP8 |
| `zai-org/GLM-5.3-Flash` | Modelo base y torre de visión | no disponible | MIT | Origen de la torre BF16 |

## Limitaciones y advertencias

- Dependencia total del runtime Flare: Transformers, vLLM, SGLang y llama.cpp no pueden leer el núcleo preparado.
- El artefacto está producido por el uploader `jedi-95` y no cuenta con el respaldo de NVIDIA ni de Z.ai; no ofrece garantía más allá de la de sus fuentes.
- La licencia NVIDIA Open Model Agreement impone condiciones de redistribución y uso comercial que deben revisarse antes de producción; la torre de visión y el modelo base están bajo MIT.
- El repositorio pesa 389,8 GB y exige un clúster de cuatro DGX Spark con ConnectX-7; no es desplegable en una sola GPU de consumo.
- El contexto máximo anunciado es de 1.048.576 tokens, pero los benchmarks publicados solo cubren hasta 128k; el comportamiento de calidad más allá de esa cifra no está verificado.
- No hay datos publicados de sesgos, tasas de alucinación, idiomas soportados ni evaluación de calidad, por lo que no pueden descartarse riesgos habituales de modelos generativos.
- El soporte de tool calling y de agentes no está documentado en la información disponible.
- La configuración usa colectivos en anillo cerrado RoCE; un arranque incorrecto del rango 0 o problemas de red CX7 impiden el servicio.
- La clave del publicador debe aceptarse en cada host en la primera carga, lo que introduce un paso manual o el uso de flags peligrosos en automatización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jedi-95/GLM-5.3-Flash-FP4-Local-FLARE
- Checkpoint fuente: https://huggingface.co/jedi-95/GLM-5.3-Flash-FP4-Local
- Decodificador upstream: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo base y torre de visión: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Copia de la licencia en el repositorio: https://huggingface.co/jedi-95/GLM-5.3-Flash-FP4-Local-FLARE/blob/main/LICENSE-NVIDIA-OPEN-MODEL-AGREEMENT.md
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
