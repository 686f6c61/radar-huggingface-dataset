# hex-community/wan2.2-i2v-a14b

## Resumen

hex-community/wan2.2-i2v-a14b es una conversión empaquetada del modelo Wan 2.2 I2V-A14B de Wan-AI, un modelo de generación de vídeo a partir de imagen (image-to-video) al que se han fusionado los LoRA destilados de 4 pasos de lightx2v. El resultado se distribuye como un único fichero HNF v10 (27,3 GB) para ejecutarse en el motor Héctor, un motor de inferencia local en C++/CUDA desarrollado por andres-agv, que carga los bloques del transformer en RAM y los mueve a la GPU de uno en uno.

La finalidad práctica es permitir inferencia local de image-to-video en tarjetas de consumo: con los LoRA de 4 pasos ya integrados no hace falta aplicar aceleradores adicionales, y el pico de VRAM medido en una RTX 4070 Ti a 1280×720 fue de 7,2 GB incluyendo el escritorio. El modelo toma una foto como primer fotograma y un texto que describe la acción, y devuelve un MP4 H.264 de 81 fotogramas (5 s a 16 fps) sin audio.

Es relevante porque evita el flujo habitual de difusión con decenas de pasos: los LoRA de destilación reducen la inferencia a 4 pasos, el quantizado del transformer (HQ8, HQ52 y HQ44 según la sensibilidad de cada matriz) y del text encoder UMT5-XXL (HQ8) reduce el peso a un único contenedor, y el motor trocea el modelo por bloques para que quepa en GPU de gama media. Los pesos originales y los LoRA se publican bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión image-to-video (transformer) de Wan 2.2, con doble transformer de ruido (A14B), text encoder UMT5-XXL y VAE; LoRA de 4 pasos fusionados |
| Parametros totales | no disponible (repo de 27,3 GB; los pesos están cuantizados y repaquetados en HQ8/HQ52/HQ44) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación de 81 fotogramas, 5 s a 16 fps) |
| Tipos de cuantizacion | HQ8, HQ52 y HQ44 según la sensibilidad de cada matriz, con importancia; text encoder UMT5-XXL en HQ8 |
| Idiomas soportados | no disponible (el prompt de texto se procesa con UMT5-XXL, multilingüe; no se detallan los idiomas evaluados) |
| Licencia | apache-2.0 |
| Formato de pesos | HNF v10 (contenedor único; los tensores están renombrados y repaquetados, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La base es Wan-AI/Wan2.2-I2V-A14B, un modelo de difusión image-to-video de Wan 2.2 con dos transformers (de ahí el sufijo A14B) que procesan el ruido en la generación, acompañados de un codificador de texto UMT5-XXL y un VAE que codifica la imagen de entrada y decodifica fotogramas. Sobre estos pesos se han fusionado dentro de los dos transformers los LoRA de 4 pasos de lightx2v (…_lightx2v_4step_1022), lo que destila la difusión a 4 pasos de denoise; además se precompute la modulación de timesteps para esos 4 pasos.

La conversión a HNF v10 no entrena pesos: aplica los LoRA, precomputea timesteps, renombra y repaqueta tensores y cuantiza los dos transformers y el text encoder, guardando también el tokenizer y los ajustes de generación dentro del fichero. Frente a los pesos originales en diffusers, con la misma entrada, la salida de cada paso difiere un 1,5-6,6 % (medido sobre tres fotos). No hay información sobre datos de entrenamiento, número de tokens ni procesos de RLHF/DPO para el modelo base en la información disponible.

## Capacidades

- Generación de vídeo a partir de una imagen fija (la foto se usa como primer fotograma) más un prompt de texto que describe la acción.
- Ejecución en 4 pasos de difusión gracias a los LoRA destilados ya fusionados.
- Salida en MP4 H.264 sin audio, a resolución configurable (por proporción de la foto o con `--width`/`--height` recortando al centro) y con longitud por defecto de 81 fotogramas (5 s a 16 fps).
- Control por prompt de acción: el texto debe describir movimiento, no la imagen, para que el vídeo se mueva.
- Inferencia local en C++/CUDA mediante el motor Héctor, con carga por bloques del transformer (los bloques viven en RAM y pasan a la GPU de uno en uno).
- Codificación de vídeo con NVENC (requiere GPU NVIDIA con NVENC).
- No incluye filtro de contenido añadido en esta conversión.

## Casos de uso

- **Prototipado rápido de ideas de vídeo:** animar una viñeta o ilustración con un prompt de acción y obtener en menos de dos minutos (69 s para los 4 pasos a 480×832 en una RTX 4070 Ti) un clip de 5 s para validar una idea antes de producir a mayor calidad.
- **Creación de contenido para redes sociales:** generar clips verticales 480×832 (proporción de foto de móvil) a partir de una imagen de producto o de un personaje, sin depender de servicios en la nube ni de suscripciones de API.
- **Previsualización de storyboards:** dar a una fotografía o key art el movimiento previsto en una escena (cámara estática, acción del personaje) para revisar la intención antes de rodar o renderizar 3D.
- **Animación de assets para videojuegos y motion design:** producir animaciones cortas (5 s) de un sprite, retrato o entorno a partir de una imagen y reintegrarlas en un pipeline de edición; la inferencia local permite iterar sin coste por generación.
- **Investigación en difusión de vídeo:** disponer de un checkpoint cuantizado y repaquetado con el que comparar el efecto de la cuantización HQ8/HQ52/HQ44 y de la fusión de LoRA frente a los pesos diffusers (diferencias del 1,5-6,6 % por paso), con ejecución reproducible en GPU de consumo.
- **Automatización por lotes offline en estaciones de trabajo:** generar variaciones de clips a partir de una biblioteca de fotos con `wan22_generate` en la rama `wan22` del motor, aprovechando que los bloques del transformer van de RAM a GPU en streaming y que el flujo solo necesita alrededor de 12 GB de RAM libres.
- **Edición con imagen de inicio controlada:** partir siempre de un frame real (foto de producto, plano grabado) para que la continuidad visual del vídeo generado dependa de la imagen y no de la aleatoriedad del prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, métricas de vídeo como FVD) en la información disponible. Solo hay dos medidas del autor de la conversión: la diferencia por paso frente a los pesos diffusers (1,5-6,6 % con la misma entrada, sobre tres fotos) y los tiempos de inferencia del motor Héctor en una RTX 4070 Ti con Linux, 30 GB de RAM y 81 fotogramas (5 s a 16 fps):

