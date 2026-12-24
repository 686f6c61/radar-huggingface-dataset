# apbernalTT/qwen3.8-flash-next-qb2-regen

## Resumen

`aapernalTT/qwen3.8-flash-next-qb2-regen` es un paquete de despliegue para el modelo multimodal Qwen/Qwen3.8-Flash-Next preparado especificamente para hardware Tenstorrent QuietBox 2 (`4× p300c`, arquitectura Blackhole). No es un modelo nuevo: es un bundle de inferencia con motor C++20 propio (`tt-lab`, RC `8669a268`), firmware embebido y pesos pre-cuantizados en formato TTQ que se carga mediante `tt-model-manager` v6.

El paquete resuelve un problema de disponibilidad muy concreto: ejecutar un modelo Qwen3.8 Flash de tipo MoE con atencion dispersa (QSA), decodificacion especulativa (MTP) y torre de vision sobre 480 nucleos Tensix repartidos en cuatro chips, sin Python, sin PyTorch, sin TT-Metal ni contenedores. Incluye servidor compatible con la API de OpenAI (HTTP/1.1 y SSE) y soporte de `image_url`, `response_format` con JSON Schema y tool calling nativo.

Su relevancia es de nicho: es un artefacto de despliegue (0 descargas, 0 likes, repositorio de 0.0 GB sin pesos cargados, estos se descargan aparte desde `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq`, ~97.5 GiB) que reporta cifras concretas de rendimiento en hardware Tenstorrent y expone el codigo fuente completo del motor. La model card no detalla parametros del modelo base ni datos de entrenamiento; unicamente la cuantizacion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con QSA (Qwen Sparse Attention) y GDN; torre de vision de 480 nucleos; cabezas MTP para decodificacion especulativa; motor de inferencia C++20 `tt-lab` con firmware RISC-V BRISC/TRISC/ERISC1 embebido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262 144 tokens (256K) en perfil por defecto; configurable (36 864 en perfil B=8) |
| Tipos de cuantizacion | BFP4 (`BFP4_B`, 4.5 bpw) para expertos MoE enrutados; BFP8 (`BFP8_B`, 8.5 bpw) para densos, expertos compartidos, QSA, GDN, LM head y MTP; BF16/FP32 para router MoE, embeddings y norms; RTN sin calibracion ni QAT |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TTQ (`model-bfp4e-bfp8d-mtp.ttq`), pre-cuantizados en el repo `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq` (~97.5 GiB); el bundle v6 de este repo ocupa ~16 MB |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo: empaqueta el modelo base `Qwen/Qwen3.8-Flash-Next` (commit `de4b8e4d43b917e7706784d8bb445c9af86a3540`) junto a un motor de inferencia bare-metal escrito en C++20. Sobre el modelo base se aplica cuantizacion RTN con formato de coma flotante en bloques nativo del hardware: BFP4 para los expertos MoE enrutados y BFP8 para el resto de componentes pesados, dejando router, embeddings y normalizaciones en BF16/FP32. No se empleo conjunto de calibracion ni QAT. El modelo base combinaria atencion dispersa QSA, GDN y cabezas MTP para especulacion; la model card cita las etiquetas think y `qwen3_xml` como convenciones del modelo.

La innovacion tecnica del paquete esta en el runtime, no en el entrenamiento: firmware Blackhole BRISC/TRISC/ERISC1 embebido, conmutacion de DRAM-stub en 0.35-0.45 ms (70x mas rapida), cache de prefijo paginada con copy-on-write auto-dimensionada (133K tokens en perfil por defecto, hasta 737K en B=8), decodificacion especulativa MTP-3/4 con paralelismo multiusuario y TP4 de prefill sobre 3 TRISC, DVFS P300c a 1150 MHz en prefill y 1350 MHz en decodificacion, y una gramatica FSM en dispositivo (`ShardedStripMask`) para JSON Schema Draft 2020-12. Todo el codigo fuente, incluidos los microkernels SFPU y el conversor `stream_convert_qwen38.py`, se incluye en `extra_code/qwen38_flash_next_regen/`.

## Capacidades

