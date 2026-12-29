# mlx-community/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision (image-text-to-text) de arquitectura mixta de expertos (mixture-of-experts) con 35.038 mil millones de parametros logicos en el backbone y 3 mil millones activados por token. Lo publica la comunidad mlx-community, que adapta y cuantiza modelos para ejecucion eficiente en hardware Apple Silicon mediante el framework MLX.

El checkpoint incorpora, ademas del backbone de lenguaje, un codificador de vision (0.447B parametros), un modulo de prediccion multi-token (MTP head, 0.859B) que acelera la decodificacion especulativa y una tabla n-gram de 20.48B parametros que actua como memoria de contexto extendida. La cuantizacion es mixta y de precision variable (oQ3e): el 56.7% de los pesos logicos se almacena a 3 bits y la tabla n-gram a 4 bits, con una media efectiva de 3.808 bits/peso en el backbone y 4.344 bits/peso en el checkpoint completo, lo que reduce el almacenamiento total a 28.736 GiB.

Su relevancia practica radica en que hace viable un modelo multimodal MoE de 35B parametros en equipos Apple Silicon con memoria unificada de 32-64 GB: en el modo por defecto ocupa 28.7 GiB en memoria y con la opcion de descarga de la tabla n-gram a SSD baja a 16.8 GiB, dejando margen para la cache KV y los buffers de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams y prediccion multi-token (MTP) |
| Parametros totales | 56.823B en el checkpoint (35.038B backbone de lenguaje, 20.48B tabla n-gram, 0.447B codificador de vision, 0.859B MTP head) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ3e: afin 3 bits/grupo 64 (56.688% de los pesos), 4, 5, 6 y 8 bits, BF16 para escalas, sesgos y tensores no cuantizados; tabla n-gram a 4 bits/grupo 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (library_name: mlx) |

## Arquitectura y entrenamiento

