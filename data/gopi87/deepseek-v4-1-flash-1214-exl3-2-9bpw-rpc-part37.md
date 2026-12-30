# gopi87/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw-RPC-Part37

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw-RPC-Part37 es un repositorio publicado por gopi87 (Gopinath) que contiene una porción autónoma de 24,8 GB (23,08 GiB) de una cuantización EXL3 de 2,9 bits por peso del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, junto con los pesos de un drafter especulativo DSpark sin pérdida. No es un modelo entrenado desde cero, sino un paquete parcial pensado para el servidor de partes `maya-ds4 --part-serve`, que permite descargar por RPC las capas 37, 38 y 39 del modelo cuantizado a una segunda máquina con GPU consumer a través de Ethernet de 1 Gbps.

La relevancia práctica del repositorio es logística y de despliegue: evita copiar el modelo completo (que supera los 200 GB) a una máquina remota. El paquete incluye `part37.bin` con pesos empaquetados de las capas 37 a 39 (3 × 384 expertos MoE en EXL3 2,9 bpw más pesos densos), el drafter especulativo DSpark de las capas L40-L42, embeddings de tokens, LM head, Markov head y norma final. El pipeline declarado es image-text-to-text, aunque los pesos y utilidades incluidas en este repositorio concreto son de texto y no incluyen tablas de visión (quedan en el `dummy.bin`).

La ficha debe leerse como ficha de un artefacto de cuantización y particionado (repo de despliegue), no como ficha de un modelo nuevo: las capacidades, benchmarks y contexto del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) según los pesos incluidos (`3 × 384` expertos en las capas 37-39); detalles completos del modelo base no disponibles |
| Parametros totales | No disponible (el repositorio solo contiene las capas 37-39, el drafter DSpark y cabeceras) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el script de arranque del servidor front menciona `1m` en su nombre, pero no se documenta como contexto oficial) |
| Tipos de cuantizacion | EXL3 de 2,9 bits por peso (codebook `mul1`, calibración `cal_v3.1`) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos derivados de deepseek-ai/DeepSeek-V4.1-Flash-1214); parches de motor y benchmarks por Gopi, también MIT |
| Formato de pesos | EXL3 binario (`part37.bin`, `dummy.bin`, `expert-profile.bin`) para ExLlamaV3 / maya-ds4; sin safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: es una cuantización de 2,9 bits por peso del modelo base DeepSeek-V4.1-Flash-1214 realizada con ExLlamaV3 (codebook `mul1`, calibración `cal_v3.1`) y un particionado en ficheros de gran tamaño orientado a servir capas por RPC. El contenido se divide en `part37.bin` (24,78 GB), con las capas 37, 38 y 39 (`3 × 384` expertos MoE más pesos densos), el drafter especulativo DSpark de las capas L40-L42 (384 expertos más densos), embeddings de tokens, LM head, Markov head y norma final; y `dummy.bin` (32 MiB), un marcador de ceros para las capas L0-L36 y las entradas de Engram y visión no usadas en este slice (soporta blobs EXL3 de hasta 17,7 MB).

Se incluyen además utilidades de meta-datos: `expert-profile.bin` (perfil de enrutado para colocar en VRAM los expertos calientes), `maya-ds4/ds4.txt` (geometría del pack), `maya-ds4/tensors.txt` (tabla de mapeo de tensores), `maya-ds4/engram.bin` (cabecera hash de Engram; las tablas completas permanecen en el servidor front) y `maya-ds4/tokenizer/` con tokenizer y plantilla de chat. El texto de la model card indica que no se han publicado detalles de entrenamiento del modelo base en esta información.

## Capacidades

- Generación de texto y respuesta multimodal declarada por el pipeline `image-text-to-text` del repositorio, si bien los pesos de visión no se incluyen en este slice (quedan en `dummy.bin`).
- Especificación de decodificación especulativa mediante el drafter DSpark incluido (`L40-L42`), con colocación en VRAM configurable (`-DraftVram 100` o parcial `100/128`).
- Servicio por partes de capas (37, 38, 39) mediante `maya-ds4 --part-serve` sobre TCP (puerto 50052 en el ejemplo) para descargar computación a una GPU remota.
- Enrutado asistido con perfil de expertos (`expert-profile.bin`) para fijar en VRAM los expertos más utilizados.
- Compatible con tres puntos de corte del slice (`--part-from 39 / 38 / 37`) según la VRAM de la GPU remota.
- No se documenta en la información disponible soporte de tool calling, agentes, idiomas, modo thinking ni audio.

## Casos de uso

