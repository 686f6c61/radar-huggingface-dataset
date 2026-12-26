# litert-community/granite-4.0-micro

## Resumen

Granite-4.0-Micro en formato LiteRT-LM es la conversion del modelo instructivo dense de IBM, `ibm-granite/granite-4.0-micro`, al formato `.litertlm` del runtime LiteRT-LM de Google AI Edge para ejecucion on-device. El modelo base tiene 3.402.836.480 parametros, 40 capas, hidden size 2560 y una ventana de contexto de 128.000 tokens en su version original (recortada a 4096 en estos ficheros), y esta orientado a asistentes y agentes que hacen uso de herramientas.

La relevancia practica de esta publicacion reside en que ofrecen dos ficheros cuantizados listos para ejecutar en CPU y GPU de Android, macOS y Linux: uno en int8 dinamico (3,77 GB) y otro en int4 blockwise-32 con OCTAV (2,20 GB, un 41,6 % mas pequeno). El runtime elegido permite delegar los grafos del decodificador en el acelerador OpenCL de telefonos Android y en la GPU de chips Apple, reduciendo el tiempo de inferencia frente a la ejecucion en CPU.

El repo lo mantiene la comunidad `litert-community`, no IBM, y la licencia declarada es Apache 2.0. Los artefactos miden 22,3 GB en total en el repositorio, aunque los ficheros descargables pesan considerablemente menos. Se han publicado mediciones de GSM8K, tiempos de prefill y decodificacion, y advertencias explicitas sobre un posible fallo de cuantizacion en prompts largos sobre GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only dense (GQA, RoPE, SwiGLU, RMSNorm); 40 capas, hidden size 2560, 40 cabezas de atencion y 8 cabezas KV, vocabulario de 100.352 tokens con embeddings atados |
| Parametros totales | 3.402.836.480 |
| Parametros activos | No aplica (modelo dense; publicado bajo la clase hybrid-MoE con 40 capas y sin expertos) |
| Longitud de contexto | 128.000 tokens en el modelo original; 4.096 en los ficheros LiteRT-LM |
| Tipos de cuantizacion | int8 dinamico en lineales con activaciones float (embedding en seccion propia); int4 blockwise-32 + OCTAV en lineales con embedding int8; perfil bf16 como referencia |
| Idiomas soportados | Doce idiomas segun IBM (del ingles al chino); en la model card de esta conversion no se enumeran |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base original en safetensors |

Ficheros publicados:

| Fichero | Receta | Tamano | sha256 |
|---|---|---|---|
| `granite-4.0-micro_int8.litertlm` | int8 dinamico, activaciones float, grafo GPU-composite | 3,77 GB | `ba910ba515525841480ad160a7977424e997c9c059b0e0f7b0d3077b6916df54` |
| `granite-4.0-micro_int4.litertlm` | int4 blockwise-32 + OCTAV, embedding int8, grafo GPU-composite | 2,20 GB | `511d1c8ac5b5ecbafc12993d9a515986c48ec18fcf6782e863feb19a58daf968` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only dense con Grouped Query Attention (40 cabezas de atencion, 8 de KV), embeddings rotatorios, activacion SwiGLU y RMSNorm. IBM lo presenta como un modelo instruct de 3.000 millones de parametros con contexto largo, afinado a partir de Granite-4.0-Micro-Base, con mejoras en seguimiento de instrucciones y en tool calling para asistentes y agentes. El checkpoint se publico originalmente bajo la clase hybrid-MoE con 40 capas de atencion y cero expertos; para la exportacion se reescribio a la clase Granite estandar sin modificar los pesos.

