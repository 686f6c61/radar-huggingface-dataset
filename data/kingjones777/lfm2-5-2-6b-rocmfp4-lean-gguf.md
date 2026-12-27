# kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-LEAN-GGUF es una cuantizacion de 4 bits en formato ROCmFP4 del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777 bajo el nombre de proyecto Super Roc. El modelo base pertenece a la familia LFM2.5 de Liquid AI, con arquitectura lfm2 y 2.697.198.592 parametros. Este checkpoint esta especificamente optimizado para GPUs AMD con arquitectura gfx1151, es decir, el chip Ryzen AI Max+ 395 con Radeon 8060S, conocido comercialmente como Strix Halo.

La relevancia de esta publicacion radica en que es, segun su autor, la primera build ROCmFP4 de cualquier checkpoint de LFM2.5. ROCmFP4 es un formato tensor de runtime que no existe en llama.cpp estandar, sino unicamente en el fork ROCmFPX. El archivo ocupa 1.559.078.944 bytes (1,45 GiB), con una media de 4,6 bits por peso, y soporta una ventana de contexto de 131.072 tokens. La licencia declarada es lfm1.0, del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (Liquid AI) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (166 tensores), Q5_K (1 tensor, embedding), F32 (99 tensores), 4,6 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (otra, con enlace a la licencia del modelo base) |
| Formato de pesos | GGUF (ftype 101, Q4_0_ROCMFP4_LEAN) |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-2.6B de Liquid AI, con arquitectura identificada como lfm2 en los metadatos del archivo GGUF. La model card de esta cuantizacion no detalla la composicion del entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO; tampoco describe innovaciones como decodificacion especulativa o atencion lineal mas alla de la mencion al especulador DSpark que LiquidAI publica por separado.

Esta build concreta redistribuye los tensores en formatos diferenciados: las capas feed-forward, las capas recurrentes y la atencion usan ROCmFP4 (4,5 bits por peso, 1,37 GB), el embedding de entrada usa Q5_K (5,5 bits por peso, 0,18 GB) y las capas recurrentes conservan 1 MB en FP32. El modelo comparte la proyeccion de salida con el embedding de tokens, por lo que no existe un tensor output.weight separado. Los tier LEAN y COHERENT se diferencian unicamente en el tipo de cuantizacion del embedding: Q5_K para LEAN y Q6_K para COHERENT. El archivo contiene 266 tensores en total. Respecto al decodificador especulativo DSpark, la model card reporta que, corregido un parche en el runtime, supone una perdida neta de rendimiento: -19,1% en este modelo de 2.6B, con una longitud media aceptada de 2,58 y tamano de bloque de 9.

## Capacidades

- Generacion de texto conversacional, con soporte de plantilla de chat y modo de razonamiento conmutable: apagado en el comando de ejemplo y activable por peticion mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Tool calling y funcion calling: la medicion registrada en la model card indica 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Generacion de codigo: 108,2 tok/s de media en dos prompts de codigo.
- Contexto largo: el modelo se ha cargado y probado con 131.072 tokens de contexto, con cache de prompt en el segundo turno de 4.815 tokens de 4.854.
- Conversaciones multiturno con reutilizacion de cache de prompt.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de programacion en un Ryzen AI Max+ 395: con 131.072 tokens de contexto cabe un proyecto mediano dentro de la ventana y la generacion de codigo ronda los 108 tok/s, suficiente para autocompletado y refactorizacion interactiva sin salir del portatil.
- Automatizacion de agentes con tool calling: la tasa medida de 7/8 llamadas correctas permite construir flujos multi-paso locales donde el modelo decida invocar funciones del sistema, con la advertencia de que uno de cada ocho intentos puede fallar.
- Atencion al cliente o chat local con privacidad por diseno: la cuantizacion de 1,45 GiB permite desplegar un asistente conversacional que no envia datos a la nube, con modo thinking por peticion para preguntas complejas.
- Procesamiento de documentos extensos por lotes: los 131.072 tokens de contexto y el prompt processing de 2.169 tok/s a 8k y 3.082 tok/s a 1k permiten resumir o clasificar contratos, informes o issues largos en memoria unificada.
- Prototipado e investigacion de inferencia en AMD: es la primera build ROCmFP4 de LFM2.5, asi que resulta util para desarrolladores que evaluan el formato ROCmFPX y la pila Super Roc frente a k-quants estandar en gfx1151.
- Integracion con Lemonade: la model card documenta el flujo lemonade config set llamacpp.rocm_bin, lemonade pull y lemonade chat para incorporar el modelo en un entorno de chat local gestionado.
- Evaluacion comparativa de cuantizaciones: este LEAN (Q5_K en embedding) frente al tier COHERENT (Q6_K) permite medir el compromiso entre calidad y tamano en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de inferencia en AMD Ryzen AI Max+ 395, Radeon 8060S (gfx1151), Super Roc 0.20.1, memoria unificada, una peticion a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 1 |
| Prompt tok/s (p1k) | 3.082,1 |
| Prompt tok/s (p8k) | 2.169,4 |
| Generacion tok/s (p1k) | 105,1 |
| Generacion tok/s (p8k) | 90,1 |
| Generacion de codigo tok/s | 108,2 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 4.815 / 4.854 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desconectado |

