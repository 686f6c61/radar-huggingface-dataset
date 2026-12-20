# kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF es una cuantizacion GGUF de tipo mixto (ROCmFP4 y MXFP4) del modelo Mistral 5 Nano Preview de Mistral AI, publicada por el usuario kingjones777. Se trata de un modelo de mezcla de expertos (MoE) con 95.200 millones de parametros totales y 6.700 millones activos por token, disenado para ejecutarse en equipos AMD Ryzen AI Max+ ("Strix Halo") con 128 GiB de memoria unificada.

La relevancia de esta publicacion reside en que incorpora tensores ROCmFP4 personalizados (tipo GGUF 101) que requieren el runtime Super Roc 0.26.6 o superior, y en que el autor documenta mediciones reales de rendimiento sobre hardware concreto: 2.639 tok/s de procesamiento de prompt y 79,5 tok/s de generacion en un Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151). El modelo emplea un bloque interno de prediccion multi-token para decodificacion especulativa con dos tokens por paso.

La cuantizacion ocupa 49,70 GiB repartidos en dos ficheros GGUF, lo que permite cargar un modelo de 95B en memoria unificada de 128 GiB sin GPU dedicada de gran capacidad. Es una opcion orientada a despliegue local en estaciones AMD con ROCm, no a servidores con GPUs NVIDIA o AMD de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; soporte de decodificacion especulativa mediante bloque multi-token-prediction interno |
| Parametros totales | 98.492.739.727 (segun metadatos del Hub); 95,2B segun la model card |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 65.536 tokens (configuracion de la receta `superroc-recipe.json`) |
| Tipos de cuantizacion | Q4 ROCmFP4 FAST combinada con tensores MXFP4; tipo GGUF 101 para ROCmFP4 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF en dos ficheros (44,41 GB + 8,95 GB); repo de 53,4 GB |
| Runtime requerido | Super Roc 0.26.6 o superior con ROCm 7.2; otros lectores GGUF no cargan los tensores ROCmFP4 |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, una mezcla de expertos con 95,2B de parametros totales y 6,7B activos, lo que reduce el coste computacional por token a la sexta parte del total. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es doble. Por un lado, la cuantizacion ROCmFP4 (tipo GGUF 101) desarrollada especificamente para GPUs AMD con ROCm, combinada con tensores MXFP4, que reduce el peso a 49,70 GiB. Por otro lado, el modelo incorpora un bloque interno de prediccion multi-token que actua como borrador de dos tokens por paso, habilitando decodificacion especulativa sin modelo auxiliar externo. La receta `superroc-recipe.json` fija los parametros medidos: contexto de 65.536 tokens, borrador de 2 tokens y ajustes de velocidad.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (el modelo "razona antes de responder"; la model card menciona etiquetas think y el parametro `reasoning_effort` con valor `low` para acortar el razonamiento).
- Razonamiento multi-paso y resolucion de problemas aritmeticos (el ejemplo de verificacion de la model card pide calcular 23 x 14 - 29 y devuelve 293).
- Decodificacion especulativa integrada mediante bloque multi-token-prediction (2 tokens por paso).
- Servidor compatible con la API OpenAI de chat completions (`/v1/chat/completions`, `GET /v1/models`).
- Soporte de sesiones concurrentes mediante el flag `-j` (hasta 8 sesiones documentadas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el modelo se sirve con Super Roc en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada, ofreciendo 79,5 tok/s de generacion en un unico flujo, suficiente para interaccion conversacional en tiempo real sin GPU dedicada.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y 2.639 tok/s de procesamiento de prompt, es adecuado para resumir o analizar contratos, informes o bases de codigo de decenas de miles de tokens en una sola pasada.
- Razonamiento aritmetico y verificacion de calculos: el modo de razonamiento con `reasoning_effort` configurable permite resolver problemas de varios pasos; la model card valida el comportamiento con una operacion aritmetica concreta.
- Servicio multi-usuario en local: con `-j 8` el servidor atiende ocho sesiones simultaneas con 82,7-84,9 tok/s agregados en prompts nuevos y 97,9-98,6 tok/s con cache de prompts repetidos, util para equipos pequenos que comparten una estacion.
- Evaluacion de cuantizaciones FP4 en ROCm: el repositorio sirve como referencia reproducible para medir el impacto de ROCmFP4 frente a MXFP4 en gfx1151, con hashes sha256 y receta de ajustes publicados.
- Integracion en pipelines internos via API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Prototipado de decodificacion especulativa: el bloque multi-token-prediction interno permite estudiar el rendimiento de drafting de 2 tokens sin desplegar un modelo borrador separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia sobre un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 10.2 en las pruebas y perfil de energia en rendimiento:

| Metrica (peticion unica) | Valor | Que se midio |
|---|---:|---|
| Prompt frio de 16.384 tokens | 2.639,48 tok/s | Tiempo hasta el primer token en streaming |
| Prompt frio de 32.768 tokens | 2.639,34 tok/s | Tiempo hasta el primer token en streaming |
| Generacion greedy | 79,54 tok/s | Tokens de razonamiento tras el primer token |
| Generacion con muestreo | 79,78 tok/s | Tokens de razonamiento tras el primer token |

| Carga con 8 peticiones simultaneas (`-j 8`) | Tokens de finalizacion agregados | Tiempo mediano hasta primera respuesta visible |
|---|---:|---:|
| Prompts nuevos (dos ejecuciones) | 82,73-84,92 tok/s | 5,97-6,20 s |
| Prompts repetidos con cache (dos ejecuciones) | 97,94-98,56 tok/s | No disponible |

Nota metodologica de la model card: las tasas de generacion son la mediana de tres pares de peticiones con 255 tokens cronometrados y esfuerzo de razonamiento bajo; todo el presupuesto de salida se consumio en razonamiento, por lo que no miden prosa visible ni codigo terminado.

## Requisitos de hardware

- VRAM/memoria: 49,70 GiB para los pesos cuantizados; el modelo esta pensado para 128 GiB de memoria unificada en Ryzen AI Max+ ("Strix Halo"), donde pesos y contexto comparten el mismo pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), etiquetado como Strix Halo y Ryzen AI Max en el repositorio.
- GPU NVIDIA o AMD de datacenter (A100, H100, RTX 4090): no disponibles; los tensores ROCmFP4 (tipo GGUF 101) no los cargan otros lectores GGUF, por lo que el despliegue en esas GPUs no esta soportado por esta publicacion.
- Opciones de despliegue: Super Roc 0.26.6 o superior (contenedor `ghcr.io/kingjones30/superroc:0.26.6` o archivo de release para Linux x86-64), con ROCm 7.2. No es compatible con llama.cpp, Ollama, vLLM ni TGI segun la model card ("Other GGUF readers do not load it").
- Latencia y throughput: 2.639 tok/s de prompt processing, 79,5-79,8 tok/s de generacion en un flujo; con `-j 8`, 82,7-98,6 tok/s agregados y 5,97-6,20 s hasta la primera respuesta visible en prompts nuevos.
- Requisitos de runtime: ROCm 7.2 (el paquete y el contenedor estan compilados con esa version; las pruebas de rendimiento se hicieron con ROCm 10.2).

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. La unica referencia interna es el modelo base sin cuantizar, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta publicacion es una cuantizacion:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF | 95,2B totales / 6,7B activos | 65.536 tokens (receta) | GGUF ROCmFP4 + MXFP4 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, runtime Super Roc |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores ROCmFP4 (tipo GGUF 101) solo los carga Super Roc 0.26.6 o superior; llama.cpp, Ollama, vLLM, TGI y otros lectores GGUF no pueden abrir el fichero.
- Dependencia de hardware concreto: las mediciones y la receta estan calibradas para Ryzen AI Max+ 395 (gfx1151) con 128 GiB; el rendimiento en otras configuraciones no esta documentado.
- Licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`); deben revisarse las restricciones de uso comercial en `LICENSE.md` antes de desplegar en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo de razonamiento consume presupuesto de tokens antes de la respuesta visible, por lo que hay que asignar `max_tokens` suficiente o la respuesta puede truncarse.
- Las tasas de generacion publicadas miden tokens de razonamiento con esfuerzo bajo, no prosa visible ni codigo terminado; el rendimiento percibido en respuestas finales puede diferir.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 19 de diciembre de 2026) sin validacion de la comunidad.
- El modelo base es una "Preview", lo que implica que puede cambiar o retirarse.
- La cuantizacion FP4 introduce perdida de precision frente al modelo base; no se publican evaluaciones de calidad que cuantifiquen esa degradacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release de Super Roc 0.26.6: https://github.com/kingjones30/superroc/releases/tag/v0.26.6
- Guia de instalacion de Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/INSTALL.md
- Contenedor: ghcr.io/kingjones30/superroc:0.26.6
- Licencia: LICENSE.md en el repositorio de Hugging Face
