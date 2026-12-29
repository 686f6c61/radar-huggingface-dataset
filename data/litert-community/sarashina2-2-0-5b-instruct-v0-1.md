# litert-community/sarashina2.2-0.5b-instruct-v0.1

## Resumen
sarashina2.2-0.5b-instruct-v0.1 en formato LiteRT-LM es la conversion a `.litertlm` del modelo instructivo japonés sarashina2.2-0.5b-instruct-v0.1 de SB Intuitions, realizada por la comunidad litert-community para el runtime LiteRT-LM de Google. Se trata de un modelo denso de 0,5 mil millones de parametros con arquitectura tipo Llama (24 capas, hidden size 1280, GQA 16:8 y vocabulario de 102.400 tokens sin tying), ajustado para chatear en japones en dispositivos sin conexion.

El paquete resuelve el despliegue local de un LLM japonés en moviles y ordenadores personales: el archivo int8 ocupa 871 MB y el int4 534 MB, y ambos se ejecutan sobre CPU o GPU en Android, iOS y macOS sin necesidad de infraestructura en la nube. Es relevante ahora porque LiteRT-LM 0.16.x permite delegar el grafo completo a aceleradores de terminal (en una Galaxy S26 se delegan 1066 de 1066 operaciones a GPU) y ofrece decodificacion de decenas de tokens por segundo en hardware de consumo.

La ficha se centra en las dos variantes cuantizadas publicadas (int8 e int4) y en las mediciones aportadas por el autor del repositorio, incluyendo la advertencia sobre problemas de generacion con prompts largos en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (24 capas, hidden 1280, GQA 16:8) |
| Parametros totales | 0,5 mil millones (500 M, segun nombre del modelo); detalle exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (limite de KV cache declarado en el paquete); ventana maxima oficial del modelo base no disponible |
| Tipos de cuantizacion | int8 dynamic (capas lineales y embeddings) e int4 blockwise-32 con OCTAV en capas lineales y embeddings en int8 |
| Idiomas soportados | Japones (principal), ingles (secundario) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); safetensors no incluido en este repositorio |
| Tamaño de artefacto | int8: 871 MB; int4: 534 MB |
| Libreria de ejecucion | litert-lm (verificado con 0.16.x) |
| Modelo base | sbintuitions/sarashina2.2-0.5b-instruct-v0.1 |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer denso de estilo Llama con 24 capas, dimension oculta de 1280 y atencion de consultas agrupadas (GQA) en proporcion 16:8, es decir, 16 cabezas de consulta por 8 de clave/valor. El vocabulario tiene 102.400 tokens con matriz de embeddings y capa de salida sin compartir pesos (untied), lo que explica que los embeddings y la cabeza de salida dominen el coste de memoria en un modelo de este tamaño. No dispone de canal de razonamiento explicito: es un modelo de chat generalista preentrenado y ajustado con instrucciones por SB Intuitions especificamente para japones.

La conversion a LiteRT-LM mantiene la plantilla de chat oficial (`<|user|>…</s><|assistant|>…</s>`, con `<|system|>…</s>` para el mensaje de sistema) como plantilla estructurada embebida, declara `</s>` (id 2) como token de parada y expone 11 firmas de prefill de 1 a 1024 tokens. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multilingue, con japones como idioma principal e ingles como secundario.
- Conversaciones multi-turno con rol de sistema: se ha verificado una conversacion de tres turnos en japones mediante la API de Python en los cuatro paquetes publicados, sin respuestas vacias ni fugas de tokens especiales.
- Instrucciones sencillas en japones: calculo aritmetico, capitales, antonimos, cuenta de dias de la semana, traduccion al ingles, comparacion de decimales y preguntas geograficas (7/8 en int8 CPU y GPU; 8/8 en int4 CPU y GPU en el chequeo realizado sobre Apple M4 Max).
- Copia fiel de cadenas numericas y de texto en prompts cortos, incluyendo caracteres emoji y variantes ideograficas (se verifico que la decodificacion token a token no produce U+FFFD).
- Capacidades de razonamiento complejo no disponibles: el modelo no incorpora modo de pensamiento ni cadena de razonamiento explicita.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el modelo es estrictamente de texto.

