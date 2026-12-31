# kingjones777/K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF

## Resumen

K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF es una coleccion de cuatro cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo base IFM/K2-Horizon-MoVA-36B-A4B, publicada por el usuario kingjones777 y optimizada especificamente para GPUs AMD con arquitectura gfx1151 (Strix Halo, Radeon 8060S, Ryzen AI Max+ 395). El modelo base emplea una arquitectura MoE dual-experto denominada MoVA (k2_horizon): 36B parametros totales con aproximadamente 4B activos por token, gracias a un banco de 64 expertos de valor top-4 combinado con una red feed-forward MoE de 100 expertos top-8, en 48 capas con dimension oculta 2560.

Se trata de un modelo orientado a razonamiento: emite cadena de pensamiento en el campo `reasoning_content` antes de responder. La relevancia de esta publicacion radica en que ofrece pesos de 4 y 8 bits con tipos de tensor nativos ROCmFP4/ROCmFPX (ggml 100-119) que no existen en las builds publicas de llama.cpp, junto con un parche (`k2-horizon-on-rocmfpx.patch`) que aplica la arquitectura k2_horizon sobre el fork ROCmFPX. Todas las cifras de rendimiento fueron medidas por el autor sobre los archivos concretos en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon MoVA (MoE dual-experto): banco de expertos de valor 64-way top-4 + MoE feed-forward 100-way top-8 |
| Parametros totales | 37.444.792.020 (~36B) |
| Parametros activos | ~4B |
| Longitud de contexto | No disponible como limite del modelo; el autor sirve con `-c 8192` en los ejemplos |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), ROCmFPX 8-bit (8,25 bits/peso), Q5_K, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

Capas internas: 48 capas, hidden 2560. Routers, normas y escalas se mantienen en FP32.

Archivos del repositorio:

| Archivo | Tipo quant | Tamano | Decode (HIP) | Prefill (HIP) |
|---|---|---:|---:|---:|
| K2-Horizon-MoVA-36B-A4B-Q4_0_ROCMFP4_FAST.gguf | 4-bit, 4,26 bpw | 18,57 GiB (19,93 GB) | 41,0 t/s | 1238 t/s |
| K2-Horizon-MoVA-36B-A4B-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 4-bit, 4,28 bpw | 18,67 GiB (20,04 GB) | 41,0 t/s | 1227 t/s |
| K2-Horizon-MoVA-36B-A4B-Q4_0_ROCMFP4_COHERENT.gguf | 4-bit, 4,54 bpw | 19,81 GiB (21,27 GB) | 39,5 t/s | 1114 t/s |
| K2-Horizon-MoVA-36B-A4B-Q8_0_ROCMFPX_AGENT.gguf | 8-bit, 8,36 bpw | 36,45 GiB (39,14 GB) | 28,9 t/s | 1183 t/s |

## Arquitectura y entrenamiento

La arquitectura k2_horizon MoVA combina dos sistemas de expertos independientes en un grafo MoE dual-experto: un banco de 64 expertos de valor con enrutamiento top-4 y una red feed-forward MoE de 100 expertos con enrutamiento top-8, distribuidos en 48 capas con dimension oculta de 2560. Esta configuracion permite un total de ~36B parametros con solo ~4B activos por token, lo que explica que la decodificacion sea mucho mas rapida que la de un modelo denso de 32B en el mismo hardware.

