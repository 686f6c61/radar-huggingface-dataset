# litert-community/KLM-1.6-Chat

## Resumen

KLM-1.6-Chat es un modelo de chat de 99 millones de parametros desarrollado por MinimaLabs, distribuido en este repositorio como un artefacto optimizado para LiteRT-LM, el runtime de inferencia on-device de Google AI Edge. El modelo original combina capas de Gated DeltaNet-2 (un mecanismo de estado recurrente) con atencion clasica, una arquitectura hibrida pensada para reducir el coste computacional en dispositivos con recursos limitados. Esta publicacion concreta no es un release de MinimaLabs, sino una conversion del modelo base a un unico fichero `KLM-1.6-Chat_int8.litertlm` de 111 MB, con pesos en int8 y activaciones en float32.

La relevancia de esta ficha reside en su caracter practico: demuestra la viabilidad de ejecutar un modelo de chat cuantizado en la CPU de un telefono de gama media-alta (Pixel 8a) con velocidades de decodificacion de aproximadamente 66 tokens por segundo y un time to first token de alrededor de 1,5 segundos. El contexto del fichero convertido se reduce a 4.096 tokens, frente a los 32.768 del modelo original, una limitacion importante para integraciones en produccion.

El modelo esta pensado exclusivamente para ingles, se distribuye bajo licencia Apache 2.0 y su uso previsto es la generacion de texto conversacional en escenarios on-device donde la privacidad y la ausencia de red son requisitos. No se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet-2 (estado recurrente) + atencion |
| Parametros totales | 99 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el fichero LiteRT-LM (32.768 en el modelo original) |
| Tipos de cuantizacion | int8 en pesos, float32 en activaciones |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (fichero unico de 111.163.776 bytes) |
| Tamano del repositorio | 0,1 GB |
| Runtime | LiteRT-LM 0.20.1 (requiere Python 3.10 o superior) |
| Backend verificado | CPU (el backend GPU fallo en Pixel 8a) |

## Arquitectura y entrenamiento

El modelo base de MinimaLabs emplea una arquitectura hibrida que intercala capas de Gated DeltaNet-2 con capas de atencion tradicional. Gated DeltaNet-2 es un mecanismo de estado recurrente con compuertas que permite mantener informacion a lo largo de la secuencia sin el coste cuadratico de la atencion completa, lo que explica que un modelo de 99 millones de parametros pueda sostener un contexto original de 32.768 tokens. Esta mezcla es la que hace viable la inferencia en CPU de movil con latencias aceptables.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del artefacto LiteRT-LM se centra en el proceso de conversion y validacion, no en el entrenamiento. La conversion a int8 se realizo a partir de la revision `8fb7672a` del modelo original, con una receta documentada en el repositorio `john-rocky/hf-to-litertlm` (seccion "KLM-1.6-Chat"). El chat template original se modifico en dos aspectos: para que LiteRT-LM pueda renderizarlo, y para que al escribir el historial descarte bloques de razonamiento cerrados de cada mensaje del asistente.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activado por defecto (la respuesta comienza con razonamiento que termina en etiquetas think; se puede desactivar con `--thinking false`).
- Respuesta a preguntas factuales simples (el ejemplo verificado responde correctamente a "cual es la capital de Francia").
- Conversacion multi-turno con memoria de contexto dentro de la ventana de 4.096 tokens (verificado en un chat de tres turnos donde el modelo recuerda el nombre del usuario).
- Decodificacion greedy disponible mediante `--top-k 1`; por defecto muestrea con top-p 0.9, temperatura 0.7 y top-k 50.
- Ejecucion on-device en CPU sin conexion a red.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones moviles Android: el fichero de 111 MB y las velocidades medidas en Pixel 8a (66 tokens/s de decodificacion, 1,5 s hasta el primer token) permiten integrar un chat funcional sin depender de servicios en la nube ni enviar datos del usuario a servidores externos.
- Clasificacion y respuesta a preguntas factuales en local: el modelo responde correctamente a preguntas cortas y directas, lo que lo hace util para asistentes de FAQ o help desks internos donde las respuestas son breves y verificables.
- Procesamiento de texto con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es adecuado para aplicaciones sanitarias, legales o financieras donde el texto del usuario no puede salir del terminal.
- Prototipado rapido de interfaces de chat: el comando `litert-lm run --from-huggingface-repo` permite probar el modelo en un Mac M4 Max o en un telefono sin infraestructura de servidores, lo que acelera la validacion de ideas antes de invertir en modelos mayores.
- Educacion y demostraciones de IA on-device: sirve como ejemplo didactico de un modelo hibrido recurrente-atencion cuantizado a int8, con una receta de conversion reproducible publicada.
- Sustitucion de modelos mayores en tareas de generacion de texto corto: para resumenes de una o dos frases, reescritura de mensajes o generacion de titulares, el coste computacional de 99 millones de parametros es drasticamente inferior al de modelos de miles de millones, siempre que la tarea encaje en la ventana de 4.096 tokens.
- Filtrado y preprocesado de texto en pipelines de datos: el modelo puede ejecutarse en CPU de portatil o movil para tareas de normalizacion o etiquetado ligero antes de enviar datos a modelos mayores.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar. Si aporta mediciones de velocidad de inferencia en hardware concreto y una validacion cualitativa de calidad.

