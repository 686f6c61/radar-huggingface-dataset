# botdevhq/Mistral-5-Nano-95B-MLX-Lossless

## Resumen

Mistral-5-Nano-95B-MLX-Lossless es una conversion comunitaria a formato MLX de los pesos de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de Mistral AI y NVIDIA preentrenado conjuntamente en el marco de la Nemotron Coalition. El repack, publicado por el usuario `botdevhq`, preserva bit a bit los pesos MXFP4 de los 512 expertos enrutados, los expertos compartidos, las 4 capas FFN densas y la cabeza MTP de 3 pasos, asi como los 112 tensores MXFP8 del "spine" tal como los calcula el runtime oficial de Mistral al cargar (diferencia maxima de 0.0 sobre 1.305.477.120 valores). El objetivo es ejecutar el modelo completo en memoria unificada de Macs con Apple Silicon de 96 GB y 128 GB sin re-cuantizacion adicional.

El modelo emplea una arquitectura Mixture-of-Experts con aproximadamente 95B parametros totales y 7B activos (segun el sufijo A7B del nombre del modelo base), ventana de contexto de 1M tokens, soporte nativo de razonamiento con niveles `reasoning_effort` (low, high, max), tool calling, framing de chat `[THINK]`/`[TOOL_CALLS]` y entrada de imagenes mediante una torre de vision Pixtral de 3,11 GiB que se carga bajo demanda. El tokenizador es Tekken v15 con vocabulario de 262.144 entradas y cubre mas de 40 idiomas.

Su relevancia actual radica en que permite ejecutar localmente en hardware de consumo profesional (Mac Studio o MacBook Pro de gama alta) un modelo de escala 95B con contexto de 1M y capacidades multimodales, con pesos identicos a los del runtime de referencia y sin perdida de fidelidad numerica respecto al formato publicado. El repo ocupa 57,6 GiB en disco y 54,5 GiB cargados para texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con expertos enrutados, expertos compartidos, 4 capas FFN densas y cabeza MTP de 3 pasos; torre de vision Pixtral |
| Parametros totales | 95B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 7B (segun sufijo A7B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (probado hasta 129K tokens) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, expertos compartidos, capas FFN densas y MTP) y MXFP8 (112 tensores del spine) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (mas de 40 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX safetensors (repo de 61,9 GB; 57,6 GiB en disco) |
| Libreria | mlx |
| Tokenizador | Tekken v15, vocabulario de 262.144 entradas |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 734979ee6f2e51b194a223139ce58b00f7a6dde2) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de Mistral AI y NVIDIA, preentrenado conjuntamente dentro de la Nemotron Coalition. El modelo combina 512 expertos enrutados, expertos compartidos, 4 capas FFN densas y una cabeza Multi-Token Prediction (MTP) de 3 pasos, lo que permite decodificacion especulativa nativa. Los pesos se publican en formato MXFP4 para los bloques expertos y MXFP8 para los 112 tensores del spine, con una torre de vision Pixtral acoplada para entrada de imagenes. El tokenizador Tekken v15 soporta un vocabulario de 262.144 tokens y mas de 40 idiomas.

El repack MLX de `botdevhq` no reentrena ni modifica los pesos: copia literalmente los expertos MXFP4 y reproduce exactamente el calculo MXFP8 que realiza `quantize_weight_to_mxfp8()` del runtime de Mistral al cargar (diferencia maxima 0.0). Se omite el archivo de recuperacion BF16 de 1,1 GiB para mantener la descarga en 57,6 GiB, lo que implica que las valores originales en BF16 del spine no son recuperables desde este repo. El archivo `tekken.json` se convierte a `tokenizer.json` y `config.json` se genera a partir de `params.json`.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El modelo soporta razonamiento configurable por peticion via `reasoning_effort` (low, high, max) y framing de chat nativo con etiquetas think y `[TOOL_CALLS]`.

## Capacidades

- Generacion de texto en mas de 40 idiomas, incluyendo lenguas de baja representacion (ne, ga, mt, or, ur, etc.).
- Razonamiento multi-paso con niveles de esfuerzo configurables por peticion (`reasoning_effort`: low, high, max).
- Tool calling / function calling nativo mediante el framing `[TOOL_CALLS]`.
- Capacidades de agente y razonamiento multi-paso.
- Entrada de imagenes mediante torre de vision Pixtral de 3,11 GiB, carga bajo demanda (se descarga tras 60 segundos sin imagenes).
- Generacion de codigo y completado de codigo (evaluado en el benchmark propio del autor).
- Contexto largo de hasta 1M tokens con recuperacion de informacion en posiciones intermedias (probado con 129K tokens).
- Decodificacion especulativa via cabeza MTP de 3 pasos (1,53x de aceleracion medida).
- Modo texto puro con `--no-vision` para desactivar la torre de vision.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede servir completado y generacion de codigo a traves de un endpoint compatible con OpenAI (`/v1/chat/completions`), integrándose en clientes como Cursor, Cline o pi. Su tamano de 95B totales con 7B activos permite calidad de modelo grande con coste de inferencia de modelo pequeno.
- Atencion al cliente multilingue: con mas de 40 idiomas soportados y ventana de 1M tokens, puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto inyectada en contexto.
- Procesamiento de documentos largos con imagenes: la combinacion de contexto de 1M tokens y torre Pixtral permite analizar informes, contratos o articulos con figuras y tablas sin trocear el contenido.
- Agentes autonomos con tool calling: el soporte nativo de `[TOOL_CALLS]` y razonamiento multi-paso lo hace adecuado para pipelines de agentes que consultan APIs, bases de datos o sistemas de archivos.
- Analisis de codigo en repositorios completos: el contexto de 1M tokens permite cargar repositorios medianos enteros para revision, refactorizacion o generacion de tests.
- Razonamiento con esfuerzo configurable: en produccion se puede usar `reasoning_effort=low` para consultas rapidas y `high`/`max` para tareas complejas de matematicas o planificacion, ajustando coste y latencia por peticion.
- Despliegue local sin nube en entornos con requisitos de privacidad: al ejecutarse integramente en memoria unificada de un Mac, los datos no salen del equipo, lo que encaja en entornos sanitarios, legales o financieros.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un Mac de 256 GB con M5 Ultra, usando `botdevhq/mlx-serve` v26.12.4-botdev.6, con cache de prompt desactivada (`--prefix-cache-entries 0 --no-pld --no-drafter`) y solo texto:

