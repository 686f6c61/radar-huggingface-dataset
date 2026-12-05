# adriandj3/Liquid-Fusion-VL-2B-LiteRT

## Resumen

Liquid Fusion VL 2B LiteRT es la versión empaquetada para Android del modelo multimodal Liquid Fusion VL 2B, desarrollado por Adrian Ciprian Iancu (adriandj3). Se trata de una fusión de los modelos LFM3-1.7B (texto) y LFM3-VL-2B (visión) de Liquid AI, reparada posteriormente con ambos modelos padre como profesores, que da como resultado un único modelo de 2B parámetros capaz de leer imágenes, razonar, invocar herramientas y actuar como agente de interfaz gráfica en dispositivos móviles.

La relevancia de esta ficha concreta reside en su formato de despliegue: tres archivos LiteRT (`.litertlm`) de aproximadamente 2,08 GB cada uno, listos para Google AI Edge Gallery y para cualquier aplicación construida sobre LiteRT-LM. El decodificador va cuantizado a 4 bits (int4 blockwise-32, con embedding y proyección de salida en int8), mientras que el codificador visual se mantiene en float32. Los tres archivos comparten pesos y contexto de 8192 tokens; solo varía la resolución a la que se leen las imágenes.

El modelo está pensado para ejecución totalmente local y offline en teléfonos, con soporte declarado para 17 idiomas (incluido el español) y licencia LFM 1.0. Su punto fuerte declarado es el GUI grounding: localizar elementos en capturas de pantalla reales para automatizar interacciones en aplicaciones móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion de LFM3-1.7B (texto) y LFM3-VL-2B (vision) de Liquid AI; transformer multimodal con codificador visual y decodificador de lenguaje |
| Parametros totales | 2B (aproximado, segun denominacion del modelo) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8192 tokens (Gallery limita los modelos importados a 4096) |
| Tipos de cuantizacion | Decodificador int4 blockwise-32; embedding y proyeccion de salida int8; codificador visual float32 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM 1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | LiteRT-LM (.litertlm), tres variantes: quality_1024, everyday_768, fast_512 |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de modelos (model merge): se combinan los pesos de LFM3-1.7B, especializado en texto, y LFM3-VL-2B, especializado en visión, en un único modelo de 2B parámetros. Posteriormente, la fusión se "repara" usando ambos modelos padre como profesores, un proceso de destilación que busca recuperar las capacidades de cada progenitor tras la combinación de pesos. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

El empaquetado LiteRT se construyó a partir de la receta oficial de Google para LFM3-VL-2B (litert-samples) con tres modificaciones: resolución de imagen nativa en lugar de 512×512 fijo, contexto ampliado a 8192 tokens en lugar de 4096, y fijación de jax 0.12.0.1 (la versión 0.12.1 rompe la exportación con el error "failed to convert VHLO to v1.19.0"). El decodificador emplea el esquema de cuantización de la receta (int4 blockwise-32, int8 en embedding y proyección de salida) y el codificador visual se mantiene en float32 porque, según las notas de la propia receta, float16 pierde precisión en algunos tokens de imagen.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable.
- Comprensión de imágenes (image-text-to-text) con lectura a resolución nativa configurable (512, 768 o 1024 píxeles).
- GUI grounding: localización de elementos en capturas de pantalla de móvil, web y escritorio.
- Agente de interfaz gráfica (computer-use): planificación y ejecución de tareas multi-paso sobre pantallas.
- Tool calling / function calling para integración con herramientas externas.
- Capacidades multilingües en 17 idiomas, incluido el español.
- Ejecución totalmente offline y on-device en Android mediante LiteRT-LM.
- Tres perfiles de inferencia (calidad, equilibrio y velocidad) que intercambian precisión de lectura de imagen por latencia.

## Casos de uso

- Automatización de tareas en el teléfono: el modelo puede actuar como agente de interfaz gráfica leyendo capturas de pantalla y localizando botones e iconos para ejecutar flujos multi-paso, gracias a los 8192 tokens de contexto que permiten mantener una traza de razonamiento larga junto a la imagen.
- Asistencia a usuarios con discapacidad visual: descripción de pantallas y localización de elementos concretos ("el botón de enviar", "el icono de ajustes") en tiempo real y sin conexión, usando la variante de 1024 píxeles para iconos pequeños.
- Pruebas automatizadas de aplicaciones móviles: integración en pipelines de QA que necesitan verificar la presencia y posición de elementos de UI en capturas, con la variante de 512 píxeles para iteraciones rápidas y la de 1024 para validación fina.
- Atención al cliente en dispositivo: respuestas multi-turno con contexto de 8192 tokens y tool calling para consultar datos locales, sin enviar información sensible a la nube.
- Procesamiento de documentos y formularios en el móvil: lectura de capturas densas o documentos con la variante quality_1024, extrayendo texto e interpretando la disposición visual.
- Asistente de productividad offline: resumen y razonamiento sobre texto e imágenes en aplicaciones LiteRT-LM integradas, con temperatura baja (0,1) y top-k 50 para respuestas deterministas.
- Prototipado de aplicaciones edge con IA: uso de los tres archivos como referencia para desarrolladores que construyen sobre LiteRT-LM y necesitan medir el equilibrio entre resolución de imagen, latencia y consumo de RAM.

## Benchmarks y rendimiento

Resultados de ScreenSpot-v2 (split móvil completo, 501 capturas de teléfono) reportados por el autor con el runtime LiteRT-LM, thinking activado, temperatura 0,1, top-k 50 y penalización de repetición 1,1:

| Archivo | Resolución | ScreenSpot-v2 móvil | Texto | Iconos | Velocidad relativa |
|---|---|---|---|---|---|
| quality_1024 | 1024×1024 | 93,6 | 98,3 | 87,2 | 1,0× |
| everyday_768 | 768×768 | 91,4 | 97,9 | 82,5 | 1,5× |
| fast_512 | 512×512 | 83,2 | 91,4 | 72,0 | 2,2× |

Comparativa con especialistas en GUI citada por el autor (mismas 501 capturas, datos del paper de UI-TARS):

| Modelo | Texto | Iconos |
|---|---|---|
| UI-TARS-7B | 96,9 | 89,1 |
| UI-TARS-2B | 95,2 | 79,1 |
| Liquid Fusion VL 2B (quality_1024) | 98,3 | 87,2 |

Rendimiento medido en un POCO X7 Pro (MediaTek Dimensity 8400, GPU Mali-G720, 12 GB de RAM) dentro de Gallery 1.0.23:

| Archivo | Acelerador | Velocidad de escritura | Primer token | RAM en uso |
|---|---|---|---|---|
| Quality | GPU | 12,9 tok/s | 1,96 s | 5,7 GB |
| Quality | CPU | 9,7 tok/s | 3,12 s | 5,0 GB |
| Everyday | GPU | 12,6 tok/s | 1,94 s | 4,4 GB |
| Everyday | CPU | 11,3 tok/s | 3,21 s | 3,6 GB |
| Fast | GPU | 11,6 tok/s | 1,98 s | 3,6 GB |
| Fast | CPU | 12,0 tok/s | 3,10 s | 3,0 GB |

## Requisitos de hardware

- Espacio en disco: aproximadamente 2,08 GB por archivo `.litertlm`; los tres archivos pueden convivir pero solo se carga uno a la vez.
- RAM en uso durante la inferencia: entre 3,0 GB (Fast en CPU) y 5,7 GB (Quality en GPU).
- GPU recomendada: Mali-G720 u equivalente en Android; la GPU reduce el tiempo hasta el primer token unas 1,6 veces respecto a CPU.
- Advertencia de memoria: Quality en GPU requiere unos 5,7 GB de RAM; en teléfonos con menos memoria libre la GPU empieza a hacer swapping y se ralentiza mucho, por lo que conviene usar CPU o el archivo Everyday.
- Cabe en GPU de consumo en el sentido de que está diseñado para GPUs integradas de teléfono; no se reportan requisitos para GPU de escritorio (A100, H100, RTX 4090) porque el formato LiteRT está orientado a edge.
- Opciones de despliegue: Google AI Edge Gallery (importación local o desde Hugging Face), cualquier aplicación construida sobre LiteRT-LM.
- Latencia y throughput: primer token de 1,94 a 3,21 s según archivo y acelerador; escritura de 9,7 a 12,9 tok/s en el dispositivo medido.
- Configuración recomendada en Gallery: max tokens 4096, top-k 50, top-p 1,0, temperatura 0,1 (con punto decimal), soporte de imagen y de pensamiento activados, aceleradores GPU y CPU con GPU seleccionada en ajustes de chat.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-v2 texto | ScreenSpot-v2 iconos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Liquid Fusion VL 2B (quality_1024) | 2B | 8192 | 98,3 | 87,2 | LFM 1.0 | LiteRT para Android en HF |
| UI-TARS-2B | 2B | no disponible | 95,2 | 79,1 | no disponible | no disponible en la información |
| UI-TARS-7B | 7B | no disponible | 96,9 | 89,1 | no disponible | no disponible en la información |

Los datos de UI-TARS provienen del paper citado por el autor y se refieren exclusivamente a las mismas 501 capturas móviles; no se dispone de comparativas con otros modelos pequeños multimodales en la información proporcionada.

## Limitaciones y advertencias

- La variante Everyday pierde unos 2 puntos frente a Quality y la Fast unos 10, principalmente en iconos pequeños.
- En las pruebas del autor, entre 2 y 7 respuestas de 501 con razonamiento muy largo alcanzaron el límite de 2048 tokens de salida y volvieron vacías.
- Gallery limita los modelos importados a 4096 tokens de contexto aunque los archivos soporten 8192; para aprovechar el contexto completo hay que llamar directamente a LiteRT-LM.
- El consumo de RAM en GPU (hasta 5,7 GB) puede provocar swapping y ralentización severa en dispositivos con poca memoria libre.
- No se han publicado en la información disponible datos sobre sesgos, tasas de alucinación ni evaluaciones independientes del modelo.
- La licencia LFM 1.0 es una licencia "other" con nombre propio; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El modelo está orientado a ejecución en Android mediante LiteRT; no se documentan rutas de despliegue en servidor, vLLM, llama.cpp ni Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es de 0.0 GB, lo que sugiere que los archivos pueden no estar completamente subidos o indexados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B-LiteRT
- Modelo base (página principal con benchmarks completos): https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Perfil de Hugging Face del autor: https://huggingface.co/adriandj3
- LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- GitHub del autor: https://github.com/ArtyomITA
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Receta oficial de Google para LFM3-VL-2B: https://github.com/google-ai-edge/litert-samples/tree/main/models/lfm/lfm3_vl_2b
- Imagen explicativa del proceso de creación: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B/resolve/main/assets/how-it-was-made-slide.png
