# jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini

## Resumen

M5-Ultra-256-CVQ-Inkling-2-Mini es una cuantizacion en formato CVQ (Ciru Vector Quantization) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario jcbtc (repositorio originalmente alojado por Ciru). No es un modelo nuevo: contiene unicamente los pesos de los expertos de las 24 capas del modelo Inkling-2-Mini re-cuantizados en dos precisiones (3,13 y 4,13 bits por peso), y requiere el checkpoint original para cargarse.

El objetivo es ejecutar un modelo de arquitectura mixture-of-experts en un Apple M5 Ultra con 256 GiB de memoria unificada mediante el motor propietario Ciru RCS. El repositorio ocupa 22,2 GB (21 GiB, 289 archivos) y permite tres configuraciones con una sola descarga: CVQ-3 (3,13 bits), mezcla CVQ-3/4 (3,46 bits) y CVQ-4 (4,13 bits).

Su relevancia es acotada: CVQ es un formato ligado a una maquina y a un motor concretos. Los pesos no cargan en Transformers, MLX ni llama.cpp, y la licencia Apache 2.0 se hereda del modelo base de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo base Inkling-2-Mini, 24 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (presets de 256K y 1M) |
| Tipos de cuantizacion | CVQ-3 (3,13 bits/peso), CVQ-3/4 mix (3,46 bits/peso), CVQ-4 (4,13 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CVQ propietario: `.vq4` (12 bytes por 32 pesos: ocho indices de 8 bits del codebook de 256 entradas y 32 bits de signo), `.g4` (un codigo de 4 bits por peso), `.sc` (escalas float32) y `.tiers` (4 bits de ganancia) |
| Tamano del repositorio | 22,2 GB (21 GiB, 289 archivos) |
| Memoria en uso | 25,8 GiB (3 bits) / 28,6 GiB (4 bits) en configuracion de benchmark; 47-50 GiB con contexto de 1M |
| Hardware minimo | Apple M5 Ultra, 256 GiB |
| Motor de ejecucion | Ciru RCS 0.2.0-beta.23 o superior |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini (commit `c9d02830`), una arquitectura mixture-of-experts de 24 capas. Este repositorio no entrena ni modifica el modelo: solo re-cuantiza las proyecciones de entrada (`w13`) y salida (`w2`) de los expertos de las 24 capas. El resto de componentes (atencion, embeddings, normalizaciones) no esta incluido y Ciru RCS los lee del checkpoint original.

La innovacion tecnica es el esquema CVQ: cuantizacion vectorial con un codebook compartido de 256 entradas (`codebook256.u8`), escalas float32 por bloque y niveles de ganancia de 4 bits. Los archivos `.vq4` empaquetan 12 bytes por cada 32 pesos (ocho indices de 8 bits y 32 bits de signo), lo que da 3,13 bits efectivos por peso. Los `.g4` usan un codigo de 4 bits por peso (4,13 bits efectivos). Todo el contenido es legible, sin cifrado ni ofuscacion. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion del modelo base.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (los idiomas del modelo base no estan documentados en la informacion disponible).
- Razonamiento y generacion de codigo: los benchmarks de velocidad mencionan prompts mixtos y de programacion.
- Tool calling: la evaluacion "needle / tool calling" reporta "pass" en las tres configuraciones.
- Recuperacion en contexto largo (needle in a haystack): "pass" hasta 1M tokens segun la model card.
- Decodificacion especulativa soportada por el motor Ciru RCS, con resultados identicos a la decodificacion plana (256 de 256 tokens en la comprobacion con 4 streams).
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:18753/v1`, modelo `main`.
- No hay informacion sobre modo thinking, vision, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Inferencia local de alta velocidad en Mac: el modelo decodifica a 170,6 tok/s en un stream y 403,1 tok/s en 8 streams con CVQ-3, lo que permite asistentes interactivos locales sin dependencia de la nube en un M5 Ultra de 256 GiB.
- Procesamiento de documentos largos: con hasta 1M tokens de contexto (47-50 GiB en uso) y prefill de 11.118 tok/s en prompts de 4K, es adecuado para analisis de repositorios completos o expedientes extensos en una sola pasada.
- Generacion de codigo asistida en local: el modelo pasa la prueba de tool calling y el motor expone una API compatible con OpenAI, lo que permite integrarlo en editores o scripts existentes sin adaptadores.
- Servicio multi-cliente en una sola maquina: con 8 streams simultaneos a 403,1 tok/s (CVQ-3) o 539-773 tok/s con decodificacion especulativa por lotes, puede atender a varios usuarios concurrentes en un entorno de desarrollo o laboratorio.
- Evaluacion de cuantizacion: las tres configuraciones (3,13, 3,46 y 4,13 bits) permiten medir el impacto de la precision en perplexidad, KL y acierto top-1 frente al modelo original, util para investigar tecnicas de cuantizacion vectorial.
- Prototipado de agentes con contexto largo: la combinacion de tool calling y ventana de 1M tokens permite construir agentes que mantengan historial extenso y llamen a herramientas via la API local.

## Benchmarks y rendimiento

Precision frente al modelo original (teacher-forced sobre 100 posiciones reservadas):

| Configuracion | Bits | Perplexidad | KL medio (max) | Top-1 | Top-10 | Needle / tool calling |
|---|---|---|---|---|---|---|
| CVQ-4 | 4,13 | 16,799 | 0,01329 (0,1059) | 95,0% | 91,9% | pass / pass |
| CVQ-3/4 mix | 3,46 | 15,977 | 0,02060 (0,1535) | 87,0% | 90,9% | pass / pass |
| CVQ-3 | 3,13 | 16,130 | 0,03522 (0,1867) | 87,0% | 89,3% | pass / pass |

La fila de la mezcla procede de una version anterior del motor. La decodificacion especulativa produce los mismos tokens que la decodificacion plana (256 de 256 en la comprobacion con 4 streams).

Velocidad (tokens por segundo, generaciones de 256 tokens, ejecuciones emparejadas en un M5 Ultra inactivo con Ciru RCS):

| Medicion | CVQ-3 | CVQ-4 |
|---|---|---|
| Prefill, prompt de 4K | 11.118 | 11.016 |
| Prefill, prompt de 32K | 9.488 | 9.428 |
| Decode, un stream | 170,6 | 168,8 |
| Decode, un stream, especulativo | 225-236 | 234-238 |
| Decode, 4 streams | 288,4 | 271,6 |
| Decode, 4 streams, especulativo por lotes | 403-460 | 325-410 |
| Decode, 8 streams | 403,1 | 383,9 |
| Decode, 8 streams, especulativo por lotes | 539-773 | 472-657 |

Los rangos cubren prompts mixtos y de codigo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 25,8 GiB en uso con CVQ-3 y 28,6 GiB con CVQ-4 en la configuracion de benchmark; 47-50 GiB con contexto de 1M tokens.
- Hardware minimo: Apple M5 Ultra con 256 GiB de memoria unificada. No se ha probado en otras GPU (A100, H100, RTX 4090) ni en Apple Silicon de menor memoria.
- No cabe en GPU de consumo: el requisito minimo de 256 GiB de memoria unificada excluye cualquier GPU consumer.
- Despliegue: exclusivamente mediante Ciru RCS 0.2.0-beta.23 o superior en Apple M5 Ultra. No carga en Transformers, MLX ni llama.cpp.
- Descarga: 22,3 GB de este repositorio mas 20,2 GB del checkpoint original thinkingmachines/Inkling-2-Mini (si no esta ya descargado).
- Latencia y throughput: prefill de 11.118 tok/s en 4K y decode de 170,6 tok/s en un stream (CVQ-3); hasta 773 tok/s con 8 streams y decodificacion especulativa por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-Inkling-2-Mini | no disponible (MoE, 24 capas) | hasta 1M | 170,6 tok/s decode (CVQ-3, 1 stream) | Apache 2.0 | Solo Ciru RCS en M5 Ultra |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | hasta 1M | no disponible | Apache 2.0 | Checkpoint original en Hugging Face |
| M5-Ultra-256-CVQ-GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Solo Ciru RCS en M5 Ultra |
| M5-Ultra-512-CVQ-Amazon-Ergo-1.1T | no disponible | no disponible | no disponible | no disponible | Solo Ciru RCS en M5 Ultra (512 GiB) |

Los dos ultimos son checkpoints hermanos del mismo autor en formato CVQ. No hay datos suficientes para comparar rendimiento con alternativas de la misma categoria fuera del ecosistema Ciru.

## Limitaciones y advertencias

- Formato y motor propietarios: los pesos solo cargan en Ciru RCS sobre Apple M5 Ultra; no son utilizables en Transformers, MLX, llama.cpp ni vLLM.
- Requiere el checkpoint original: este repositorio solo contiene los pesos de los expertos; sin thinkingmachines/Inkling-2-Mini el modelo no funciona.
- Hardware muy restringido: minimo 256 GiB de memoria unificada en Apple M5 Ultra, lo que excluye practicamente todo el parque de GPU existente.
- Perdida de precision: con CVQ-3 el top-1 baja al 87,0% frente al 95,0% de CVQ-4 y el KL medio se multiplica por 2,6 (0,03522 frente a 0,01329).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual del modelo base ni de las versiones cuantizadas.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados ni sesgos conocidos del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero Ciru no esta afiliado a Thinking Machines y el formato CVQ depende de un motor externo cuya licencia y soporte no se detallan.
- Madurez: el motor requerido es una version beta (0.2.0-beta.23) y la fila de benchmark de la mezcla CVQ-3/4 procede de una version anterior del motor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor listado en Hugging Face (jcbtc) difiere del espacio `ciruai` referenciado en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