## Casos de uso
- Chat japonés sin conexion en Android: el paquete int8 (871 MB) puede importarse en Google AI Edge Gallery o en LiteRT-LM y responder preguntas como la capital de Japon en GPU a 36 tok/s de decodificacion, lo que permite asistentes locales con privacidad total y sin coste de API.
- Asistente de escritorio en macOS: con LiteRT-LM sobre GPU de un Apple M4 Max el modelo alcanza 197 tok/s de decode con un TTFT de 58 ms, adecuado para autocompletado interactivo o resumenes breves en japones.
- Procesado de texto japonés en aplicaciones moviles con presupuesto de memoria ajustado: la variante int4 (534 MB) reduce el artefacto un 39 % respecto a int8 y permite integrarla en apps con limite estricto de tamano de descarga manteniendo 8/8 en el chequeo japonés en CPU y 31,8 a 40,3 tok/s de decode en GPU de Galaxy S26.
- Clasificacion y respuesta a preguntas de opcion multiple en japones: el rendimiento medido en JCommonsenseQA (62/100 en int8 y 65/100 en int4 frente a 65/100 del bf16 de referencia en el mismo harness) lo hace viable para tareas de QA simple en dispositivos sin red, siempre que se valide el formato de salida.
- Traduccion y generacion de texto bilingue japones-ingles: el modelo base cubre ambos idiomas, aunque las pruebas demuestran que el rendimiento en ingles queda por debajo del japones (6/8 en ingles frente a 8/8 en japones en la referencia bf16).
- Prototipado de aplicaciones con LiteRT-LM: el paquete incluye plantilla de chat y tokens de parada declarados, de modo que un desarrollador puede probar el flujo completo con el comando `litert-lm run` antes de llevar la misma configuracion a Android.
- Demostraciones web con WebGPU: el paquete int4 (535 MB de descarga) se carga en la demo web de LiteRT-LM y ejecuta el modelo en el navegador, util para demos de producto o pruebas de concepto sin instalar nada.

## Benchmarks y rendimiento

Precision en JCommonsenseQA (JGLUE v1.3 valid, primeros 100 items, greedy, harness propio del autor del repositorio):

| Configuracion | Correctas |
|---|---:|
| PyTorch bf16 (referencia, MPS) | 65/100 |
| LiteRT int8 (CPU) | 62/100 |
| LiteRT int4 block-32 (CPU) | 65/100 |

Los valores de la model card del modelo base citados en el repositorio son Elyza-tasks-100 2,38 y Japanese MT Bench 4,55. El propio autor advierte que su harness no es comparable con los resultados publicados de JGLUE.

Rendimiento medido en dispositivo (litert-lm 0.16.0, prompt de 321 tokens, dos repeticiones):

| Dispositivo y archivo | Backend | Prefill | Decode | TTFT | RSS pico |
|---|---|---:|---:|---:|---:|
| Galaxy S26, int8 | GPU (OpenCL) | 862-895 tok/s | 36,2-36,5 tok/s | 0,39-0,40 s | 848-849 MiB |
| Galaxy S26, int8 | CPU | 295-349 tok/s | 20,1-21,0 tok/s | 0,97-1,14 s | 1623-1625 MiB |
| Galaxy S26, int4 | GPU (OpenCL) | 661-903 tok/s | 31,8-40,3 tok/s | 0,38-0,52 s | 882-883 MiB |
| Galaxy S26, int4 | CPU | 133-135 tok/s | 18,8-19,5 tok/s | 2,44-2,47 s | 1316-1400 MiB |
| Mac Studio M4 Max, int8 | GPU | 5722 tok/s | 197,1 tok/s | 58 ms | no disponible |
| Mac Studio M4 Max, int4 | GPU | 5754 tok/s | 197,8 tok/s | 58 ms | no disponible |

Checklist de 8 preguntas en Mac (Apple M4 Max, litert-lm 0.16, un proceso por pregunta, greedy):

| Archivo y backend | Ingles | Japones |
|---|---:|---:|
| int8 CPU | 7/8 | 7/8 |
| int8 GPU | 6/8 | 7/8 |
| int4 CPU | 6/8 | 8/8 |
| int4 GPU | 6/8 | 8/8 |
| Referencia bf16 PyTorch | 6/8 | 8/8 |

