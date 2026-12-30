# FlagRelease/MiniCPM-o-5.5-BF16-metax-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo agente omni-modal desarrollado por ModelBest que soporta de forma nativa interaccion audio-visual full-duplex. Esta ficha corresponde a la adaptacion `MiniCPM-o-5.5-BF16-metax-FlagOS`, publicada por la comunidad FlagOS, que porta el modelo original a aceleradores MetaX mediante la pila de software MACA y el servidor de inferencia SGLang 1.0.0 con extensiones `sglang_fl`.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.944.829.138 parametros totales y aproximadamente 3.000 millones activados por inferencia. Puede recibir contexto visual continuo durante la conversacion (hasta 60 fotogramas de video por unidad de audio de un segundo), detectar interrupciones del usuario y cambios visuales en tiempo real, y ejecutar tool calling mientras mantiene el flujo de voz gracias al mecanismo OmniAgent-Flow.

Su relevancia radica en ser una de las primeras adaptaciones de un modelo omni-modal a hardware MetaX con validacion de consistencia frente a la implementacion nativa en NVIDIA: obtiene los mismos 81 puntos en mathvista y una puntuacion ligeramente superior (84,5 frente a 84,1) en F1 de seleccion de herramientas en FDB-V3-Full. El modelo se distribuye bajo licencia Apache 2.0 y cubre chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), omni-modal con encoder de vision y audio |
| Parametros totales | 35.944.829.138 |
| Parametros activos | Aproximadamente 3.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint en BF16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards) y ONNX; codigo personalizado (`custom_code`, `minicpmo`) |

## Arquitectura y entrenamiento

Se trata de un modelo Mixture-of-Experts de aproximadamente 35.900 millones de parametros totales con unos 3.000 millones activados por token generado. El pipeline es omni-modal: procesa simultaneamente audio, video e imagen y genera respuestas de texto y voz. La interaccion es full-duplex, lo que permite que la entrada continua de video y audio coexista con la salida de voz bidireccional. La model card no detalla el numero de expertos, la top-k de enrutamiento ni la longitud de contexto del modelo base.

El mecanismo OmniAgent-Flow prioriza la generacion de voz y aprovecha el tiempo restante para razonamiento y tool calling, lo que habilita el reanudar o modificar instrucciones del usuario mientras una herramienta esta en ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La adaptacion de FlagOS sustituye las bibliotecas nativas por la pila `sglang_fl` sobre MetaX, con variables de entorno que configuran proveedores MoE, chunks de GDN y una lista negra de operadores de FlagOS. La model card reporta validacion de consistencia frente a la implementacion nativa NVIDIA.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles.
- Interaccion audio-visual full-duplex: entrada continua y sincronizada de video y audio con respuesta de voz bidireccional.
- Deteccion en tiempo real de interrupciones del usuario y de cambios en el escenario visual.
- Acepta hasta 60 fotogramas de video por unidad de audio de un segundo.
- Tool calling y function calling en tiempo real, con posibilidad de que el usuario revise instrucciones mientras las herramientas se ejecutan.
- Razonamiento multi-paso orientado a agentes (mecanismo OmniAgent-Flow).
- Capacidad matematica y visual-matematica (mathvista: 81 puntos).
- Modo de voz con deteccion de fin de turno y gestion de latencia para asistencia en directo.
- No se documenta en la informacion disponible soporte de etiquetas think, vision de imagenes fijas como tarea aislada ni capacidades de audio diferidas fuera del flujo full-duplex.

## Casos de uso

- Asistente visual en directo: el modelo recibe hasta 60 fotogramas por segundo de audio, por lo que puede describir y razonar sobre lo que capta una camara en tiempo real mientras el usuario habla. Es adecuado para asistencia en reparaciones, conduccion asistida o accesibilidad.
- Agente de escritorio con control de maquina: la model card menciona FlagDive, un agente de escritorio open source construido sobre MiniCPM-o 5.5. El modelo puede ejecutar tool calling mientras mantiene la conversacion de voz, integrando acciones sobre la aplicacion activa.
- Atencion al cliente con voz y soporte visual: la interaccion full-duplex permite que el cliente interrumpa y redirija la conversacion sin cortar el flujo. Adecuado para soporte tecnico donde el agente muestra el producto por camara.
- Automatizacion de herramientas en tiempo real: la puntuacion de 60,0% Pass@1 en tool calling en tiempo real y el OmniAgent-Flow habilitan flujos en los que el modelo decide cuando llamar a una API mientras sigue hablando al usuario.
- Traduccion e interpretacion conversacional chino-ingles: el modelo soporta ambos idiomas de forma nativa y puede usarse como interprete en videollamadas con audio de entrada continuo.
- Evaluacion y monitorizacion de escenas: la deteccion de cambios visuales en tiempo real permite su uso en sistemas que alertan al usuario cuando aparece un objeto o una persona relevante en el video.
- Investigacion en agentes omni-modales: el checkpoint BF16 de 16 shards y la implementacion FlagOS facilitan la reproduccion de experimentos sobre hardware MetaX sin depende de verificaciones propias de CUDA.

