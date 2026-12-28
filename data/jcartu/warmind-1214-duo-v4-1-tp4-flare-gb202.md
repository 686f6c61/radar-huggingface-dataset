# jcartu/WARMIND-1214-DUO-v4.1-TP4-FLARE-gb202

## Resumen

WARMIND-1214 DUO v4.1 TP4 FLARE gb202 es un paquete de inferencia de terceros (no un modelo entrenado desde cero) publicado por el usuario jcartu que empaqueta el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en una distribucion cuantizada MXFP4-CSF y optimizada para ejecutarse en configuracion tensor-parallel de 4 tarjetas de 96 GB (arquitectura Blackwell SM120, `gb202-tp4`). El paquete se distribuye mediante la libreria `flare` / HyperFlare, una libreria distinta de los stack habituales (vLLM, llama.cpp), y ocupa 517 GB en el repositorio de Hugging Face.

El objetivo es servir un modelo de frontera con prefill y decodificacion acelerados sobre hardware Blackwell de consumo profesional: el autor reporta 80 408 tok/s de prefill a 128K con TTFT de 1,630 s y 454,6 tok/s por peticion a 64K en decodificacion, con una cache KV en VRAM de 23,05 millones de tokens. Ademas incorpora un mecanismo de steering llamado DUO con una escala por peticion (`steering_scale` de 0,0 a 1,0) que, segun el autor, modifica la tasa de rechazos sin recargar el modelo.

