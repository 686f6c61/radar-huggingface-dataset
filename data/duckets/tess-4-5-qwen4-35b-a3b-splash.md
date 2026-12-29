# Duckets/Tess-4.5-Qwen4-35B-A3B-Splash

## Resumen

Tess-4.5-Qwen4-35B-A3B-Splash es un paquete de inferencia para el modelo Tess-4.5-Qwen4-35B-A3B, un fine-tune orientado a programacion agentica de Qwen4-35B-A3B publicado por Migel Tissera (migtissera) y empaquetado por el usuario Duckets. Se trata de un modelo multimodal de tipo MoE (mezcla de expertos) cuantizado en MXFP4, pensado para ejecutarse mediante el motor Splash de Inco AI y dentro de LM Studio, con un drafter de decodificacion especulativa (DFlash2) incluido en el propio repositorio para que el paquete sea autocontenido.

El problema que resuelve es doble: por un lado, ofrece una version de 4 bits (~4,346 bits por peso) de un MoE multimodal de gran tamano que, de otro modo, requeriria pesos BF16 mucho mas pesados; por otro lado, integra la configuracion de decodificacion especulativa y sampling en un sidecar (`splash-prep.json`) que evita tener que configurar a mano el motor y el drafter. Su relevancia es practica: el autor documenta pruebas de carga completas en LM Studio el 26 de diciembre de 2026, con vision funcional y generacion larga a ~71 tok/s en un Apple M5 Max mediante llamada REST.

El modelo tiene 40 capas, 256 expertos con 8 activos por token, un cabezal MTP que no se conserva en este paquete y una tabla PLE de n-gramas de 20,5B. El repo ocupa 31,2 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4, `model_type` `qwen4_moe`), 40 capas, 256 expertos / 8 por token |
| Parametros totales | No disponible como cifra exacta; la etiqueta del nombre indica "35B-A3B" (35B totales, ~3B activos), pero el autor advierte que el recuento de parametros no esta verificado |
| Parametros activos | No disponible de forma verificada; segun la convencion del nombre, ~3B activos |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso) con routers y gates en 8 bits affine; el drafter empaquetado va en BF16 |
| Idiomas soportados | Ingles (tag `en`); no se listan otros idiomas |
| Licencia | Apache-2.0 (siguiendo el modelo fuente) |
| Formato de pesos | safetensors en 6 shards con layout mlx_vlm (`language_model.` para 2.116 claves, 333 claves del vision tower, 240 tensores `switch_mlp`), mas `processor_config.json` y `splash-prep.json` |

## Arquitectura y entrenamiento

El paquete contiene un MoE multimodal de 40 capas con enrutamiento a 256 expertos del que se seleccionan 8 por token, mas una torre de vision con 333 claves. Los tensores de expertos se almacenan apilados por capa en `switch_mlp`. Los pesos se convirtieron desde la release BF16 completa de `migtissera/Tess-4.5-Qwen4-35B-A3B` (revision `7c17f404f91ee214f9e7a123b559789876b99333`) con mlx-vlm 0.8.6 y se cuantizaron a MXFP4, manteniendo en 8 bits affine los routers y gates. El cabezal MTP del modelo original no se incluye: Splash empareja su propio drafter en su lugar.

El fine-tune de partida es el modelo agentico de codigo de Migel Tissera sobre Qwen4-35B-A3B; no se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La decodificacion especulativa se apoya en el drafter `incoai/Qwen4-35B-A3B-DFlash2` (un fine-tune de contexto largo de RadixArk DFlash2), del que se incluye una copia en BF16 en `draft/incoai-Qwen4-35B-A3B-DFlash2/`; la verificacion de DFlash se describe como sin perdida. La configuracion de sampling por defecto de la familia es temperatura 1,0, top_p 0,95 y top_k 20, y el esfuerzo de razonamiento se controla mediante la plantilla del modelo con los niveles low, high, xhigh y off (se recomienda `high` por defecto). El prompt de razonamiento utiliza las etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno y razonamiento (el autor verifica un bloque think limpio y una operacion aritmetica 27 x 13 + 40 = 391).
- Capacidad multimodal de imagen a texto: pipeline `image-text-to-text` con torre de vision integrada; se verifico una sonda de vision sobre una imagen roja solida con respuesta correcta ("red").
- Tool calling en formato Qwen estandar, con llamadas parseadas correctamente.
- Uso en flujos agenticos de programacion, para los que el fine-tune esta orientado.
- Generacion larga sin bucle de repeticion en las pruebas realizadas (1.400 tokens a temperatura 0).
- Decodificacion especulativa mediante drafter DFlash2 empaquetado para reducir la latencia.
- Control del esfuerzo de razonamiento via plantilla (low / high / xhigh / off).
- Integracion con LM Studio y con el motor Splash (version 1.7.6 o superior).
- Idiomas: ingles.

## Casos de uso