| Metrica | Pixel 8a (CPU, 4 hilos) |
|---|---|
| Prefill (tokens/s) | 673,49 – 710,38 |
| Decodificacion (tokens/s) | 66,31 – 66,70 |
| Time to first token (s) | 1,46 – 1,54 |

Condiciones de la medicion: Android 16, LiteRT-LM 0.20.1, `litert_lm_advanced_main` con `--backend=cpu --num_cpu_threads=4 --use_session=true --benchmark_prefill_tokens=1024 --benchmark_decode_tokens=256 --max_num_tokens=2048 --max_output_tokens=2048 --async=false --num_iterations=1`. Cada rango abarca tres procesos.

Comprobacion de calidad: sobre 8 preguntas cortas con decodificacion greedy en CPU, el modelo int8 respondio correctamente 6 y el modelo original en float32 respondio 5. Una compilacion float32 del mismo grafo reprodujo la respuesta final del modelo original caracter por caracter en las 8, lo que atribuye las diferencias a la cuantizacion int8.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero ocupa 111 MB en disco; en ejecucion en CPU el consumo de memoria es modesto (por debajo de 1 GB en la configuracion probada), aunque no se publica una cifra exacta.
- GPU recomendadas: no se documenta una GPU compatible. En Pixel 8a el backend GPU fallo al crear el motor con el error `Failed to modify graph with delegate`; la model card indica usar `--backend cpu`.
- Compatibilidad con GPU de consumo: no verificada. El modelo se probo en la CPU de un Pixel 8a y en la CPU de un Mac M4 Max.
- Opciones de despliegue: LiteRT-LM 0.20.1 o superior (Python 3.10+), mediante el comando `litert-lm run`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 673–710 tokens/s de prefill, 66 tokens/s de decodificacion y 1,46–1,54 s hasta el primer token en Pixel 8a con 4 hilos de CPU.
- Nota operativa: en scripts hay que anadir `< /dev/null` al comando, porque `litert-lm run` lee stdin hasta el final cuando no es un terminal y un pipe abierto bloquea la ejecucion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria (modelos de chat de aproximadamente 100 millones de parametros para on-device). La siguiente tabla recoge unicamente los datos verificables del modelo y deja constancia de la ausencia de datos comparativos.

| Modelo | Parametros | Contexto | Licencia | Formato on-device | Rendimiento publicado |
|---|---|---|---|---|---|
| KLM-1.6-Chat (LiteRT-LM int8) | 99 M | 4.096 (32.768 en original) | Apache 2.0 | `.litertlm` | 66 tok/s decodificacion en Pixel 8a |
| Modelos comparables de ~100 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto reducida a 4.096 tokens en el fichero LiteRT-LM, frente a los 32.768 del modelo original. El prompt, los tokens que anade el chat template y la respuesta deben caber juntos en ese limite.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de 99 millones de parametros: la validacion cualitativa con 8 preguntas es insuficiente para garantizar fiabilidad factual en produccion.
- La cuantizacion int8 introduce diferencias respecto al modelo original: respondio correctamente 6 de 8 preguntas frente a 5 del float32 original, pero una compilacion float32 del mismo grafo igualo al original en las 8, lo que confirma que las divergencias provienen de la cuantizacion.
- El backend GPU no funciona en Pixel 8a con LiteRT-LM 0.20.1; hay que usar CPU.
- Gestion de estado recurrente: LiteRT-LM 0.20.0 y 0.20.1 inician cada conversacion nueva sobre un motor con estado a cero (PR #4347). Con versiones anteriores, una conversacion iniciada sobre un motor que ya sirvio otra continua desde el estado de la anterior; en esas versiones hay que crear un motor nuevo por conversacion. El retroceso a un punto intermedio de la conversacion (`Conversation.clone()`) no esta cubierto por ese cambio (issue #3165).
- Descargas interrumpidas sin error quedan en la cache (`~/.litert-lm/cache/huggingface/litert-community/KLM-1.6-Chat/`) y se reutilizan en ejecuciones posteriores; la CLI 0.20.1 no compara el tamano descargado con el esperado. Ante errores de bus o `too large for file size`, hay que borrar el fichero de la cache y reintentar.
- El chat template modificado descarta bloques de razonamiento cerrados de cada mensaje del asistente al construir el historial, incluido el que sigue al ultimo mensaje del usuario, donde el template original lo conserva. Esto puede alterar el comportamiento en conversaciones multi-turno respecto al modelo original.
- Este fichero no es un release de MinimaLabs; es una conversion de la comunidad. Para uso en produccion conviene evaluar tambien el modelo original y su model card.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el reconocimiento a MinimaLabs como autor del modelo.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/litert-community/KLM-1.6-Chat
- Modelo original en Hugging Face: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Revision del modelo original usada en la conversion: https://huggingface.co/MinimaLabs/KLM-1.6-Chat/tree/8fb7672abf4334913d92627c1bd2b568e0c7e5c1
- Licencia del modelo original: https://huggingface.co/MinimaLabs/KLM-1.6-Chat/blob/main/LICENSE
- Receta de conversion (REPRODUCE.md, seccion "KLM-1.6-Chat"): https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- PR #4347 de LiteRT-LM (estado recurrente a cero por conversacion): https://github.com/google-ai-edge/LiteRT-LM/pull/4347
- Issue #3165 de LiteRT-LM (clone de conversacion): https://github.com/google-ai-edge/LiteRT-LM/issues/3165
