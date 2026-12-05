# jalenluorion/Inkling-2-Mini-prefetchable-store

## Resumen

Inkling 2 Mini prefetchable store es un reempaquetado del modelo thinkingmachines/Inkling-2-Mini (Apache-2.0, de Thinking Machines Lab) realizado por el usuario jalenluorion para ejecutarlo en Macs e iPhones con menos memoria que la que requiere el modelo completo. La idea central es mantener los 3.072 expertos enrutados del modelo MoE como registros individuales en el SSD y leerlos a una caché bloqueada a medida que las capas los necesitan, dejando el resto de los pesos en memoria.

El reempaquetado anade enrutadores entrenados que nombran los expertos que necesitara un paso dos pasos antes, junto con un enrutador entre tokens que anticipa los primeros expertos del siguiente token, de modo que las lecturas del SSD arrancan mientras se computa. El motor de inferencia (dmeng, en C++) ofrece dos modos (exact y fast) y tres perfiles (mac, phone y phone-small) que se seleccionan automaticamente segun el dispositivo.

La relevancia actual esta en que permite ejecutar un MoE de gran tamano en hardware de consumo Apple con memoria limitada, incluyendo telefonos de la clase de 6 GB, manteniendo los pesos congelados y dejando que el enrutador original del modelo tome todas las decisiones de enrutamiento. Es texto unicamente y no se dispone de datos publicados sobre arquitectura base, contexto o entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con 3.072 expertos enrutados; resto de detalles no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (phone-small reserva 4.096 posiciones) |
| Tipos de cuantizacion | Pesos en memoria: 8-bit affine (grupos de 64) en mac/phone; 4-bit affine calibrado (grupos de 64) en phone-small; expertos en NVFP4 y MXFP8 (phone-small usa NVFP4 para las cuatro capas MXFP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (resident.safetensors, mtp.safetensors, store_nv4/); configuracion en moved-store.json |

## Arquitectura y entrenamiento

El modelo base es un MoE con 3.072 expertos enrutados. El reempaquetado conserva los pesos congelados y el enrutador original del modelo sigue tomando todas las decisiones de enrutamiento; no se reentrena el modelo, sino que se anaden enrutadores auxiliares (pequenos y entrenados) que predicen con dos pasos de antelacion que expertos necesitara un paso, mas un enrutador entre tokens que nombra los primeros expertos del siguiente token. Esto convierte al modelo en "prefetchable": las lecturas del SSD se solapan con el computo.

El motor dmeng implementa dos modos. En exact, el enrutador original elige 8 expertos por paso y el motor espera a todos, de modo que los tokens generados no dependen de la cache ni de los tiempos. En fast, el enrutador original sigue eligiendo, pero un experto no presente en memoria se lee y se espera si su peso de enrutamiento supera 0,15 o si su lectura ya esta en vuelo; en caso contrario se omite sin sustituto ni renormalizacion. Los perfiles mac y phone usan los bytes NVFP4 y MXFP8 del release sin modificar; phone-small usa copias NVFP4 de las cuatro capas MXFP8 y pesos en memoria de 4 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto (el modelo es texto unicamente).
- Razonamiento y codigo: el modo fast mantiene la eleccion top igual a exact en el 0,975 de las posiciones de codigo en Mac.
- Enrutamiento MoE con prediccion anticipada de expertos mediante enrutadores auxiliares.
- Ejecucion en Apple Silicon (macOS) y iOS con perfiles adaptados a la memoria disponible.
- Servidor compatible con OpenAI (dmserve.py) para integracion con clientes como OpenCode.
- Memoria extra en telefonos de 11 GB o mas: usa la cache de ficheros del sistema antes de leer el SSD.
- No disponible: tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio o modo de razonamiento explicito.

## Casos de uso

- Inferencia local en Mac: el perfil mac (17,99 GB, 35 ficheros) permite ejecutar el modelo en un Mac con modo exact por defecto, usando 8-bit affine para los pesos en memoria y una cache de expertos dimensionada a la memoria libre.
- Inferencia en iPhone: el perfil phone se activa con al menos 5,0 GB disponibles al abrir y usa modo fast por defecto, adecuado para asistentes de texto en el dispositivo.
- Telefonos de 6 GB: el perfil phone-small (15,53 GB de descarga) usa pesos de 4 bits y expertos NVFP4 para ajustarse a un footprint de 2,96 GB, pensado para la clase de 6 GB.
- Servidor compatible con OpenAI: dmserve.py expone el modelo en un puerto local para integrarlo en herramientas que hablan la API de OpenAI, como OpenCode.
- Prototipado de tecnicas de prefetch de expertos: el codigo y los perfiles permiten experimentar con enrutadores de prediccion y politicas de cache en hardware de consumo.
- Despliegue con memoria limitada: la cache de expertos se reduce 1 GB por comprobacion bajo presion de memoria y vuelve a crecer, lo que permite convivir con otras aplicaciones en el Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta medidas de calidad del modo fast frente a exact:

| Medida | Resultado |
|---|---|
| Mac, prosa, top choice igual a exact | 0,985 de las posiciones (cache de 7,8 GB) |
| Mac, codigo, top choice igual a exact | 0,975 de las posiciones (cache de 7,8 GB) |
| iPhone 15 Plus, texto de agente, igual a exact del telefono | 570 de 600 posiciones |

## Requisitos de hardware

- Descarga: 17,99 GB para mac y phone (21,87 GB con los ficheros opcionales); 15,53 GB para phone-small.
- Mac: pesos en memoria 8-bit affine; cache de expertos bloqueada con techo = memoria fisica - 5,5 GB - otra memoria del proceso; 0,4 de las proyecciones y 0,6 de los expertos en GPU.
- iPhone: requiere al menos 5,0 GB disponibles al abrir para el perfil phone; cache dimensionada como disponible - pesos en memoria - enrutador - 0,3 GB - 0,9 GB de margen, limitada a 0,6-8 GB.
- iPhone de 6 GB: perfil phone-small con footprint objetivo de 2,96 GB y cache de 1,70 GB; reserva 4.096 posiciones de contexto.
- Telefonos de 11 GB o mas: memoria extra activada por defecto, usando la cache de ficheros del sistema.
- Despliegue: motor dmeng (C++) compilado con CMake, script python/fetch.py para descargar perfiles y dmserve.py como servidor compatible con OpenAI.
- Hilos: los dos perfiles de telefono usan 8 hilos de lectura y computan el prompt solo en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento de modelos comparables.

## Limitaciones y advertencias

- Modelo solo de texto; no hay soporte de vision, audio ni otras modalidades.
- El modo fast puede omitir expertos cuyo peso de enrutamiento sea inferior a 0,15 y cuya lectura no este en vuelo, sin sustituto ni renormalizacion, lo que puede alterar la salida respecto a exact.
- El modo exact en iPhone es opt-in y puede ser mas lento por esperar todas las lecturas.
- El rendimiento depende del SSD y de la memoria libre; la cache se reduce bajo presion de memoria.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero el reempaquetado depende de los terminos del modelo base thinkingmachines/Inkling-2-Mini.
- El repositorio es un reempaquetado de terceros (jalenluorion), no una publicacion oficial de Thinking Machines Lab.

## Enlaces

- Hugging Face: https://huggingface.co/jalenluorion/Inkling-2-Mini-prefetchable-store
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia: https://github.com/jalenluorion/prefetchable-store