| Metrica (256 GB M5 Ultra) | Resultado |
|---|---:|
| Tiempo de arranque (MTP off / on) | 6,1 s / 5,1 s |
| Memoria wired tras carga / pico de todas las pruebas | 57,9 GiB / 59,7 GiB |
| Swapping (pageouts / swapouts) | 0 / 0 |
| Velocidad con MTP (prompt Python) | 122,7 tok/s |
| Velocidad sin MTP | 80,4 tok/s |
| Aceleracion MTP | 1,53x |
| Throughput agregado (8 peticiones) | 288,2 tok/s |
| Lectura de prompt de 129K tokens | 46,5 s (recupero el dato plantado en el medio) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las mediciones anteriores son de velocidad y memoria, no de calidad.

## Requisitos de hardware

- VRAM/memoria: 57,6 GiB en disco, 54,5 GiB cargados para texto. Con la torre de vision cargada se anaden 3,11 GiB bajo demanda. Pico medido de memoria wired: 59,7 GiB (incluyendo ~4,3 GiB de macOS).
- Macs objetivo: 96 GB y 128 GB de memoria unificada, segun el autor. El calculo del autor indica que cabe bajo el limite por defecto de GPU de un Mac de 96 GB (~72 GiB) sin cambiar ajustes del sistema.
- Hardware realmente probado: un unico Mac de 256 GB con M5 Ultra. El autor indica explicitamente que no se ha probado en Macs de 96 GB ni 128 GB.
- Chips M3, M4 y M5 Max tienen menos ancho de banda de memoria que el M5 Ultra, por lo que se esperan velocidades menores (no medidas).
- No aplica a GPUs NVIDIA/AMD: el formato es MLX y esta orientado a Apple Silicon.
- Despliegue: runtime `botdevhq/mlx-serve` (v26.12.4-botdev.9) con CLI `botdev-local`; instalacion via script `https://bot.dev/local/install.sh`; servidor compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Requisitos del sistema: macOS 26.2 o superior, Apple Silicon. El instalador no requiere Homebrew, Xcode ni Python.
- Latencia y throughput: 122,7 tok/s con MTP en M5 Ultra (80,4 tok/s sin MTP); 288,2 tok/s agregados en 8 peticiones; 46,5 s para leer un prompt de 129K tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-Lossless (este) | 95B totales / 7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | MLX / Apple Silicon |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | pesos originales MXFP4/MXFP8 + BF16 spine |
| Otras alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Conversion comunitaria no oficial: no esta afiliada ni respaldada por Mistral AI ni por NVIDIA. Para produccion conviene evaluar el modelo base oficial.
- Pesos no recuperables en BF16: el archivo de recuperacion BF16 de 1,1 GiB del spine no esta incluido en `main`, por lo que no se pueden reconstruir los valores BF16 originales del spine.
- Hardware no validado en los tamanos objetivo: el autor solo ha probado en un Mac de 256 GB con M5 Ultra; no hay mediciones en Macs de 96 GB ni 128 GB, que son los objetivos declarados.
- Build no re-medido: las cifras corresponden a la version v26.12.4-botdev.6; no se han re-medido en botdev.7, botdev.8 ni botdev.9.
- Vision no verificada en este build: las comprobaciones de imagen se hicieron en los builds de 48 GB y 64 GB con la misma torre Pixtral, no en este repack. En el build de 64 GB pasaron 47 de 49 pruebas en un M4 Pro de 64 GB y 48 de 49 en el M5 Ultra.
- Rendimiento dependiente del ancho de banda: chips M3, M4 y M5 Max rendiran mas lento que el M5 Ultra; no hay cifras medidas.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` (license: other) puede imponer condiciones para uso comercial; debe revisarse el archivo `LICENSE.md` antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Dependencia de ecosistema: requiere macOS 26.2+, Apple Silicon y el runtime `botdevhq/mlx-serve`; no es portable a CUDA ni a otros backends sin reconversion.
- Idiomas de baja representacion: aunque se listan mas de 40 idiomas, no hay evaluaciones de calidad por idioma en la informacion disponible.
- Recuento de parametros no verificado: el propio repo advierte que el numero de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-Lossless
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
- Guia de instalacion y seleccion de hardware: https://bot.dev/local
- Configuracion de clientes (pi, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Script de instalacion: https://bot.dev/local/install.sh
