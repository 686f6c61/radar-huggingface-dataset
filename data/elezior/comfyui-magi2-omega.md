# ELEZIOR/ComfyUI-MAGI2-Omega

## Resumen

ComfyUI-MAGI2-Omega es un paquete de nodos personalizados para ComfyUI que permite ejecutar la generacion de video con audio de MAGI-2 Omega, una modificacion no oficial del modelo MAGI-2. Lo desarrolla el usuario ELEZIOR y se distribuye como repositorio de nodos, no como pesos del modelo: el pack no incluye archivos de modelo y remite a otros repositorios (MAGI-2-Omega-Super-Fast-INT8 y MAGI-2-Omega-V1-INT8) para descargar las variantes INT8.

El paquete agrupa las tres variantes del modelo en un unico nodo: Super Fast (8 pasos en un film pequeno y 4 a tamano completo), Fast (10 pasos de segundo orden) y Quality (16 pasos). Su proposito es ofrecer una interfaz de generacion texto-a-video e imagen-a-video con pista de audio integrada, orientada a despliegues tanto en un solo GPU (mediante ComfyUI-MAGI2Wrapper, con streaming desde SSD) como en un cluster de cuatro DGX Sparks.

Es relevante ahora porque introduce una alternativa de generacion de video con audio dentro del ecosistema ComfyUI, con tiempos de generacion medidos (unos 7, 9 y 14 minutos para 5 segundos a 540p y 25 fps en cuatro DGX Sparks) y soporte para cancelacion inmediata y para pegar leyendas completas en JSON de MAGI-2. La licencia es no comercial y el proyecto es una modificacion no aprobada por los creadores de MAGI-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete de nodos no documento la arquitectura interna del modelo MAGI-2 subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (variantes Super Fast INT8 y V1 INT8 referenciadas en los repositorios de pesos) |
| Idiomas soportados | No disponibles |
| Licencia | MAGI Model Community License Agreement (uso no comercial; cualquier uso por organizacion con animo de lucro requiere permiso escrito de los creadores) |
| Formato de pesos | No disponible en este repositorio; los pesos residen en repositorios externos (MAGI-2-Omega-Super-Fast-INT8 y MAGI-2-Omega-V1-INT8) |

Nota: este repositorio contiene nodos personalizados de ComfyUI, no pesos del modelo. Los datos de arquitectura, parametros y contexto corresponden al modelo MAGI-2 original y a sus modificaciones, y no se detallan en la informacion disponible.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, difusion o hibrido), ni sobre el volumen de datos de entrenamiento, composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La model card del paquete de nodos no documenta estos aspectos.

Lo que si se describe es la capa de ejecucion: el nodo "MAGI-2 Omega (4 DGX Sparks)" coordina cuatro DGX Sparks mediante un archivo `ring.json`, muestra cada paso y permite cancelar en ComfyUI deteniendo los cuatro nodos en segundos; antes de ejecutar, libera la memoria retenida por ComfyUI porque MAGI-2 necesita casi toda la memoria de cada Spark. El nodo "MAGI-2 Omega Sampler (one GPU)" se integra con ComfyUI-MAGI2Wrapper, que transmite el modelo desde un SSD a una sola tarjeta grafica. La variante Fast emplea 10 pasos en lugar de 16, y Super Fast usa 4 pasos grandes pero 12 en total. El bucle de pasos del modo one-GPU produce exactamente los mismos numeros que el motor de cuatro Sparks probado, segun el autor, aunque la ruta a traves de encoder y decoder solo se ha probado con un sustituto del modelo grande y no con los archivos completos.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con pista de audio integrada.
- Generacion de video a partir de una imagen (image-to-video), mediante el flujo `_from-a-picture`.
- Tres modos de calidad/precision: Super Fast, Fast y Quality, seleccionables en un mismo nodo.
- Acepta como entrada texto plano o una leyenda completa de MAGI-2 en formato JSON.
- Ejecucion distribuida en cuatro DGX Sparks o en una sola GPU con streaming desde SSD.
- Visualizacion del progreso paso a paso y cancelacion inmediata de la generacion.
- Salida en formato de video normal de ComfyUI, que puede guardarse, cortarse o dividirse en imagenes y audio.
- Integracion como nodo de ComfyUI, con flujos accesibles desde Workflow, Browse Templates, ComfyUI-MAGI2-Omega.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal adicional ni soporte multilingue.

## Casos de uso

