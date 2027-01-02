# Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom

## Resumen

Este repositorio distribuye un paquete nativo de HRX Loom (version 0.3.0) con los pesos cuantizados en Q4_K_M del modelo openbmb/MiniCPM5-15B-A2.5B, una arquitectura Mixture-of-Experts con 15.002.556.640 parametros totales, 160 expertos (KU = 16 activos) y 2.5B de parametros activos. Lo publica el usuario Kawlyn con licencia Apache 2.0 y un tamano de repositorio de 9.1 GB.

El valor diferencial del bundle es que compila kernels para dos objetivos AMD: RDNA 4 (gfx1201, RX 9070 XT) y RDNA 3 (gfx1103, Radeon 780M y Ryzen Z1 Extreme), de modo que el usuario puede ejecutar el modelo sin recompilacion manual sobre GPUs e iGPUs de consumo. El endpoint expuesto implementa la ruta OpenAI-compatible `/v1/chat/completions`, con control nativo de las etiquetas think mediante `chat_template_kwargs`.

Es relevante ahora porque lleva un MoE de 15B totales a hardware de consumo AMD: en una RX 9070 XT de 16 GB el autor reporta 180.1 tok/s de decodificacion y 26.4 ms de TTFT, y en una Radeon 780M integrada con DDR5 alcanza 20.1 tok/s, con una ventana de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; 160 expertos, KU = 16 activos |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (calibrada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dentro de un bundle HRX Loom (libreria `hrx-loom`, runtime IREE) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 160 expertos, de los cuales 16 estan activos por token (KU = 16), lo que da 15B de parametros totales con solo 2.5B activos. Esta relacion de activacion es la que permite desplegar los pesos en 16 GB de VRAM y mantener velocidades de decodificacion del orden de 180 tok/s en una GPU de gama de consumo como la RX 9070 XT.

Esta ficha corresponde a una cuantizacion del modelo base, no a un entrenamiento nuevo: el autor no publica datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica del repositorio es el empaquetado: compila kernels IREE/HRX Loom para `gfx1201` (RDNA 4) y `gfx1103` (RDNA 3) en un solo bundle, e incorpora calibracion imatrix para la cuantizacion Q4_K_M.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat compatible con la API de OpenAI.
- Razonamiento controlable mediante etiquetas think, activables o desactivables por peticion con `chat_template_kwargs` (`enable_thinking`).
- Capacidad de agente y seguimiento de instrucciones multi-turno, segun los tags `conversational` y `endpoints_compatible` del modelo.
- Recuperacion en contexto largo: el autor reporta 3/3 en una prueba Mini-NIAH sobre la ventana de 32.768 tokens en RX 9070 XT.
- Ejecucion nativa en GPUs e iGPUs AMD RDNA 3 y RDNA 4 a traves del runtime HRX Loom.
- Capacidades de codigo parcialmente verificadas en benchmarks: el autor mide "Code Decode" (160.2 tok/s en RX 9070 XT), pero no publica puntuaciones de calidad de codigo.
- Tool calling / function calling: compatibilidad con API OpenAI en el endpoint, sin datos publicados sobre soporte nativo de tools en la plantilla de chat.

## Casos de uso

- Asistente conversacional local en una GPU de consumo: en una RX 9070 XT de 16 GB el bundle carga en 2.02 s y responde con 26.4 ms de TTFT, suficiente para interacciones en tiempo real sin servicios en la nube.
- Chatbot embebido en un portatil o minipc con iGPU RDNA 3: con una Radeon 780M y memoria DDR5 el modelo decodifica a 20.1 tok/s, lo que permite prototipos offline y demos locales sin GPU dedicada.
- Analisis de documentos largos: la ventana de 32.768 tokens y el 3/3 en Mini-NIAH permiten resumir y consultar contratos, informes o documentacion tecnica en bloques de decenas de miles de tokens.
- Asistencia de codigo en editor local: el modelo actua como backend OpenAI-compatible, por lo que se puede apuntar cualquier cliente que use `/v1/chat/completions` contra `loom-serve --model=./model.json` sin tocar el codigo del cliente.
- Prototipado de agentes con razonamiento opcional: el interruptor de etiquetas think permite activar razonamiento extendido en tareas de planificacion y desactivarlo en consultas de baja latencia.
- Evaluacion de MoE sparse en entornos AMD: el bundle sirve para comparar el rendimiento de un MoE de 15B totales y 2.5B activos frente a modelos densos de tamano similar en RDNA 3 y RDNA 4, usando los scripts del repositorio de benchmarks.
- Servidor de inferencia multi-GPU en el entorno Lemonade: el autor orienta el bundle a sus benchmarks de runtime Lemonade, por lo que encaja en despliegues reproducibles con `loom-serve --device=amdgpu://0`.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor (`hrx-loom 0.3.0`, `enable_thinking: false`). Son metricas de rendimiento de inferencia, no de calidad (MMLU, HumanEval, GSM8K, etc.), de las que no hay datos publicados.

| GPU | Objetivo | Carga | TTFT | Decode (ensayo) | Decode (codigo) | Prefill 1K | Prefill 8K | Mini-NIAH |
|---|---|---|---|---|---|---|---|---|
| Radeon RX 9070 XT (16 GB) | `@rdna4` | 2.02 s | 26.4 ms | 180.1 tok/s | 160.2 tok/s | 10.291,5 tok/s | 9.694,7 tok/s | 3/3 |
| Legion Go Z1 Extreme (12 GB GTT) | `@rdna3` | 67.7 s | 1.968 ms | 44.3 tok/s | no disponible | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | `@rdna3` | 2.02 s | 315.0 ms | 20.1 tok/s | 17.6 tok/s | 666,9 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (razonamiento, matematicas, codigo) en la informacion disponible.

## Requisitos de hardware

- VRAM: el bundle asigna 8.5 GiB a pesos y 2.1 GiB al pool de Key-Value para 32.768 tokens de contexto, es decir, del orden de 10.6 GiB en total a contexto maximo.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GB, RDNA 4, `gfx1201`). Tambien funciona en AMD RDNA 3 (`gfx1103`), incluida la Radeon 780M integrada y el Ryzen Z1 Extreme.
- GPUs de consumo: si, en RDNA 4 y RDNA 3. En portatiles de 16 GB con GTT de 12 GB (Legion Go, Z1E) el bundle queda cerca del limite de memoria; el autor recomienda planificar margen de VRAM.
- GPUs NVIDIA: no soportadas por este bundle, que solo compila kernels AMD (`amdgpu`).
- Despliegue: runtime HRX Loom `v0.3.0` con `loom-serve --device=amdgpu://0 --listen=127.0.0.1:8080 --model=./model.json`. No es portable a llama.cpp, Ollama, vLLM ni TGI sin reconvertir los pesos GGUF a esos runtimes.
- Latencia y throughput: segun los benchmarks del autor, 180.1 tok/s de decodificacion y 26.4 ms de TTFT en RX 9070 XT; 44.3 tok/s y 1.968 ms de TTFT en Z1 Extreme; 20.1 tok/s y 315.0 ms de TTFT en Radeon 780M. El tiempo de carga es de 2.02 s en RX 9070 XT y 780M, y de 67.7 s en Z1 Extreme.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de calidad ni de licencia de otros modelos comparables, por lo que la comparativa se limita a caracteristicas objetivas del base model frente a esta cuantizacion.