El proceso de conversion a LiteRT-LM ha supuesto dos cambios principales: cuantizacion de la tabla de embeddings en una seccion independiente y generacion de un grafo GPU-composite para los lineales. El fichero int8 anadio el grafo composite el 16 de octubre de 2026 conservando los pesos del 13 de octubre; el fichero int4 se reexporto el 14 de diciembre de 2026. No se detalla en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat y conversaciones de varios turnos.
- Seguimiento de instrucciones (instruct model), con mejoras declaradas por IBM en esta tarea.
- Tool calling / function calling y uso orientado a agentes.
- Razonamiento con cadenas de pasos: la evaluacion de GSM8K usa instrucciones step-by-step.
- Capacidad multilingue limitada a doce idiomas declarados por IBM (ingles, chino y otros).
- Ejecucion on-device en Android (CPU y GPU via OpenCL), macOS (GPU Metal) y Linux/CPU.
- Delegacion completa de las 7 firmas del decodificador al acelerador OpenCL en Pixel 8a y Galaxy S26.
- Ventana de contexto operativa de 4.096 tokens en estos ficheros.

## Casos de uso

- Asistente de voz o texto en aplicacion movil Android: con 2,20-3,77 GB de fichero y contexto de 4.096 tokens, el modelo cabe en la memoria de un telefono de gama alta y responde localmente sin envio de datos a la nube; las pruebas sobre Pixel 8a y Galaxy S26 validan ejecucion en CPU y GPU.
- Agente corto con llamadas a herramientas en el dispositivo: el modelo soporta tool calling, por lo que puede orquestar acciones como consultar contactos, fijar recordatorios o lanzar busquedas locales sin salir del dispositivo.
- Automatizacion de tareas en escritorio macOS y Linux: el fichero int8 en CPU procesa 1024 tokens de prefill y 256 de decodificacion en 17,4 s sobre un M4 Max, adecuado para asistentes locales que no requieren baja latencia estricta.
- Procesado local de documentos cortos: resumen, extraccion de datos y clasificacion de hasta 4.096 tokens en entornos con requisitos de privacidad, como informes medicos o contractos, usando la version int8 en CPU para evitar los posibles fallos de cuantizacion en GPU con prompts largos.
- Generacion de codigo asistida en el editor: el modelo sigue instrucciones y puede autocompletar o explicar fragmentos dentro de herramientas ligeras en dispositivos sin GPU dedicada, delegando al CPU el fichero int8, algo mas rapido que int4 en esa ruta.
- Enseñanza e investigacion sobre despliegue on-device: el formato `.litertlm` y las mediciones publicadas permiten reproducir comparativas de latencia, throughput y calidad con el runtime LiteRT-LM, util para evaluar pipelines de IA de borde.
- Razonamiento matematematico basico en entornos desconectados: con un 84-90 sobre GSM8K dependiendo de la cuantizacion y del backend, es viable para ejercicios escolares y validacion de formulas simples sin conexion.

## Benchmarks y rendimiento

Metrica GSM8K (preguntas 0-99, paradigma greedy con instruccion step-by-step y linea final `#### <numero>`, proceso nuevo por pregunta, litert-lm 0.18.0):

| Variante y backend | GSM8K (n=100) |
|---|---|
| bf16 en transformers (MPS) | 86 |
| int8 en CPU | 84 |
| int8 en GPU | 90 |
| int4 en GPU | 84 |

La model card advierte de que estas cifras no son comparables con el 85,45 publicado por IBM (8-shot, protocolo distinto). IFEval-lite no se ejecuto para este modelo.

Latencia (prefill de 1024 tokens + 256 tokens decodificados con contexto 2048, segundos):

| Configuracion | Mac M4 Max | Galaxy S26 |
|---|---:|---:|
| int4 GPU | 3,04 | 16,70 |
| int8 GPU | 3,61 | 21,83 |
| int8 CPU | 17,30 | 42,25 |
| int4 CPU | 20,84 | 46,03 |

La model card indica ademas reducciones del 16-17 % en tiempo total con el grafo composite en GPU respecto a los ficheros del 13 de octubre de 2026, a cambio de un tiempo hasta el primer token mayor.

