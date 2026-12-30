# jcartu/Vanguard-Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw-FLARE-gb202

## Resumen

Vanguard-Muse-Glimmer-1.5-30B es una cuantizacion experimental del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario jcartu dentro de su iniciativa Black Armory y basada en los checkpoints HYB-E4M3 de 4,00 bpw y 5,50 bpw creados por Derek Yates (Eidonix). El modelo se distribuye en formato nativo del runtime Flare, no en safetensors convencional para transformers, y esta orientado a inferencia en GPUs NVIDIA Blackwell SM120 (concretamente una RTX PRO 6000 de 96 GB).

Su relevancia tecnica reside en tres elementos: kernels CuTeDSL propios para pesos HYB-E4M3 en SM120, una arquitectura de steering por peticion denominada Vanguard (modos Blue y Red) que permite cambiar el comportamiento sin reiniciar el servidor, y la combinacion de contexto de 1M tokens, torre de vision de 50 capas y decodificacion especulativa DFlash-2 en una sola GPU. El autor reporta cifras de rendimiento muy concretas, aunque se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta.

No hay informacion sobre los datos de entrenamiento originales del modelo base, los idiomas soportados ni resultados de benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision de 50 capas, segun la model card; detalles de atencion no disponibles |
| Parametros totales | No disponible (el identificador indica 30B, pero el recuento no esta verificado por Hugging Face) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HYB-E4M3 de 4,00 bpw y 5,50 bpw (cuantizacion hibrida de 8 bits, region: us) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Flare (libreria flare, runtime CUDA); el tag principal es safetensors |
| Tamano del repositorio | 23,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B; eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw; eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw |
| Hardware objetivo | NVIDIA Blackwell SM120 / gb202 (RTX PRO 6000 de 96 GB) |
| Runtime requerido | Flare v0.7.10 o superior |
| Fecha de publicacion | 30 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text de Meta que procesa texto e imagenes. La variante publicada por jcartu no modifica los pesos del modelo base en cuanto a entrenamiento: aplica sobre los checkpoints cuantizados de Eidonix (HYB-E4M3 a 4,00 y 5,50 bpw) una capa de ingenieria de runtime y de control de comportamiento. La model card describe una torre de vision de 50 capas que, segun el autor, se mantiene intacta en BF16 y supera 24 de 24 pruebas de la "fase B" y 6 de 6 pruebas smoke de tres modos Vanguard.

La innovacion principal esta en el runtime Flare: kernels densos de matriz-multiplicacion y preparacion de activaciones escritos en CuTeDSL para SM120, capaces de ejecutar pesos HYB-E4M3 directamente dentro del grafo CUDA de Flare. El autor reporta 0 errores del sanitizador de memoria, una similitud coseno de 0,999999 frente a un oraculo FP32 y 22 pruebas CUDA superadas (0 fallos, 5 omitidas). Sobre ese runtime se anaden dos mecanismos: DFlash-2 para decodificacion especulativa con borrador y el sistema Vanguard de steering en vivo por peticion, que se conmuta mediante `core_parameters` sin reiniciar el proceso ni duplicar el modelo. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Muse-Glimmer-1.5-30B.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text, torre de vision de 50 capas).
- Contexto muy largo de hasta 1.048.576 tokens, con 11.075.584 tokens de cache KV FP8 residentes en VRAM (1.171 ranuras de snapshot compartido y 0,0 GiB de offload a memoria host, segun el autor).
- Decodificacion especulativa DFlash-2 para acelerar la generacion.
- Steering por peticion con dos modos: Vanguard Blue (comportamiento de seguridad estandar sin steering de rechazo, enfocado en precision de codigo y formato) y Vanguard Red (steering condicional para ciberseguridad autorizada y analisis de vulnerabilidades, con verificacion obligatoria de rechazo ante dano severo).
- Soporte de peticiones concurrentes con aislamiento de cache de prefijo y paridad de cache coincidente.
- Generacion de codigo, segun los casos de uso descritos por el autor (estacion de trabajo de programacion, vision y documentos largos).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso; no disponible.

## Casos de uso

- Estacion de trabajo de programacion en una sola GPU: el modelo cabe en 24,18 GiB de VRAM a 4,00 bpw y deja 69,62 GiB libres, permitiendo mantener decenas de contextos largos en cache KV FP8 sin desbordar a RAM del host, lo que resulta adecuado para asistentes de codigo con repositorios extensos.
- Analisis de documentos largos con imagenes: la combinacion de contexto de 1M tokens y torre de vision permite procesar informes, manuales tecnicos o contratos con tablas y figuras en una sola pasada, sin troceado manual.
- Auditoria de seguridad defensiva autorizada: el modo Vanguard Red permite analizar vulnerabilidades y codigo de defensa sin rechazos falsos en tareas legitimas, manteniendo el rechazo ante dano severo segun la verificacion del autor.
- Servidor compartido entre equipos: el cambio entre Blue y Red por peticion mediante `core_parameters`, sin reinicio ni proxy ni segunda copia del modelo, permite que un mismo despliegue atienda a equipos de ingenieria general y a equipos de seguridad autorizados.
- Atencion con alta concurrencia: las cifras reportadas de 524,8 tok/s con C=8 y 757,2 tok/s con C=16 a 64K indican que el modelo es adecuado para servidores de inferencia con muchas peticiones simultaneas y contexto medio o largo.
- Prototipado de tareas visuales y de razonamiento en local: al ejecutarse en una unica RTX PRO 6000 con arranque en frio de 5,6 segundos, sirve para experimentar con modelos multimodales de 30B sin infraestructura multi-GPU.
- Evaluacion de cuantizacion hibrida E4M3: util para investigadores que quieran comparar la calidad y el rendimiento de los formatos HYB-E4M3 a 4,00 y 5,50 bpw frente a BF16 en un modelo multimodal de 30B.

