# litert-community/NVIDIA-Nemotron-Labs-Dory2.0-4B

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de generacion de texto de 4.000 millones de parametros desarrollado por NVIDIA Labs, publicado en formato BF16 y redistribuido por la comunidad litert-community como una version cuantizada a int4 para el runtime LiteRT-LM de Google. El modelo resuelve tareas de generacion de texto y razonamiento en ingles con un modo de pensamiento ("thinking") activado por defecto, que puede desactivarse mediante un interruptor de control.

La version empaquetada en este repositorio ocupa 2,3 GB y esta disenada para ejecutarse en GPU de Apple Silicon (con backend GPU por defecto en macOS) y en CPU en Linux, lo que la hace adecuada para inferencia local en dispositivos de consumo. La arquitectura subyacente es un transformer de 4B parametros con una innovacion destacable: el archivo ejecuta las capas intermedias del modelo dos veces por cada token, una tecnica de computo recurrente que NVIDIA recomienda como configuracion inicial.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de razonamiento de NVIDIA en hardware de consumo sin GPU dedicada, con contexto de 4.096 tokens en el runtime LiteRT-LM, mientras que la version original de NVIDIA soporta hasta 256K tokens mediante vLLM en GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (capas intermedias ejecutadas dos veces por token) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en LiteRT-LM; hasta 256K en la version original con vLLM |
| Tipos de cuantizacion | int4 (version LiteRT-LM); BF16 en el modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | litertlm (LiteRT-LM); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4.000 millones de parametros de NVIDIA Labs, del que no se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica documentada en esta version es la ejecucion repetida de las capas intermedias: el archivo LiteRT-LM ejecuta las capas centrales del modelo dos veces por cada token, configuracion que NVIDIA recomienda como punto de partida.

La version redistribuida por litert-community es una cuantizacion int4 del modelo BF16 original, empaquetada con el manifiesto de LiteRT-LM (schema 0.1.6). El runtime aplica por defecto top_k=1 (decodificacion greedy) y un limite de 4.096 tokens por conversacion, que incluye la pregunta, el pensamiento y la respuesta. NVIDIA recomienda sampling con temperatura 1.0 y top-p 0.95, aunque esta configuracion no se ha probado con este archivo.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("thinking") activado por defecto y desactivable mediante interruptor.
- Razonamiento matematico basico y resolucion de problemas aritmeticos (el ejemplo de la model card resuelve un calculo de duracion de viaje).
- Soporte de conversaciones multi-turno mediante llamadas repetidas a `send_message_stream` dentro del mismo bloque de contexto.
- Soporte de tool calling / function calling: se pueden pasar funciones de Python a `create_conversation`.
- Capacidad de agentes y razonamiento multi-paso a traves del modo de pensamiento, con presupuesto de tokens configurable (por defecto 1.024 tokens de pensamiento en el ejemplo).
- Capacidades multilingues: solo ingles.
- Vision: no soportada.
- Audio: no soportada.

## Casos de uso

- **Asistente local en Mac Apple Silicon**: el modelo se ejecuta en la GPU de un Mac con backend GPU por defecto, con un uso de memoria de 3,5 GB en un Apple M5 Max. Es adecuado para asistentes de escritorio que no envian datos a la nube.
- **Inferencia en movil Android**: la model card documenta ejecucion correcta con el programa C++ `litert_lm_advanced_main` en GPU de Galaxy S26 (Snapdragon SM8850) y Pixel 9 Pro, lo que permite integrar un asistente de texto en aplicaciones Android.
- **Resolucion de problemas aritmeticos y de logica**: el modo de pensamiento permite descomponer problemas en pasos intermedios antes de dar la respuesta, como demuestra el ejemplo del calculo de duracion de un viaje.
- **Chatbots de atencion al cliente en ingles**: el soporte de conversaciones multi-turno y tool calling permite gestionar dialogos con acceso a funciones externas, aunque limitado a 4.096 tokens por conversacion en LiteRT-LM.
- **Pipelines de agentes con herramientas**: la posibilidad de pasar funciones de Python a `create_conversation` permite construir agentes que invocan APIs o funciones locales en un entorno de escritorio o servidor Linux con CPU.
- **Prototipado y evaluacion de modelos de razonamiento en local**: al ser un archivo de 2,3 GB ejecutable con `litert-lm==0.21.0` y Python 3.11+, sirve para probar tecnicas de razonamiento con presupuesto de tokens de pensamiento sin necesidad de GPU NVIDIA.
- **Despliegue en servidores Linux sin GPU**: el backend CPU esta soportado en Linux x86-64, lo que permite ejecutar el modelo en entornos sin acelerador dedicado, aunque con latencias mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son mediciones de inferencia en un Apple M5 Max con 64 GB: lectura de un prompt de 1.024 tokens a 1.350 tokens por segundo, generacion de respuesta a 111,8 tokens por segundo y uso de memoria de 3,5 GB. La model card indica que la velocidad aun se esta ajustando.

## Requisitos de hardware

- **VRAM / memoria estimada**: 3,5 GB de memoria en Apple M5 Max con el archivo int4 de 2,3 GB.
- **GPU recomendadas**: Apple M5 Max (64 GB) con backend GPU en macOS; GPU de Galaxy S26 (Snapdragon SM8850) y Pixel 9 Pro documentadas para ejecucion con `litert_lm_advanced_main`.
- **CPU**: Linux x86-64 soportado con backend CPU (la model card advierte que puede tardar varios minutos).
- **Consumer GPU**: si, en Apple Silicon; no se han probado otras Mac, otras telefonos, GPU Linux ni Windows.
- **Opciones de despliegue**: LiteRT-LM 0.21.0 (runtime principal, con backends GPU y CPU); la version original BF16 de NVIDIA soporta vLLM en GPU NVIDIA con contexto de hasta 256K tokens.
- **Latencia y throughput**: 1.350 tokens/s de lectura de prompt y 111,8 tokens/s de generacion en Apple M5 Max (GPU).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, del que esta version es una cuantizacion int4 para LiteRT-LM.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B (LiteRT-LM int4) | 4B | 4.096 (LiteRT-LM) | openmdw-1.1 | litertlm |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | hasta 256K (vLLM) | openmdw-1.1 | BF16 |

## Limitaciones y advertencias

- **Solo ingles**: el modelo no soporta otros idiomas segun la model card.
- **Contexto reducido en LiteRT-LM**: 4.096 tokens compartidos entre pregunta, pensamiento y respuesta; para textos mas largos hay que usar la version original de NVIDIA con vLLM.
- **Riesgo de alucinacion**: no se documentan evaluaciones de fidelidad; el modo de pensamiento puede consumir hasta 1.024 tokens antes de responder, lo que reduce el espacio disponible para la respuesta.
- **Cortes de pensamiento**: LiteRT-LM no indica cuando corta un pensamiento, por lo que el conteo de tokens puede ser impreciso.
- **Sampling no probado**: la configuracion recomendada por NVIDIA (temperatura 1.0, top-p 0.95) no se ha probado con este archivo; el runtime usa top_k=1 por defecto.
- **Cobertura de plataformas limitada**: solo se ha probado en Apple M5 Max (macOS), CPU Linux x86-64 y dos telefonos Android; no se han probado otras Mac, GPU Linux ni Windows.
- **Cache de GPU desactivada**: el ejemplo recomienda `cache_dir=":nocache"` porque la reutilizacion de cache no se ha probado en Mac.
- **Licencia**: openmdw-1.1; es necesario revisar los terminos en https://openmdw.ai/license/1-1/ para uso comercial.
- **Sin benchmarks publicados**: no hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-Labs-Dory2.0-4B
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