- Generacion de texto e inferencia multimodal con entrada `image_url` (pipeline `image-text-to-text`); la torre de vision logra PCC 0.999843 frente a FP32 en Hugging Face.
- Razonamiento en modo think con etiquetas think `qwen3_xml`.
- Tool calling nativo compatible con estilo `qwen3_xml`, con FSM de gramaticas en dispositivo.
- Salida estructurada mediante `response_format` con JSON Schema Draft 2020-12 y modo de gramatica sin coste de decodificacion apreciable (+0.08% a +2.08%).
- Decodificacion especulativa MTP-3 o MTP-4 (desactivable con `--mtp 0`).
- Servicio concurrente de hasta 8 usuarios (`--users 8`) con ventana reducida o 4 usuarios con ventana de 256K.
- Cache de prefijo en GDDR6 con copy-on-write para reutilizacion de contexto entre peticiones.
- Servidor compatible con la API de OpenAI sobre HTTP/1.1 con streaming SSE, enlazable a `0.0.0.0` pasado `-- --host 0.0.0.0`.
- Recuperacion en contexto largo: la model card reporta 5/5 en prueba needle a 256K.

## Casos de uso

- Atencion al cliente multiusuario en local: con `--users 4 --context 262144` el modelo sostiene cuatro conversaciones simultaneas con historial completo y cache de prefijo de 133K tokens, lo que amortiza el prefijo repetido entre turnos y reduce el TTFT en caliente a ~163-187 ms hasta 128K.
- Asistentes sobre documentacion extensa: en perfil B=8 con 36 864 tokens de contexto y 737K tokens de cache de prefijo encaja el codigo o la documentacion residente de un equipo y responde sobre ella manteniendo la sesion en GDDR6 sin recalcular el prefijo.
- Extraccion y validacion de datos estructurados: con `response_format` y JSON Schema Draft 2020-12 forzado por la FSM en dispositivo (`ShardedStripMask`) el modelo emite JSON conforme al esquema con sobrecoste de decodificacion de +0.08% a +2.08%, adecuado para pipelines que necesitan parseo fiable sin reintentos.
- Agentes con tool calling: la model card reporta 45/45 de cumplimiento con `qwen3_xml`; el servidor OpenAI expone el formato, de modo que un orquestador puede encadenar llamadas a funciones y ejecutar razonamiento multi-paso pidiendole argumentos validos.
- Analisis de imagenes en red interna: la torre de vision acepta `image_url` y se puede atacar desde clientes HTTP sobre una QuietBox 2, util para extraer contenido de capturas, formularios o documentacion escaneada sin enviar datos a servicios externos.
- Liberacion de lote de 8 peticiones en GPU dedicada: con B=8 y 8K de contexto la model card reporta 457 t/s agregados en frio (574.5 en regimen estable) y 702 t/s E2E en caliente con 286 W por placa, util para procesar en lote empresas con una maquina QuietBox 2 ya instalada.
- Prototipado y evaluacion sobre hardware Tenstorrent: con el fuente completo en `extra_code/`, un equipo puede recompilar el motor, ajustar perfiles (MTP, usuarios, contexto) o instrumentar el firmware para medir casos propios antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los datos que la model card si reporta son de rendimiento de inferencia del runtime:

