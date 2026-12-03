# Blaze-Workshop/KineT-rex

## Resumen

KineT-rex es un runtime de inferencia local para Windows distribuido por Blaze-Workshop, no un modelo de lenguaje en sentido estricto. Su proposito es ejecutar modelos Mixture-of-Experts (MoE) de gran tamano —desde 26B hasta 280B parametros totales— en equipos de consumo, incluyendo portatiles con GPU de 4 GB de VRAM (NVIDIA GTX 1650) o incluso en modo solo CPU sobre x86_64 con AVX2/AVX-512. Esta construido sobre un fork propio de `llama.cpp` y se distribuye como freeware de codigo cerrado.

El repositorio de Hugging Face (3,5 GB) contiene los artefactos de distribucion: instaladores de Windows en edicion CUDA (607,69 MiB) y edicion solo CPU (66,92 MiB), ademas de los pesos en formato GGUF de los modelos que el runtime esta disenado para servir. La propuesta de valor es el offloading agresivo de expertos a RAM del sistema combinado con cuantizaciones de muy baja precision (IQ2_XXS, IQ3_XXS, Q2_K_XL, NVFP4), lo que permite activar solo una fraccion reducida de parametros por token.

Es relevante para desarrolladores que quieran evaluar modelos MoE de gran escala en hardware modesto sin infraestructura de servidor, aunque su naturaleza cerrada, la ausencia de model card tecnica detallada y la falta de benchmarks publicados en el propio repositorio limitan su uso en entornos de produccion regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia basado en fork propio de `llama.cpp`; sirve modelos MoE (Mixture-of-Experts) en formato GGUF |
| Parametros totales | Depende del modelo servido: desde 26,4B hasta 280B (segun tabla del autor) |
| Parametros activos | Depende del modelo: 2,5B (Flint), 5,4B efectivos (Inkling-2-Mini), 6B (Qwen3.8-Flash-Next) |
| Longitud de contexto | Hasta 16k tokens verificados en la tabla de referencia del autor (4k y 16k medidos) |
| Tipos de cuantizacion | NVFP4, Q2_K_XL, IQ3_S, IQ3_XXS, IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | `other` (freeware de codigo cerrado; no se especifican terminos de uso comercial) |
| Formato de pesos | GGUF (artefactos de distribucion: instaladores `.exe` para Windows) |

## Arquitectura y entrenamiento

KineT-rex no es un modelo entrenado, sino una capa de ejecucion. Internamente se apoya en un fork de `llama.cpp` que implementa la carga y el despacho de modelos MoE con cuantizaciones de bloque de muy baja precision (NVFP4, IQ2_XXS, IQ3_XXS, Q2_K_XL, IQ3_S). La innovacion principal es la gestion de memoria: los expertos no activos se mantienen en RAM del sistema o en disco, y solo se cargan en VRAM los que requiere cada token, lo que permite servir modelos de 125B o 280B parametros totales con 4 GB de VRAM.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni procesos de RLHF/DPO, porque el repositorio no incluye model card de los pesos servidos ni detalles de entrenamiento. El runtime incorpora utilidades operativas como `kinetrex doctor` (diagnostico del sistema), `kinetrex pull` (descarga de modelos), `kinetrex chat` (interfaz de chat), comandos `/model`, `/kv`, `/ram clean`, y atajos como Alt+T (presupuesto de razonamiento) y Alt+W (busqueda web). El autor declara soporte para un "thinking budget" configurable, lo que sugiere integracion con modelos que exponen modo de razonamiento.

## Capacidades

- Ejecucion local de modelos MoE de gran escala (26B–280B parametros totales) en Windows, con GPU de 4 GB o solo CPU.
- Gestion de contexto hasta 16k tokens verificados en la tabla de referencia del autor.
- Seleccion de modelo en caliente dentro del chat mediante `/model`.
- Control de la ventana KV mediante `/kv` y liberacion de RAM con `/ram clean`.
- Presupuesto de razonamiento configurable (Alt+T, "thinking budget") para modelos que soportan modo thinking.
- Busqueda web integrada en el chat (Alt+W).
- Soporte de cuantizaciones NVFP4, Q2_K_XL, IQ3_S, IQ3_XXS e IQ2_XXS.
- Modo solo CPU con requisito de AVX2 o AVX-512 en x86_64.
- Capacidades de generacion de texto, codigo y razonamiento: heredadas del modelo servido, no documentadas de forma independiente en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de modelos MoE de gran escala en portatiles: un desarrollador con una GTX 1650 de 4 GB puede lanzar `kinetrex pull` y `kinetrex chat` para probar modelos de 26B–125B sin alquilar GPU en la nube, usando la cuantizacion IQ3_XXS o Q2_K_XL segun el presupuesto de memoria.
- Prototipado offline en entornos sin conectividad: la edicion CPU-only (66,92 MiB) permite desplegar el runtime en cualquier PC x86_64 con AVX2 y operar con pesos descargados previamente, util para demos en campo o entornos air-gapped.
- Analisis de documentos largos: con 16k tokens de contexto verificado y modelos de 5,4B–6B parametros activos, es viable procesar informes, contratos o transcripciones en una sola pasada sin fragmentacion excesiva.
- Asistencia de codigo en local: modelos como DeepSeek-V4.1-Coder o Qwen3.8-Flash-Next pueden servirse a 3–9,6 t/s para autocompletado y revision de parches en un flujo de trabajo de escritorio, con la latencia suficiente para tareas asincronas.
- Experimentacion con cuantizaciones extremas: el runtime expone NVFP4, IQ2_XXS e IQ3_XXS, lo que permite medir la degradacion de calidad frente a velocidad en un mismo equipo de referencia (Ryzen 5 5600H + GTX 1650 + 16 GB DDR4).
- Formacion y docencia: al ser freeware y ejecutable en hardware de consumo, sirve para talleres practicos sobre arquitecturas MoE, offloading de expertos y limites de memoria sin requerir infraestructura institucional.
- Diagnostico de rendimiento: `kinetrex doctor` y los comandos `/kv` y `/ram clean` permiten perfilar cuellos de botella de VRAM/RAM antes de comprometerse con un modelo mayor.

