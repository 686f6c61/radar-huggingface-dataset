# firelzrd/Qwen4-35B-A3B-HIA-GGUF

## Resumen

Qwen4-35B-A3B-HIA-GGUF es una redistribucion en formato GGUF del modelo Qwen4-35B-A3B (desarrollado por Qwen, sobre pesos de 55.518.065.792 parametros totales con 35B nominales) publicada por el usuario firelzrd para su uso con HIA (Hierarchical Indexed Attention), una atencion dispersa libre de entrenamiento que acelera las inferencias de contexto largo en llama.cpp. La relevancia del repositorio no radica en los pesos, que son copias exactas de los archivos Q2_K de ggml-org, sino en el motor `hiattn`, que implementa esa atencion dispersa y permite trabajar con ventanas de hasta 1.038k tokens reduciendo la VRAM ocupada.

Los archivos del repositorio son tres particiones `Qwen4-35B-A3B-Q2_K-00001-of-00003.gguf` a `00003-of-00003.gguf`, copiadas sin modificaciones de la revision `3491e7c` del GGUF oficial de ggml-org, por lo que pueden ejecutarse en cualquier llama.cpp estandar (con la atencion dispersa nativa del propio modelo). El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE orientado a generacion de texto y conversacion, con licencia Apache 2.0.

