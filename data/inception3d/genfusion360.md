# Inception3D/GenFusion360

## Resumen

GenFusion360 es un sistema de reconstruccion 3D y generacion de panoramas desarrollado por Inception3D, publicado en Hugging Face bajo licencia Apache 2.0. El modelo convierte unas pocas fotografias en una escena 3D explorable representada mediante Gaussian Splatting (3DGS), y a medida que se anaden fotos actualiza los panoramas existentes y genera vistas desde nuevas posiciones de camara.

El repositorio distribuye tres checkpoints: `global3dgs.safetensors` para la reconstruccion de la escena, y dos adaptadores generadores de panoramas, `generator.safetensors` (14B, sobre Wan2.1-I2V-14B-480P) y `generator-5b.safetensors` (5B, con el VAE de Wan2.2-TI2V-5B). La propuesta encaja en la linea de trabajo de "memoria panoramica evolutiva": la escena se refina incrementalmente con cada imagen nueva en lugar de requerir un dataset completo de antemano.

Es relevante ahora porque combina generacion de video/imagen panoramica con reconstruccion 3D Gaussian Splatting en un unico pipeline, y porque ofrece una variante de 5B parametros que reduce los requisitos de hardware frente al generador de 14B. El repo ocupa 13,6 GB e incluye pesos en formato safetensors; la model card no detalla arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el generador se basa en Wan2.1-I2V-14B-480P y Wan2.2-TI2V-5B; la reconstruccion usa Gaussian Splatting 3D) |
| Parametros totales | 14B (variante GenFusion360-14B) y 5B (variante GenFusion360-5B); `global3dgs.safetensors` no especificado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del sistema. Por los checkpoints publicados se deduce que GenFusion360 se compone de dos piezas: un generador de panoramas basado en los modelos de video-imagen Wan (Wan2.1-I2V-14B-480P para la variante de 14B y Wan2.2-TI2V-5B con su VAE para la de 5B), que produce vistas panoramicas desde nuevas posiciones de camara, y un modulo de reconstruccion 3D representado con Gaussian Splatting (`global3dgs.safetensors`), que mantiene la escena global y la actualiza cuando se incorporan nuevas imagenes.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas concretas en la informacion disponible. El concepto declarado en la model card es una "memoria panoramica evolutiva": los panoramas existentes se actualizan y se generan vistas coherentes desde camaras nuevas a medida que crece el conjunto de fotos de entrada.

## Capacidades

- Reconstruccion 3D de escenas a partir de unas pocas fotografias mediante Gaussian Splatting, bien solo con fotos o combinando fotos con panoramas generados.
- Generacion de imagenes panoramicas desde nuevas posiciones de camara.
- Actualizacion incremental de panoramas existentes al anadir nuevas fotografias ("memoria panoramica evolutiva").
- Reconstruccion autonoma: el checkpoint `global3dgs.safetensors` permite reconstruir sin ejecutar el generador.
- Dos niveles de generacion: adaptador de 14B sobre Wan2.1-I2V-14B-480P y modelo de 5B con el VAE de Wan2.2-TI2V-5B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no disponible mas detalle.
- Capacidades especiales: generacion de vistas condicionada por camara y reconstruccion 3D explorable.

## Casos de uso

- Reconstruccion de interiores a partir de fotos de movil: el usuario toma unas pocas imagenes de una habitacion, ejecuta `global3dgs.safetensors` y obtiene una escena 3D explorable con Gaussian Splatting; el pipeline incremental permite ir anadiendo fotos y refinando la reconstruccion.
- Generacion de panoramas para realidad virtual y recorridos inmersivos: con el generador de 14B se crean vistas panoramicas desde posiciones de camara nuevas, utiles para experiencias 360 en visores VR.
- Digitalizacion de inmuebles para visitas virtuales: combinando fotos reales con panoramas generados se completa la cobertura de zonas con pocas capturas, reduciendo el numero de fotografias necesario en un inmueble.
- Prototipado de escenarios para videojuegos y simulacion: a partir de unos bocetos o fotos de referencia se reconstruye una escena explorable que sirve como base para level design o entrenamiento en simulador.
- Planificacion de captura fotografica: el modelo genera vistas desde angulos no fotografiados, lo que permite anticipar que tomas adicionales mejorarian una reconstruccion antes de desplazarse al lugar.
- Despliegue con recursos limitados mediante la variante de 5B: al usar el modelo de 5B con el VAE de Wan2.2-TI2V-5B se reduce el coste computacional frente al generador de 14B, adecuado para estaciones de trabajo con una sola GPU.
- Investigacion en reconstruccion 3D generativa: el codigo y los pesos Apache 2.0 permiten reproducir el pipeline y experimentar con la actualizacion incremental de panoramas y la fusion de fotos reales con vistas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamano de pesos, un generador de 14B en fp16 requiere del orden de 28 GB solo para pesos, y uno de 5B del orden de 10 GB; ambos extremos son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU consumer: la variante de 5B es la opcion mas plausible para GPUs consumer de gama alta; la de 14B exige, por tamano, GPUs de clase A100/H100 o multi-GPU. No hay confirmacion del autor.
- Opciones de despliegue: el repositorio de codigo (github.com/Inception3D/GenFusion360) incluye una guia de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Los generadores requieren descargar archivos adicionales de Wan.
- Latencia y throughput estimados: no disponible.
- Nota de descarga: el repo completo ocupa 13,6 GB; para reconstruccion sola solo hace falta `global3dgs.safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenFusion360 | 14B / 5B (generadores) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face + GitHub |
| Wan2.1-I2V-14B-480P | 14B | No disponible | Base del generador de 14B | No disponible en esta ficha | Requerido como dependencia |
| Wan2.2-TI2V-5B | 5B | No disponible | Base del generador de 5B | No disponible en esta ficha | Requerido como dependencia |

No se dispone de informacion sobre otros sistemas de reconstruccion 3D generativa comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo solo declara ingles como idioma y no se documentan sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al generar vistas panoramicas desde camaras nuevas, las zonas no observadas en las fotos son inferidas por el generador y pueden no corresponderse con la realidad.
- Limitaciones de contexto o idioma: solo ingles declarado; no hay datos sobre resolucion maxima de entrada ni numero maximo de fotos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los generadores dependen de los modelos Wan; deben revisarse las licencias de Wan2.1 y Wan2.2 antes de un uso comercial.
- Caveats para produccion: no hay benchmarks, no se documenta la arquitectura interna ni los datos de entrenamiento, y el repo tiene 0 descargas y 3 likes, por lo que el soporte comunitario es minimo. El pipeline requiere descargar archivos adicionales de Wan y seguir la guia de inferencia del repositorio.
- El enlace a la publicacion (Paper) aparece vacio en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Inception3D/GenFusion360
- Repositorio de codigo: https://github.com/Inception3D/GenFusion360
- Pagina del proyecto: https://sibo2rr.github.io/GenFusion360/
- Checkpoint de reconstruccion: https://huggingface.co/Inception3D/GenFusion360/resolve/main/global3dgs.safetensors
- Generador 14B: https://huggingface.co/Inception3D/GenFusion360/resolve/main/generator.safetensors
- Generador 5B: https://huggingface.co/Inception3D/GenFusion360/resolve/main/generator-5b.safetensors
