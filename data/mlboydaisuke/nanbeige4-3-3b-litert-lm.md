# mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM

## Resumen

Nanbeige4.3-3B-LiteRT-LM es la conversion a formato LiteRT-LM (`.litertlm`) del modelo Nanbeige4.3-3B, publicada por el usuario mlboydaisuke. El objetivo es ejecutar un transformer de 3.000 millones de parametros directamente en dispositivos (moviles Android, CPU de escritorio y GPU de Mac) mediante el runtime LiteRT-LM de Google, sin necesidad de servidores ni de GPU de datacenter. El paquete incluye dos ficheros: una variante int4 generica (`Nanbeige4.3-3B_int4.litertlm`) y una variante int4 optimizada para la GPU de Mac con grafos de prefill de 512, 128, 64 y 32 tokens.

La relevancia de esta ficha radica en que demuestra que un modelo base de 3B con arquitectura de transformer en bucle ("looped transformer": cada token atraviesa sus 22 capas dos veces) puede ejecutarse en la GPU de un Galaxy S26 obteniendo 46/50 en las 50 primeras preguntas de GSM8K, el mismo resultado que el modelo original en float32. Es, por tanto, un caso practico de cuantizacion int4 bloque a bloque con preservacion de precision en razonamiento matematico.

Los pesos se cuantizan con ai-edge-quantizer 0.9.0: int4 simetrico en bloques de 32 (formato OCTAV) para las matrices y int8 por canal para la tabla de embeddings. La ventana de contexto del fichero convertido es de 4.096 tokens, muy inferior a la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer), 22 capas recorridas dos veces por token |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en el fichero LiteRT-LM (el modelo original admite entradas mucho mas largas) |
| Tipos de cuantizacion | int4 simetrico en bloques de 32 (OCTAV) para matrices; int8 por canal para embeddings |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; se mencionan respuestas en frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `Nanbeige4.3-3B_int4.litertlm` (2.577.995.008 bytes) y `Nanbeige4.3-3B_int4_mac_gpu_v0200.litertlm` (2.577.760.256 bytes) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza un transformer en bucle: cada token atraviesa sus 22 capas dos veces antes de emitir la prediccion. La conversion a LiteRT-LM mantiene los pesos cuantizados a int4 (simetrico, bloques de 32, esquema OCTAV) mediante ai-edge-quantizer 0.9.0, con la tabla de embeddings en int8 por canal. El fichero generico contiene un grafo de prefill de 128 tokens y un grafo de decodificacion; la variante para GPU de Mac (`_mac_gpu_v0200`) replica los mismos pesos pero sustituye el grafo por cuatro grafos de prefill (512, 128, 64 y 32 tokens) mas el de decodificacion, reduciendo el numero de pasos por token.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta en la informacion disponible ninguna innovacion adicional del modelo original mas alla de la arquitectura en bucle. La model card del autor de la conversion indica que la actualizacion de la KV cache y el calculo de atencion en el fichero generico se realizan con operaciones generales, no con las operaciones dedicadas de atencion y cache que LiteRT-LM ofrece para GPU, lo que explica la lentitud de decodificacion en el Galaxy S26.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat.
- Razonamiento matematico basico y resolucion de problemas de varios pasos: 46 de 50 en las primeras 50 preguntas de GSM8K con decodificacion greedy y sin modo thinking.
- Modo thinking opcional: con thinking activado, el modelo genera una traza de razonamiento que LiteRT-LM devuelve por separado en `reply["reasoning_content"]`; con thinking desactivado responde directamente.
- Conversion de unidades y calculo numerico elemental (el ejemplo de la model card resuelve 60 km en 45 minutos y concluye 80 km/h).
- Decodificacion greedy (top_k=1, temperature=0) como configuracion por defecto en los ejemplos.
- Capacidad multilingue: no disponible como lista declarada; hay evidencia anecdótica de respuestas en frances.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Razonamiento matematico en el movil sin conexion: el fichero int4 generico corre en la GPU de un Galaxy S26 y resuelve problemas de aritmetica de varios pasos con precision equivalente al modelo en float32 (46/50 en GSM8K). Es adecuado para apps de educacion o calculo asistido que deban funcionar sin red.
- Asistente conversacional en CPU de escritorio: el ejemplo oficial de la model card ejecuta el modelo en Linux con `litert-lm-api==0.20.1` y `Backend.CPU()`, con contexto de 4.096 tokens. Sirve para prototipos, demos y pruebas de integracion de la API LiteRT-LM.
- Aceleracion en Mac con GPU: la variante `m_ac_gpu_v0200` en un Apple M5 Max escribio respuestas 2,63 veces mas rapido y leyo un prompt de 1.024 tokens 2,30 veces mas rapido que el fichero generico (LiteRT-LM 0.21.0, contexto de 4.096). Util para asistentes locales en portatiles Apple con latencia interactiva.
- Evaluacion de cuantizacion int4 en modelos de razonamiento: la equivalencia 46/50 frente a float32 convierte este fichero en una referencia para medir degradacion de precision al cuantizar transformers en bucle a int4 con bloques de 32.
- Despliegue embebido en Android con runtime LiteRT-LM: el fichero cargo y respondio dos preguntas cortas con thinking desactivado en la GPU de un Galaxy S26 y de un Pixel 9 Pro con LiteRT-LM 0.21.0 y contextos de 2.048 y 4.096 tokens. Es adecuado como punto de partida para apps Android que integren LiteRT-LM.
- Prototipado de pipelines de texto con API conversacional: la API `Engine` y `create_conversation` de `litert-lm-api` permite integrar el modelo en scripts Python con control explicito de `ThinkingConfig` y `SamplerConfig`, util para comparar modos con y sin traza de razonamiento.

