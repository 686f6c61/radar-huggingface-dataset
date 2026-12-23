# disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-DF4-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-DF4-Basalt es un empaquetado cuantizado en un unico fichero Basalt del modelo Qwen4-35B-A3B-abliterated de OrcaRouter, un mixture of experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token. Lo publica el usuario disillusioned y su proposito es ofrecer una distribucion lista para ejecutar en una unica GPU de consumo (RTX 5090 de 32 GiB) sin perder fidelidad respecto a la referencia BF16.

La relevancia de este paquete reside en la combinacion de tecnicas de compresion heterogenea: expertos enrutados en NVFP4 calibrado (256 expertos por capa en 40 capas, top-8 activos), tabla de embeddings n-gram por capa (PLE) en Q8_0 con 20,27 GiB, proyecciones densas y cabeza de salida en INT8, hyper-connections en FP8 y un drafter DFlash 2 de RadixArk para decodificacion especulativa. El modelo conserva el tokenizer original, la torre de vision y el proyector, por lo que mantiene capacidad image-text-to-text.

La variante DF4 cambia unicamente el modelo drafter DFlash 2 respecto al pack original PLE-Q8_0, manteniendo intacto el target calibrado. Segun las mediciones del autor en una RTX 5090, DF4 mejora la decodificacion greedy mixta un 2,14 % y produce los mismos token IDs generados en 48 prompts, con una divergencia KL media de 0,0696558 frente a la referencia BF16 abliterada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer, con hyper-connections, torre de vision y proyector, mas drafter DFlash 2 para decodificacion especulativa |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (top-8 expertos activos de 256 por capa en 40 capas) |
| Longitud de contexto | 36.864 tokens en las pruebas del autor; 66.661 tokens en el preset community-1 de Basalt 0.10.0 |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 calibrado; PLE en Q8_0 (20,27 GiB); proyecciones densas y cabeza de salida en INT8; hyper-connections en FP8; drafter DFlash 2 con 36 proyecciones en NVFP4 y 45 tensores en BF16; KV cache en INT8 en las pruebas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico, libreria `basalt`), tamano del repo 44,5 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 35B parametros totales con unos 3B activos por token. Cada una de las 40 capas contiene 256 expertos enrutados, de los que se activan los 8 mejores por token. La cuantizacion es heterogenea y calibrada por componente: los expertos enrutados usan NVFP4 calibrado, la tabla de embeddings n-gram por capa (PLE) se almacena en Q8_0 ocupando 20,27 GiB, las proyecciones densas y la cabeza de salida van en INT8 y las hyper-connections en FP8. Se incluyen el tokenizer original, la torre de vision y el proyector, de modo que el pipeline es image-text-to-text.

Sobre el modelo base se aplico abliteration, una tecnica de edicion de pesos que reduce el comportamiento de rechazo del modelo. El paquete incluye ademas un drafter DFlash 2 de RadixArk (36 proyecciones en NVFP4 y 45 tensores en BF16) para decodificacion especulativa, y un drafter MTP alternativo de la revision `e21b34a6` de OrcaRouter con su vocabulario de draft. La conversion la realizo Basalt 0.10.0 a partir del checkpoint fijado de RadixArk (`162f0a55c9d0649a91eaf7d4514df15f6c5c95c8`); al reproducir la conversion anterior coincidieron los 81 tensores de draft almacenados, y la nueva seccion de draft ahorra 122,5 MiB. Todos los checksums de las 20 secciones pasaron; solo cambiaron `dflash2` y `meta`, y las otras 18 secciones coinciden byte a byte con el pack original. Vision y MTP se verificaron solo por hash en esta release.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision y proyector incluidos.
- Generacion de codigo, con pruebas especificas de carga de trabajo de codigo en los benchmarks del autor.
- Soporte de tool calling, con una carga de trabajo dedicada de llamadas a herramientas en las mediciones.
- Razonamiento multi-paso y modo de razonamiento (las pruebas de fidelidad se ejecutaron con reasoning off; existe carga de trabajo de reasoning en los benchmarks).
- Decodificacion especulativa mediante drafter DFlash 2 o, alternativamente, drafter MTP.
- Contexto largo: pruebas con entradas de hasta 31.528 tokens y limite de 36.864 tokens, y 66.661 tokens en el preset community-1.
- Comportamiento de rechazo reducido por abliteration (uncensored).

## Casos de uso