Mediciones adicionales con llama-cli -ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234: 104,9 t/s de generacion con este archivo. Con -c 2048 -n 512 y tres repeticiones: 103,1 t/s sin drafter frente a 83,4 t/s con --spec-type draft-dspark --spec-draft-n-max 8, un -19,1% neto.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 1,45 GiB; con overhead de contexto, el modelo cabe comodamente en unos pocos GB de memoria unificada o dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), con 128 GB o 125 GB de memoria unificada en las mediciones del autor.
- Producto previo: existe una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otra RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas; el autor pide reportes en el issue #4 de GitHub.
- Otros casos: una GPU con menos memoria que el modelo puede mantener algunas capas en memoria de sistema a menor velocidad.
- Despliegue: Super Roc (https://github.com/kingjones30/superroc), integrable con Lemonade; depende de ROCm 7.13.0 y del fork ROCmFPX de llama.cpp para los tipos ROCmFP4.
- Rendimiento medido en Strix Halo: 3.082 tok/s de prompt a 1k, 2.169 tok/s a 8k, 105 tok/s de generacion a 1k y 90 tok/s a 8k; carga en 1 segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks para comparar cuantitativamente con alternativas de la misma categoria. A nivel de formato, la model card indica que el resto de builds publicos de LFM2.5-2.6B (LiquidAI, unsloth y otros) usan k-quants estandar, frente al ROCmFP4 de este repositorio.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ROCmFP4-LEAN-GGUF | 2.697.198.592 | 131.072 | ROCmFP4, Q5_K, F32 | lfm1.0 | Hugging Face, 295 descargas, 0 likes |
| LiquidAI/LFM2.5-2.6B | no disponible | no disponible | no disponible | lfm1.0 | modelo base en el Hub |
| Builds Unsloth de LFM2.5-2.6B | no disponible | no disponible | k-quants | lfm1.0 | Hub (mencionado sin enlace) |

## Limitaciones y advertencias

- Dependencia del runtime: los tipos ROCmFP4 solo existen en el fork ROCmFPX de llama.cpp, no en llama.cpp estandar; Hugging Face no reconoce esos tensores y su etiqueta de cuantizacion puede mostrar un valor distinto del real.
- Decodificacion especulativa: el especulador DSpark de LiquidAI empeora el rendimiento en este hardware (-19,1% en 2.6B) tras el parche necesario en lfm2.cpp (ablacion en GGML_ASSERT sobre t_layer_inp); no se ha publicado drafter ROCmFP4.
- Fallos de tool calling: 1 de 8 llamadas fallidas en las pruebas de la model card, tanto en modo requerido como automatico.
- Rendimiento solo verificado en gfx1151: no hay cifras para RDNA 3, otras RDNA 3.5 ni RDNA 4; el soporte allí es de vista previa.
- Licencia: lfm1.0 del modelo base, distinta a una licencia open source permisiva; conviene revisar los terminos en el enlace antes de uso comercial.
- Contexto e idiomas: la ventana de 131.072 tokens se ha cargado, pero no hay resultados de calidad con contextos muy largos ni listado de idiomas soportados.
- Sin evaluaciones de calidad: no hay datos de MMLU, HumanEval u otros benchmarks que permitan estimar la degradacion de la cuantizacion frente al modelo en precision completa.
- Adopcion limitada: 295 descargas y 0 likes en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes AMD: https://github.com/kingjones30/superroc/issues/4
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
