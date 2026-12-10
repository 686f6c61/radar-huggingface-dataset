# koldo2k/ideogram-4.6-mlx

## Resumen

Ideogram 4.6 MLX es un port comunitario del modelo de generacion y edicion de imagenes Ideogram 4.6 dev, reimplementado en MLX para ejecutarse de forma nativa en Apple Silicon. Lo desarrolla el usuario koldo2k y no tiene vinculacion con Ideogram. El repositorio contiene unicamente codigo, sin pesos: el usuario debe descargar los pesos oficiales en fp8 desde Hugging Face y aceptar la licencia de Ideogram.

El problema que resuelve es la falta de soporte eficiente del pipeline oficial en hardware Apple: el pipeline original basado en PyTorch/MPS falla al decodificar imagenes de 4096x4096 y consume mucha mas memoria y tiempo. Este port sustituye el transformer DiT de 9.3B parametros por una implementacion en MLX cuantizada a int8 (con int4 y bf16 opcionales), manteniendo el codificador de texto, el VAE, el scheduler y la gestion de imagenes de referencia del codigo oficial. El resultado es un pipeline drop-in aproximadamente 1,6 veces mas rapido que el stock y capaz de generar a resoluciones de hasta 4096x4096.

Es relevante para desarrolladores que trabajan en Mac y necesitan ejecutar generacion de imagenes de alta calidad de forma local, sin depender de APIs en la nube ni de GPUs NVIDIA, incluyendo edicion de imagenes por instruccion en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 9.3B parametros, con VAE y codificador de texto del pipeline oficial |
| Parametros totales | 9.3B (transformer DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no conversacional) |
| Tipos de cuantizacion | int8 por defecto en MLX; int4 y bf16 opcionales; pesos oficiales en fp8 |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista oficial) |
| Licencia | Codigo: Apache-2.0. Modelo: Ideogram Non-Commercial Model Agreement (uso no comercial) |
| Formato de pesos | Pesos oficiales fp8 (safetensors, descarga externa); el repo no incluye pesos |

## Arquitectura y entrenamiento

El modelo subyacente es Ideogram 4.6 dev, un diffusion transformer (DiT) de 9.3B parametros que genera imagenes a partir de captions en formato JSON y soporta edicion mediante el formato `instruction_caption` con una imagen de referencia. El pipeline completo incluye codificador de texto, VAE y scheduler, que en este port se mantienen tal cual el codigo oficial de Ideogram.

La innovacion tecnica del port reside en tres piezas. Primero, `mlx_ideogram46.py` reimplementa el transformer en MLX: carga los pesos oficiales fp8, los desquantiza y los recuantiza a int8, y se integra como `conditional_transformer` drop-in. Incluye atencion por chunks de queries, necesaria porque MLX no dispone de atencion fusionada para head_dim 256 y sin chunking una imagen 4K requeriria una matriz de scores de 157 GB; el resultado coincide exactamente con la atencion completa. Segundo, `decode_tiled.py` implementa una decodificacion VAE exacta a cualquier tamano, manteniendo las activaciones en RAM de CPU y ejecutando cada convolucion en tiras horizontales en GPU con un halo de una fila, con GroupNorm global y atencion mid por chunks; el error maximo frente a una decodificacion completa es de aproximadamente 1e-6. Tercero, `generate.py` ofrece una CLI para text-to-image, edicion con referencias y modo solo-latente para imagenes grandes. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes text-to-image a partir de captions en formato JSON, con campos como `style_description`.
- Edicion de imagenes por instruccion en lenguaje natural usando el formato `instruction_caption` y la imagen fuente como referencia.
- Resoluciones de hasta 4096x4096, con decodificacion VAE exacta por tiles.
- Modo solo-latente para separar la difusion de la decodificacion en imagenes muy grandes.
- Cuantizacion configurable (int8 por defecto, int4 y bf16 opcionales) para ajustar memoria y velocidad.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de ilustraciones y arte conceptual en local: un disenador en Mac puede generar imagenes de 1024x1280 en unos 23 segundos con 12 pasos, integrando el flujo en su trabajo diario sin enviar prompts a servicios externos.
- Edicion de posters y material grafico: el modo de edicion con `instruction_caption` permite transformar una imagen existente (por ejemplo, convertir un poster de dia a noche en unos 48 segundos a 1024x1536) manteniendo la composicion original.
- Prototipado de assets para videojuegos o animacion: la generacion a 2048x2048 en aproximadamente 2,5 minutos permite iterar sobre variaciones de personajes y fondos con un upscaler posterior.
- Produccion de imagenes de gran formato: el modo 4K con decodificacion por tiles posibilita generar material para impresion o fondos de pantalla de alta resolucion (unos 26 minutos de difusion mas 50 segundos de VAE en un Mac Studio M5 Max con 128 GB).
- Investigacion y experimentacion con modelos de difusion: el codigo abierto bajo Apache-2.0 permite estudiar la implementacion MLX del DiT, la atencion por chunks y la decodificacion VAE por tiras como referencia tecnica.
- Automatizacion de pipelines creativos en macOS: la CLI `generate.py` puede invocarse desde scripts para generar lotes de imagenes con captions predefinidos en JSON, aprovechando la velocidad del port frente al pipeline MPS.
- Demostraciones y pruebas de concepto sin GPU NVIDIA: equipos con Apple Silicon pueden validar flujos de text-to-image y edicion antes de escalar a infraestructura con CUDA.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor en un Mac Studio M5 Max con 128 GB, comparando el pipeline stock (MPS) con este port (MLX int8):

