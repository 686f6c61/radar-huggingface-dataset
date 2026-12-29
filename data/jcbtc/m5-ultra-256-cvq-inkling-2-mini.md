# jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines, publicado en Hugging Face como `thinkingmachines/Inkling-2-Mini`. La ficha que nos ocupa no contiene los pesos originales, sino una cuantizacion vectorial propietaria denominada CVQ (Ciru Vector Quantization) preparada por el usuario `jcbtc` para ejecutarse en Apple Silicon, concretamente en el chip M5 Ultra con 256 GiB de memoria unificada.

El checkpoint cuantizado incluye unicamente las proyecciones de los expertos de las 24 capas (matrices `w13` de entrada y `w2` de salida) en dos precisiones alternativas, 3,13 y 4,13 bits por peso, ademas de un codebook compartido de 256 entradas. El resto del modelo (atencion, embeddings, normas, cabezales) no se incluye: el motor Ciru RCS lo lee del checkpoint original de Thinking Machines. El modelo base tiene 26,4B parametros segun la propia model card.

La relevancia de esta publicacion es retrospectiva: la model card la marca como retirada y superada el 26 de diciembre de 2026. En M5 Ultra, las variantes CVQ-3 y CVQ-4 se han sustituido por los modos nativos `w8b16` y `source` del checkpoint original porque CVQ-4 ahorra solo 0,35 GiB (1,2 % de RAM) a cambio de un aumento del 59 % en KL y una perdida del 4 % en velocidad de decodificacion con un solo flujo. El repositorio se mantiene archivado por trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (segun tags); detalle de la arquitectura base no disponible |
| Parametros totales | 26,4B en el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (47-50 GiB en uso en la configuracion de referencia) |
| Tipos de cuantizacion | CVQ-3 (3,13 bits/peso), CVQ-3/4 mix (3,46 bits/peso), CVQ-4 (4,13 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario CVQ: archivos `.vq4`, `.g4`, `.sc` (float32) y `.tiers` (4 bits); codebook `codebook256.u8`; no cargable en safetensors ni GGUF |
| Tamano del repositorio | 22,2 GB (21 GiB, 289 archivos) |
| Memoria en uso (inferencia) | 25,8 GiB (CVQ-3) o 28,6 GiB (CVQ-4) en la configuracion de benchmark |
| Hardware minimo | Apple M5 Ultra, 256 GiB |
| Motor de ejecucion | Ciru RCS 0.2.0-beta.23 o superior |

## Arquitectura y entrenamiento

El modelo base, `thinkingmachines/Inkling-2-Mini` (commit `c9d02830`), es un MoE de 26,4B parametros segun la model card. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se especifica el numero de expertos, la dimension oculta ni si emplea atencion dispersa a 1M de contexto.

La capa de cuantizacion es el elemento diferencial. CVQ agrupa los pesos en bloques de 32 elementos y los representa con un codebook de 256 entradas compartido a nivel de modelo. Los archivos `.vq4` almacenan 12 bytes por cada 32 pesos (ocho indices de 8 bits mas 32 bits de signo, lo que da 3,13 bits por peso efectivos), mientras que los `.g4` almacenan un codigo de 4 bits por peso (4,13 bits/peso efectivos). Cada matriz se acompaná de un archivo `.sc` con escalas en float32 y un `.tiers` con ganancias de 4 bits. No hay cifrado ni ofuscacion de los datos, segun la model card. Se declara soporte de decodificacion especulativa con verificacion por lotes implementada en kernels Metal 4.1; la model card indica que produce exactamente los mismos tokens que la decodificacion plana (256 de 256 en una comprobacion con cuatro flujos).

## Capacidades

- Generacion de texto autoregresiva con ventana de hasta 1M de tokens.
- Razonamiento en contexto largo: la model card reporta resultado "pass" en la prueba de needle (localizacion de informacion en contexto extenso).
- Tool calling / function calling: reportado tambien como "pass" en la evaluacion del autor.
- Decodificacion especulativa con verificacion por lotes y equivalencia exacta frente a decodificacion estandar.
- Ejecucion con lotes de varios flujos simultaneos (se miden configuraciones de 1, 4 y 8 flujos).
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:18753/v1` con el identificador de modelo `main`.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Analisis de repositorios completos o corpus documentales extensos: con 1M de tokens de contexto el modelo puede procesar un codebase grande o un conjunto de documentos legales en una sola pasada sin fragmentacion manual.
- Localizacion de respuestas en bases documentales largas: la prueba needle superada indica que el modelo recupera informacion concreta en ventanas muy extensas, util para sistemas de preguntas y respuestas sobre normativa o manuales tecnicos.
- Agentes con tool calling en local: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local en pipelines de agentes que invocan funciones, reduciendo dependencia de proveedores externos.
- Prototipado offline en Apple Silicon: un portatil o estacion con M5 Ultra puede servir 8 flujos concurrentes (hasta 773 tok/s con especulacion segun la model card), util para desarrollo sin conexion o con datos sensibles que no deben salir del equipo.
- Generacion de codigo asistida en editor: con prompts de codigo la model card reporta rangos de decodificacion de 225 a 238 tok/s en un flujo con especulacion, suficiente para autocompletado interactivo.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas reproducibles de KL, top-1 y top-10 frente al modelo original, lo que lo convierte en un caso de referencia para investigar cuantizacion vectorial de MoE en precisiones sub-4 bits.
- Advertencia: para nuevos despliegues en M5 Ultra, la propia model card recomienda usar los modos `w8b16` o `source` del checkpoint original en lugar de este CVQ, por lo que estos casos de uso aplican principalmente a entornos Ciru RCS heredados o a investigacion sobre la tecnica CVQ.

## Benchmarks y rendimiento

Metricas de fidelidad respecto al modelo original, evaluadas con teacher forcing sobre 100 posiciones reservadas:

| Variante | Bits/peso | Perplejidad | KL media (max) | Top-1 | Top-10 | Needle / tool calling |
|---|---|---|---|---|---|---|
| CVQ-4 | 4,13 | 16,799 | 0,01329 (0,1059) | 95,0 % | 91,9 % | pass / pass |
| CVQ-3/4 mix | 3,46 | 15,977 | 0,02060 (0,1535) | 87,0 % | 90,9 % | pass / pass |
| CVQ-3 | 3,13 | 16,130 | 0,03522 (0,1867) | 87,0 % | 89,3 % | pass / pass |

La fila del mix procede de una version anterior del motor, segun la model card.

Rendimiento en tokens por segundo sobre Apple M5 Ultra con Ciru RCS, generaciones de 256 tokens y ejecuciones emparejadas:

| Medicion | CVQ-3 | CVQ-4 |
|---|---|---|
| Prefill, prompt de 4K | 11.118 | 11.016 |
| Prefill, prompt de 32K | 9.488 | 9.428 |
| Decode, 1 flujo | 170,6 | 168,8 |
| Decode, 1 flujo, especulativo | 225-236 | 234-238 |
| Decode, 4 flujos | 288,4 | 271,6 |
| Decode, 4 flujos, especulativo por lotes | 403-460 | 325-410 |
| Decode, 8 flujos | 403,1 | 383,9 |
| Decode, 8 flujos, especulativo por lotes | 539-773 | 472-657 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware minimo declarado: Apple M5 Ultra con 256 GiB de memoria unificada. No hay soporte para GPU NVIDIA, AMD ni para otros chips Apple.
- Memoria en uso: 25,8 GiB con CVQ-3 y 28,6 GiB con CVQ-4 en la configuracion de benchmark a contexto corto; 47-50 GiB con contexto de 1M tokens.
- Descarga total: 22,3 GB de este repositorio mas 20,2 GB del checkpoint original de `thinkingmachines/Inkling-2-Mini` (se omite el segundo si ya estaba descargado en la aplicacion).
- Motor obligatorio: Ciru RCS 0.2.0-beta.23 o superior. Los pesos no cargan en Transformers, MLX ni llama.cpp.
- Presets disponibles en Ciru RCS: CVQ-3 · 256K, CVQ-3 · 1M, CVQ-4 · 256K y CVQ-4 · 1M, intercambiables sin nueva descarga. No hay preset para el mix CVQ-3/4.
- Throughput: hasta 773 tok/s con 8 flujos y decodificacion especulativa por lotes (CVQ-3); 170,6 tok/s en un flujo sin especulacion.
- No cabe en GPU de consumo convencional: la ejecucion depende de una estacion Apple M5 Ultra de 256 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Estado |
|---|---|---|---|---|---|
| M5 Ultra 256 - CVQ - Inkling 2 Mini (este) | 26,4B (MoE) | 1M tokens | CVQ propietario / Ciru RCS | Apache 2.0 | Archivado, retirado el 2026-12-26 |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B (MoE) | no disponible | Pesos originales; modo `w8b16` y `source` en Ciru RCS | Apache 2.0 (segun este repo) | Activo y recomendado por el autor |
| M5 Ultra 256 - CVQ - GLM-5.3-Flash | no disponible | no disponible | CVQ / Ciru RCS | no disponible | Checkpoint hermano en CVQ |
| M5 Ultra 512 - CVQ - Amazon Ergo 1.1T | 1,1T (segun nombre) | no disponible | CVQ / Ciru RCS | no disponible | Checkpoint hermano en CVQ |

La model card indica que, para Inkling-2-Mini en M5 Ultra, los modos nativos `w8b16` y `source` superan a CVQ-3 y CVQ-4 en equilibrio entre memoria, calidad y velocidad: CVQ-4 solo ahorra 1,2 % de RAM frente a la alternativa, con un 59 % mas de KL y un 4 % menos de velocidad en decodificacion con un flujo.

## Limitaciones y advertencias

- Estado retirado: el repositorio se declara superseded desde el 26 de diciembre de 2026 y se conserva solo por trazabilidad. No es la opcion recomendada para nuevos despliegues.
- Dependencia de un motor propietario: los pesos solo funcionan en Ciru RCS sobre Apple M5 Ultra. No hay ruta de ejecucion en Transformers, MLX, llama.cpp, vLLM ni TGI.
- Checkpoint incompleto: el repositorio contiene solo los pesos de expertos. Sin el checkpoint original de Thinking Machines el modelo no carga.
- Perdida de calidad medible: CVQ-3 multiplica por 2,65 la KL media de CVQ-4 (0,03522 frente a 0,01329) y baja el top-1 del 95,0 % al 87,0 %.
- La propia model card reconoce que CVQ-4 aporta un ahorro marginal de memoria (0,35 GiB, 1,2 %) con un coste de calidad y velocidad frente a los modos nativos.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue fiable.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion se limita a 100 posiciones y a pruebas needle/tool calling.
- Datos del benchmark parcialmente desactualizados: la fila del mix CVQ-3/4 proviene de una build anterior del motor.
- Se recomienda verificar la compatibilidad de la licencia Apache 2.0 con el codigo propietario de Ciru RCS, que no forma parte de este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano CVQ GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano CVQ Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
