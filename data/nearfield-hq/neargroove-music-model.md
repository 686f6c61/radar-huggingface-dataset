# Nearfield-HQ/neargroove-music-model

## Resumen

NearGroove music model es un paquete de pesos derivado de Stable Audio 3 Small Music (de Stability AI), publicado por Nearfield-HQ para su uso dentro de NearGroove, un reproductor de música con plato giratorio para iPhone. No es un modelo nuevo: es una copia recortada de los ficheros optimizados de Stable Audio 3, convertida a formato LiteRT/TFLite para ejecución en el propio dispositivo (on-device) en lugar de en servidor.

El paquete contiene únicamente dos ficheros: el modelo de difusión (DiT) cuantizado a 8 bits y el decodificador de audio, también a 8 bits. El recorte consiste en eliminar las variantes de longitud de audio que soportaban los originales, conservando una sola, de modo que el teléfono necesita menos memoria. Los pesos restantes no se han reentrenado ni modificado.

Es relevante ahora porque ilustra un patrón creciente: destilar y cuantizar modelos generativos de audio para inferencia local en móvil, con la contrapartida de que el codificador de texto no se incluye y el modelo no puede convertir texto nuevo en música por sí solo. El repo ocupa 0,5 GB y se publica bajo la licencia comunitaria de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para generacion de audio, derivado de Stable Audio 3 Small Music; decodificador de audio separado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo text-to-audio) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits) en los ficheros TFLite |
| Idiomas soportados | no disponible (la entrada de texto no se procesa en este paquete) |
| Licencia | Stability AI Community License (license_name: stable-audio-community) |
| Formato de pesos | TFLite (LiteRT): `dit.tflite` (456 MB) y `decoder.tflite` (67 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Audio 3 Small Music, un modelo de generacion de audio basado en difusion con un transformer (DiT) como red de ruido y un decodificador de audio que convierte las latentes en forma de onda. Nearfield-HQ no ha entrenado nada: parte de los ficheros `tflite/sa3-sm-music/dit_w8a8.tflite` y `tflite/same-s/dec_w8a8.tflite` del repositorio `stabilityai/stable-audio-3-optimized` y los recorta.

El unico cambio documentado es la reduccion de las variantes de longitud de audio: los originales soportan varias duraciones y aqui se conserva una sola para reducir el consumo de memoria en el telefono. Los pesos restantes no se han modificado ni reentrenado. El codificador de texto se ha excluido por completo: NearGroove utiliza un conjunto fijo de descripciones previamente codificadas, de modo que estos ficheros por si solos no pueden transformar texto nuevo en musica.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original uso RLHF o DPO.

## Capacidades

- Generacion de audio musical a partir de representaciones de texto previamente codificadas (embeddings fijos incluidos en la aplicacion, no en este repo).
- Inferencia on-device en iPhone mediante LiteRT/TFLite, sin dependencia de servidor.
- Ejecucion con un unico tamano de audio (las demas duraciones fueron eliminadas en el recorte).
- No soporta generacion de texto nuevo a partir de descripciones arbitrarias: falta el codificador de texto.
- No disponible: tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada, modo thinking.
- Capacidades multilingues: no disponibles (no hay procesamiento de texto en el paquete).

## Casos de uso

- Reproduccion musical generativa en iPhone dentro de la app NearGroove: el modelo se ejecuta en el dispositivo para generar pistas a partir de las descripciones precomputadas que la app incluye, evitando llamadas a servidor y costes de inferencia en la nube.
- Aplicaciones de musica ambiental o de fondo offline: al caber en 0,5 GB y ejecutarse en TFLite, permite generar bucles musicales sin conexion en moviles con memoria limitada.
- Prototipado de experiencias de audio generativo en movil: sirve como referencia de como recortar y cuantizar un modelo de difusion de audio para LiteRT.
- Evaluacion de inferencia local de modelos de difusion: util para medir latencia, memoria y consumo energetico de un DiT w8a8 en hardware Apple.
- Integracion en apps de bienestar o meditacion que necesiten audio generado localmente sin enviar datos del usuario a la nube.
- Base para experimentos de destilacion: al estar los ficheros separados (DiT y decoder), se pueden sustituir o comparar componentes con los originales de Stable Audio 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 0,5 GB (456 MB el DiT + 67 MB el decodificador); en inferencia hay que sumar las activaciones y el buffer de audio, no cuantificados en la informacion disponible.
- Disenado para ejecucion on-device en iPhone mediante LiteRT/TFLite; no se especifican modelos de telefono concretos.
- GPU de escritorio: no disponible; el paquete esta en formato TFLite, no en safetensors ni GGUF, por lo que no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI.
- Opciones de despliegue: LiteRT/TFLite (unico formato incluido). Para otros entornos habria que partir de `stabilityai/stable-audio-3-optimized`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NearGroove music model | no disponible | no aplica | TFLite (w8a8) | Stability AI Community License | Hugging Face, 0 descargas, 0 likes |
| stabilityai/stable-audio-3-optimized | no disponible | no aplica | TFLite optimizado (incluye codificador de texto y varias duraciones) | Stability AI Community License | Hugging Face (modelo base oficial) |
| Stable Audio 3 Small Music (original) | no disponible | no aplica | no disponible en la informacion | Stability AI Community License | Referenciado como origen del recorte |

La diferencia clave frente al original es que NearGroove elimina el codificador de texto y las duraciones adicionales, a cambio de menor huella de memoria; no es un modelo autonomo para text-to-audio arbitrario.

## Limitaciones y advertencias

- No es una release oficial de Stability AI y Stability AI no lo respalda; para cualquier otro uso debe partirse de los originales en `stabilityai/stable-audio-3-optimized`.
- Falta el codificador de texto: estos ficheros no pueden convertir texto nuevo en musica, solo funcionan con las descripciones precomputadas de la app NearGroove.
- Solo soporta una longitud de audio (las demas variantes fueron eliminadas).
- Licencia: Stability AI Community License. El uso comercial requiere registro con Stability AI, y las organizaciones con mas de 1.000.000 USD de ingresos anuales necesitan una licencia separada.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Sin benchmarks publicados ni datos de latencia; no se recomienda su uso en produccion fuera del contexto para el que fue recortado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Nearfield-HQ/neargroove-music-model
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-optimized
- Aplicacion NearGroove: https://nearfield-hq.de/neargroove
- Licencia comunitaria de Stability AI: https://stability.ai/community-license