La relevancia es acotada pero especifica: es uno de los pocos ejemplos de cuantizacion lossless con verificacion Ed25519 y telemetria publica de rendimiento por silicio, aunque con 0 descargas y 0 likes, sin benchmarks de calidad publicados y con reclamaciones de rendimiento no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `deepseek_v41` (familia DeepSeek V4.1), empaquetado como nucleo Flare Blackwell SM120; el detalle interno exacto de capas y atencion no esta disponible |
| Parametros totales | No disponible (el autor indica que el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Prefill medido a 32K y 128K; capacidad de cache KV de 23 046 784 tokens en VRAM a precision FP8 KV |
| Tipos de cuantizacion | MXFP4-CSF (los tags indican 8-bit y mxfp4; el autor lo describe como "lossless MXFP4-CSF") |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria `flare` (HyperFlare) |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Tamano del repositorio | 517,0 GB |
| Pesos cargados | 74,99 GiB por GPU, 292,5 GiB de pesos totales en 4 GPU |
| Hardware objetivo | 4x 96 GB, arquitectura SM120 / Blackwell (`gb202-tp4`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de DeepSeek, segun el identificador `deepseek_v41` y la familia de tags `deepseek`, `ds41-flash` y `multimodal`. Este repositorio no reentrena ese modelo: es un paquete de cuantizacion y ejecucion. El autor declara que la cuantizacion MXFP4-CSF es "lossless" y que el kernel Ed25519 firmado despliega los expertos cuantizados en cuatro tarjetas de 96 GB reduciendo paradas entre etapas de computo ("streamlined GPU routines for reading long prompts and executing lossless MXFP4-CSF experts", "persistent-decode execution").

Las innovaciones tecnicas documentadas son tres. Primero, rutinas de prefill y decodificacion persistente optimizadas para Blackwell, con las que el autor reporta 76 042 tok/s en prefill de 32K (TTFT 0,431 s, +12,2 % sobre v3.5) y 80 408 tok/s en prefill de 128K (TTFT 1,630 s), con saturacion del limite de potencia de 600 W por tarjeta. Segundo, una planificacion de buffers temporales que libera 1,2 GiB de memoria por GPU, ampliando el presupuesto de KV de 76,0 a 77,2 GiB y la capacidad de cache KV en VRAM de 22 704 512 a 23 046 784 tokens (+342 272 tokens, +2 674 paginas KV, 5 453 snapshots compartidos), manteniendo precision FP8 para la KV. Tercero, un dial de comportamiento DUO por peticion (`steering_scale` entre 0,0 y 1,0) integrado en la ruta de decodificacion: el autor afirma que en 0,0 la salida es identica bit a bit al modelo base (deriva top-3 de 0,000000) y que en 1,0 los rechazos pasan de 89/100 a 0/100 conservando 12/12 en vision y 8/8 de aislamiento en lotes concurrentes.

Se menciona tambien una "Engram tier" de 188,8 GiB en RAM del host, usada presumiblemente como desbordamiento de la cache KV. No hay informacion sobre los datos de entrenamiento del modelo base, numero de tokens, composicion del dataset, ni sobre procesos RLHF/DPO aplicados; tampoco hay detalles disponibles sobre atencion linear o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de un modelo de frontera de la familia DeepSeek V4.1 Flash, servido a traves de los kernels de cuantizacion.
- Capacidades multimodales nativas por el modelo base: el autor reporta 12/12 aciertos en pruebas de vision multimodal ("native multimodal vision") durante la verificacion del dial DUO, y el tag `multimodal` aparece en la ficha.
- Ejecucion de prompts largos: prefill medido a 32K y 128K, con decodificacion concurrente hasta C=16 sin degradacion apreciable (retencion del 97,8 % de la tasa hasta 128K).
- Capacidad de servir hasta 64 agentes de programacion o sesiones de investigacion multi-turno concurrentes sobre cuatro tarjetas, segun el autor.
- Control de comportamiento por peticion mediante `steering_scale` (0,0 = comportamiento stock del modelo base; 1,0 = modo "unrestricted" segun el autor), compartiendo el mismo servidor y lote concurrente.
- Aislamiento de lotes concurrentes entre escalas distintas de steering, con "zero cross-scale prefix bleed" segun la verificacion del autor.
- Soporte de tool calling / function calling y modo de razonamiento explicito: no documentado en la informacion disponible.

## Casos de uso

- Analisis de repositorios y workspaces completos: con capacidad de prefill a 128K en 1,630 s, el modelo puede recibir un workspace multilenguaje entero o registros extensos y devolver el primer token en menos de dos segundos, mientras aloja la memoria de trabajo en 23,05 millones de tokens de KV en VRAM.
- Atencion concurrente de agentes de programacion: el autor lo orienta a servir hasta 64 agentes concurrentes con caches de prefijo compartidas profundas (5 453 snapshots), adecuado para plataformas de revision de codigo o pipelines de CI/CD con prefijos compartidos.
- Bifurcacion de politicas en un mismo servidor: con `steering_scale` por peticion se puede atender un asistente de produccion con comportamiento estandar (0,0, bit-identico al stock) y, en el mismo lote, agentes internos de investigacion en seguridad o programacion con el modo 1,0 sin recargar el modelo.
- Analisis multimodal en lotes: el paquete conserva 12/12 en pruebas de vision nativa segun el autor, lo que permite procesar imagenes junto a texto en el mismo batching.
- Investigacion sobre cuantizacion de modelos de frontera: al declarar cuantizacion "lossless" MXFP4-CSF con telemetria publica de rendimiento por silicio, es un artefacto util para experimentos de fidelidad numerica frente al modelo base.
- Despliegue on-premise con hardware Blackwell aislado: al ejecutarse en cuatro tarjetas de 96 GB con kernels SM120 propios, permite servir el modelo en entornos sin acceso a APIs externas.
- Benchmarks de inferencia propios y medicion de decodificacion persistente: el paquete publica un `lil-bench` con identificador de ejecucion y comparativas entre versiones v3.5, v4.0 y v4.1, util como linea base reproducible para equipos que midan infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de rendimiento de inferencia y de verificacion de comportamiento, medidos por el autor:

| Metrica (4x 96 GB, gb202-tp4, s=0.0) | WARMIND v4.1 | WARMIND v4.0 | WARMIND v3.5 |
|---|---:|---:|---:|
| Prefill 32K (tok/s) | 76 042 | 75 951 | 67 751 |
| TTFT 32K (s) | 0,431 | 0,431 | No disponible |
| Prefill 128K (tok/s) | 80 408 | 80 382 | 77 481 |
| TTFT 128K (s) | 1,630 | 1,631 | No disponible |
| Decodificacion C=1, 0K / 64K / 128K (tok/s) | 441,7 / 454,6 / 448,1 | 446,2 / 450,8 / 456,5 | 401,9 (0K) |
| Decodificacion C=8, 0K / 64K / 128K (tok/s) | 1 596,8 / 1 570,4 / 1 569,3 | 1 591,6 / 1 572,2 / 1 575,5 | 1 394,6 (0K) |
| Decodificacion C=16, 0K / 64K / 128K (tok/s) | 2 271,8 / 2 266,5 / 2 220,9 | 2 256,0 / 2 281,4 / 2 257,6 | 2 038,8 (0K) |
| Cache KV en VRAM (tokens) | 23 046 784 | 22 704 512 | 22 704 512 |
| `lil-bench` publico | XRPaF-QMyoNe | 0wUVjgaGVbgz | No disponible |

Otras metricas declaradas: arranque en frio de 40,7 s con 36 000 kernels y 576 grafos a C=64; verificacion DUO completa en 23,41 s con XID_DELTA = 0. El autor advierte de que en cuatro RTX PRO 6000 Blackwell ambas versiones saturan el limite de 600 W en prefill, por lo que las diferencias de prefill entre v4.0 y v4.1 son pequeñas. No hay verificacion independiente de estas cifras.

## Requisitos de hardware

- VRAM necesaria: 4 GPU de 96 GB como configuracion minima y unica documentada (`gb202-tp4`), con 74,99 GiB de pesos cargados por GPU (292,5 GiB totales) y 77,2 GiB de presupuesto para cache KV por GPU.
- Memorizacion complementaria: 188,8 GiB de "Engram tier" en RAM del host, lo que implica al menos ~256 GB de RAM de sistema para operar sin desbordamiento.
- GPU soportadas: tarjetas SM120 / Blackwell de 96 GB, concretamente RTX PRO 6000 Blackwell segun las mediciones del autor. No hay soporte documentado para A100, H100 ni GPUs de consumo como la RTX 4090, y el tamano de pesos (292,5 GiB) lo descarta para cualquier tarjeta consumer individual.
- Opciones de despliegue: la libreria propietaria `flare` / HyperFlare a traves de cuatro rankes en tensor parallel. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: TTFT de 0,431 s a 32K y 1,630 s a 128K; 454,6 tok/s a C=1 y 64K; 1 596,8 tok/s a C=8; 2 271,8 tok/s a C=16 en 0K, con retencion del 97,8 % hasta 128K. Arranque en frio de 40,7 s.

## Comparativa con modelos similares

| Modelo | Hardware / formato | Contexto y KV | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 DUO v4.1 (este) | 4x 96 GB SM120, MXFP4-CSF via Flare | Prefill 128K, 23,05M tokens KV en VRAM, 188,8 GiB en RAM | 80 408 tok/s prefill 128K, 454,6 tok/s C=1 a 64K | MIT | Hugging Face, 0 descargas |
| WARMIND-1214 DUO v4.0 | 4x 96 GB SM120, MXFP4-CSF via Flare | 22,70M tokens KV; preserva despliegues de 3x 96 GB y DCP | 80 382 tok/s prefill 128K | MIT | Hugging Face (`jcartu/WARMIND-1214-DUO-FLARE-gb202`) |
| WARMIND-1214 v3.5 | 4x 96 GB SM120 | 22,70M tokens KV | 77 481 tok/s prefill 128K, 401,9 tok/s C=1 a 0K | No disponible en la informacion | Linea base previa del autor |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (modelo base) | No disponible | Es el modelo cuyos pesos cuantiza este pack | Rendimiento stock es la referencia frente a la deriva top-3 de 0,000000 declarada | No disponible en la informacion | Hugging Face, referenciado como `base_model` |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en el material proporcionado. La comparativa se limita a las versiones del propio autor y al modelo base.

## Limitaciones y advertencias

- Datos de calidad ausentes: no hay benchmarks de MMLU, HumanEval, GSM8K ni evaluaciones de calidad, solo mediciones de velocidad del autor.
- Cero adopcion verificable: 0 descargas, 0 likes y creacion el 27 de diciembre de 2026, dos dias antes de esta ficha; el ecosistema de la libreria `flare` no es habitual.
- Cuantizacion "lossless" no verificada de forma independiente: la afirmacion de perdida cero MXFP4-CSF y la deriva top-3 de 0,000000 a `steering_scale=0.0` proceden del autor y carecen de audit externo.
- Desarrollo de seguridad declarado: el modo `steering_scale=1.0` se describe como reduccion de rechazos de 89/100 a 0/100; debe tratarse como una modificacion de comportamiento de seguridad y evaluarse antes de exponerlo a usuarios finales.
- Hardware extremadamente especifico: requiere 4 tarjetas SM120 de 96 GB y ~256 GB de RAM de sistema; no hay soporte documentado para A100, H100 ni GPUs de consumo.
- Huella de 517 GB de repositorio, lo que implica almacenamiento y ancho de banda de transferencia considerables.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; el modelo base es de DeepSeek y el castellano no esta verificado.
- Riesgo de alucinacion: inherente a los modelos generativos de gran tamano; no hay tasa medida en la informacion disponible.
- Licencia MIT declarada, sin restricciones adicionales documentadas para uso comercial, pero el modelo base y la libreria `flare` pueden tener condiciones propias no detalladas aqui.
- Versionado agresivo (v3.5, v4.0, v4.1 en corto espacio de tiempo) y mecanismo de seguimiento por defecto de la libreria `flare` no documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-DUO-v4.1-TP4-FLARE-gb202
- Repositorio de la version v4.0: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Benchmark publico `lil-bench` v4.1: https://docker.local-inference-lab.ai/bench/runs/XRPaF-QMyoNe
- Benchmark publico `lil-bench` v4.0: https://docker.local-inference-lab.ai/bench/runs/0wUVjgaGVbgz
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