- Prototipado rapido de clips de video con sonido en ComfyUI: escribir una descripcion y obtener un clip de 5 segundos a 540p y 25 fps en unos 7 minutos (Super Fast) en cuatro DGX Sparks, suficiente para iterar sobre ideas antes de una produccion mas larga.
- Generacion de video a partir de una imagen fija con movimiento y audio: el flujo `_from-a-picture` permite animar fotografias o ilustraciones con sonido, util para piezas promocionales o contenido editorial.
- Exploracion de guiones cinematograficos: pegar una leyenda completa de MAGI-2 en formato JSON para controlar con precision la escena, el movimiento de camara y el audio, en lugar de una descripcion breve.
- Despliegue en un unico GPU con streaming desde SSD: usar el nodo Sampler junto a ComfyUI-MAGI2Wrapper para generar video en una workstation con una sola tarjeta, aunque cada paso lea el modelo desde disco.
- Investigacion sobre generacion de video con audio: el modo de 4 Sparks permite probar las tres variantes (8/4 pasos, 10 pasos de segundo orden y 16 pasos) con tiempos medidos comparables sobre el mismo hardware.
- Produccion de clips para redes sociales de baja duracion: la licencia no comercial permite crear contenido en entornos personales, academicos o de investigacion sin licencia comercial.
- Integracion en pipelines de postproduccion: la salida es un video de ComfyUI que puede guardarse, cortarse o separarse en imagenes y audio para montaje posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, CLIPScore, etc.) en la informacion disponible. El autor si publica tiempos de generacion medidos para 5 segundos de video a 540p y 25 fps sobre cuatro DGX Sparks:

| Version | Pasos | Tiempo (5 s, 540p, 25 fps en 4 DGX Sparks) |
|---|---|---|
| Super Fast | 8 pasos en un film pequeno y 4 a tamano completo | Aproximadamente 7 min |
| Fast | 10 pasos de segundo orden | Aproximadamente 9 min |
| Quality | 16 pasos | Aproximadamente 14 min |

## Requisitos de hardware

- Cuatro DGX Sparks en red (flujo principal `MAGI-2 Omega (4 DGX Sparks)`), con el archivo `ring.json` configurado y ComfyUI ejecutandose en el primer Spark del anillo.
- Una sola GPU con ComfyUI-MAGI2Wrapper en modo streaming desde SSD (flujo `MAGI-2 Omega Sampler (one GPU)`). No se detalla la VRAM minima requerida por tarjeta.
- MAGI-2 necesita casi toda la memoria de cada Spark, por lo que el nodo libera previamente lo que ComfyUI retiene.
- Variantes INT8 disponibles en repositorios separados (Super Fast INT8 y V1 INT8), lo que reduce los requisitos de memoria respecto a precision completa.
- Opciones de despliegue: ComfyUI con nodos personalizados; ComfyUI-MAGI2Wrapper para una GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se indican latencias ni throughput para tarjetas consumer (RTX 4090, etc.).
- En modo one-GPU, el autor advierte de que, si cada paso lee todo el modelo desde disco, la variante Fast (10 pasos) puede resultar mas rapida que Super Fast (12 pasos totales).
- Si `ring.json` incluye el propio ComfyUI en `busy_ports`, hay que quitarlo para evitar que espere a si mismo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (generacion de video con audio) con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Omega es una modificacion no oficial basada en el modelo MAGI; no esta hecha ni aprobada por los creadores de MAGI-2.
- Licencia MAGI Model Community License Agreement: solo uso no comercial; cualquier uso por una organizacion con animo de lucro requiere permiso escrito de los creadores. Se aplica la Politica de Uso Aceptable del Anexo 1 a todo descargador.
- Este repositorio no contiene archivos de modelo; hay que obtener los pesos de los repositorios INT8 externos.
- El modo one-GPU no se ha probado con los archivos completos del modelo: el bucle de pasos coincide numericamente con el motor de cuatro Sparks, pero la ruta de encoder y decoder solo se probo con un sustituto.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del generador de video.
- La model card esta redactada en ingles y no detalla parametros, contextos ni arquitectura, lo que limita la evaluacion tecnica del modelo subyacente.
- Los tiempos de generacion publicados corresponden exclusivamente a cuatro DGX Sparks; no hay datos para configuraciones consumer.
- Al ser un paquete de nodos con 0 descargas y publicado el mismo dia de su creacion, no existe evidencia de uso ni de estabilidad en produccion.

## Enlaces

- Repositorio principal: https://huggingface.co/ELEZIOR/ComfyUI-MAGI2-Omega
- Variante Super Fast INT8: https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8
- Variante Quality y Fast INT8: https://huggingface.co/ELEZIOR/MAGI-2-Omega-V1-INT8
- ComfyUI-MAGI2Wrapper (integracion one-GPU): https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Imagen del flujo Super Fast: https://huggingface.co/ELEZIOR/ComfyUI-MAGI2-Omega/resolve/main/workflow.jpg