## Benchmarks y rendimiento

El autor publica throughput medido en un equipo de referencia (Ryzen 5 5600H, GTX 1650 4 GB, 16 GB DDR4):

| Modelo | Parametros | 4k ctx | 16k ctx | Tier |
|---|---|---|---|---|
| Flint (NVFP4) | 39,8B total / 2,5B activos | 26,2 t/s | 25,0 t/s | Tier 2 CUDA |
| Inkling-2-Mini (Q2_K_XL) | 26,4B total / 5,4B efectivos | 14,2 t/s | 13,8 t/s | Tier 1 y 2 |
| Inkling-2-Mini (IQ3_S) | 26,4B total / 5,4B efectivos | 12,9 t/s | 13,0 t/s | Tier 2 CUDA |
| Qwen3.8-Flash-Next (IQ3_XXS) | 125B total / 6B activos | 9,6 t/s | 9,4 t/s | Tier 2 CUDA |
| DeepSeek-V4.1-Coder (IQ2_XXS) | 280B total | 3,0 t/s | 2,9 t/s | Tier 3 (Beta) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 4 GB suficientes para el Tier 2 CUDA (GTX 1650 o superior) con modelos de hasta 125B totales en cuantizacion IQ3_XXS; el Tier 1 funciona sin GPU.
- GPU recomendadas: NVIDIA GTX 1650 (4 GB) como minimo verificado; GPUs superiores (RTX 3060, RTX 4090, A100, H100) no han sido verificadas por el autor en la informacion disponible.
- RAM: 16 GB DDR4 en el equipo de referencia; modelos de 280B en IQ2_XXS se marcan como Tier 3 (Beta) y probablemente requieren mas RAM de la verificada.
- CPU: x86_64 con AVX2 o AVX-512 para la edicion CPU-only.
- Cabe en GPU de consumo: si, en GTX 1650 de 4 GB para modelos de hasta 125B totales con cuantizacion agresiva.
- Despliegue: instalador Windows (CUDA o CPU-only), CLI `kinetrex` con subcomandos `doctor`, `pull` y `chat`. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp estandar.
- Latencia y throughput: 3,0–26,2 t/s segun modelo y cuantizacion en el equipo de referencia; el throughput se mantiene practicamente estable entre 4k y 16k de contexto en todos los modelos medidos.

## Comparativa con modelos similares

| Runtime / solucion | Modelos soportados | Contexto | Licencia | Offloading a RAM | Windows nativo |
|---|---|---|---|---|---|
| KineT-rex | MoE GGUF 26B–280B | hasta 16k verificado | freeware cerrado (`other`) | si, gestion de expertos | si (instalador) |
| llama.cpp (upstream) | GGUF amplio | configurable | MIT | parcial (capas, no expertos MoE) | via compilacion |
| Ollama | GGUF curado | configurable | MIT | limitado | si |
| vLLM | safetensors, FP16/INT | alto | Apache 2.0 | no orientado a consumer | no (Linux) |

No se dispone de comparativa de calidad frente a estos runtimes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye model card tecnica de los pesos servidos: no hay datos de entrenamiento, dataset, tokens ni proceso de alineacion.
- Licencia `other` sin terminos publicados: no se puede confirmar si el uso comercial esta permitido; el autor lo describe como "closed-source freeware".
- Codigo cerrado sobre un fork de `llama.cpp`: no es auditable, lo que dificulta su adopcion en entornos regulados o con requisitos de trazabilidad.
- Solo Windows: no hay soporte documentado para Linux ni macOS.
- Modelos de 280B marcados como Tier 3 (Beta) con 3,0 t/s: rendimiento bajo para uso interactivo.
- Riesgo de alucinacion y sesgos: inherente a los modelos servidos; no documentado de forma independiente por el autor.
- Idiomas soportados: no disponibles; dependen enteramente del modelo cargado.
- Sin benchmarks de calidad publicados: la seleccion de modelo y cuantizacion debe hacerse por prueba empirica.
- Los hashes SHA-256 publicados permiten verificar los instaladores, pero no hay firma de codigo ni proceso de release documentado.
- Fechas del repositorio (creado y actualizado en diciembre de 2026) y nombres de modelos referenciados (Flint, Inkling-2-Mini, Qwen3.8-Flash-Next, DeepSeek-V4.1-Coder) no han podido contrastarse con fuentes independientes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Blaze-Workshop/KineT-rex
- Web oficial y benchmarks interactivos: https://kinet-rex.pages.dev
- GitHub del autor: https://github.com/Blaze-Workshop