Pruebas de correccion: 8/8 en un test de 8 preguntas (int8 e int4 en CPU y GPU, y bf16 en transformers); 37/32/37 tokens de conteo del primer prompt frente a transformers; 3 conversaciones de tres turnos validadas en CPU y GPU.

## Requisitos de hardware

- VRAM/RAM de inferencia: 2,20 GB de peso para `granite-4.0-micro_int4.litertlm` y 3,77 GB para el int8; el runtime anade overhead de activaciones y soporte del grafo composite, no cuantificado en la informacion disponible.
- GPU recomendadas: chips Apple M4 Max (medido), GPU OpenCL de Android probada en Pixel 8a y Galaxy S26; no hay datos para RTX 4090, A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs integradas de Apple y GPUs moviles OpenCL de gama alta; para GPU dedicada de sobremesa no se han publicado mediciones.
- Opciones de despliegue: LiteRT-LM (libreria `litert-lm` 0.18.0, CLI `litert-lm run`), con exportacion previa desde safetensors o el checkpoint original.
- Latencia y throughput estimados: ver tabla de benchmarks; en Mac M4 Max con GPU el int4 completa el trabajo de 1024+256 tokens en 3,04 s y el int8 en CPU en 17,30 s. En Android, el int4 sobre GPU Galaxy S26 lo hace en 16,70 s y el int8 en CPU en 42,25 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-micro (LiteRT-LM, int4/int8) | 3,4B dense | 4.096 en estos ficheros | GSM8K 84-90 (protocolo propio) | Apache-2.0 | Ficheros `.litertlm` para runtime LiteRT-LM |
| ibm-granite/granite-4.0-micro (original) | 3,4B dense | 128.000 | GSM8K 85,45 con 8-shot | Apache-2.0 | safetensors en Hugging Face |
| litert-community/granite-4.1-3b | No disponible | No disponible | No disponible | No disponible (no figurado) | Fichero LiteRT-LM del mismo autor comunitario; la card explica por que no se midio en iOS |

La unica comparativa detallada en la informacion disponible es entre las variantes cuantizadas y el original: int4 es un 41,6 % mas pequeno y algo mas rapido en GPU macOS y Android, mientras que int8 es mas rapido en CPU.

## Limitaciones y advertencias

- Posible fallo silencioso sobre GPU con prompts mayores de aproximadamente 2.048 tokens (contando texto de sistema y turnos previos): puede transcribir mal numeros largos o entrar en repeticiones sin lanzar error. La model card sugiere usar CPU si los prompts pueden superar esa longitud; en pruebas previas con otros ficheros construidos igual, la CPU acerto un numero de 48 digitos en las 9 pruebas largas.
- Contexto operativo reducido a 4.096 tokens frente a los 128.000 del modelo base: los casos de uso deben respetar ese limite.
- IFEval-lite no fue evaluado, por lo que el seguimiento de instrucciones no cuenta con medicion publicada en esta conversion.
- La evaluacion GSM8K se hizo con 100 preguntas y protocolo propio; las puntuaciones no son directamente comparables con las cifras de IBM.
- No hay mediciones en iOS; la model card referencia que la de granite-4.1-3b explica el motivo.
- El repo tiene 22,3 GB por la acumulacion de revisiones, aunque los ficheros individuales son mucho menores; conviene descargar solo el fichero deseado.
- La licencia Apache-2.0 permite uso comercial, pero el repo pertenece a la comunidad y no a IBM; conviene validar las condiciones del modelo base original antes de produccion.
- Riesgo general de alucinacion inherente a modelos de 3B cuantizados a int4/int8, no medido en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/granite-4.0-micro
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Fichero int4: https://huggingface.co/litert-community/granite-4.0-micro/blob/main/granite-4.0-micro_int4.litertlm
- Fichero int8: https://huggingface.co/litert-community/granite-4.0-micro/blob/main/granite-4.0-micro_int8.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Scripts de conversion y verificacion (autor comunitario): https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
- Modelo relacionado: https://huggingface.co/litert-community/granite-4.1-3b