- Asistente conversacional local en una RTX 5090: el modelo cabe en 32 GiB de VRAM con PLE en RAM del host y los 10.240 expertos en VRAM, ofreciendo unos 540-590 tokens/s de decodificacion en cargas de chat, lo que permite uso interactivo de un solo usuario sin infraestructura de servidor.
- Generacion de codigo en estacion de trabajo: en la carga de codigo el autor midio 743,0 tok/s con el drafter original y 765,5 tok/s con DF4, adecuado para autocompletado y generacion de funciones en un IDE local.
- Razonamiento de contexto largo: con 36.864 tokens de contexto y 562,9 tok/s en la carga de contexto largo (DF4), es viable analizar documentos extensos, logs o repositorios completos en una sola pasada.
- Atencion al cliente o procesamiento multilingue ingles-chino: la carga multilingue rinde 420,8-430,6 tok/s, suficiente para conversaciones multi-turno en los dos idiomas soportados.
- Flujos con tool calling: el modelo soporta llamadas a funciones (615,6 tok/s con el drafter original en la carga de tool calls), lo que permite integrarlo en agentes que consultan APIs o ejecutan acciones; el autor advierte de revisar el codigo y las llamadas generadas antes de usarlas.
- Analisis de imagenes combinado con texto: al incluir torre de vision y proyector, puede describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellas.
- Evaluacion de modelos abliterados: util para investigadores que estudian el efecto de la abliteration sobre la tasa de rechazo y la fidelidad, ya que el pack documenta divergencia KL, acuerdo top-1 y ratio de perplejidad frente a la referencia BF16.

## Benchmarks y rendimiento

Hardware de prueba: una NVIDIA GeForce RTX 5090 con 32 GiB de VRAM, limite de 600 W y PCIe 5.0 x16; AMD Ryzen 9 9950X3D (16 nucleos, 32 hilos); 64 GiB DDR5-5600; Samsung 9100 PRO 2 TB PCIe 5.0 NVMe; Windows 11 Enterprise. Motor: Basalt 0.10.0 en el commit `4e0bc6f90c`. Configuracion: una peticion activa, KV en INT8, DFlash 2, `--spec 8`, vocabulario original, PLE en RAM del host y los 10.240 expertos en VRAM, sin adaptacion de expertos.

Generacion greedy en vivo (48 prompts, temperatura 0, limite de contexto 36.864, hasta 128 tokens generados, entradas de 32 a 31.528 tokens):

| Carga de trabajo | Prompts | Original tok/s | DF4 tok/s | Cambio |
|---|---:|---:|---:|---:|
| Chat | 15 | 539,6 | 548,0 | +1,56 % |
| Codigo | 8 | 743,0 | 765,5 | +3,03 % |
| Razonamiento | 6 | 987,0 | 996,9 | +1,01 % |
| Multilingue | 7 | 420,8 | 430,6 | +2,33 % |
| Tool calls | 5 | 615,6 | 604,1 | -1,86 % |
| Contexto largo | 7 | 540,0 | 562,9 | +4,24 % |
| Decodificacion agrupada | 48 | 579,4 | 591,7 | +2,14 % |

Los 5.781 IDs generados y las razones de finalizacion coincidieron en todas las ejecuciones; seis peticiones pararon de forma natural y 42 alcanzaron el limite. Incluyendo el tiempo de prompt, el throughput subio de 355,8 a 360,2 tokens de salida por segundo.

Comparacion con fixtures sembrados (bloques ABBA y BAAB, seed 42, contexto 16.720): la decodificacion agrupada paso de 958,8 a 977,4 tok/s (+1,93 %); los dos bloques mejoraron un 2,93 % y un 0,91 %; el prefill cambio de direccion entre bloques y promedió +0,10 %.

Fidelidad frente a BF16 (suite de calidad de Basalt, referencia OrcaRouter BF16, reasoning off, contexto 36.864, top 256, 2.000 remuestreos bootstrap, 417 conversaciones y 209.143 posiciones de asistente):

| Metrica | Original | DF4 |
|---|---:|---:|
| Divergencia KL media ± error estandar bootstrap | 0,0696558 ± 0,0034764 | 0,0696558 ± 0,0034764 |
| Acuerdo top-1 con BF16 | 93,5374 % | 93,5374 % |
| Ratio de perplejidad frente a BF16 | 1,04633 | 1,04633 |

