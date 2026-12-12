# meshllm/dflash-pairings

## Resumen

meshllm/dflash-pairings no es un modelo de lenguaje, sino un repositorio de índices de emparejamiento (pairings) para decodificación especulativa dentro del ecosistema mesh-llm. Cada entrada del índice asocia la identidad GGUF de un modelo objetivo (arquitectura, número de capas ejecutables, anchura, número de expertos y, opcionalmente, familia) con un modelo borrador DFlash concreto, fijado por revisión de Hugging Face y hash SHA-256. El repositorio lo mantiene el proyecto Mesh-LLM y se publica con licencia Apache 2.0.

El propósito es doble: por un lado, servir de fuente de verdad reproducible para que las distintas versiones de mesh-llm resuelvan el borrador adecuado sin ambigüedad; por otro, documentar qué emparejamientos han demostrado una mejora real de velocidad de decodificación en DGX Spark (CUDA) y Apple Silicon (Metal). Un pairing solo se marca como predeterminado en un backend si superó al mecanismo anterior, ya fuera MTP nativo del modelo o ausencia de especulación.

La relevancia actual es operativa: la decodificación especulativa exige que el borrador comparta tokenizador y distribución con el objetivo, y elegir mal el borrador degrada el throughput o rompe la corrección. Este índice fija esa elección con hashes inmutables, de modo que releases antiguas siguen resolviendo aunque el índice evolucione. No contiene pesos de modelo ni parámetros propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de índices JSON, no un modelo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible como modelo; los borradores referenciados usan Q8_0, BF16 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`index/<sha256>.json`, `index.json`); los borradores enlazados son GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su contenido es un conjunto de ficheros JSON versionados por el SHA-256 de sus bytes: `index/<sha256>.json` contiene los índices que cada release de mesh-llm ha fijado y nunca se modifica ni se borra, mientras que `index.json` es una copia legible del más reciente que ningún release consume. La fuente de verdad reside en el árbol `mesh/crates/mesh-llm-skippy-adapter/data/dflash-pairings/` del repositorio de mesh-llm; para cambiar un pairing se edita `index.json` allí, se actualiza la variable `DFLASH_PAIRING_INDEX_SHA256` con el nuevo hash y se fusiona, tras lo cual la CI publica los artefactos.

Cada pairing recoge cuatro campos: el patrón de coincidencia del objetivo (arquitectura, capas, anchura, expertos y, en algunos casos, una cadena en el nombre del modelo), el borrador DFlash con su revisión y fichero GGUF, el límite por defecto de tokens especulados (cap) y los backends donde es predeterminado. Los emparejamientos se seleccionaron a partir de velocidad de decodificación medida en DGX Spark (CUDA) y Apple Silicon (Metal), y el cap se recorta adicionalmente a 6 en Metal. Un paquete de capas puede sobrescribir el índice declarando su propio borrador en `generation.speculative_decoding.proposers` con `type: dflash`.

## Capacidades

- Resolución determinista del borrador especulativo para un objetivo GGUF dado, mediante coincidencia por arquitectura, capas, anchura y número de expertos.
- Verificación de integridad por SHA-256: un release solo usa el fichero si los bytes coinciden con el pin.
- Compatibilidad retroactiva: los índices antiguos permanecen accesibles indefinidamente.
- Distinción por backend: cada pairing indica si es predeterminado en todos los backends, solo en Metal o en todos menos Metal.
- Control del cap de especulación por pairing (valores 5, 7 y 15 en el índice actual) con recorte a 6 en Metal.
- Cobertura de familias diversas: qwen35, qwen35moe, qwen3next, gemma4, nemotron_h_moe, laguna y deepseek4.
- Mecanismo de precedencia: la declaración en el paquete de capas tiene prioridad sobre el índice global.

## Casos de uso