| Escenario | Pipeline stock (MPS) | Este repo (MLX int8) |
|---|---|---|
| 1024x1024, 12 pasos | 37,1 s (2,90 s por paso) | 23,2 s (1,69 s por paso) |
| Edicion 832x480 | 17,2 s | 10,3 s |
| 2048x2048 | no medido | ~2,5 min |
| 4096x4096 | falla la decodificacion VAE (solicita buffer de 128 GiB) | funciona: ~26 min de difusion + ~50 s de VAE |
| Carga del modelo | no disponible | 75-110 s |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX; probado en Mac Studio M5 Max con 128 GB de memoria unificada.
- VRAM/memoria unificada: no se especifica el minimo; el modo 4K requiere "mucha memoria unificada" y se probo con 128 GB. Para 1024x1024 el consumo es menor pero no se documenta la cifra exacta.
- GPU recomendadas: chips Apple Silicon (M-series); no aplica a A100, H100 ni RTX 4090 porque el port es exclusivo de MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se detalla que modelos base son suficientes.
- Opciones de despliegue: scripts Python del repo (`generate.py`, `decode_tiled.py`) sobre MLX, requiriendo el paquete oficial `ideogram4` instalado desde el repositorio de Ideogram.
- Latencia y throughput: 1,69 s por paso a 1024x1024 (12 pasos, 23,2 s totales); edicion 832x480 en 10,3 s; 2048x2048 en ~2,5 min; 4096x4096 en ~26 min de difusion mas ~50 s de VAE; carga del modelo 75-110 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ideogram 4.6 MLX (este repo) | 9.3B DiT | hasta 4096x4096 | 1024x1024 en 23,2 s (M5 Max) | Codigo Apache-2.0; modelo no comercial | Hugging Face (codigo, sin pesos) |
| Ideogram 4.6 dev (pipeline oficial) | 9.3B DiT | hasta 2048x2048 medido; 4K falla | 1024x1024 en 37,1 s (MPS) | Ideogram Non-Commercial Model Agreement | Hugging Face (pesos fp8) |
| Alternativas de difusion open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes de Stable Diffusion o Flux) en la informacion proporcionada, por lo que no se incluyen cifras que no esten verificadas.

## Limitaciones y advertencias

- El modelo no esta incluido en el repositorio: hay que descargar los pesos fp8 desde Hugging Face y aceptar la licencia de Ideogram.
- La licencia del modelo es la Ideogram Non-Commercial Model Agreement: no permite uso comercial. Solo el codigo del port es Apache-2.0.
- El port no esta afiliado ni respaldado por Ideogram.
- A 4096x4096 el modelo a veces repite detalles de fondo porque fue entrenado a resoluciones menores; el autor recomienda 2048 mas un upscaler para la mayoria de usos.
- En ediciones, una instruccion debil suele devolver una imagen casi identica; se recomienda describir el cambio con enfasis y probar 2 semillas.
- Los captions deben ser JSON y `style_description` no puede contener a la vez ajustes de foto y `art_style`, o el verificador de captions los rechaza.
- Las imagenes de referencia se redimensionan a multiplos de 32.
- El modo 4K exige mucha memoria unificada (probado con 128 GB) y tiempos de decodificacion largos.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldo2k/ideogram-4.6-mlx
- Pesos oficiales: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-fp8
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Codigo oficial de Ideogram: https://github.com/ideogram-oss/ideogram4.6
- Licencia del modelo: https://github.com/ideogram-oss/ideogram4.6/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