| Metric | Valor | Condicion |
|---|---|---|
| Decodificacion un usuario | 270-381 tok/s | QuietBox 2 (`2× p300c`), MTP-3/4 |
| Agregado E2E en frio (8K, B=8) | 457.0 t/s (574.5 regimen estable) | SPEED-Bench 8K B=8 |
| Agregado E2E en caliente (8K, B=8) | 702.0 t/s (739.6 en decodificacion) | multi-turno, 8K B=8 |
| Agregado E2E (32K, B=8) | 686.1 t/s | 32K B=8 |
| Agregado E2E (CLI corto) | 1013 t/s | CLI corto |
| Consumo placa dual | 718 W (0.636 tok/s/W) | 2 tarjetas enteras |
| TTFT en frio | 698 ms (8K, 11.7K t/s) / 3.00 s (32K) / 13.9 s (128K) / 29.6 s (256K) | prefill TP4 a 1150 MHz |
| TTFT en caliente | ~163-187 ms | cache de prefijo, 2K-128K; speedup 74x a 128K |
| Cambio de DRAM-stub | 0.35-0.45 ms | 70x frente al metodo previo |
| Compatibilidad de la torre de vision | PCC 0.999843 vs. HF FP32 | 480 nucleos |
| Cumplimiento de tool calling | 45/45 (100%) | `qwen3_xml` |
| Recuperacion needle a 256K | 5/5 | single-user, `--mtp 4` |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2, cuatro chips p300c (una placa `2× p300c` en el informe), con KMD `≥ 2.11.0`. No es ejecutable en GPU de NVIDIA ni AMD: el binario `tt-lab` embebe firmware Blackhole y apunta a 480 nucleos Tensix.
- Memoria: 32 GiB de GDDR6 por chip, con una unica copia unificada de pesos y un pico declarado de `≤ 30.81 GiB/chip` (30.80 GiB/chip en los perfiles por defecto).
- Espacio en disco: ~97.5 GiB para los pesos TTQ pre-cuantizados, descargados aparte del bundle de ~16 MB mediante `tt-model pull ... --with-weights`.
- No cabe en GPU de consumo: no hay version GGUF ni soporte de llama.cpp, Ollama, vLLM ni TGI; el despliegue se hace con `tt-model-manager` v6 usando `tt-model pull`, `serve`, `check` y `stop`.
- Potencia y termica: en la model card se indica DVFS a 1150 MHz en prefill y 1350 MHz en decodificacion, 718 W de placa dual y 0 muestras `≥ 1600 W` con ARC CSM a 1 kHz.
- Rendimiento esperado: 270-381 token/s por usuario y hasta 702 token/s agregados E2E en 8K B=8, segun los perfiles anteriores.
- Memoria disponible para contexto: el sampleo de perfiles muestra compromiso entre usuarios y ventana (4 usuarios a 256K, 8 usuarios a 36 864, 1 usuario a 256K con MTP-4, o 1 usuario sin MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Disponibilidad en hardware QuietBox 2 |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base, HF) | no disponible | no disponible | Apache-2.0 (segùn el repo derivado) | safetensors; normalmente con Python/PyTorch | requiere conversion a TTQ |
| `apbernalTT/qwen3.8-flash-next-qb2-regen` (este) | no disponible | 262 144 | Apache-2.0 | TTQ + motor C++20 `tt-lab` | si, nativa |
| `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq` | no disponible | no disponible | Apache-2.0 | TTQ (`~97.5 GiB`) | si, es la fuente de pesos del bundle |

No se identifican en la informacion disponible otros modelos de la misma categoria con despliegue nativo en QuietBox 2 ni comparativas publicadas de calidad; por tanto, la comparativa se limita al modelo base y su conversion.

## Limitaciones y advertencias

- No hay datos de benchmarks de calidad del modelo base en esta ficha; las cifras de la model card son de rendimiento del runtime, no de precision en tareas.
- El modelo base no trae parametros, contexto original ni idiomas documentados en la informacion disponible; dado que Qwen/Qwen3.8-Flash-Next es un modelo de la familia Qwen, todo lo relativo a su calidad y sesgos debe verificarse en su model card original.
- Dependencia total de hardware y software propietario de Tenstorrent: Blackhole, QuietBox 2, KMD `≥ 2.11.0` y `tt-model-manager` v6; sin esa maquinaria el bundle no arranca.
- El repositorio esta vacio de contenido util sin los pesos: 0.0 GB y ~16 MB de bundle; sin descargar `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq` no hay modelo.
- El codigo sale de un candidato de publicacion (`RC 8669a268`) y los perfiles son ajustes manuales; los resultados de velocidad dependen de la configuracion de usuarios, contexto y MTP. Los propios datos del autor proceden de un unico entorno `2× p300c` y no constan replicaciones externas.
- Riesgo de alucinacion: la FSM garantiza el formato de la salida, no la veracidad del contenido.
- En perfil B=8 se reduce la ventana a 36 864 tokens, lo que puede truncar historiales largos si se configura a ciegas.
- Licencia Apache-2.0 declarada tanto para el modelo base como para el paquete; debe revisarse igualmente la model card original del modelo base y los terminos de uso del firmware y del runtime de Tenstorrent antes de uso comercial.
- La model card solo documenta el uso en un servidor local por defecto (`127.0.0.1`); exponer a red requiere `-- --host 0.0.0.0` de forma explicita y sin autenticacion documentada, lo que es un riesgo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/apbernalTT/qwen3.8-flash-next-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos pre-cuantizados TTQ: https://huggingface.co/apbernalTT/Qwen3.8-Flash-Next-QB2-ttq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Codigo fuente incluido en el bundle: `extra_code/qwen38_flash_next_regen/` (motor C++20, firmware Blackhole, microkernels SFPU, `stream_convert_qwen38.py`, tests y reglas de compilacion)