| Aspecto | MiniCPM5-15B-A2.5B (base) | Este bundle (Q4_K_M, HRX Loom) | Alternativa densa de ~15B | Alternativa MoE de ~14B activos |
|---|---|---|---|---|
| Parametros totales | 15B | 15B | no disponible | no disponible |
| Parametros activos | 2.5B | 2.5B | 15B | no disponible |
| Contexto | 32.768 tokens | 32.768 tokens | no disponible | no disponible |
| Cuantizacion | pesos originales | Q4_K_M + imatrix | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face (OpenBMB) | Hugging Face (Kawlyn), 515 descargas | no disponible | no disponible |
| Runtime | generico | HRX Loom, solo AMD | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento medido unicamente en hardware AMD; el bundle no incluye kernels para NVIDIA y no se puede ejecutar sin el runtime HRX Loom.
- En dispositivos de 12 GB de GTT el consumo de memoria (8.5 GiB de pesos + 2.1 GiB de KV a contexto completo) queda cerca del techo disponible; es necesario reducir el contexto o el numero de capas en cache.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales del modelo base; no hay evaluacion publicada de la degradacion en calidad.
- El tiempo de carga en Z1 Extreme (67.7 s) es muy superior al de las otras plataformas (2.02 s), lo que afecta al arranque en frio.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion para este modelo.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano ni en otros idiomas distintos de los usados en el entrenamiento del modelo base.
- No hay datos sobre soporte de tool calling nativo, vision, audio ni otras modalidades; las capacidades declaradas en los tags se limitan a `conversational` y `endpoints_compatible`.
- Restricciones de licencia: Apache 2.0 en este repositorio y en el modelo base, lo que permite uso comercial; las notas de atribucion exigen citar OpenBMB, HRX Loom y el repositorio de benchmarks del autor.
- El paquete procede de un autor individual con 515 descargas y 1 like; no hay garantia de mantenimiento ni de que las actualizaciones del runtime mantengan compatibilidad con el bundle.
- El endpoint expuesto esta pensado para `127.0.0.1`; exponerlo en red requiere una capa de autenticacion adicional.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Benchmarks y scripts de compilacion: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo y benchmarks en vivo: https://lemoncream.paniclab.org/