- Servir un modelo cuantizado de gran tamaño desde un servidor Linux con varias GPU hacia un portátil Windows con RTX 3080 Mobile 16 GB: se descarga solo el slice de 24,8 GB y la GPU remota ejecuta `L39` (384/384 expertos en VRAM, ~5 GB) más el drafter y el LM head.
- Ahorro de memoria en el servidor front Linux: según el punto de corte elegido se reportan un ahorro de `~-6 GiB` de RSS con `--part-from 39`, `~-11 GiB` con `--part-from 38` y `~-16 GiB` con `--part-from 37`, más 2,3 GB de VRAM de expertos liberados en Linux.
- Despliegue en redes limitadas a 1 Gbps: el empaquetado y la decodificación especulativa DSpark están diseñados para no requerir copiar 200+ GB de pesos y funcionar sobre Ethernet estándar.
- Configuraciones de GPU consumer con 20-24 GB (RTX 3090/4090) usando `--part-from 38` para descargar dos capas completas más drafter y cabeceras.
- Configuraciones con 24-32 GB (RTX 5090 32 GB) usando `--part-from 37` para descargar las tres capas del slice.
- Reproducción de los benchmarks de RPC y de decodificación especulativa sin pérdida publicados en el repositorio de Gopinath, ejecutando los scripts `start-ds4-1214-part39-win.ps1` y `restart-ds4-1214-2.9bpw-1m-rpc-clean.sh`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio sí enlaza un informe de benchmarks de RPC y decodificación sin pérdida con fecha 2026-12-30 (`2026-12-30-ds4-rpc-rtx3080-and-tierA.md`), pero los valores numéricos no aparecen en la información proporcionada, por lo que no se reproducen.

## Requisitos de hardware

- VRAM remota según el flag `--part-from`: 16 GB recomienda `--part-from 39` (`L39`, ~5 GB en VRAM más 100/128 de DSpark, LM Head y Markov); 20-24 GB recomienda `--part-from 38`; 24-32 GB o más recomienda `--part-from 37`.
- GPU de ejemplo citadas en la model card: RTX 3080 Mobile 16 GB, RTX 4080 y RTX 5060 Ti 16 GB para `--part-from 39`; RTX 3090 y RTX 4090 24 GB para `--part-from 38`; RTX 5090 32 GB para `--part-from 37`.
- El servidor front Linux es multi-GPU (el script del repositorio se llama `restart-ds4-1214-2.9bpw-1m-rpc-clean.sh` y la guía enlazada indica 5-GPU RPC).
- Requiere red TCP con el puerto 50052 abierto en el firewall para el part server, suponiendo un enlace de 1 Gbps.
- Opciones de despliegue: `maya-ds4 --part-serve` sobre ExLlamaV3; se menciona también compatibilidad con packs GGUF tipo `UD-Q2_K_XL` (que usan `DS4_DECODE_TRIM=15` frente a `DS4_DECODE_TRIM=12` para EXL3).
- No se documentan latencias ni throughput concretos en la información disponible; la decodificación especulativa DSpark se describe como sin pérdida.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| gopi87/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw-RPC-Part37 | Slice RPC de 24,8 GB (capas 37-39 + DSpark + cabeceras) | No disponible | No disponible | MIT | Requiere `maya-ds4 --part-serve`; pensado para offload remoto por Ethernet |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base completo | No disponible en la información | No disponible | MIT según el repo derivado | Full model >200 GB según la model card del slice |
| Packs GGUF `UD-Q2_K_XL` (mencionados) | Cuantización alternativa en formato GGUF | No disponible | No disponible | No disponible | Usan `DS4_DECODE_TRIM=15` en lugar de 12 |

## Limitaciones y advertencias

- Este repositorio no es un modelo utilizable por sí solo: es un slice parcial diseñado para ejecutarse junto al servidor front `maya-ds4`, y fuera de ese flujo no contiene todas las capas del modelo.
- Los benchmarks, capacidades de idioma, contexto efectivo y sesgos del modelo base no están documentados en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopción y verificación por terceros no está contrastada.
- Aunque el pipeline es `image-text-to-text`, los pesos de visión no están incluidos (quedan en `dummy.bin`) según la descripción del pack.
- Depende de software específico (`maya-ds4`, parches de RPC de `gopinath87607/fast-multi-gpu-cpu-maya`, ExLlamaV3), con requisitos operativos como abrir el puerto 50052 y `DS4_DECODE_TRIM=12` para EXL3.
- La licencia MIT del repo derivado aplica a los pesos; conviene revisar además la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de un uso comercial, ya que no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gopi87/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw-RPC-Part37
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de motor, slice y benchmarks: https://github.com/gopinath87607/fast-multi-gpu-cpu-maya
- Guía de configuración RPC 5-GPU y descarga de pesos: https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/docs/DS4-RPC-GUIDE.md
- Informe de benchmarks RPC y decodificación sin pérdida (2026-12-30): https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/docs/benchmarks/2026-12-30-ds4-rpc-rtx3080-and-tierA.md
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://github.com/gopinath87607