- Despliegue de mesh-llm en producción: el runtime descarga el índice fijado por su release y resuelve el borrador sin intervención manual, garantizando que todos los nodos usan el mismo pairing verificado.
- Aceleración de inferencia en DGX Spark: para un objetivo Qwen3.5-9B de 32 capas y 4096 de anchura, el índice indica el borrador `Qwen3.5-9B-DFlash.Q8_0.gguf` con cap 15 en todos los backends, configuración validada por medida de velocidad de decodificación.
- Ajuste específico para Apple Silicon: en objetivos MoE qwen35moe de 40 capas y 256 expertos, el índice distingue entre un borrador válido en Metal (cap 15) y otro válido fuera de Metal (cap 7), evitando configuraciones no probadas en cada plataforma.
- Auditoría de reproducibilidad: un equipo puede verificar qué borrador exacto usó una release pasada consultando `index/<sha256>.json` y comprobando el hash contra el pin publicado.
- Integración en CI/CD del propio mesh-llm: el flujo de edición de `index.json`, actualización de `DFLASH_PAIRING_INDEX_SHA256` y publicación automática permite introducir nuevos pairings sin romper releases existentes.
- Selección de borradores para modelos de código: el pairing de `qwen3next` (48 capas, 512 experts) apunta a `Qwen3-Coder-Next-DFlash.Q8_0.gguf` con cap 15 en Metal, útil para pipelines de generación de código que requieran baja latencia.
- Evaluación comparativa de estrategias de especulación: al registrar qué pairing superó a MTP nativo o a la ausencia de especulación, el índice sirve como referencia para decidir si activar decodificación especulativa en un objetivo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los pairings se eligieron a partir de velocidad de decodificación medida en DGX Spark (CUDA) y Apple Silicon (Metal), sin cifras de throughput, latencia ni tasas de aceptación.

## Requisitos de hardware

- No aplica VRAM propia: el repositorio son ficheros JSON de tamaño reducido.
- El coste de memoria lo determina el borrador DFlash referenciado, no este repositorio; los formatos citados son Q8_0, BF16 y NVFP4.
- Plataformas de referencia para la medición: NVIDIA DGX Spark (CUDA) y Apple Silicon (Metal).
- Backends soportados según el índice: CUDA y Metal, con restricciones explícitas por pairing (`not Metal` en cuatro entradas, `Metal` en dos, `all` en el resto).
- Opciones de despliegue: el runtime mesh-llm, que consume el índice mediante el adaptador `mesh-llm-skippy-adapter`; los borradores son ficheros GGUF.
- Latencia y throughput: no disponibles; no se publican cifras concretas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de índices de emparejamiento para decodificación especulativa, ni se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo ejecutable: no genera texto ni puede usarse para inferencia por sí mismo.
- Los pairings solo cubren las arquitecturas y geometrías listadas; un objetivo con otra combinación de capas, anchura o expertos no tendrá entrada y quedará sin borrador predeterminado.
- La coincidencia por nombre de familia es frágil: varias entradas dependen de cadenas como `Qwen3.8`, `Nemotron-3.5-Bolt`, `Nemotron-3.5-Lightning` o `DeepSeek-V4-Flash-0731` presentes en el nombre del modelo, por lo que un renombrado puede impedir la resolución.
- El índice no garantiza mejora en hardware distinto de DGX Spark o Apple Silicon; las mediciones no cubren otras GPU.
- El cap se recorta a 6 en Metal, de modo que el comportamiento efectivo difiere del declarado en esa plataforma.
- Los borradores están fijados a revisiones concretas de Hugging Face; si esos repositorios se eliminan o quedan inaccesibles, el pairing deja de poder descargarse aunque el índice siga publicándose.
- La licencia Apache 2.0 cubre este repositorio, pero no necesariamente los borradores de terceros enlazados (AtomicChat, z-lab, aminya, Alittlehammmer, unsloth, magnitudedev, poolside), cuyas condiciones deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes, y no declara idiomas soportados; no hay evidencia de adopción externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meshllm/dflash-pairings
- Fuente de verdad en mesh-llm: https://github.com/Mesh-LLM/mesh-llm/tree/main/mesh/crates/mesh-llm-skippy-adapter/data/dflash-pairings
- Borrador Qwen3.5-9B-DFlash: https://huggingface.co/AtomicChat/Qwen3.5-9B-DFlash-GGUF
- Borrador Qwen3.6-27B-DFlash: https://huggingface.co/AtomicChat/Qwen3.6-27B-DFlash-GGUF
- Borrador Qwen3.8-27B-DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Borrador Qwen3.6-35B-A3B-DFlash2: https://huggingface.co/aminya/Qwen3.6-35B-A3B-DFlash2-GGUF
- Borrador Qwen3.6-35B-A3B-DFlash (llama.cpp): https://huggingface.co/Alittlehammmer/Qwen3.6-35B-A3B-DFlash-GGUF-llama.cpp
- Borrador Qwen3-Coder-Next-DFlash: https://huggingface.co/AtomicChat/Qwen3-Coder-Next-DFlash-GGUF
- Borrador NVIDIA-Nemotron-3.5-Bolt-E4B: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Borrador NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark: https://huggingface.co/magnitudedev/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark-GGUF
- Borrador Laguna-S-2.1: https://huggingface.co/poolside/Laguna-S-2.1-GGUF
- Borrador DeepSeek-V4-Flash-0731: https://huggingface.co/unsloth/DeepSeek-V4-Flash-0731-GGUF