## Requisitos de hardware
- VRAM/RAM: el paquete int8 ocupa 871 MB en disco y alcanza un RSS pico de 848-849 MiB en GPU de Galaxy S26 y 1623-1625 MiB en CPU; el int4 ocupa 534 MB y registra 882-883 MiB en GPU y 1316-1400 MiB en CPU.
- La variante int4 esta marcada como edge-compat; ambas caben en GPU de moviles de gama alta (Galaxy S26, Pixel 8a) y en ordenadores de consumo.
- GPU recomendadas: no hay lista oficial; las pruebas se han realizado sobre GPU Adreno de Galaxy S26, GPU de Pixel 8a y GPU de Apple M4 Max. No hay datos para A100, H100 ni RTX 4090.
- Despliegue: LiteRT-LM 0.16.x con CLI `litert-lm run` y backend CPU o GPU (`--backend gpu`); Google AI Edge Gallery en Android; demo web con WebGPU en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es especifico de LiteRT-LM.
- Latencia y throughput: TTFT desde 58 ms en M4 Max GPU hasta aproximadamente 1 s (int8 CPU) o 2,5 s (int4 CPU) en Galaxy S26; decodificacion de 18,8 a 40,3 tok/s en Galaxy S26 y cerca de 197 tok/s en M4 Max.
- Todos los nodos de prefill y decode se delegan en GPU de Galaxy S26: 1066/1066 nodos en prefill_2 a prefill_1024, 947/947 en prefill_1 y 975/975 en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sarashina2.2-0.5b-instruct-v0.1 (LiteRT-LM, int8/int4) | 0,5 M | 4.096 tokens en KV cache | MIT | `.litertlm`, LiteRT-LM | Ejecucion en dispositivo; JCommonsenseQA 62-65/100 en harness propio |
| sbintuitions/sarashina2.2-0.5b-instruct-v0.1 (base) | 0,5 M | no disponible | MIT | Pesos HF (bf16) | Referencia; JCommonsenseQA 65/100 en harness propio; Elyza-tasks-100 2,38 y Japanese MT Bench 4,55 |
| Alternativas de menos de 1.000 M para edge | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Aviso explicito del autor del repositorio: con la configuracion por defecto en GPU, si el prompt supera aproximadamente 2.048 tokens (incluyendo el mensaje de sistema y los turnos previos), el modelo puede equivocarse al copiar numeros largos o repetir caracteres y palabras de forma continua sin mostrar error alguno. En prompts de esa longitud recomienda usar CPU. Este comportamiento no fue probado de forma exhaustiva en estos dos archivos: el aviso se extrapola de otros paquetes de construccion similar.
- El rendimiento en ingles es inferior al japones, tanto en el modelo base bf16 (6/8 en ingles frente a 8/8 en japones) como en los paquetes cuantizados; en la demo web se observo una respuesta correcta en japones y una respuesta sin sentido en ingles a la misma pregunta.
- El limite de KV cache declarado es de 4.096 tokens; el modelo no esta pensado para documentos largos ni conversaciones extensas.
- La cuantizacion degrada ligeramente la precision: en JCommonsenseQA, int8 obtiene 62/100 frente a 65/100 del bf16 de referencia. No obstante, el autor recomienda int8 como opcion preferente por comportamiento mas cercano a bf16 y velocidad equivalente o superior a int4.
- El tokenizador divide los emoji en cuatro tokens de bytes, por lo que las aplicaciones que decodifiquen token a token deben verificar que no aparezcan caracteres U+FFFD.
- No hay modo de razonamiento ni cadena de pensamiento: no es adecuado para tareas que requieran descomposicion de problemas o calculos complejos.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas; no se detallan excepciones.
- El modelo procede de un repositorio comunitario de conversion, no del autor original; actualizaciones o soporte del modelo base pueden no reflejarse en el paquete `.litertlm`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/sarashina2.2-0.5b-instruct-v0.1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- Archivo int8: https://huggingface.co/litert-community/sarashina2.2-0.5b-instruct-v0.1/blob/main/sarashina2.2-0.5b-instruct-v0.1_int8.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-0.5b-instruct-v0.1
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Registro de compatibilidad int4 (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-0.5b-instruct-v0.1-int4/CARD.md
- Registro de compatibilidad int8 (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-0.5b-instruct-v0.1-int8/CARD.md
