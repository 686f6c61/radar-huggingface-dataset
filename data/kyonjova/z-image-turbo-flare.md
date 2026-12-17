# kyonjova/Z-Image-Turbo-FLARE

## Resumen

Z-Image-Turbo-FLARE es un paquete de inferencia publicado por el usuario kyonjova que empaqueta el modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo en el formato propietario Flare, un runtime nativo escrito en Rust que ejecuta kernels CUDA precompilados y grafos de ejecucion capturados directamente sobre la GPU, sin Python, sin conversion de modelo y sin compilacion en tiempo de ejecucion. El paquete esta dirigido especificamente a una unica NVIDIA DGX Spark (arquitectura GB10, SM121) y se publica bajo la revision `gb10`.

No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada del checkpoint base de Tongyi-MAI en BF16, con soporte para resoluciones de 1024x1024, 1280x720, 720x1280, 1536x1024 y 1024x1536, entre 1 y 8 pasos de muestreo (8 por defecto) y hasta 4 peticiones concurrentes. Su relevancia radica en que demuestra un flujo de despliegue de difusion de alto rendimiento sobre hardware de escritorio con GPU Grace-Blackwell, aunque con un fuerte acoplamiento al ecosistema Flare y a un unico target de hardware.

El repositorio incluye `publisher.json` con firma Ed25519 para verificar la integridad del paquete en la descarga y carga, y expone una API HTTP compatible con el endpoint `/v1/images/generations`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (checkpoint base Tongyi-MAI/Z-Image-Turbo), empaquetado en runtime Flare |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Flare propietario (no safetensors, no GGUF); runtime Rust con kernels CUDA precompilados |
| Hardware objetivo | 1x NVIDIA DGX Spark (GB10 / SM121), TP=1 |
| Resoluciones soportadas | 1024x1024, 1280x720, 720x1280, 1536x1024, 1024x1536 |
| Pasos de muestreo | 1 a 8 (por defecto 8) |
| Concurrencia | 4 peticiones concurrentes |
| Modelo base | Tongyi-MAI/Z-Image-Turbo (commit f332072aa78be7aecdf3ee76d5c247082da564a6) |

## Arquitectura y entrenamiento

El modelo subyacente es Z-Image-Turbo de Tongyi-MAI, un modelo de difusion para generacion de imagenes a partir de texto. El paquete FLARE no modifica los pesos ni el entrenamiento: redistribuye el checkpoint base en BF16 dentro de un runtime de inferencia nativo denominado Flare, desarrollado en Rust, que ejecuta kernels CUDA precompilados y grafos de ejecucion capturados sobre la GPU. Esta aproximacion elimina la necesidad de Python, de conversion de formatos y de compilacion JIT en tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento del modelo base en la informacion proporcionada. El unico detalle tecnico destacable del empaquetado es la firma Ed25519 mediante `publisher.json`, que Flare verifica en la descarga y carga del paquete, y la exposicion de una API HTTP con el endpoint `/v1/images/generations` compatible con el esquema de OpenAI para imagenes.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en cinco resoluciones predefinidas, tanto cuadradas como apaisadas y verticales.
- Muestreo rapido con un rango de 1 a 8 pasos (8 por defecto), orientado a baja latencia.
- Servicio HTTP con API compatible con `/v1/images/generations`, incluyendo parametros de prompt, tamano y semilla.
- Soporte de hasta 4 peticiones concurrentes en una unica GPU.
- Ejecucion sin Python ni conversion de modelo, mediante el runtime Flare en Rust.
- Verificacion de integridad del paquete mediante firma Ed25519 (`publisher.json`).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en prototipos locales sobre DGX Spark: el paquete permite levantar un servidor de imagenes con un solo comando (`flare run`) y consumirlo via HTTP, adecuado para entornos de desarrollo con hardware Grace-Blackwell.
- Servicio de imagenes para aplicaciones internas: la API `/v1/images/generations` con parametros de tamano y semilla facilita integrar la generacion en backends que ya hablan el esquema OpenAI, con hasta 4 peticiones concurrentes.
- Creacion de assets para marketing y contenidos: las resoluciones 1536x1024 y 1024x1536 cubren formatos apaisados y verticales habituales en redes y banners sin reescalado posterior.
- Generacion rapida de miniaturas y variaciones: el rango de 1 a 8 pasos permite ajustar el compromiso entre calidad y latencia segun el caso, util para iterar sobre prompts con semillas fijas.
- Pipelines de datos sinteticos: la posibilidad de fijar semilla y tamano hace reproducible la generacion de imagenes para conjuntos de entrenamiento o pruebas de percepcion.
- Demostraciones y evaluacion de runtime: el paquete sirve para comparar el rendimiento de Flare frente a stacks Python (Transformers, vLLM, SGLang) en el mismo hardware, aunque estos ultimos no pueden cargar este formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: 1x NVIDIA DGX Spark con arquitectura GB10 (SM121), tensor parallelism 1.
- VRAM estimada: no disponible en la informacion proporcionada (pesos en BF16, tamano exacto no indicado).
- No hay soporte documentado para A100, H100, RTX 4090 ni otras GPU consumer; el paquete esta compilado especificamente para SM121.
- Despliegue: exclusivamente mediante el runtime Flare (`flare download` y `flare run`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput estimados: no disponibles; se documenta el limite de 4 peticiones concurrentes y el rango de 1 a 8 pasos, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-FLARE (este) | Difusion text-to-image empaquetado en Flare | no disponible | 5 resoluciones hasta 1536x1024; 1-8 pasos | Apache 2.0 | Solo runtime Flare, GPU GB10 |
| Tongyi-MAI/Z-Image-Turbo | Difusion text-to-image (modelo base) | no disponible | no disponible en esta ficha | Apache 2.0 | Pesos estandar en Hugging Face |
| Otros modelos text-to-image de la misma categoria | Difusion | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de parametros, contexto ni benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El formato Flare es propietario: no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que impide reutilizar el paquete fuera del runtime Flare.
- El paquete esta compilado para un unico target de hardware (DGX Spark, GB10/SM121); no funciona en otras GPU sin una revision especifica.
- Solo se publica en BF16; no hay versiones cuantizadas (FP8, INT8, GGUF) que reduzcan el consumo de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el uso esta condicionado a la aceptacion del namespace del publicador `kyonjova` y a la verificacion de la firma Ed25519 en la primera carga.
- No se documentan sesgos, idiomas soportados ni evaluaciones de calidad de imagen; el riesgo de alucinacion visual o de sesgo no puede valorarse con los datos disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-17), por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La longitud maxima de prompt y el comportamiento con prompts multilingues no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/Z-Image-Turbo-FLARE
- Revision `gb10` y model card completa: https://huggingface.co/kyonjova/Z-Image-Turbo-FLARE/blob/gb10/README.md
- Modelo base Tongyi-MAI/Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Runtime y recetas NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Recetas de difusion Hyperflare: https://github.com/local-inference-lab/hyperflare-diffusion-recipes