## Benchmarks y rendimiento

El autor publica cifras medidas con su propia herramienta `lil-bench`, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se recogen tal cual, sin comparacion contra otros modelos:

| Metrica | 4,00 bpw (reportado) |
|---|---|
| Prefill cold 32K | 2.424 tok/s (+17,7% frente al build de 4,50 bpw) |
| Prefill 128K | 2.139 tok/s (+12,2%) |
| Decode C=8 a 0K | 524,8 tok/s (+25,0%) |
| Decode C=8 a 64K | 531,2 tok/s (+24,7%) |
| Decode C=16 a 64K | 757,2 tok/s (+13,1%) |
| Decode C=16 a 0K | 793,0 tok/s |
| Tetris C1 (1-shot) | 196,33-200,43 tok/s de media; 282,10-290,15 tok/s pico; 11/11 superadas |
| VRAM de carga en produccion | 24,18 GiB |
| Arranque en frio | 5,6 s |

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- GPU: una NVIDIA RTX PRO 6000 de 96 GB con arquitectura Blackwell SM120 (gb202); el modelo y los kernels estan especializados para esa arquitectura.
- VRAM ocupada por los pesos a 4,00 bpw: 24,18 GiB, dejando 69,62 GiB para cache KV y otros usos.
- No cabe en GPUs de consumo como RTX 4090 (24 GB), dado que los pesos solos ocupan 24,18 GiB a 4,00 bpw y el runtime esta limitado a SM120.
- Despliegue: exclusivamente mediante Flare v0.7.10 o superior (`flare run`); no consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado por el autor: prefill de 2.424 tok/s a 32K y hasta 793 tok/s en decodificacion con lotes de 16 peticiones; las cifras son de su propio banco de pruebas.
- Cache KV: 11.075.584 tokens FP8 en VRAM con 0,0 GiB de offload a host en la configuracion probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vanguard-Muse-Glimmer-1.5-30B (este) | 30B indicados, no verificado | 1M | Flare / HYB-E4M3 4,00 y 5,50 bpw | Apache 2.0 | Publicado por jcartu, 0 descargas y 0 likes al consultar |
| eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw | 30B indicados | No disponible | HYB-E4M3 | No disponible en la informacion | Checkpoint base de cuantizacion |
| Meta muse-glimmer-1.5-30B | 30B indicados | No disponible | No disponible | No disponible en la informacion | Modelo base de Meta |
| Alternativas de 30B multimodal de codigo abierto | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto experimental: la model card lo enmarca en Black Armory ("donde probamos ideas nuevas"), con 0 descargas y 0 likes; no hay validacion independiente de las cifras de rendimiento ni de las pruebas de seguridad.
- Hardware y runtime cerrados: solo funciona en Blackwell SM120 con Flare v0.7.10+, lo que descarta su uso en GPUs anteriores y en pilas de despliegue habituales como vLLM, llama.cpp u Ollama.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 30B proviene solo del nombre y de informacion del autor, y no se debe inferir VRAM o calidad a partir de el.
- Riesgo de alucinacion del modelo base no cuantificado: no hay benchmarks academicos publicados en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar rendimiento fuera del ingles o del castellano.
- Las afirmaciones de seguridad del modo Vanguard Red (rechazo del 100% ante dano severo, ausencia de rechazos falsos) son declaraciones del autor, no verificadas de forma independiente; conviene auditar antes de un despliegue en produccion.
- La licencia Apache 2.0 figura en los metadatos, pero el modelo base de Meta puede tener condiciones adicionales no reflejadas en la informacion disponible; debe revisarse antes de un uso comercial.
- El sistema Vanguard ofrece solo Blue y Red, sin modo sin restricciones; no es una herramienta de jailbreak, pero su modo Red debe usarse solo en ciberseguridad autorizada.
- El enlace de la model card esta truncado (termina en `https://huggingface.c`), por lo que no se dispone de las instrucciones completas de arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/Vanguard-Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw-FLARE-gb202
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en los metadatos, sin URL completa en la informacion)
- Checkpoint cuantizado base: eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw
- Checkpoint cuantizado base alternativo: eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw
- Repositorio WARMIND: https://github.com/jcartu/WARMIND
- Benchmark 4,00 bpw (lil-bench): https://docker.local-inference-lab.ai/bench/runs/fc_0Hq1sR1h6
- Benchmark 5,50 bpw (lil-bench): https://docker.local-inference-lab.ai/bench/runs/hNjvmj1R6a3u
