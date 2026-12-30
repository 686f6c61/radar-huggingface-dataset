# Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom

## Resumen

MiniCPM5-15B-A2.5B (Q4_K_M) en formato HRX Loom es una cuantizacion del modelo Mixture of Experts de OpenBMB, empaquetada por el usuario Kawlyn como bundle nativo para las arquitecturas de GPU AMD RDNA 4 (`gfx1201`) y RDNA 3 (`gfx1103`). El modelo original cuenta con 15.002.556.640 parametros totales y 2,5B activos por token, con 160 expertos y `KU = 16` activos, y una ventana de contexto de 32.768 tokens.

La relevancia de este bundle no reside en el modelo base, sino en la infraestructura de ejecucion: se compila para el runtime HRX Loom v0.3.0, que expone una API compatible con OpenAI (`/v1/chat/completions`) y permite ejecutar el MoE cuantizado sobre GPUs de escritorio AMD y APUs integradas, un terreno habitualmente desatendido por los stacks de inferencia mainstream. El repositorio ocupa 9,1 GB en el Hub, lo que corresponde a aproximadamente 8,5 GiB de pesos Q4_K_M mas un pool de KV de 2,1 GiB para los 32.768 tokens de contexto.

El interes practico es doble: por un lado, ofrece una alternativa de inferencia local de un MoE de 15B en hardware AMD sin depender de CUDA; por otro, los benchmarks publicados por el autor permiten estimar el rendimiento real en tres configuraciones (RX 9070 XT, Ryzen Z1 Extreme y Radeon 780M) antes de descargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 160 expertos con `KU = 16` activos; compilado para IREE sobre AMDGPU RDNA 3 / RDNA 4 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle HRX Loom con pesos GGUF (libreria `hrx-loom`, targets `@rdna4` y `@rdna3`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 15B parametros totales con 2,5B activos por token, distribuidos en 160 expertos de los que se activan 16 en cada paso (`KU = 16`). Esta estructura permite que el coste computacional por token se acerque al de un modelo denso de 2,5B mientras la capacidad representacional corresponde a un modelo de 15B. El contexto maximo es de 32.768 tokens y la model card menciona soporte nativo de modo de razonamiento conmutable mediante etiquetas think.

La ficha disponible no incluye datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta si la atencion es estandar o lineal. El elemento diferencial de este repositorio es el proceso de compilacion: Kawlyn empaqueta los pesos Q4_K_M con una matriz de importancia (`imatrix`) y los compila para el runtime HRX Loom v0.3.0 mediante IREE, generando variantes especificas para RDNA 4 (`gfx1201`, RX 9070 XT) y RDNA 3 (`gfx1103`, Radeon 780M y Ryzen Z1 Extreme).

## Capacidades

- Generacion de texto conversacional en formato multi-turno, con plantilla de chat compatible con la API de OpenAI.
- Modo de razonamiento conmutable: el bundle permite activar o desactivar el razonamiento extendido mediante `chat_template_kwargs` con `enable_thinking` (etiquetas think).
- Ejecucion de tareas de codigo y redaccion, con velocidades de decodificacion medidas por el autor para ambos dominios (160,2 tok/s en codigo y 180,1 tok/s en redaccion libre sobre RX 9070 XT).
- Recuperacion de informacion en contexto largos: la prueba Mini-NIAH con 8K de prefill obtuvo 3/3 aciertos en RX 9070 XT.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en equipos con GPU AMD: el bundle se sirve con `loom-serve` y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes de chat existentes sin adaptar el codigo de la aplicacion.
- Inferencia en portatiles y consolas con memoria unificada: con 8,5 GiB de pesos y 2,1 GiB de pool KV, el modelo cabe en los 12 GB de GTT del Ryzen Z1 Extreme y rinde a 44,3 tok/s, lo que lo hace viable para un asistente offline en una handheld.
- Generacion de codigo asistida en un escritorio AMD: los 160,2 tok/s de decodificacion en tareas de codigo sobre RX 9070 XT permiten ciclos de autocompletado y explicacion de codigo interactivos sin salida a la nube.
- Analisis de documentos extensos: la ventana de 32.768 tokens junto con la prueba Mini-NIAH 3/3 a 8K de prefill lo habilita para resumir y consultar contratos, informes tecnicos o actas de reunion que superen el tamano de un prompt puntual.
- Sumarizacion y redaccion de documentos largos con un throughput de prefill superior a 10.000 tok/s en RX 9070 XT, lo que reduce el coste de entrada en tareas de digestion de material extenso.
- Replicacion reproducible de benchmarks de inferencia en hardware AMD: el repositorio de scripts `kawlyn/rx9070xt-loom-models` y el informe interactivo `lemoncream.paniclab.org` permiten reproducir las cifras de TTFT y decodificacion, util para comparar runtime y cuantizaciones.
- Servicio interno de bajo coste en iGPU: con 20,1 tok/s de decodificacion y 666,9 tok/s de prefill en una Radeon 780M con DDR5, es adecuado para tareas por lotes no interactivas (etiquetado, clasificacion, resumenes) en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor con HRX Loom 0.3.0 y `enable_thinking: false`:

| GPU | Target | Carga | TTFT | Decode (ensayo) | Decode (codigo) | Prefill 1K | Prefill 8K | Mini-NIAH |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Radeon RX 9070 XT (16 GB) | `@rdna4` | 2,02 s | 26,4 ms | 180,1 tok/s | 160,2 tok/s | 10.291,5 tok/s | 9.694,7 tok/s | 3/3 |
| Legion Go Z1 Extreme (12 GB GTT) | `@rdna3` | 67,7 s | 1.968 ms | 44,3 tok/s | no disponible | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | `@rdna3` | 2,02 s | 315,0 ms | 20,1 tok/s | 17,6 tok/s | 666,9 tok/s | no disponible | no disponible |

No se han publicado resultados comparativos con modelos similares (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,5 GiB de pesos Q4_K_M mas 2,1 GiB de pool KV para la ventana completa de 32.768 tokens; en configuracion completa conviene reservar entre 11 y 12 GB.
- GPU validadas por el autor: AMD Radeon RX 9070 XT (RDNA 4, 16 GB) con el target `@rdna4`; Radeon 780M iGPU (RDNA 3) y Ryzen Z1 Extreme (12 GB GTT, handheld Legion Go) con el target `@rdna3`.
- Compatibilidad con GPU NVIDIA: no disponible; el bundle esta compilado especificamente para objetivos AMDGPU (`gfx1201`, `gfx1103`).
- Cabe en hardware consumer: si, en iGPUs y APUs AMD con al menos 12 GB de memoria unificada, y en GPUs dedicadas RDNA 3 o RDNA 4 con 12 GB o mas.
- Opciones de despliegue: comando `loom-serve --device=amdgpu://0 --listen=127.0.0.1:8080 --model=./model.json`, que expone `/v1/chat/completions`. Otros sistemas de despliegue (vLLM, llama.cpp, Ollama, TGI) no estan soportados por este bundle al ser especifico de HRX Loom.
- Latencia y throughput estimados: en RX 9070 XT la carga tarda 2,02 s, el TTFT es de 26,4 ms y la decodificacion oscila entre 160 y 180 tok/s. En Ryzen Z1 Extreme la carga se eleva a 67,7 s y el TTFT a 1.968 ms, con 44,3 tok/s en decodificacion. En Radeon 780M el TTFT es de 315 ms y la decodificacion se queda en 17,6-20,1 tok/s.
- Advertencia de memoria: el propio autor senala que en dispositivos handheld de 16 GB con 12 GB de GTT asignables, el bundle queda cerca del limite, ya que 8,5 GiB de pesos mas 2,1 GiB de KV casi llenan la ventana de memoria disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo de referencia estructural, esta cuantizacion se situa en la categoria de MoE de 15B parametros totales con 2,5B activos y 32.768 tokens de contexto, lo que la aproxima a familias MoE de rango 12-30B, pero no hay cifras de benchmarks del modelo base ni de alternativas para establecer una comparacion cuantitativa honesta.

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (Q4_K_M, HRX Loom) | 15B / 2,5B | 32.768 | Q4_K_M (imatrix) | Apache 2.0 | HRX Loom (AMDGPU) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | no disponible | no disponible | Apache 2.0 | no disponible en esta ficha |
| Alternativas MoE de rango comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia exclusiva de hardware AMD con soporte RDNA 3 o RDNA 4 y del runtime HRX Loom v0.3.0: no hay caminos de ejecucion documentados para CUDA, ROCm generico o CPU en esta ficha.
- La nomenclatura numera el modelo como 15B y el Q4_K_M ocupa 8,5 GiB, pero el consumo total con el pool KV de contexto completo eleva el requisito a unos 12 GB; en equipos de 16 GB con memoria unificada el margen es minimo.
- Tiempo de carga muy alto en Ryzen Z1 Extreme (67,7 s), lo que penaliza el arranque de servicios que reinician el modelo con frecuencia.
- No se han documentado sesgos, tasa de alucinacion ni cobertura idiomatica; la lista de idiomas soportados figura como no disponible.
- No hay informacion sobre soporte de tool calling ni de razonamiento multi-paso, por lo que no deberia asumirse su uso en pipelines de agentes sin validacion previa.
- La licencia Apache 2.0 permite uso comercial del modelo base, pero el bundle es un artefacto derivado publicado por un tercero (Kawlyn); conviene verificar la licencia y las condiciones del runtime HRX Loom antes de un despliegue comercial.
- Los benchmarks son autoconsumo del autor, con un conjunto de pruebas reducido (Mini-NIAH de tres puntos y velocidad de decode en dos dominios), y no sustituyen a evaluaciones estandarizadas de calidad.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base; no se ha publicado una comparacion de calidad entre cuantizaciones en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/minicpm5-15b-a2.5b-q4_k_m-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Scripts y benchmarks: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
