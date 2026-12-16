# litert-community/granite-3.0-1b-a400m-instruct

## Resumen

`litert-community/granite-3.0-1b-a400m-instruct` es la conversion al formato LiteRT-LM (`.litertlm`) del modelo `ibm-granite/granite-3.0-1b-a400m-instruct` de IBM, publicada por la comunidad `litert-community` para el runtime LiteRT-LM de Google. Se trata de un transformer decoder-only de tipo mixture-of-experts (MoE) disperso con 24 capas, 32 expertos por capa y 1,3B parametros totales (400M activos por token en la definicion original de IBM), empaquetado en un unico fichero int8 de 1,37 GB pensado para inferencia on-device en movil, portatil y edge.

La relevancia de esta ficha radica en que documenta una conversion concreta con decisiones tecnicas poco habituales: el export usa la ruta `litert_moe_sequential` de litert-torch, que evalua los 32 expertos de cada capa para cada token en lugar de solo los 8 del top-k, con lo que el coste computacional por token equivale al de los 1,33B parametros completos y no a los 400M activos. Ademas, el fichero declara activaciones fp32 en GPU porque el runtime LiteRT-LM 0.18.0 rechaza el operador `moe` disperso con activacion SiLU y porque las activaciones fp16 degradan la precision (28-29 frente a 35 en GSM8K n=100).