- Asistente de programacion agentico en local: con tool calling en formato Qwen y un fine-tune orientado a codigo agentico, el modelo puede encadenar llamadas a herramientas (lectura de ficheros, ejecucion de comandos) en un bucle multi-paso sobre Apple Silicon, sin salir del equipo.
- Desarrollo asistido dentro de LM Studio: al cargarse como `tess-4.5-qwen4-35b-a3b-splash` con el drafter en la libreria (`incoai/Qwen4-35B-A3B-DFlash2`), el usuario obtiene generacion especulativa configurada automaticamente en la aplicacion de escritorio.
- Analisis de capturas y diagramas tecnicos: la torre de vision permite pasar imagenes junto a texto, por ejemplo para explicar un diagrama de arquitectura o revisar una captura de error en el contexto de una conversacion de codigo.
- Servicio de inferencia local mediante REST: `splash serve --model Duckets/Tess-4.5-Qwen4-35B-A3B-Splash` expone el modelo por API para integrarlo en herramientas internas; las pruebas documentan ~71 tok/s en modo solo objetivo y ~191-202 tok/s de referencia de decodificacion de la familia en Splash 1.7.6.
- Entorno aislado sin acceso al Hub: la opcion `--model-dir` y `--draft-model` permite servir el paquete y el drafter desde disco, adecuada para entornos con datos sensibles o sin conectividad.
- Experimentacion con decodificacion especulativa: el paquete sirve como referencia reproducible para comparar aceptacion y velocidad entre el drafter DFlash2 de Inco y el build stock de RadixArk en la familia Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de MMLU, HumanEval, GSM8K ni similares).

Los unicos datos de rendimiento documentados son mediciones de inferencia del autor:

| Medicion | Valor | Entorno |
|---|---|---|
| Generacion larga (1.400 tokens, temp. 0) | ~71 tok/s | Apple M5 Max, via REST API, solo objetivo (sin drafter) |
| Decodificacion de referencia de la familia | ~191-202 tok/s | Apple M5 Max, RadixArk drafter, Splash 1.7.6 standalone |
| Penetracion de la copia de drafter parcheada localmente | ~47% mas lenta por ciclo draft/verify | Splash |

## Requisitos de hardware

- El repositorio ocupa 31,2 GB en 6 shards MXFP4 (4,346 bits/peso); los pesos en BF16 equivaldrian a aproximadamente el doble en bits/peso, pero no se da la cifra exacta.
- Se recomienda Apple Silicon: todas las mediciones documentadas se hicieron en un Apple M5 Max. El formato (MLX + MXFP4) esta orientado a ese ecosistema.
- No se proporcionan estimaciones de VRAM para GPU NVIDIA ni AMD, ni una lista de GPUs recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue documentadas: Splash 1.7.6 o superior (`splash serve`, en local o desde el Hub) y LM Studio con el paquete de Splash. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- El drafter debe servirse tal como se publica: una copia parcheada localmente ralentiza cada ciclo draft/verify ~47% en Splash.
- El paquete debe cargarse a traves de la aplicacion de LM Studio para que se aplique la configuracion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tess-4.5-Qwen4-35B-A3B-Splash (este) | ~35B totales, ~3B activos (no verificado) | No disponible | MXFP4, safetensors MLX, drafter BF16 incluido | Apache-2.0 | Paquete Splash con sidecar y drafter |
| Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit | Los mismos | No disponible | MXFP4, safetensors MLX | Apache-2.0 | Checkpoint MLX sin empaquetar para Splash; mismos pesos y layout |
| migtissera/Tess-4.5-Qwen4-35B-A3B | Los mismos | No disponible | BF16 | No disponible en la informacion | Modelo fuente del fine-tune |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | Contexto largo (fine-tune de contexto largo) | BF16 | No disponible en la informacion | Drafter, no modelo generativo objetivo |

## Limitaciones y advertencias

- Bucle de repeticion: los objetivos Qwen4-35B-A3B pueden entrar en un bucle de repeticion dentro del bloque de razonamiento en sesiones agenticas largas que reinyectan razonamientos previos en el historial. Esta documentado como comportamiento del modelo objetivo (no del drafter) y se mitiga con un presupuesto de tokens think, `presence_penalty` de 1,0 a 1,5, evitar temperatura 0 en sesiones agenticas y limitar `max_tokens` por turno. Estas pruebas no reprodujeron el bucle, pero no se volvio a probar el disparador de historial reinyectado.
- El paquete no se probo con un `splash serve` standalone en el momento de la publicacion; el soporte de la familia se apoya en la tabla de familias de Splash 1.7.6 y en la verificacion con el paquete de LM Studio.
- El paquete de Splash de LM Studio ha mostrado traducciones erroneas de las peticiones de esfuerzo de razonamiento (observado el 2026-12-09).
- No se debe usar una copia parcheada del drafter: ralentiza los ciclos draft/verify ~47%.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de la etiqueta del nombre.
- Idioma: solo ingles segun los tags; no hay datos de evaluacion multilingue.
- Riesgo de alucinacion: no se dan evaluaciones ni tasas; el modelo es un fine-tune conversacional y de codigo sin datos publicados de fiabilidad factual.
- Contexto maximo no disponible en la informacion proporcionada.
- Uso comercial: la licencia Apache-2.0 lo permite, con atribucion a Migel Tissera (fine-tune), Qwen (modelo base), mlx-vlm (herramientas de conversion) y RadixArk / Inco AI (drafter DFlash2). Verificar siempre la licencia de los modelos base y del drafter por separado.
- No hay VRAM ni despliegue fuera de Apple Silicon documentados; no asumir funcionamiento en GPU NVIDIA sin validacion propria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Tess-4.5-Qwen4-35B-A3B-Splash
- Modelo fuente del fine-tune: https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B
- Hermano MLX (mismos pesos, sin empaquetar): https://huggingface.co/Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit
- Drafter DFlash2 de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Splash (Inco AI): https://github.com/incoai/splash
- Incidencias relacionadas con bucles de repeticion: incoai/splash #1050 y #326 (referenciadas en la model card)