## Benchmarks y rendimiento

| Run en | Runtime | Prueba | Resultado |
|---|---|---|---|
| Galaxy S26, GPU | LiteRT-LM v0.20.2 Android command-line build | GSM8K test, preguntas 0-49, thinking off, greedy, hasta 2.048 tokens de respuesta | 46 / 50 (el original en float32 obtiene lo mismo) |
| Apple M5 Max, GPU | LiteRT-LM 0.21.0, contexto 4.096 | Velocidad de generacion frente a `int4.litertlm` | 2,63x mas rapido |
| Apple M5 Max, GPU | LiteRT-LM 0.21.0, contexto 4.096 | Lectura de prompt de 1.024 tokens frente a `int4.litertlm` | 2,30x mas rapido |

No se han publicado otros resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni evaluaciones multilingues).

## Requisitos de hardware

- VRAM/almacenamiento: el fichero `int4.litertlm` ocupa 2.577.995.008 bytes (aproximadamente 2,4 GiB) y la variante de Mac 2.577.760.256 bytes. Con cuantizacion int4 de pesos y embeddings en int8, el espacio de memoria de pesos es de unos 2,4 GiB, sin contar la KV cache del contexto de 4.096 tokens.
- GPU moviles verificadas: Galaxy S26 (Snapdragon SM8850) con LiteRT-LM v0.20.2 en la GPU; Pixel 9 Pro con LiteRT-LM 0.21.0 cargó y respondio dos preguntas cortas con thinking desactivado. La velocidad en telefono no se midio.
- Mac: Apple M5 Max verificado con LiteRT-LM 0.21.0 y `Backend.GPU()`. Otras Macs, Windows y PCs Linux con GPU no se han probado.
- CPU: ejecutable en CPU Linux con Python 3.10 o superior mediante `litert-lm-api==0.20.1`; en la model card se indica que en CPU debe usarse el fichero `Nanbeige4.3-3B_int4.litertlm`.
- No hay datos de despliegue con vLLM, llama.cpp, Ollama ni TGI: el unico runtime documentado es LiteRT-LM.
- El fichero int8 no se suministra: en su primera ejecucion en la GPU del Galaxy S26, el servidor de sistema Android se reinicio (el telefono no se reinicio).
- Latencia y throughput: no disponibles en cifras absolutas; solo se publican ratios relativos en M5 Max y la advertencia de que la decodificacion en el Galaxy S26 es lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-LiteRT-LM (esta ficha) | 3B | 4.096 tokens en `.litertlm` | int4 bloques de 32, embeddings int8, `.litertlm` | Apache 2.0 | GSM8K 46/50 en Galaxy S26 GPU |
| Nanbeige/Nanbeige4.3-3B (original) | 3B | "mucho mas larga" que 4.096, sin cifra en la informacion disponible | float32 y otras, safetensors u otros formatos del repo base | no disponible en la informacion | GSM8K 46/50 en float32 segun la model card de la conversion |
| Otras conversiones LiteRT-LM de 3B | no disponible | no disponible | `.litertlm` | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (mismo tamano, misma tarea y mismo formato de despliegue) con datos verificables.

