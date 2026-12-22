# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF es una cuantizacion GGUF en formato ROCmFP4 (ftype 102) del modelo Ornith-1.5-35B-A3B, una arquitectura MoE de 34.660.610.688 parametros totales con aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B). El repositorio lo publica el usuario kingjones777 y no aporta trabajo propio de modelado: la ablacion (eliminacion de rechazos) proviene de huihui-ai, el GGUF en BF16 del que se parte es de PocketAiHub y el modelo base es de ornith-ai. Lo que anade este repositorio es la escalera de cuantizacion ROCmFP4/ROCmFPX, una compilacion con doble backend (ROCm y Vulkan) y mediciones de rendimiento.

La relevancia practica es que permite ejecutar un MoE de 35B en hardware AMD de memoria unificada, en concreto el Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, con un unico fichero de 18,5 GiB a 4,58 bits por peso. El autor reporta 64,51 tok/s de decodificacion en Vulkan y 1.738,8 tok/s de procesamiento de prompt en ROCm, cifras que lo sitúan como una opcion viable para bucles conversacionales y agenticos en local sobre GPU integrada AMD.

El modelo esta etiquetado como abliterated y uncensored, es decir, con los mecanismos de rechazo suprimidos, y se distribuye bajo licencia Apache 2.0. La variante COHERENT destaca por proteger tanto la cabeza de salida (`output.weight`) como los embeddings de tokens (`token_embd.weight`) en q6_K, algo que ninguna otra cuantizacion de 4 bits de esta familia mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles de capas y atencion no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (deducido de la nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 / ROCmFPX, ftype 102; fichero Q4_0_ROCMFP4_COHERENT a 4,58 BPW; embeddings y cabeza de salida en q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 18,5 GiB; repo de 20,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 35B de parametros totales y unos 3B activos, lo que explica el rendimiento de decodificacion cercano a 70 tok/s en una GPU integrada. La informacion disponible no detalla el numero de expertos, el numero de capas, el mecanismo de atencion ni la composicion del dataset de entrenamiento original de ornith-ai. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento.

Sobre el modelo base se aplico una ablacion de direcciones de rechazo realizada por huihui-ai, que elimina el comportamiento de negativa a responder. Posteriormente PocketAiHub genero el GGUF en BF16 y kingjones777 lo cuantizo a ROCmFP4. La innovacion tecnica del repositorio es la cuantizacion ROCmFP4/ROCmFPX, orientada a las unidades matriciales de AMD (gfx1151), junto con un binario unico con dos backends seleccionables en tiempo de ejecucion mediante el flag `-dev` (Vulkan0 o ROCm0). El autor indica que la cabeza de salida y los embeddings se mantienen en q6_K, verificado por lectura de vuelta, para evitar la degradacion de coherencia que se observa en cuantizaciones de 4 bits agresivas.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 131.072 tokens de contexto.
- Razonamiento con modo de pensamiento opcional: el autor indica que se activa por peticion con `chat_template_kwargs.enable_thinking` y que en el comando de ejemplo se desactiva con `--think off`.
- Generacion de codigo, con una medicion especifica de 70,0 tok/s de media en dos prompts de codigo.
- Soporte de tool calling y function calling: el autor reporta 7/8 en modo required y 7/8 en modo auto.
- Bucles agenticos de varios pasos sobre Vulkan, que el autor presenta como el caso de uso objetivo de esta cuantizacion.
- Reutilizacion de cache de prompt: 6.962 de 6.986 tokens servidos desde cache en el segundo turno.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Vision: no soportada en esta compilacion, aunque el comando de ejemplo referencia un `mmproj` en F16.
- Decodificacion especulativa: el drafter esta desactivado en las mediciones.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: con 131.072 tokens de contexto y 64,5 tok/s de decodificacion en Vulkan, el modelo mantiene conversaciones largas con historial extenso sin salir del equipo, algo relevante para entornos con requisitos de privacidad.
- Agente de codigo en bucles iterativos: el soporte de tool calling (7/8 en las pruebas del autor) y los 70 tok/s de generacion de codigo permiten encadenar edicion de ficheros, ejecucion de comandos y verificacion dentro de un bucle agentico local.
- Automatizacion de tareas con herramientas externas: el modelo puede emitir llamadas a funciones en formato estructurado y consumir sus resultados, integrándose en pipelines que necesiten un modelo local sin coste por token.
- Analisis de documentos extensos: los 131.072 tokens de contexto cargados permiten procesar informes, contratos o bases de codigo completas en una sola pasada, con prefill de 1.738,8 tok/s en ROCm para prompts de 1K y 1.835,3 tok/s para 8K.
- Experimentacion con modelos sin censura: la variante abliterated es adecuada para investigacion sobre comportamiento de modelos, evaluacion de sesgos y estudios de seguridad donde se necesita medir la respuesta sin mecanismos de rechazo.
- Inferencia en entornos AMD sin CUDA: el doble backend ROCm/Vulkan permite desplegar el mismo fichero en distintas GPU AMD (Strix Halo, RDNA 3 y RDNA 4 en preview) cambiando solo el flag de dispositivo.
- Servidor compatible con OpenAI: el tag `endpoints_compatible` y el uso de `llama-server` con `--jinja` permiten exponer el modelo como API local para clientes que hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (release candidate), una peticion cada vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3 s |
| Prompt tok/s (p1k) | 1.738,8 |
| Prompt tok/s (p8k) | 1.835,3 |
| Generacion tok/s (p1k) | 69,92 |
| Generacion tok/s (p8k) | 64,48 |
| Generacion de codigo tok/s | 70,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada en esta compilacion |
| Drafter | desactivado |

Comparativa entre backends del mismo fichero:

| Metrica | Vulkan | ROCm |
|---|---|---|
| Decodificacion | 64,51 tok/s | 56,38 tok/s |
| Prefill | 249 tok/s | 395 tok/s |
| Mejora de Vulkan | +14,4 % | - |
| Tamano / BPW | 18,5 GiB / 4,58 | - |
| VRAM/GTT a 32K de contexto | ~20-21 GiB | - |

El autor indica que esta cuantizacion obtuvo la mayor velocidad de decodificacion de las seis variantes medidas de este modelo. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/GTT estimada: ~20-21 GiB con 32K de contexto segun el autor; el fichero en memoria pesa 18,5 GiB. Con 131K de contexto la huella es mayor, aunque no se publica la cifra exacta.
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, donde se midieron los rendimientos.
- GPUs AMD adicionales (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la compilacion AMD Preview 1. No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, es posible mantener algunas capas en memoria del sistema a costa de velocidad.
- No cabe en GPU de consumo con 24 GB o menos si se quiere cargar todo el modelo, dado que el fichero pesa 18,5 GiB y el contexto consume memoria adicional.
- Despliegue: Super Roc (motor local para Strix Halo), llama.cpp con `llama-server` y backend Vulkan o ROCm, y Lemonade como cliente. El autor no menciona soporte de vLLM ni TGI para este fichero.
- Throughput: 64,51 tok/s de decodificacion en Vulkan y 56,38 tok/s en ROCm; prefill de 395 tok/s en ROCm y 249 tok/s en Vulkan.
- Recomendacion de sampling del autor: `--repeat-penalty 1.05 --repeat-last-n 256`; advierte de que con los controles de repeticion por defecto una decodificacion greedy puede entrar en un bucle de repeticion sin fin en tareas agenticas, y que evitar esto cuesta entre un 7 % y un 11 % de throughput. Desaconseja DRY sampling en tareas de checksum o hash porque midio corrupcion de un sha256.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia publicadas por el autor:

| Variante | Decodificacion | Prefill | Tamano / BPW | Embeddings |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT (Vulkan) | 64,51 tok/s | 249 tok/s | 18,5 GiB / 4,58 | q6_K |
| Q4_0_ROCMFP4_COHERENT (ROCm) | 56,38 tok/s | 395 tok/s | 18,5 GiB / 4,58 | q6_K |
| Otras cinco cuantizaciones de la familia | inferiores a 64,51 tok/s | no disponible | no disponible | no disponible |

El autor afirma que esta es la unica variante de 4 bits de la familia que mantiene tanto la cabeza de salida como los embeddings en q6_K. No se han publicado comparaciones con modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido suprimidos deliberadamente, por lo que puede generar contenido que otros modelos rechazarian. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Bucles de repeticion: con los parametros de repeticion por defecto, una decodificacion greedy puede entrar en un bucle sin fin en tareas agenticas. Es obligatorio configurar `--repeat-penalty` y `--repeat-last-n`.
- DRY sampling corrompe tareas de checksum o hash: el autor midio un sha256 alterado al usar DRY.
- Vision no soportada en esta compilacion, pese a que el comando de ejemplo referencia un fichero `mmproj`.
- Idiomas soportados no disponibles: el campo de idiomas del Hub esta vacio y el modelo base no documenta cobertura multilingue en la informacion proporcionada.
- Rendimiento medido unicamente en Strix Halo (gfx1151): las cifras para RDNA 3 y RDNA 4 son preview sin mediciones publicadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de ornith-ai y de la ablacion de huihui-ai, ya que la informacion disponible no detalla si existen terminos adicionales.
- El repositorio no es trabajo original de modelado: cualquier problema de calidad del modelo base o de la ablacion se hereda.
- El autor advierte de que no se debe usar DRY en tareas de checksum y de que el modo de pensamiento se controla por peticion; un uso incorrecto del template puede desactivarlo sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF
- Modelo base cuantizado (PocketAiHub): https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Modelo abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo base original (ornith-ai): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Compilacion AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Formatos ROCmFPX: https://github.com/charlie12345/ROCmFPX