| Etapa | 480×832 | 1280×720 |
|---|---|---|
| Foto pasada por el VAE | 8,5 s | 20 s |
| Text encoder | 7 s | 5 s |
| Los 4 pasos de difusión | 69 s | 265 s |
| VAE y codificación H.264 | 16 s | 37 s |

El primer vídeo añade unos 30 s para leer los transformers.

## Requisitos de hardware

- GPU NVIDIA desde la serie RTX 20 en adelante, con NVENC para la codificación H.264.
- VRAM: pico medido de 7,2 GB en una RTX 4070 Ti a 1280×720 incluyendo el escritorio; vídeos generados solo en una tarjeta de 12 GB sobre Linux hasta la fecha.
- RAM: unos 22 GB disponibles para mantener los dos transformers cargados; con unos 12 GB se leen de disco de uno en uno.
- No probado en Windows ni en tarjetas de 8 GB.
- Despliegue: motor Héctor (rama `wan22`, aún sin release; compilación desde fuente con `wan22_generate`). No aplica vLLM, llama.cpp ni Ollama, al no estar los pesos en safetensors ni GGUF.
- Latencia y throughput estimados: 480×832 en torno a 100 s totales de primera generación (más cooldown de carga del modelo) y 1280×720 en torno a 327 s, según las tablas del autor.
- El transformer no cabe entero en GPU: opera por bloques desde RAM, por lo que la memoria del sistema y el ancho de banda PCIe condicionan el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hex-community/wan2.2-i2v-a14b | no disponible (repo de 27,3 GB cuantizado) | 81 fotogramas, 5 s a 16 fps | no disponible (travel/benchmarks) | apache-2.0 | Hugging Face, formato HNF v10; rama `wan22` del motor Héctor |
| Wan-AI/Wan2.2-I2V-A14B | no disponible en la información | no disponible | referencia para la comparación: diferencia de 1,5-6,6 % por paso frente a esta conversión | apache-2.0 | Hugging Face, pesos originales y diffusers |
| lightx2v/Wan2.2-Distill-Loras | LoRA (no disponible) | no aplica | destilación a 4 pasos | apache-2.0 | Hugging Face, LoRA separados para aplicar sobre Wan 2.2 |

No se dispone de datos de otros modelos image-to-video en la información proporcionada para comparar rendimiento o calidad.

## Limitaciones y advertencias

- Esta conversión no añade filtro de contenido; el uso responsable queda ligado a los términos de la model card original de Wan-AI.
- Solo se ha probado la generación de vídeo en tarjetas de 12 GB sobre Linux; no hay resultados en Windows ni en GPU de 8 GB.
- La rama `wan22` del motor Héctor no está en un release; hay que compilarla desde el repositorio y el formato HNF v10 no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La cuantización HQ8/HQ52/HQ44 y la fusión de LoRA introducen una desviación de 1,5-6,6 % por paso respecte a los pesos originales; no hay evaluación publicada de calidad de vídeo (FVD u otras) para esta conversión.
- El detalle fino de objetos rápidos puede cambiar mientras se mueven; un prompt que solo describa la foto produce vídeos que apenas se mueven.
- La salida es H.264 sin audio; no hay soporte de audio en esta conversión.
- Riesgo de sesgos y de contenido no deseado heredado del modelo base; no se documentan idiomas evaluados ni sesgos conocidos en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar los términos de uso responsable del modelo original publicado por Wan-AI.
- El peso (27,3 GB) y la necesidad de 22 GB de RAM para mantener los transformers cargados limitan el despliegue en estaciones de trabajo de gama media.

## Enlaces

- Hugging Face: https://huggingface.co/hex-community/wan2.2-i2v-a14b
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- LoRA de 4 pasos: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Motor Héctor (C++/CUDA): https://github.com/andres-agv/Hector-engine-v1.1
