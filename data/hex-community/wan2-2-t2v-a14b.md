# hex-community/wan2.2-t2v-a14b

## Resumen

`hex-community/wan2.2-t2v-a14b` es una conversión cuantizada y empaquetada del modelo de generación de vídeo a partir de texto Wan 2.2 T2V-A14B (desarrollado por el equipo Wan de Alibaba), con los LoRA de destilación a 4 pasos de lightx2v ya fusionados en los pesos. El resultado se distribuye como un único fichero HNF v10 (27,2 GB) listo para el motor Héctor, un runtime de inferencia local en C++/CUDA.

El problema que resuelve es el de ejecutar un modelo de difusión de vídeo de 14B parámetros en GPUs de consumo (desde la serie RTX 20) sin necesidad de infraestructura de servidor: los bloques del transformer residen en RAM y se transfieren a la GPU uno a uno, y la cuantización mixta (HQ8, HQ52 y HQ44 según la sensibilidad de cada matriz) reduce el peso del modelo manteniendo la calidad percibida.

Es relevante porque combina tres optimizaciones poco habituales en un mismo artefacto: destilación a 4 pasos (frente a las decenas de pasos típicas en difusión de vídeo), cuantización selectiva por bloques (los 15 primeros bloques de cada transformer concentran más del 90 % del error de cuantización y reciben formatos más finos) y un formato de contenedor propio con tokenizer y ajustes de generación embebidos, lo que permite generar un MP4 H.264 con un solo comando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo basada en transformers (dos transformers de ruido, high noise y low noise) con codificador de texto UMT5-XXL y VAE |
| Parametros totales | 14B (denominación A14B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQ8, HQ52 y HQ44 (cuantización mixta por matriz con importancia); text encoder en HQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor único de 27,2 GB; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Wan 2.2 T2V-A14B emplea una arquitectura de difusión para texto a vídeo con dos transformers (uno para ruido alto y otro para ruido bajo) que operan sobre latentes del VAE, condicionados por un codificador de texto UMT5-XXL. La conversión de hex-community fusiona los LoRA de destilación a 4 pasos (`…_lightx2v_4step_1217`) en ambos transformers, precomputa la modulación de timesteps para los 4 pasos, renombra y reempaqueta los tensores en el contenedor HNF v10, y cuantiza los transformers y el codificador de texto.

La innovación técnica principal es la asignación de precisión por bloques: los 15 primeros bloques de cada transformer generan más del 90 % del error de cuantización, por lo que reciben formatos más finos (HQ8/HQ52) mientras el resto usa HQ44. Con la misma semilla el vídeo no es idéntico píxel a píxel a los pesos FP16, pero la escena y la calidad percibida son equivalentes según el autor. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resolución hasta 1280×720, con 81 frames por defecto (5 s a 16 fps).
- Salida en un único fichero H.264 MP4, con el VAE y la codificación incluidos en el pipeline.
- Generación en 4 pasos de difusión gracias a los LoRA destilados ya fusionados (no requieren LoRA de velocidad adicional).
- Soporte de LoRA de estilo, movimiento o personaje compatibles con Wan 2.2 T2V-A14B, aplicables en tiempo de generación sin reconversión (`--lora high_noise.safetensors,low_noise.safetensors,0.8`).
- Control de semilla (`--seed`) y de resolución (`--width`, `--height`) por línea de comandos.
- Tokenizer y ajustes de generación embebidos en el propio fichero HNF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada más allá del texto.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeos de 5 s a 720p en 4 pasos, adecuado para prototipado rápido de piezas para redes sociales sin depender de servicios en la nube.
- Previsualización de guiones y storyboards: convertir descripciones textuales de escenas en clips de referencia para equipos de producción antes de rodar.
- Creación de contenido para blogs y webs: generar clips de acompañamiento (por ejemplo, paisajes o animaciones de producto) en una estación de trabajo con una RTX 4070 Ti en menos de 5 minutos por clip a 720p.
- Investigación en difusión de vídeo: el formato HNF con cuantización mixta por bloques permite estudiar el impacto de la precisión en los primeros 15 bloques sobre la calidad final, con un runtime C++/CUDA abierto.
- Personalización de estilo con LoRA: aplicar LoRA de estilo o personaje entrenados para Wan 2.2 en tiempo de generación para mantener coherencia visual en una serie de clips.
- Despliegue local con requisitos de privacidad: al ejecutarse íntegramente en local (GPU NVIDIA con NVENC y ~22 GB de RAM), es apto para entornos donde el contenido no puede salir a servicios externos.
- Evaluación comparativa de motores de inferencia: sirve como banco de pruebas para medir latencia de transferencia de bloques RAM-GPU en GPUs de 11-12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta tiempos de generación medidos en Linux con 30 GB de RAM y 81 frames (5 s a 16 fps):

| Configuración | RTX 4070 Ti, 832×480 | RTX 4070 Ti, 1280×720 | RTX 2080 Ti, 832×480 |
|---|---|---|---|
| 4 pasos de difusión | 69 s | 273 s (con LoRA de estilo) | 158 s (con LoRA de estilo) |
| VAE y H.264 | 16 s | 36 s | 21 s |

Añadir unos 7 s para el codificador de texto y, para el primer vídeo, unos 30 s para leer los transformers.

## Requisitos de hardware

- GPU NVIDIA desde la serie RTX 20 en adelante, con soporte NVENC (necesario para la codificación H.264).
- VRAM: probado en tarjetas de 11 y 12 GB; no probado en tarjetas de 8 GB. Los bloques del transformer residen en RAM y pasan a la GPU de uno en uno, por lo que la VRAM necesaria es moderada.
- RAM: unos 22 GB disponibles para mantener ambos transformers cargados; con unos 12 GB se leen de disco uno a uno.
- Almacenamiento: 27,2 GB para el fichero HNF.
- Sistemas operativos: probado en Linux; no probado en Windows.
- Despliegue: motor Héctor (rama `wan22`, aún no incluida en una release), compilado desde el repositorio `andres-agv/Hector-engine-v1.1`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, entre 85 s (832×480 en RTX 4070 Ti, sumando difusión y VAE) y 309 s (720p en RTX 4070 Ti) por clip de 5 s, más ~7 s de codificador de texto y ~30 s de carga inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Pasos de inferencia | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| hex-community/wan2.2-t2v-a14b (esta ficha) | 14B | 81 frames (5 s a 16 fps), hasta 1280×720 | 4 (LoRA destilados fusionados) | Apache 2.0 | HNF v10; motor Héctor (C++/CUDA) |
| Wan-AI/Wan2.2-T2V-A14B | 14B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | pesos originales (safetensors, presumiblemente) |
| lightx2v/Wan2.2-Distill-Loras | LoRA sobre Wan 2.2 T2V-A14B | no disponible | 4 (destilación) | no disponible en esta ficha | LoRA safetensors |

La comparativa se limita a los artefactos citados en la información disponible; no se dispone de datos de otros modelos de texto a vídeo para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La conversión no añade filtro de contenido; el autor remite a la model card original de Wan 2.2 T2V-A14B para los términos de uso responsable.
- Con la misma semilla, el vídeo no es idéntico píxel a píxel a los pesos FP16: la escena es la misma o muy similar, con calidad equivalente según el autor, pero no hay garantía de reproducibilidad exacta frente al modelo original.
- La cuantización mixta introduce error, concentrado en los primeros 15 bloques de cada transformer (más del 90 % del error total); el resto de bloques usa HQ44.
- El soporte de Wan 2.2 en el motor Héctor está en la rama `wan22` y no en una release; requiere compilación manual.
- Solo probado en Linux y en GPUs de 11-12 GB; no hay pruebas en Windows ni en tarjetas de 8 GB.
- Requiere NVENC para la codificación H.264; GPUs sin NVENC no están soportadas según los requisitos.
- Requiere ~22 GB de RAM para mantener ambos transformers cargados; con menos RAM la inferencia se degrada a lectura desde disco.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto del condicionador de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/hex-community/wan2.2-t2v-a14b
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- LoRA de destilación a 4 pasos: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