El modelo base combina capas de Gated DeltaNet (atencion lineal con estados recurrentes) con Qwen Sparse Attention (QSA), lo que da lugar a una arquitectura hibrida en la que solo una fraccion de las capas usa atencion dispersa y el resto emplea mecanismos de estado. Sobre esa base se anade una estructura MoE con 35B parametros totales y 3B activos, y flujos Gated Residual que modulan el paso de informacion entre capas. El checkpoint anade tres modulos auxiliares: un codificador de vision de 0.447B que habilita la entrada de imagenes, una tabla de embeddings n-gram de 20.48B y una cabeza MTP de 0.859B. Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion, realizada con la herramienta oQ de oMLX v0.8.5 (con las mejoras oQe de los PR 4930 y 5292), asigna los bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia calculada sobre 1024 muestras de 512 tokens, aplicando un reajuste de escala y sesgo por minimos cuadrados ponderados. La tabla n-gram se cuantiza con una politica propia y nunca por debajo de 4 bits. La version del 7 de diciembre de 2026 actualizo unicamente la cabeza MTP a los pesos nuevos del modelo base, lo que mejora la velocidad de decodificacion sin cambiar las salidas.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes y texto como entrada y produce texto.
- Razonamiento y generacion de lenguaje con 3B parametros activos sobre un total de 35B, lo que reduce el coste por token.
- Decodificacion especulativa acelerada mediante la cabeza MTP actualizada el 2026-12-07.
- Ampliacion efectiva de contexto mediante la tabla n-gram de 20.48B parametros, con opcion de paginado desde SSD.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ejecucion nativa en Apple Silicon mediante MLX, con modo Trust Remote Code para versiones de oMLX anteriores a 0.8.6.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: con 16.8 GiB en modo SSD n-gram Offload y 28.7 GiB con la tabla n-gram residente, el modelo cabe en equipos de memoria unificada de 32 GB o superior y permite trabajar sin GPU dedicada ni conexion a la nube.
- Analisis de documentos e imagenes en local: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas y resumirlas sin enviar datos a terceros, util en entornos con requisitos de confidencialidad.
- Generacion de codigo asistida en el escritorio: el backbone MoE de 35B con 3B activos mantiene calidad de modelo grande a coste computacional de modelo pequeño, adecuado para autocompletado y explicacion de codigo en IDE local.
- Prototipado de agentes conversacionales con contexto extenso: la tabla n-gram actua como memoria de recuperacion sobre historicos largos; el ajuste SSD N-gram Offload permite mantener conversaciones largas sin saturar la memoria del portatil.
- Investigacion y evaluacion de tecnicas de cuantizacion: el checkpoint documenta la distribucion exacta de bits por formato (3, 4, 5, 6, 8 y BF16), por lo que sirve como caso de estudio reproducible de cuantizacion mixta sensible a capas.
- Demostraciones de decodificacion especulativa: la inclusion de la cabeza MTP permite medir el incremento de throughput respecto a la decodificacion autoregresiva estandar en el mismo hardware.
- Despliegue en entornos educativos: la licencia Apache 2.0 permite usarlo, modificarlo y redistribuirlo en cursos y laboratorios sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento en disco: 41.6 GB para el repositorio completo; los pesos cuantizados ocupan 28.736 GiB en safetensors.
- Memoria en inferencia (modo por defecto, tabla n-gram en memoria): 30.9 GB / 28.7 GiB, mas cache KV y buffers de ejecucion.
- Memoria en inferencia (SSD N-gram Offload activado en oMLX): 18.1 GB / 16.8 GiB, mas cache KV y buffers; la tabla n-gram de 12.8 GB permanece en SSD y se leen solo las filas necesarias por token.
- GPU recomendadas: el checkpoint es MLX, pensado para Apple Silicon (familias M con memoria unificada); no hay datos de rendimiento en GPU NVIDIA (A100, H100) ni en RTX 4090.
- Cabe en consumer GPU: si en Apple Silicon de 32 GB o mas de memoria unificada con SSD offload; en 48-64 GB puede funcionar con la tabla n-gram residente. No hay datos para GPU de consumo NVIDIA con este formato.
- Opciones de despliegue: oMLX v0.8.5 o posterior (0.8.6+ carga el tokenizer y el chat rendering sin necesidad de activar Trust Remote Code). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que la actualizacion de la cabeza MTP hace la decodificacion especulativa mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp | 56.823B en checkpoint / 35.038B backbone | 3B | no disponible | Apache 2.0 | MLX + safetensors, oQ3e mixta (3-8 bits + BF16) | Incluye n-gram, vision y MTP; 28.736 GiB |
| Qwen/Qwen4-35B-A3B | 35B + modulos auxiliares | 3B | no disponible | Apache 2.0 (segun el modelo fuente) | safetensors | Modelo base sin cuantizar; el checkpoint oQ3e es una cuantizacion suya |
| Alternativas MLX cuantizadas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 3 bits en el 56.7% de los pesos logicos puede degradar la precision respecto al modelo base; no se han publicado evaluaciones comparativas de calidad en la informacion disponible.
- El tamaño de contexto y los idiomas soportados no estan documentados, por lo que no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del principal.
- Riesgo de alucinacion inherente a un modelo de lenguaje de este tamano; en tareas de vision o documentos la salida debe verificarse en produccion.
- Version exigida de oMLX: por debajo de 0.8.6 es obligatorio activar Trust Remote Code, porque el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio; esto implica un riesgo de seguridad si se carga de terceros no verificados.
- La tabla n-gram exige 12.8 GB adicionales de SSD en modo offload y puede incrementar la latencia por lectura de disco; no hay cifras de throughput publicadas.
- El checkpoint solo se distribuye en formato MLX y depende del ecosistema oMLX; no se documenta portabilidad a vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; conviene conservar el aviso de licencia del modelo fuente.
- El campo de parametros de Hugging Face aparece sin verificar; las cifras de esta ficha provienen de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mejoras oQe: https://github.com/jundot/omlx/pull/4930
- PR de refinado de redondeo oQe: https://github.com/jundot/omlx/pull/5292