El uso con HIA requiere compilar la rama `hia-llama` del repositorio github.com/firelzrd/hiattn y lanzar llama-server con `-np 1` (una sola secuencia en cache), cuantizacion de KV cache a q8_0 y, en configuraciones de dos GPU, `GGML_CUDA_P2P=1`. El autor reporta ganancias medibles de tokens por segundo a partir de 131k de contexto y un ahorro de aproximadamente 5.7 GiB de VRAM por GPU, con salida identica a la obtenida sin HIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B; atencion con componente dispersa propia) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nomenclatura comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | Hasta 1.038k tokens en las pruebas del autor (configuracion `-c 262144` en el ejemplo; el modelo base soporta contexto largo) |
| Tipos de cuantizacion | Q2_K (unica cuantizacion publicada en este repo); KV cache compatible con q8_0 (`-ctk q8_0 -ctv q8_0`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 particiones, llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base: solo indica que los pesos son copias exactas del GGUF `Qwen4-35B-A3B-GGUF` de ggml-org (revision `3491e7c`), cuantizado en Q2_K, y que el credito del modelo y de la cuantizacion corresponde a sus autores. Qwen4-35B-A3B pertenece a la familia Qwen4 con arquitectura de mezcla de expertos (MoE), segun la nomenclatura A3B y los datos de parametros del Hub; los detalles de composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable es el motor HIA (Hierarchical Indexed Attention), descrito en el repositorio como una atencion dispersa libre de entrenamiento que reside en el motor y no en el modelo. Como Qwen4 ya incorpora su propia atencion dispersa, HIA solo aporta su componente de memoria: el KV cache se mantiene en RAM con un pool de copias en VRAM. La implementacion se distribuye en la rama `hia-llama` de github.com/firelzrd/hiattn y esta documentada en `docs/hiattn.md`; hay paper en ingles y japones en las releases del repositorio. En AMD (HIP) el autor solo ha medido HIA con Qwen2.5-7B-Instruct-1M.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Contexto largo: el ejemplo de uso configura `-c 262144` y las mediciones llegan a 1.038k tokens con HIA.
- Atencion dispersa nativa del modelo base, complementada por el ahorro de memoria de HIA.
- Funciona como servidor compatible con la API de llama.cpp (`llama-server`, tag `endpoints_compatible`).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision: el autor indica que el repositorio es solo texto; el proyector de vision y los archivos MTP estan en el repositorio fuente.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con contexto de hasta 1.038k tokens y HIA, el modelo puede cargar varios cientos de miles de tokens de codigo y documentacion en una sola pasada, manteniendo el KV cache en RAM para no agotar la VRAM.
- Resumen y preguntas sobre documentacion legal o tecnica extensa: el ejemplo de servidor con `-c 262144` permite indexar manuales o contratos completos y consultarlos en una unica conversacion.
- Servidores de chat de contexto largo en dos GPU de consumo o de gama profesional: la configuracion con `GGML_CUDA_P2P=1` y cuantizacion Q2_K reduce la VRAM en ~5.7 GiB por GPU frente a la ejecucion sin HIA, lo que facilita desplegar 262k de contexto en hardware limitado.
- Procesamiento por lotes de documentos largos: con `-np 1` (una secuencia a la vez) el caso encaja en tareas de una sola peticion larga, como transcripcion/resumen de libros o informes.
- Evaluacion comparativa de atencion dispersa para investigadores: el repositorio sirve para reproducir las mediciones del autor (131k, 262k, 524k y 1.038k tokens en RTX 3090) y comparar HIA con la atencion dispersa nativa.
- Integracion en pipelines existentes de llama.cpp: los GGUF son identicos a los oficiales de ggml-org, por lo que un usuario puede probar primero sin HIA y migrar despues a la rama `hia-llama` sin cambiar de pesos.
- Despliegue en entorno AMD (HIP): la rama documenta soporte HIP, aunque las mediciones de HIA en AMD solo se han hecho con Qwen2.5-7B-Instruct-1M, por lo que en esta GPU seria un caso a validar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta mediciones propias de velocidad de generacion en tokens por segundo con dos RTX 3090:

| Contexto (tokens) | Sin HIA (tokens/s) | Con HIA (tokens/s) |
|---|---|---|
| 131k | 98.5 | 107.1 |
| 262k | 88.9 | 104.3 |
| 524k | 74.7 | 98.5 |
| 1.038k | 57.9 | 90.2 |

La salida fue identica con y sin HIA y la VRAM se redujo en aproximadamente 5.7 GiB por GPU. Son datos del autor, sin replicacion independiente.

## Requisitos de hardware

- VRAM: el repo ocupa 27.9 GB en disco (tres particiones Q2_K); en las pruebas con dos RTX 3090 y KV cache en RAM, HIA ahorra ~5.7 GiB de VRAM por GPU. El consumo base exacto del modelo cargado no se detalla.
- GPU recomendadas: NVIDIA con CUDA (RTX 3090 usadas por el autor, con dos unidades y `GGML_CUDA_P2P=1` para enlace directo entre GPU) y AMD con HIP. Otras GPU (A100, H100, RTX 4090) no aparecen en las mediciones disponibles.
- GPU de consumo: dos RTX 3090 (24 GB cada una) es la configuracion medida, por lo que se necesita mas de una GPU consumer para 262k-1.038k de contexto en esta cuantizacion.
- Despliegue: llama.cpp rama `hia-llama` (comando `git clone --single-branch -b hia-llama https://github.com/firelzrd/hiattn`), servidor `llama-server` con `-c 262144 -fa on -ctk q8_0 -ctv q8_0 -np 1`. No hay soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (57.9 a 107.1 tokens/s segun contexto y modo).
- Opciones de memoria: `HIATTN_OFFLOAD=1` y `HIATTN_POOL=1024` en el ejemplo del autor, con KV cache en RAM y pool de copias en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-HIA-GGUF | 55.518.065.792 (metadatos) | hasta 1.038k con HIA | GGUF Q2_K | Apache 2.0 | Motor HIA para contexto largo; 195 descargas, 1 like |
| ggml-org/Qwen4-35B-A3B-GGUF | mismos pesos | segun modelo base (no disponible) | GGUF (incluye Q2_K) | Apache 2.0 | Fuente original de los archivos; sin HIA |
| Qwen/Qwen4-35B-A3B | 55.518.065.792 (metadatos) | no disponible | safetensors (no confirmado en la informacion) | Apache 2.0 | Modelo base oficial |
| Qwen2.5-7B-Instruct-1M | no disponible | 1M (segun nombre y pruebas del autor) | GGUF en pruebas | no disponible | Solo usado por el autor para medir HIA en AMD |

## Limitaciones y advertencias

- Los pesos no estan modificados ni reentrenados; el beneficio depende enteramente de ejecutar el motor con soporte HIA. En un llama.cpp estandar los archivos se comportan como un GGUF Q2_K convencional.
- La cuantizacion Q2_K es agresiva: cabe esperar perdida de calidad respecto al modelo en precision completa, aunque el autor no aporta evaluaciones de calidad.
- Solo texto: el proyector de vision y los archivos MTP (decodificacion especulativa) no estan en este repositorio, sino en el repositorio fuente.
- HIA exige `-np 1` (una unica secuencia en cache), lo que impide paralelizar varias peticiones simultaneas en el mismo servidor.
- En AMD (HIP) HIA solo se ha medido con Qwen2.5-7B-Instruct-1M; el rendimiento con Qwen4-35B-A3B en AMD no esta validado.
- Las cifras de rendimiento proceden unicamente del autor, con dos RTX 3090; no hay replicacion independiente.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Licencia Apache 2.0, la misma del modelo original; no se documentan restricciones adicionales.
- Repositorio con muy baja traccion (195 descargas, 1 like, creado el 2026-12-20), por lo que el mantenimiento y la continuidad no estan garantizados.
- Idiomas soportados no declarados en los metadatos del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-HIA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF fuente: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Codigo HIA: https://github.com/firelzrd/hiattn
- Rama hia-llama: https://github.com/firelzrd/hiattn/tree/hia-llama
- Documentacion de configuracion: https://github.com/firelzrd/hiattn/blob/hia-llama/docs/hiattn.md
- Paper (ingles): https://github.com/firelzrd/hiattn/releases/latest/download/hia_en.pdf
- Paper (japones): https://github.com/firelzrd/hiattn/releases/latest/download/hia_ja.pdf
