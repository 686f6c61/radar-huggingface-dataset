# gopi87/DeepSeek-V4.1-Flash-1214-UD-Q2_K_XL-RPC-Part37

## Resumen

`gopi87/DeepSeek-V4.1-Flash-1214-UD-Q2_K_XL-RPC-Part37` no es un modelo nuevo, sino un fragmento de pesos (slice) de 25,8 GB del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` en cuantización `UD-Q2_K_XL` (derivada de la versión GGUF de Unsloth), empaquetado por el usuario gopi87 para su motor `maya-ds4` con soporte de offloading remoto de GPU mediante RPC. El paquete contiene exclusivamente las capas 37, 38 y 39 (más el drafter especulativo DSpark, embeddings de tokens, LM head, Markov head y normalización final), lo que lo convierte en una pieza pensada para ejecutarse en un segundo equipo a través de Ethernet de 1 Gbps, no para usarse de forma autónoma.

Su interés técnico reside en la arquitectura de despliegue: permite descargar 25,8 GB en lugar de los más de 200 GB del modelo completo en un portátil Windows o servidor Linux con GPU de 16-32 GB, y reparte el cómputo de las capas finales y la decodificación especulativa entre la máquina frontal (4 GPUs Linux) y la remota. El modelo base es multimodal (`image-text-to-text`), con cabeceras MoE por capa, y el paquete incluye perfiles de enrutamiento de expertos calientes (`expert-profile.bin`) para optimizar la colocación en VRAM.

Es relevante para desarrolladores que quieran ejecutar modelos de gran tamaño repartidos entre varias máquinas heterogéneas sin copiar el conjunto de pesos completo, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y depende íntegramente de una cadena de herramientas externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion del slice; el modelo base usa bloques MoE (expertos por capa) con drafter especulativo DSpark y cabeceras Engram y Vision mencionadas en el pack |
| Parametros totales | No disponible para el modelo base; el slice contiene 3 capas densas y MoE (L37-L39) y el drafter L40-L42 |
| Parametros activos | No disponible |
| Longitud de contexto | 1M (mencionado en la configuracion de benchmark del motor: `1M context`) |
| Tipos de cuantizacion | `UD-Q2_K_XL` (Unsloth Dynamic); expertos MoE en `IQ3_XXS` (L37-L39) y drafter en `MXFP4` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor propietario `part37.bin` (25,79 GB) + `dummy.bin` (16 MiB) + metadatos `ds4.txt`, `tensors.txt`, `engram.bin`, tokenizer; no es safetensors ni GGUF estandar |
| Tamano del repositorio | 25,8 GB (24,02 GiB) |
| Tag de pipeline | `image-text-to-text` |
| Motor compatible | `maya-ds4` (`--part-serve`) |
| Modelos base | `deepseek-ai/DeepSeek-V4.1-Flash-1214`, `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` |

## Arquitectura y entrenamiento

El paquete corresponde a un corte por capas de un modelo de tipo transformer con mezcla de expertos (MoE) y un drafter de decodificacion especulativa denominado DSpark. Segun los metadatos del pack, las capas 37, 38 y 39 contienen 384 expertos MoE cuantizados en `IQ3_XXS` junto con pesos densos; el drafter DSpark (capas 40-42) utiliza 384 expertos en `MXFP4` y pesos densos. El slice incluye tambien los embeddings de tokens, la LM head, la Markov head y la normalizacion final. Existe una cabecera Engram (`engram.bin`) cuyas tablas permanecen en el servidor frontal, lo que sugiere un mecanismo de memoria o hashing asociativo externo al bloque descargado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, porque la model card del slice no describe el entrenamiento del modelo base. La innovacion tecnica destacable de este repositorio no esta en el modelo en si, sino en el sistema de particionado y offloading: el archivo `tensors.txt` mapea los tensores de L37-L39, DSpark y la cabeza a `part37.bin` y los tensores no utilizados a `dummy.bin`, permitiendo que el servidor remoto ejecute solo las capas finales y el drafter mientras el front server mantiene el resto. El paquete admite tres puntos de corte (`--part-from 39`, `38` o `37`) segun la VRAM disponible en la GPU remota.

## Capacidades

- Generacion de texto y razonamiento dentro del modelo base DeepSeek-V4.1-Flash-1214 (capacidades heredadas del modelo base, no verificables desde el slice).
- Capacidad multimodal declarada mediante el tag `image-text-to-text`; los pesos de vision no estan en este slice (el pack indica que las entradas de Vision se mapean a `dummy.bin`).
- Decodificacion especulativa mediante el drafter DSpark incluido en el paquete (capas 40-42).
- Offloading remoto de capas via RPC sobre TCP (puerto por defecto 50052 en los ejemplos del autor) y Ethernet de 1 Gbps.
- Enrutamiento optimizado de expertos calientes mediante `expert-profile.bin`.
- Ejecucion cooperativa multi-GPU (hasta 4 GPUs Linux + 1 GPU Windows en los benchmarks publicados).
- NO es capaz por si solo de generar texto: requiere el front server con el resto de capas. Cualquier capacidad de tool calling, agentes o multilingue depende del modelo base y no se documenta en este repositorio.

## Casos de uso

- **Repartir la inferencia entre un portatil Windows y un servidor Linux**: descargar los 25,8 GB en el portatil con RTX 3080 16 GB y usar `--part-from 39` para que el portatil ejecute L39 completo y 100 de 128 expertos DSpark, mientras el servidor Linux frontal mantiene el resto. Es el caso de uso principal documentado por el autor.
- **Offloading a demas centricas o nodos con GPU de 24-32 GB**: con RTX 3090/4090 24 GB o RTX 5090 32 GB usar `--part-from 38` o `37`, liberando 11-16 GiB de RSS en el front server. Util para escenarios con RAM insuficiente en la maquina frontal.
- **Estaciones de investigacion con inventarios GPU heterogeneos**: mezclar RTX 3060 12 GB, RTX 5060 8 GB y RTX 3080 16 GB en una topologia de inferencia es exactamente lo que el autor midio en los benchmarks (5 GPUs en total).
- **Reduccion del tamano de descarga en redes limitadas**: el slice permite bajar 25,8 GB en vez de mas de 200 GB del modelo completo, relevante en despliegues con ancho de banda restringido.
- **Evaluacion de decodificacion especulativa remota**: el drafter DSpark en el nodo remoto acelera la generacion al liberar al front server de ese computo; los datos del autor muestran hasta +15,1% de velocidad de decode en contexto 32,3K con SHA bit-identico, lo que puede servir para validacion de precision de mecanismos especulativos.
- **Pruebas de validacion de identidad numérica**: el benchmark de 32,3K con `sha=3fa2b46618e2` identico entre configuraciones sola y RPC sugiere que el slice preserva exactitud bit a bit, util para pipelines que exigen reproducibilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en 4 GPUs Linux (`2x RTX 3060 12 GB + 2x RTX 5060 8 GB`) mas 1 GPU Windows (`RTX 3080 16 GB`) sobre Ethernet 1 Gbps, `temp=0`, contexto 1M, `--part-from 39`:

| Benchmark | Solo 4-GPU (`m18`) | 5-GPU RPC (`R5`) | Delta |
|---|---|---|---|
| 8,1K contexto (`prefill4k_128`) | 678,4 PF / 26,59 DEC | 706,5 PF / 29,56 DEC | +4,1% PF / +11,2% DEC |
| 32,3K contexto (`prefill16k_64`) | 1.190,1 PF / 24,02 DEC | 1.188,8 PF / 27,65 DEC | +15,1% DEC (SHA identico) |
| Media de decode en 5 pruebas | 25,33 tok/s | 25,34 tok/s | Practicamente igual |
| RSS pico del motor en Linux | 195,05 GiB | 189,12 GiB | -5,93 GiB de RAM |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en este repositorio.

## Requisitos de hardware

- **GPU remota (donde va este slice)**: minimo 16 GB de VRAM para `--part-from 39` (RTX 3080 Mobile 16 GB, RTX 4080 16 GB, RTX 5060 Ti 16 GB); 20-24 GB para `--part-from 38` (RTX 3090, RTX 4090); 24-32 GB para `--part-from 37` (RTX 5090 32 GB).
- **Servidor frontal**: en los benchmarks publicados, 4 GPUs Linux (2x RTX 3060 12 GB + 2x RTX 5060 8 GB) con un RSS pico del motor de 189,12 GiB cuando se combina con el slice remoto.
- **Red**: Ethernet directa de 1 Gbps, con TCP 50052 abierto en el cortafuegos del nodo remoto.
- **Comunicacion**: configuracion por ejemplo `--remote-ip:50052` en el script `restart-ds4-1214-q2kxl-1m-rpc-clean.sh` del front server.
- **Despliegue**: exclusivamente con el motor `maya-ds4` (derivado de Project Maya, Strata, exllamav3 y llama.cpp/ggml) desde `gopinath87607/fast-multi-gpu-cpu-maya`. No hay integracion documentada con vLLM, llama.cpp estandar, Ollama ni TGI, porque el formato de pesos es propietario.
- **Throughput**: ~25,34 tok/s de decode en la configuracion de referencia 4+1 GPUs; ~706 PF en prefill a 8K y ~1.189 PF a 32K.
- **Escalado de VRAM remota declarado**: `--part-from 39` consume ~1,58 GB de RAM host en el remoto y libera 5,93 GiB de RSS; `--part-from 38` libera ~11 GiB; `--part-from 37` libera 16,31 GiB (19,3 GB de expertos en CPU).

## Comparativa con modelos similares

| Aspecto | Este slice (`Part37`) | Modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` | `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` |
|---|---|---|---|
| Funcion | Servidor de capas finales para offloading RPC | Modelo completo multimodal | Cuantizaciones GGUF del modelo base |
| Tamano | 25,8 GB | Mas de 200 GB segun el autor | No disponible |
| Autonomia de inferencia | No; requiere front server | Si | Si, con motor GGUF |
| Motor | `maya-ds4` | No disponible | llama.cpp, Ollama, etc. en general |
| Licencia | MIT | MIT (segun el slice) | No disponible en la informacion |
| Descargas / likes | 0 / 0 | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- **No es un modelo ejecutable de forma autonoma**: el slice solo contiene L37-L39, DSpark y cabeceras; `dummy.bin` bloquea 16 MiB de tensores no usados y el resto se ejecuta en el front server. Intentar cargarlo con llama.cpp estandar o vLLM no funcionara.
- **Dependencia total de una toolchain externa**: `maya-ds4` y los scripts de `fast-multi-gpu-cpu-maya` estan versionados por un unico autor; no hay garantias de mantenimiento ni compatibilidad con futuras revisiones del motor.
- **Fiabilidad de los datos**: el repositorio tiene 0 descargas y 0 likes; los benchmarks publicados son autoinformados por el autor, sin replicacion independiente conocida.
- **Formato propietario**: `part37.bin`, `tensors.txt` y `ds4.txt` no siguen un estandar abierto y dificultan la portabilidad fuera de `maya-ds4`.
- **Riesgo de alucinacion**: heredado del modelo base; no se documenta en este repositorio ninguna mitigacion especifica (no se menciona safety alignment ni evaluaciones de toxicidad).
- **Idiomas**: no se declaran idiomas soportados en la informacion; no asumir cobertura multilingue de calidad.
- **Restricciones de licencia**: MIT en el slice y en los parches del autor, pero conviene verificar la licencia del modelo base y de la cuantizacion `unsloth` antes de uso comercial en produccion.
- **Rendimiento dependiente de la red**: los benchmarks usan Ethernet directa de 1 Gbps; latencias mayores o congestion incrementaran el tiempo por token perceptible.
- **Requiere al menos dos nodos con GPU**: los requisitos de memoria relevados (mas de 189 GiB RSS pico en el front server en el caso de referencia) implican infraestructura considerable aunque se ahorre una GPU en la maquina frontal.

## Enlaces

- [Repositorio del slice en Hugging Face](https://huggingface.co/gopi87/DeepSeek-V4.1-Flash-1214-UD-Q2_K_XL-RPC-Part37)
- [Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Cuantizacion GGUF de Unsloth](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF)
- [Motor fast-multi-gpu-cpu-maya](https://github.com/gopinath87607/fast-multi-gpu-cpu-maya)
- [Guia de configuracion RPC 5-GPU y descarga](https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/docs/DS4-RPC-GUIDE.md)
- [Informe de benchmarks 2026-12-30](https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/docs/benchmarks/2026-12-30-ds4-rpc-rtx3080-and-tierA.md)
- [Perfil del autor](https://github.com/gopinath87607)