El modelo base fue publicado por IBM en octubre de 2024, con licencia Apache 2.0, contexto de 4096 tokens (2048 en este fichero) y soporte declarado para doce idiomas. Esta conversion esta orientada a despliegue local en dispositivos con GPU integrada o CPU movil, y se ha medido en un Mac Studio M4 Max, un Galaxy S26 y un Pixel 8a.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts disperso (24 capas, hidden size 1024, 16 cabezas de atencion y 8 KV heads, 32 expertos por capa con SwiGLU y hidden size 512) |
| Parametros totales | 1.334.628.352 (bf16, segun el conteo del Hub); 1,3B en la tabla de IBM |
| Parametros activos | 400M por token en la definicion original de IBM (8 de 32 expertos); en este fichero se computan los 32 expertos por token, por lo que el coste efectivo es el de 1,33B |
| Longitud de contexto | 4096 tokens en el modelo base; 2048 en este fichero |
| Tipos de cuantizacion | int8 dinamico en capas lineales con activaciones float; fp32 declarado para activaciones en GPU (`prefer_activation_type` fp32) |
| Idiomas soportados | Doce idiomas segun IBM (de ingles a chino); no se detalla la lista completa en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), un unico fichero int8 de 1.372.769.280 bytes (1,37 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con atencion multi-cabeza agrupada (16 cabezas de atencion y 8 KV heads) y un bloque MoE por capa con 32 expertos SwiGLU de hidden size 512, de los que se seleccionan 8 por token. El vocabulario es de 49.155 tokens con embeddings atados. IBM lo describe como un modelo de 1B finetuneado desde `granite-3.0-1B-A400M-Base` sobre datasets de instrucciones de codigo abierto con licencias permisivas y datos sinteticos internos, mediante supervised finetuning, alineamiento por refuerzo y model merging, con publicacion en octubre de 2024.

La conversion a LiteRT-LM introduce dos cambios tecnicos relevantes. Primero, descarta la ruta `litert_moe` dispersa de litert-torch porque esta implementa los expertos con GELU-tanh mientras el modelo usa SiLU, y porque LiteRT-LM 0.18.0 rechaza en GPU el operador `moe` que genera (`moe only supports activation='gelu'.`). En su lugar emplea `litert_moe_sequential`, que evalua los 32 expertos por capa y asigna peso de encaminamiento cero a los 24 expertos fuera del top-8 del token. Segundo, fusiona los 32 FC de expertos de cada capa en dos FC, lo que reduce el numero de operadores sin alterar la semantica. La conversion se realizo con litert-torch en el commit 0d3869c y se probo con litert-lm 0.18.0.

## Capacidades

- Generacion de texto autoregresiva con modo instruct (plantilla de chat del modelo base, sin turno de sistema en la plantilla usada en las pruebas).
- Razonamiento paso a paso y resolucion de problemas matematicos basicos (GSM8K, con precision moderada y sin formato `####` consistente).
- Generacion de codigo y tareas de instrucciones generales heredadas del finetune instruct de Granite 3.0.
- Capacidades multilingues segun IBM (doce idiomas, de ingles a chino); el grado real de calidad por idioma no esta documentado en la informacion disponible.
- Ejecucion on-device en el runtime LiteRT-LM, con backend WebGPU en GPU y ejecucion en CPU con uno o varios hilos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Muestreo configurable en el runtime (`--top-k 1` para greedy); el fichero no define sampler propio y `litert_lm_advanced_main` aplica su sampler por defecto.

## Casos de uso

- Asistente conversacional offline en movil: el fichero de 1,37 GB cabe en el almacenamiento de un smartphone moderno y se ejecuta con LiteRT-LM en GPU o CPU; en un Galaxy S26 completa 1024 tokens de prefill mas 256 de decodificacion en 12,25-12,35 s en GPU y 13,57-14,12 s en CPU, lo que permite respuestas interactivas sin conexion.
- Clasificacion y resumen de texto en el dispositivo: con contexto de 2048 tokens en este fichero, el modelo puede resumir correos, noticias o notas de voz transcritas localmente sin enviar datos a la nube, lo que simplifica el cumplimiento de privacidad.
- Prototipado rapido de aplicaciones edge en Android y escritorio: al estar en formato `.litertlm`, se integra directamente con el runtime LiteRT-LM y con `litert_lm_advanced_main`, lo que reduce el trabajo de conversion y permite validar ideas en un Mac o en un telefono antes de invertir en un modelo mayor.
- Evaluacion de modelos MoE en hardware de consumo: sirve como banco de pruebas para medir el coste real de evaluar los 32 expertos por token frente a la ruta dispersa, y para estudiar el efecto de fp16 frente a fp32 en las activaciones GPU (28-29 frente a 35 en GSM8K n=100).
- Generacion de codigo asistida en entornos sin red: el modelo base esta finetuneado con datos de instrucciones y codigo, por lo que puede autocompletar o explicar fragmentos en un IDE local; la calidad es limitada por el tamano y no se recomienda para tareas complejas de ingenieria.
- Razonamiento matematico de apoyo en aplicaciones educativas: resuelve problemas aritmeticos de varios pasos con precision cercana al 35 % en GSM8K (n=100) en este fichero, suficiente para ejercicios guiados con verificacion posterior, no para evaluacion automatica.
- Inferencia en portatiles sin GPU dedicada: en CPU de un Mac Studio M4 Max decodifica a 53,0-53,1 tok/s y completa la prueba de 1024+256 tokens en 6,48-6,49 s, lo que permite usar el modelo como asistente local en equipos de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card incluye unicamente una evaluacion propia de GSM8K con 100 preguntas (test 0-99), instruccion paso a paso, greedy (top-k 1), maximo 1024 tokens de salida y un proceso nuevo por pregunta:

| Configuracion | GSM8K (n=100) |
|---|---|
| bf16 de referencia (transformers, MPS) | 34 |
| Este fichero, GPU de Mac M4 Max (activaciones fp32) | 35 / 35 / 35 |
| Mismos pesos, GPU de Mac con activaciones fp16 por defecto | 28 / 29 / 29 |
| Mismos pesos, CPU de Mac | 39 / 35 |

Notas de la evaluacion: el modelo no escribio la linea `####` en ninguna de las 100 respuestas en ninguna configuracion, por lo que la puntuacion se calculo con la ultima cifra tras "answer", "total" o "result" con "is", ":" o "=", o la ultima cifra de la respuesta. Las puntuaciones solo son comparables dentro de esta tabla. El model-index del README de IBM (entrada `granite-3.0-2b-instruct`) lista GSM8K 26,31 con un setup no especificado.

Tiempos medidos para 1024 tokens de prefill mas 256 tokens decodificados a contexto 2048:

| Segundos | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| GPU | 2,06 y 2,07 (dos ejecuciones) | 12,25, 12,35 y 12,34 (tres ejecuciones, reloj GPU reducido por calor) | 28,24 y 28,40 (dos ejecuciones) |
| CPU | 6,48 y 6,49 (dos ejecuciones) | 14,12 y 13,57 (dos ejecuciones) | 26,59 y 29,15 (dos ejecuciones) |

Velocidad de decodificacion en Mac Studio M4 Max: 146,2-146,5 tok/s en GPU y 53,0-53,1 tok/s en CPU. En el Galaxy S26 la GPU fue mas rapida que la CPU en todas las ejecuciones; en el Pixel 8a la CPU fue un 1,6 % mas rapida de media. Prueba de correccion de 8 preguntas: 8/8 en GPU y CPU de Mac y 8/8 en bf16; en los telefonos, 8/8 en GPU y 7/8 en CPU (la respuesta de rima en CPU no contiene "blue"). Los primeros ocho tokens coinciden con la respuesta greedy de bf16 en 8 de 8 en GPU y 7 de 8 en CPU.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 1,37 GB en int8; con activaciones fp32 declaradas y contexto 2048, el pico de memoria en GPU se situa en torno a 2-2,5 GB, aunque no se publica una cifra exacta.
- GPU de escritorio: funciona en Apple M4 Max con backend Metal/WebGPU (1.365 de 1.365 nodos en las firmas de prefill y 1.266 de 1.266 en decode ejecutados en WebGPU, una particion cada uno). No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de movil: probado en Galaxy S26 y Pixel 8a con LiteRT-LM 0.18.0; el Galaxy S26 completa la prueba de prefill+decode en 12,25-12,35 s en GPU y 13,57-14,12 s en CPU.
- Cabe en GPU de consumo y en telefonos de gama alta; el tamano de 1,37 GB lo hace apto para dispositivos con 4 GB o mas de RAM libre.
- Opciones de despliegue: runtime LiteRT-LM (CLI `litert-lm run`, `litert_lm_advanced_main` y API Python de litert-lm 0.18.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es especifico de LiteRT-LM.
- Latencia y throughput: Mac M4 Max 146,2-146,5 tok/s en GPU y 53,0-53,1 tok/s en CPU; Galaxy S26 y Pixel 8a con tiempos de prefill+decode de 12-14 s y 26-29 s respectivamente.
- Nota de estabilidad: en la tercera pasada fp16 en Mac GPU, un proceso registro un error de validacion de WebGPU; reejecutado en un proceso nuevo, la pregunta se respondio correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `litert-community/granite-3.0-1b-a400m-instruct` (esta ficha) | 1,33B totales, 400M activos nominales (32 expertos evaluados por token en este fichero) | 2048 en este fichero (4096 en el base) | LiteRT-LM (`.litertlm`), 1,37 GB int8 | Apache 2.0 | GSM8K n=100: 35 (GPU fp32), 39/35 (CPU Mac); 146 tok/s en M4 Max GPU |
| `ibm-granite/granite-3.0-1b-a400m-instruct` | 1,33B totales, 400M activos | 4096 | safetensors bf16, transformers | Apache 2.0 | Referencia bf16: GSM8K n=100 = 34; ruta MoE dispersa real |
| `ibm-granite/granite-3.0-2b-instruct` | ~2B | no disponible en la informacion proporcionada | safetensors, transformers | Apache 2.0 | El model-index de IBM cita GSM8K 26,31 con setup no especificado |
| Otros modelos on-device de tamano similar (p. ej. Gemma 2B, Phi-3 mini) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita a los modelos de la familia Granite 3.0 citados en la model card; no se han proporcionado datos de benchmarks ni de rendimiento de alternativas fuera de esa familia.

## Limitaciones y advertencias

- Precision matematica limitada: GSM8K n=100 se situa en 34-39 segun configuracion, y el modelo no respeta el formato de respuesta solicitado (`####`) en ninguna de las 100 respuestas.
- Sensibilidad a la precision de activaciones: usar fp16 en GPU en lugar de fp32 reduce la puntuacion de 35 a 28-29 en GSM8K n=100, con cambios de veredicto en 23-25 preguntas entre pasadas.
- El fichero evalua los 32 expertos por token en lugar de los 8 del top-k, por lo que el coste real de inferencia es el de 1,33B parametros y no el de 400M activos; el rendimiento en tok/s refleja ese coste.
- Contexto reducido a 2048 tokens en este fichero frente a los 4096 del modelo base, lo que limita tareas de documentos largos.
- El modelo base esta finetuneado sobre datos de instrucciones y sinteticos; no se documentan evaluaciones de sesgo, toxicidad ni robustez en la informacion disponible.
- Riesgo de alucinacion propio de un modelo de 1B con alineamiento por refuerzo; no se han publicado tasas de alucinacion.
- La lista de doce idiomas de IBM no se detalla en la informacion disponible y no hay evaluaciones por idioma; el rendimiento fuera del ingles no esta verificado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento si se redistribuye.
- Dependencia de un runtime especifico: el formato `.litertlm` solo se carga con LiteRT-LM, y la version 0.18.0 presenta limitaciones conocidas en GPU (rechazo del operador `moe` disperso con SiLU, error de validacion WebGPU observado en una pasada fp16).
- En el Pixel 8a la CPU fue marginalmente mas rapida que la GPU (1,6 % de media) y una de las ejecuciones GPU fue mas lenta que ambas de CPU; el rendimiento en movil varia con la gestion termica.
- El fichero no define sampler propio; el comportamiento por defecto depende de `litert_lm_advanced_main`, lo que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/granite-3.0-1b-a400m-instruct
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-1b-a400m-instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de verificacion de calidad usado en la model card: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
- Repositorio de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
