# Antinet/codon-beta

## Resumen

Antinet Codon Beta es un modelo de lenguaje conversacional disenado para ejecutarse integramente en un microcontrolador ESP32-S3, sin conexion de red, sin nube y sin un host que realice la inferencia. Lo desarrolla Antinet y se distribuye bajo licencia Apache 2.0. Su propuesta no es competir en calidad de generacion, sino demostrar que un transformer de 54 millones de parametros cuantizado a 2 bits puede vivir y generar texto dentro de un chip con 16 MB de flash y 8 MB de PSRAM.

El modelo emplea una arquitectura transformer de 20 capas, anchura 576, feed-forward de 768 y atencion con 8 cabezas de consulta que comparten una unica cabeza de clave-valor (GQA), con un vocabulario de 24.576 tokens y una ventana de contexto de 512 tokens. Los pesos se almacenan en 2 bits (combinacion de pesos ternarios y de 2 bits) con cache de clave-valor en int8, lo que permite que el fichero completo ocupe 14.488.320 bytes.

Es relevante ahora como pieza de investigacion en inferencia en el borde extrema: sistemas air-gapped, dispositivos con requisitos de privacidad estrictos y validacion de integridad criptografica del modelo en cada arranque. No obstante, su rendimiento es de 2,3 a 2,5 tokens por segundo y su primera respuesta tarda entre 3 y 5 segundos, lo que lo situa en un nicho muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion GQA (8 cabezas de consulta, 1 cabeza de clave-valor) |
| Parametros totales | 54 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 2 bits (pesos ternarios y de 2 bits), cache de clave-valor en int8 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propio (`.bin`) para el runtime Antinet; no se indica safetensors ni GGUF |
| Capas | 20 |
| Anchura | 576 |
| Feed-forward | 768 |
| Vocabulario | 24.576 tokens |
| Tamano del fichero | 14.488.320 bytes |
| SHA-256 | `fbbbad2d501a141888368de6262d61dade60ea9e3104d7db43727937c3f10c6c` |
| Hardware objetivo | ESP32-S3 con 16 MB de flash y 8 MB de PSRAM octal |

## Arquitectura y entrenamiento

La model card describe un transformer de 20 capas con anchura 576 y feed-forward de 768, con atencion de grupo (8 cabezas de consulta compartiendo una sola cabeza de clave-valor), lo que reduce el coste de memoria de la cache KV, critico en un dispositivo con 8 MB de PSRAM. El vocabulario es de 24.576 tokens y el contexto maximo de 512 tokens. Los pesos se cuantizan a 2 bits combinando pesos ternarios y de 2 bits, y la cache de clave-valor se mantiene en int8.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla la tecnica de cuantizacion mas alla de la descripcion de los tipos. La innovacion destacable no esta en el entrenamiento sino en el despliegue: la firma criptografica del modelo se verifica en la subida y en cada arranque, cada respuesta incluye un registro con el SHA-256 del modelo, recuentos de tokens, tiempos, contexto usado y motivo de finalizacion, y la generacion es determinista tanto en la placa como en la compilacion de host del mismo runtime.

## Capacidades

- Generacion de texto conversacional en ingles (chat multi-turno dentro de la ventana de 512 tokens).
- Inferencia completamente local en el microcontrolador, sin red ni nube.
- Verificacion de integridad del modelo mediante firma y SHA-256 en el arranque.
- Registro auditable por respuesta: hash del modelo, tokens, tiempos y causa de fin.
- Comportamiento determinista: misma entrada, misma salida token a token.
- Streaming de respuestas a medida que se generan.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun la model card.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Dispositivos air-gapped con requisitos estrictos de privacidad: el modelo y la inferencia residen en el ESP32-S3, de modo que ningun dato de conversacion sale del dispositivo, adecuado para entornos donde la red esta prohibida.
- Asistentes de chat embebidos en hardware de bajo coste: con 16 MB de flash y 8 MB de PSRAM, un ESP32-S3 puede alojar el modelo y ofrecer respuestas conversacionales basicas sin depender de un servidor.
- Auditoria y trazabilidad de respuestas: el registro por respuesta con SHA-256, tiempos y motivo de finalizacion permite reconstruir que modelo genero cada salida, util en entornos regulados.
- Verificacion de cadena de suministro de modelos: la firma comprobada en subida y arranque sirve para validar que el binario desplegado es el esperado antes de ejecutar una sola instruccion.
- Pruebas de determinismo y reproducibilidad: al dar la misma salida token a token en placa y en host, es util para validar runtimes de inferencia y comparar implementaciones.
- Prototipado educativo e investigacion en inferencia en el borde: permite estudiar el comportamiento de un transformer cuantizado a 2 bits en un microcontrolador real con metricas de latencia y throughput medibles.
- Kioscos o terminales de consulta desconectados: con 2,3-2,5 tokens/s y primera respuesta en 3-5 segundos, encaja en interacciones de texto cortas donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de despliegue: 2,3 a 2,5 tokens por segundo en la placa y primera respuesta entre 3 y 5 segundos tras el mensaje.

## Requisitos de hardware

- Hardware objetivo: ESP32-S3 con 16 MB de flash y 8 MB de PSRAM octal.
- VRAM: no aplica; el modelo reside en flash y PSRAM del microcontrolador.
- GPU: no aplica; no se documenta ejecucion en GPU.
- Inferencia en consumer GPU: no disponible (el runtime es especifico para el dispositivo).
- Despliegue: firmware de chat de Antinet para ESP32-S3, con herramientas `anet-sign`, `micro/scripts/run-esp32s3-suite` y `anet-micro-link` para firma, flasheo, subida y chat.
- Latencia y throughput en placa: 2,3-2,5 tokens/s; primera respuesta en 3-5 segundos.
- Ejecucion en host: existe una compilacion de host del mismo runtime que reproduce la salida determinista, segun la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LLM en microcontrolador) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Capacidad muy limitada: 54 millones de parametros y contexto de 512 tokens restringen la coherencia en conversaciones largas y el conocimiento factual.
- Solo ingles: no se declara soporte de otros idiomas.
- Throughput bajo: 2,3-2,5 tokens/s limita su uso a interacciones cortas y no interactivas en tiempo real.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de sesgos; a este tamano el riesgo es alto.
- Dependencia del runtime propietario: el formato de pesos es binario propio y requiere el firmware y las herramientas de Antinet; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Proceso de despliegue con requisitos criptograficos: es necesario firmar el modelo con una clave y flashear el firmware con la clave de dispositivo correspondiente; sin ellas no se puede ejecutar.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla condiciones adicionales sobre el firmware ni sobre las claves de firma.
- Version beta: la etiqueta `v1.0.0-beta.1` indica que la API y el formato pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/codon-beta