Ambos ficheros de salida top-256 coincidieron byte a byte. El autor indica que las estadisticas del preset community-1 de Basalt 0.10.0 se ejecutaron una vez en la misma RTX 5090 con KV en INT8, contexto de 66.661 tokens y lecturas directas desde SSD para PLE, pero la model card no proporciona los valores numericos de esas estadisticas.

## Requisitos de hardware

- VRAM: el pack completo ocupa 44,5 GB; en la configuracion medida por el autor, los 10.240 expertos residen en VRAM y la PLE (20,27 GiB en Q8_0) en RAM del host, lo que encaja en los 32 GiB de una RTX 5090. Con PLE en VRAM seria necesario un acelerador de 48-80 GB o mas.
- GPU recomendadas: NVIDIA RTX 5090 (32 GiB) es el hardware de referencia y el objetivo declarado del pack; para mantener PLE y expertos en VRAM se requeririan GPUs de 80 GB como A100 o H100, aunque no hay mediciones publicadas en esas tarjetas.
- GPU de consumo: cabe en una RTX 5090 con PLE en RAM del host; no cabe en GPUs de 24 GB o menos con esta configuracion.
- Memoria del sistema: la prueba uso 64 GiB DDR5-5600; la PLE en RAM ocupa 20,27 GiB, por lo que se recomienda al menos 32 GiB de RAM del host.
- Opciones de despliegue: el formato es Basalt (libreria `basalt` 0.10.0, con `basalt-bench` y el preset community-1); no se mencionan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 579,4-591,7 tok/s de decodificacion greedy agrupada (original frente a DF4), hasta 996,9 tok/s en razonamiento, 355,8-360,2 tok/s de salida incluyendo tiempo de prompt, y 958,8-977,4 tok/s en los fixtures sembrados.
- Almacenamiento: se recomienda NVMe PCIe 5.0 (la prueba uso un Samsung 9100 PRO de 2 TB) por las lecturas directas desde SSD de la PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-DF4-Basalt (este) | 35B totales, ~3B activos | 36.864 (66.661 en preset community-1) | 579,4-591,7 tok/s decode en RTX 5090; KL 0,0697 frente a BF16 | Apache 2.0 | Hugging Face (Basalt, 44,5 GB) |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | Referencia BF16 para la fidelidad; sin mediciones de throughput publicadas en esta ficha | Apache 2.0 (segun el pack derivado) | Hugging Face |
| disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt | 35B totales, ~3B activos | 36.864 | 579,4 tok/s decode agrupado con el drafter original; DF4 lo supera un 2,14 % | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de decodificacion especulativa (no es un modelo completo) | no disponible | Mejora la decodificacion del target; sin metricas propias en esta ficha | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria ajenos al ecosistema Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce el comportamiento de rechazo; el autor advierte explicitamente de que las salidas pueden ser inexactas o daninas. Debe revisarse el codigo y las llamadas a herramientas generadas antes de usarlas.
- Riesgo de alucinacion: la divergencia KL media de 0,0697 y el ratio de perplejidad de 1,046 frente a BF16 indican una degradacion medible por la cuantizacion, aunque el acuerdo top-1 es del 93,54 %.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Contexto: el limite medido es de 36.864 tokens (66.661 en el preset community-1); las entradas de mas de 31.528 tokens no se probaron en la carga en vivo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el drafter DFlash 2 tienen sus propias condiciones que conviene verificar; la licencia del drafter RadixArk no esta disponible en esta ficha.
- Las mediciones se hicieron con una sola peticion activa en una RTX 5090 con Windows 11; el autor advierte de que la generacion con muestreo y los clientes concurrentes pueden comportarse de forma distinta, y que los grupos pequenos de la tabla son solo descriptivos.
- Los resultados de tool calls con DF4 empeoraron un 1,86 %, por lo que en cargas intensivas de llamadas a herramientas el drafter original puede ser preferible.
- Vision y MTP se verificaron solo por hash en esta release, no por ejecucion.
- El pack depende de la libreria Basalt 0.10.0; no hay soporte documentado para otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-DF4-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Revision BF16 de referencia: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/tree/4ef6fe6da5a1543b5b8f41de884a17c3ce3430fc
- Pack Basalt original (PLE-Q8_0): https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Checkpoint fijado del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/4e0bc6f90c617af34ac4959be6ef2f0612db6a6f/docs/precision/quality-suite.md
- Preset community-1 de Basalt: https://github.com/jesdga95/basalt/blob/4e0bc6f90c617af34ac4959be6ef2f0612db6a6f/docs/community.md
