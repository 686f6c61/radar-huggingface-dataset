# hex-community/wan2.2-i2v-a14b

## Resumen

Wan 2.2 I2V-A14B en formato HNF v10 es una conversión del modelo de generación de vídeo a partir de imagen (image-to-video) de Wan-AI, realizada por la comunidad hex-community para el motor de inferencia local Héctor (C++/CUDA). El modelo recibe una fotografía y un texto descriptivo: la foto actúa como primer fotograma y el texto indica qué acción debe ocurrir a continuación, produciendo un MP4 H.264 sin audio.

La particularidad de esta conversión es que integra los LoRA de destilación de 4 pasos publicados por lightx2v, de modo que la generación completa requiere solo cuatro pasos de difusión en lugar del proceso estándar. Todo el pipeline (dos transformers, codificador de texto UMT5-XXL y VAE) se empaqueta en un único fichero de 27,3 GB con cuantización mixta HQ8/HQ52/HQ44.

Es relevante porque permite ejecutar un modelo de vídeo de escala A14B en GPUs de consumo: según las mediciones del autor, 8 GB de VRAM bastan para generar vídeo a 1280×720, con tiempos de entre 3 y 10 minutos para clips de 81 fotogramas (5 segundos a 16 fps). La licencia es Apache 2.0 y el fichero está orientado exclusivamente al motor Héctor, no a difusores estándar como diffusers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para image-to-video (Wan 2.2 I2V-A14B) con dos transformers y LoRA de destilación de 4 pasos integrados |
| Parámetros totales | No disponible (nomenclatura A14B del modelo base; conteo exacto no publicado en la información disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (modelo de vídeo; no aplica ventana de contexto textual) |
| Tipos de cuantización | HQ8, HQ52 y HQ44 según la sensibilidad de cada matriz, con información de importancia; codificador de texto UMT5-XXL en HQ8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (fichero único `wan2.2-i2v-a14b-4steps.v10.hnf`, 27,3 GB); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La conversión parte de Wan-AI/Wan2.2-I2V-A14B, un modelo de difusión para generación de vídeo condicionada por imagen, y le incorpora los LoRA de destilación de 4 pasos de lightx2v (`Wan2.2-Distill-Loras`, variante `…_lightx2v_4step_1022`). Los LoRA se fusionan en los dos transformers y la modulación de timesteps se precalcula para los cuatro pasos, de forma que el sampler no necesita la trayectoria completa de ruido a vídeo.

El pipeline incluye VAE (codificador y decodificador), dos transformers cuantizados con precisión variable según la sensibilidad de cada matriz, y el codificador de texto UMT5-XXL en HQ8. Los tensores se renombran y reempaquetan en el contenedor HNF v10; el tokenizer y los ajustes de generación quedan almacenados dentro del fichero. No se ha añadido filtro de contenido en la conversión. El autor reporta que, frente a los pesos originales en diffusers con la misma entrada, la salida de cada paso difiere entre un 1,5 % y un 6,6 % en tres fotografías de prueba.

## Capacidades

- Generación de vídeo a partir de una imagen fija y una descripción textual de la acción.
- Salida en H.264 MP4 sin audio.
- Resolución configurable: mediciones del autor a 480×832 y 1280×720, con recorte centrado si se especifican ancho y alto.
- Duración de 81 fotogramas (5 segundos a 16 fps) en las pruebas reportadas.
- Inferencia en 4 pasos de difusión gracias a los LoRA de destilación ya fusionados.
- Ejecución local en Windows y Linux mediante el motor Héctor, con protocolo de runtime y utilidad de línea de comandos `wan22_generate`.
- No soporta generación de vídeo solo a partir de texto: la fotografía es obligatoria.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni multilingüismo en la información disponible.

## Casos de uso

- Animación de retratos y fotos de producto: el modelo toma una imagen fija como primer fotograma y anima la acción descrita, útil para prototipos de publicidad o presentaciones con material fotográfico existente.
- Previsualización de guiones: un guionista puede convertir un storyboard en clips de 5 segundos a 1280×720 para validar ritmo y encuadre antes de una producción mayor.
- Prototipado de escenas para videojuegos o animación: generar clips cortos a partir de capturas de concepto, con la ventaja de ejecutarse en una GPU de consumo de 8-12 GB.
- Creación de contenido para redes sociales: clips verticales u horizontales de 5 segundos animando una única imagen, con tiempos de generación de entre 3 y 10 minutos según hardware.
- Investigación en modelos de difusión de vídeo: el fichero permite reproducir el pipeline destilado de 4 pasos sin montar diffusers, comparando resultados frente a los pesos originales.
- Automatización de montajes con material fotográfico: integrar `helios_runtime` o `wan22_generate` en un flujo batch que reciba carpetas de imágenes y descripciones y devuelva MP4.
- Evaluación de cuantización en modelos de vídeo: la mezcla HQ8/HQ52/HQ44 por matriz y la desviación reportada del 1,5-6,6 % sirven como referencia para estudiar el impacto de la cuantización en la calidad temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta mediciones de rendimiento de inferencia con 81 fotogramas (5 s a 16 fps):

| Etapa | RTX 4070 Ti, 480×832 | RTX 4070 Ti, 1280×720 | RTX 5070 Laptop, 480×832 | RTX 5070 Laptop, 1280×720 |
|---|---|---|---|---|
| Foto por el VAE | 8,5 s | 20 s | 13 s | 30 s |
| Codificador de texto | 7 s | 5 s | 3 s | 2 s |
| Lectura de los transformers | ~30 s (solo primer vídeo) | ~30 s (solo primer vídeo) | 8 s | 7 s |
| Los 4 pasos | 69 s | 265 s | 131 s | 509 s |
| VAE y H.264 | 16 s | 37 s | 24 s | 58 s |
| Total | No publicado | No publicado | 3 min | 10 min |

Ambos equipos disponían de unos 30 GB de RAM. En el portátil los dos transformers no cabían simultáneamente en memoria, por lo que se leen de disco en cada vídeo.

## Requisitos de hardware

- GPU NVIDIA desde la serie RTX 20 en adelante, con NVENC para la codificación H.264.
- VRAM: 8 GB son suficientes para 1280×720; el motor alcanzó un pico de 6,7 GB en el portátil con RTX 5070. Los bloques del transformer residen en RAM y pasan a la GPU de uno en uno.
- RAM: unos 22 GB disponibles para mantener ambos transformers cargados; con unos 12 GB se leen de disco uno cada vez.
- Cabe en GPU de consumo: RTX 4070 Ti (12 GB) y RTX 5070 Laptop (8 GB) son los casos medidos por el autor.
- Opciones de despliegue: motor Héctor (C++/CUDA) versión 2026.12.26 o posterior, con `helios_runtime --model <fichero>` y peticiones `video` con una foto adjunta, o la utilidad `wan22_generate` compilada desde la rama `main`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF ni safetensors.
- Latencia y throughput: totales de 3 minutos (RTX 5070 Laptop a 480×832) y 10 minutos (RTX 5070 Laptop a 1280×720) para 5 segundos de vídeo; en RTX 4070 Ti solo se publican tiempos por etapa, con 265 s para los 4 pasos a 1280×720.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hex-community/wan2.2-i2v-a14b (esta conversión) | No disponible (base A14B) | 81 fotogramas, 5 s a 16 fps | Apache 2.0 | HNF v10, motor Héctor | 4 pasos destilados, cuantización HQ8/HQ52/HQ44, 27,3 GB en un fichero |
| Wan-AI/Wan2.2-I2V-A14B | No disponible (base A14B) | No disponible | Apache 2.0 | Pesos originales para diffusers | Requiere el pipeline estándar de difusión; esta conversión deriva de él |
| lightx2v/Wan2.2-Distill-Loras | LoRA (no aplica) | No disponible | No disponible | LoRA para diffusers | Aporta la destilación de 4 pasos fusionada en esta conversión |
| Otras alternativas de image-to-video | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La fotografía es obligatoria: el modelo no genera vídeo solo a partir de texto.
- El texto debe describir la acción, no la imagen; una descripción que solo describa la foto produce vídeo prácticamente estático.
- El detalle fino en objetos rápidos puede cambiar mientras se mueven.
- La salida es MP4 H.264 sin audio.
- La conversión no añade filtro de contenido; el autor remite a la model card original de Wan-AI para los términos de uso responsable.
- Solo funciona con el motor Héctor 2026.12.26 o posterior (Windows y Linux) sobre GPU NVIDIA con NVENC; no hay integración con diffusers, ComfyUI u otros runtimes documentada.
- La cuantización introduce desviaciones de hasta el 6,6 % por paso frente a los pesos originales en diffusers, según las tres fotografías medidas.
- Con menos de unos 22 GB de RAM los transformers se releen de disco, lo que añade latencia.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- Licencia Apache 2.0 para esta conversión y para los pesos y LoRA originales; conviene verificar las condiciones de uso responsable del modelo base antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hex-community/wan2.2-i2v-a14b
- Modelo base Wan 2.2 I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- LoRA de destilación de 4 pasos (lightx2v): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Motor Héctor (GitHub): https://github.com/andres-agv/Hector-engine-v1.1
- Release del motor 2026.12.26: https://github.com/andres-agv/Hector-engine-v1.1/releases/tag/engine-2026.12.26
- Protocolo del runtime: https://github.com/andres-agv/Hector-engine-v1.1/blob/main/tools/RUNTIME_PROTOCOL.md