## Limitaciones y advertencias

- Contexto reducido: el fichero se construyo con 4.096 tokens, que incluyen la plantilla de chat, los turnos previos, el mensaje nuevo y los tokens generados, incluida la traza de razonamiento. El modelo original admite entradas mucho mas largas.
- Fallos de runtime con contextos llenos: en pruebas de CPU con otros modelos, LiteRT-LM 0.19.1 devolvio `RESOURCE_EXHAUSTED` y 0.19.2 devolvio `INVALID_ARGUMENT` cuando el mensaje no cabia, y los mensajes posteriores de la misma conversacion seguian fallando. Conviene abrir una conversacion nueva si un mensaje no cabe.
- Limite de 10 minutos: en LiteRT-LM 0.18.1, 0.19.0 y 0.20.0 (medido con otros modelos) y segun el codigo de 0.20.1, una llamada bloqueante `send_message` que siga generando tras 10 minutos falla con `DEADLINE_EXCEEDED`. La llamada en streaming `send_message_async` no se detuvo a los 10 minutos en 0.20.0.
- Alucinaciones en detalles concretos: al preguntar como dar las gracias en frances, el fichero respondio "Merci" pero anadio un detalle incorrecto en dos ejecuciones en CPU Linux ("Veuillez" como forma mas formal en una, "masculino/neutro" en la otra). La respuesta en float32 del modelo original no lo hizo.
- Decodificacion lenta en movil: el transformer en bucle recorre 22 capas dos veces por token y el fichero generico usa operaciones generales para la KV cache y la atencion en lugar de las operaciones dedicadas de LiteRT-LM para GPU. La model card indica que la velocidad sigue en optimizacion.
- Sin probar: CPU del Galaxy S26, chat multiturno, NPU, iPhone y telefonos distintos del Galaxy S26. Con la variante de Mac: otras Macs, Windows, PCs Linux y LiteRT-LM 0.20.2.
- Compatibilidad de versiones: la variante de Mac esta pensada para LiteRT-LM 0.20 o 0.21; con una version posterior conviene cronometrar primero ambos ficheros. La API de ejemplo usa `litert-lm-api==0.20.1`.
- Licencia: Apache 2.0 en la conversion; las condiciones del modelo base no se detallan en la informacion disponible.
- Restricciones de uso comercial: no se documentan mas alla de la licencia Apache 2.0 del fichero publicado.
- Caveat de produccion: no hay pruebas publicadas de chat multiturno ni de estabilidad en sesiones largas con este fichero, y la traza de razonamiento con thinking activado consume parte del presupuesto de 4.096 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision del modelo base usada en la conversion: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/963be8dceaa1c122bf76d50bbc56c5eaff3c0e23
- Ficheros de la conversion: `Nanbeige4.3-3B_int4.litertlm` (SHA-256 3ef5006df06268575ef2c7145967f990ceae50b420e6aee47db4597b9e1046f6) y `Nanbeige4.3-3B_int4_mac_gpu_v0200.litertlm` (SHA-256 a1a2f903364a8b8160419a0087c2a5b2185ed1bf186ad9eb436980c4e3cefc33)
- Paquete Python del runtime: `litert-lm-api==0.20.1` en PyPI (no se proporciona URL directa en la informacion disponible)