## Benchmarks y rendimiento

Los unicos resultados disponibles en la informacion son los de la validacion de consistencia entre el modelo nativo y la adaptacion FlagOS. La model card cita tambien cifras de ModelBest sin tabla: Omni-StreamingEval 76,6; media de 86,4 en las cuatro tareas de voz de FDB v1.5; 60,0% Pass@1 en tool calling en tiempo real; OmniLiveAct 35,0. No se describen las condiciones ni las metricas exactas de estas cifras, por lo que solo se reportan como referencia del autor.

| Metrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Metax-FlagOS |
|---|---|---|
| mathvista | 81 | 81 |
| FDB-V3-Full (F1 seleccion de herramientas) | 84,1 | 84,5 |

Se reporta tambien una reduccion del 46% en la latencia P95 de procesamiento de la unidad de audio al ejecutar cuatro sesiones de voz full-duplex simultaneas sobre una unica NVIDIA H100, comparando FlagOS con la implementacion nativa.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 72 GB de pesos (35.944.829.138 parametros por 2 bytes) mas estados de KV y buffers de audio y video. El repo ocupa 73,2 GB en disco.
- Configuracion de referencia de la adaptacion: 2 x MetaX C550 de 64 GiB cada una, sistema Linux x86_64, driver MetaX 3.3.12 y MACA 3.10.1.
- Sustrato de software: contenedor Docker con Python 3.12, PyTorch 2.10.0 y SGLang 1.0.0 con extensiones `sglang_fl`; no se documenta soporte de vLLM ni llama.cpp para este checkpoint.
- No cabe en GPUs de consumo en BF16. Para GPU de consumo seria necesaria cuantizacion (no distribuida en esta release); una cuantizacion de 8 bits rondaria los 36 GB y una de 4 bits unos 18 GB, cifras inferidas del tamano de parametros, no publicadas.
- Despliegue oficial: imagen `harbor.baai.ac.cn/flagrelease-public/minicpm-o-5.5-metax001-...:20261230-realtime-r1` con `MODEL_DIR` montado en el host y los dispositivos `/dev/dri` y `/dev/mxcd`.
- Latencia: la unica cifra publicada es la reduccion del 46% en P95 de procesamiento de audio en NVIDIA H100 para cuatro sesiones full-duplex; no hay datos de throughput en MetaX.

## Comparativa con modelos similares

La informacion disponible no incluye especificaciones de modelos comparables, por lo que la comparativa se limita a los datos presentes en la model card.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| MiniCPM-o-5.5-Metax-FlagOS | 35,9 B | ~3 B | No disponible | Apache 2.0 | mathvista 81; FDB-V3-Full F1 84,5 |
| MiniCPM-o-5.5-Nvidia-Origin | 35,9 B | ~3 B | No disponible | Apache 2.0 | mathvista 81; FDB-V3-Full F1 84,1 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint es una adaptacion a MetaX mediante la pila FlagOS; no hay verificacion publicada de que las capacidades full-duplex se mantengan integras fuera de las pruebas de consistencia mostradas.
- La model card advierte de la existencia de una lista negra de operadores y de parametros especificos de GDN que deben configurarse; una configuracion incorrecta puede degradar el rendimiento o producir resultados inconsistentes.
- La longitud de contexto, el detalle de los expertos y la composicion del entrenamiento no estan disponibles, lo que impide evaluar el riesgo de alucinacion con datos objetivos.
- Idiomas: solo se documentan chino e ingles; el rendimiento en castellano no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero el codigo personalizado (`custom_code`, `minicpmo`) y las dependencias de SGLang/FlagOS deben revisarse en la imagen de produccion.
- El ejemplo de despliegue expone el servidor en `127.0.0.1:18947`; para produccion habria que anadir autenticacion y aislamiento de red.
- La descarga se indica en la model card como `modelscope download FlagRelease/MiniCPm-o-5.5-metax-FlagOS` (con errata de capitalizacion en el identificador) y no se detalla el procedimiento para Hugging Face.
- No se proporciona informacion sobre sesgos demograficos o sesgos de contenido del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-metax-FlagOS
- Descarga de la imagen FlagOS (Harbor): harbor.baai.ac.cn/flagrelease-public/minicpm-o-5.5-metax001-gems0.0-tree0.8.0-cxnone-pluginnone-vllmnone-sglang1.0.0-sglangfl0.1-cp312-pt210-maca310-x64-3.3.12:20261230-realtime-r1
- Commit de la imagen: sha256:3aae584f5137cdf44abf99ec12f21d94174e3bd26cebb76c8159a1a0686277fb
- Repositorio de FlagDive: no se proporciona URL en la informacion disponible.
- Model card de MiniCPM-o 5.5 en ModelScope: no se proporciona URL en la informacion disponible.
- Paper o blog oficial de ModelBest: no se proporciona URL en la informacion disponible.