Las cuantizaciones se generaron a partir del GGUF oficial BF16 (`K2-Horizon-36B-BF16.gguf`, 74,9 GB) del modelo IFM/K2-Horizon-MoVA-36B-A4B. Los tensores ROCmFP4 almacenan un escala por cada 32 pesos (4,25 bits) o dos escalas por cada 32 pesos (4,5 bits). No se aplico override de `--output-tensor-type` en la cabeza de salida: cada tier se cuantizo con el enrutamiento nativo y se publico tal cual. La informacion disponible no detalla el dataset de entrenamiento, numero de tokens, ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo razonamiento: emite cadena de pensamiento en `reasoning_content` antes de la respuesta final en `content`.
- Soporte de tool calling y function calling, con un tier 8-bit especificamente etiquetado para enrutamiento de agentes y llamadas a herramientas (AGENT).
- Inferencia en GPU AMD gfx1151 mediante dos backends alternativos: HIP/ROCm y Vulkan, cambiando unicamente el flag `-dev`.
- Prefill de alta velocidad (hasta 1238 t/s medidos) adecuado para prompts largos, RAG y flujos agente multi-paso.
- Ejecucion verificada en el hardware del autor: respuestas correctas a preguntas factuales basicas ("capital de Francia" -> "Paris", "capital de Japon" -> respuesta correcta).
- Modo de servicio compatible con endpoints OpenAI mediante `--jinja` en llama-server.
- Capacidades exactas de vision, audio o idiomas adicionales no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento local en estaciones de trabajo AMD Strix Halo: un Ryzen AI Max+ 395 con 128 GB unificados puede servir el tier FAST con 41 t/s de decodificacion y prefill superior a 1200 t/s, permitiendo un asistente interactivo con contexto de 8192 tokens sin depender de la nube.
- RAG sobre documentacion tecnica: el alto throughput de prefill (hasta 1238 t/s con el tier FAST) reduce la latencia cuando se inyectan documentos largos en el prompt, y el modo razonamiento mejora la sintesis de respuestas sobre fuentes heterogeneas.
- Agente con llamadas a herramientas: el tier AGENT de 8-bit esta orientado al enrutamiento de tool calling; con un presupuesto de al menos ~500 tokens para la cadena de pensamiento se obtienen respuestas correctas y llamadas a herramientas utiles.
- Automatizacion de tareas de razonamiento por lotes en local: el throughput de decodificacion de 41 t/s con solo 4B activos permite procesar volumenes de consultas clasificacion, extraccion y sintesis con coste cero de API en un unico equipo.
- Desarrollo y experimentacion en backends AMD startups: el repositorio incluye el parche `k2-horizon-on-rocmfpx.patch` que permite a desarrolladores reproducir y extender el soporte de la arquitectura MoVA dual-experto y de los tipos ROCmFP4/ROCmFPX en llama.cpp.
- Evaluacion de cuantizaciones de 4 bits en hardware consumer: los tiers FAST, STRIX_LEAN y COHERENT permiten comparar el impacto de bits por peso (4,26 frente a 4,28 y 4,54 bpw) y del almacenamiento de embeddings (Q5_K frente a Q6_K) con medidas reales de velocidad y estabilidad de respuestas.
- Integracion con herramientas locales compatibles con el protocolo OpenAI: mediante llama-server con `--jinja` el modelo se expone como endpoint conversacional y puede conectarse a clientes y frameworks habituales.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GB unificados, ROCm 7.2.4) con llama-server, `-fa on -ngl 999 --no-mmap -fit off -np 1 -b 2048 -ub 1024 -t 16 --poll 100 -c 8192 --jinja`:

| Archivo | Decode HIP (t/s) | Prefill HIP (t/s) |
|---|---:|---:|
| Q4_0_ROCMFP4_FAST | 41,0 | 1238 |
| Q4_0_ROCMFP4_STRIX_LEAN | 41,0 | 1227 |
| Q4_0_ROCMFP4_COHERENT | 39,5 | 1114 |
| Q8_0_ROCMFPX_AGENT | 28,9 | 1183 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20 GB para los tiers de 4 bits (18,57 a 19,81 GiB) y ~39 GB para el tier de 8 bits (36,45 GiB). En Strix Halo con memoria unificada de 128 GB estas cifras se reservan de la memoria compartida del sistema.
- GPU recomendadas: Radeon 8060S (gfx1151) en Ryzen AI Max+ 395 es la plataforma para la que se generaron y midieron los archivos; el repositorio no reporta medidas en otras GPUs AMD ni en GPUs NVIDIA.
- Cabe en consumer GPU: no hay datos especificos; los tiers de 4 bits (~19-20 GiB) estan en el rango de GPUs consumer de 24 GB, pero el soporte de ROCmFP4 y de la arquitectura k2_horizon solo esta verificado en gfx1151 segun el autor.
- Opciones de despliegue: llama-server de llama.cpp con backend HIP/ROCm o Vulkan, previa aplicacion del parche `k2-horizon-on-rocmfpx.patch` sobre el fork ROCmFPX. No hay soporte confirmado en vLLM, Ollama ni TGI.
- Compilacion requerida: `-DGGML_HIP=ON -DGGML_VULKAN=ON -DAMDGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`. No existe ninguna build publica que incluya a la vez la arquitectura k2_horizon y los tipos ROCmFP4/ROCmFPX.
- Latencia y throughput estimados: 41 t/s de decodificacion y 1238 t/s de prefill para el tier FAST en la configuracion medida; 28,9 t/s y 1183 t/s respectivamente para el tier AGENT de 8 bits.
- Presupuesto de generacion: el modelo razona antes de responder; el autor verifico que con 40 tokens de presupuesto el campo `content` queda vacio, mientras que con 500 tokens responde correctamente. Se recomienda reservar al menos ~500 tokens para respuestas cortas y llamadas a herramientas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a otros modelos de la misma categoria; los unicos puntos de referencia que aporta la ficha es que, al ser un MoE A4B, decodifica a 41 t/s en Strix Halo frente a la decodificacion mucho mas lenta esperada en un denso de 32B en el mismo hardware, y las diferencias de velocidad y tamano entre sus propios cuatro tiers (4-bit frente a 8-bit).

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF | ~36B | ~4B | no disponible | GGUF ROCmFP4/ROCmFPX | Apache 2.0 | verificada en gfx1151 |
| IFM/K2-Horizon-MoVA-36B-A4B (base BF16) | ~36B | ~4B | no disponible | GGUF BF16 | Apache 2.0 | publico en Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se aportan evaluaciones especificas; al ser un modelo de razonamiento conviene validar sus cadenas de pensamiento en dominios criticos.
- Requisito de compilacion especifica: el repositorio no funciona con llama.cpp estandar; hace falta aplicar el parche sobre el fork ROCmFPX, ya que ninguna build publica combina la arquitectura k2_horizon con los tipos ROCmFP4/ROCmFPX.
- Trampa en el etiquetado de Hugging Face: la plataforma no reconoce los tipos de tensor ROCmFP4 y puede mostrar una precision distinta a la real de los archivos; la fuente fiable es la tabla de precisiones de la model card.
- Comportamiento con presupuesto corto: un limite de tokens bajo devuelve HTTP 200 con `content` vacio y los tokens en el campo de razonamiento; no indica un archivo corrupto, sino que el modelo estaba pensando.
- Hardware verificado limitado: todas las medidas proceden de un unico equipo Ryzen AI Max+ 395 con ROCm 7.2.4 y driver gfx1151; el comportamiento en otras GPUs AMD o NVIDIA no esta documentado.
- Contexto de servicio: los ejemplos usan `-c 8192`; la longitud de contexto maxima teorica del modelo base no consta en la informacion disponible.
- Idiomas: no se ha publicado la lista de idiomas soportados, por lo que no se puede asumir un rendimiento multilingue concreto.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; aun asi, conviene revisar las condiciones del modelo base IFM/K2-Horizon-MoVA-36B-A4B antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Fork de llama.cpp con la arquitectura k2_horizon (MBZUAI-IFM): https://github.com/MBZUAI-IFM/llama.cpp/tree/model/K2Horizon
- Fork ROCmFPX con los tipos ROCmFP4/ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
- Parche incluido en el repositorio: https://huggingface.co/kingjones777/K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF/resolve/main/k2-horizon-on-rocmfpx.patch
