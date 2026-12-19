# infosave/MiniMax-H3-Tiny-FewStep-cmf

## Resumen

MiniMax-H3-Tiny-FewStep-cmf es un paquete de inferencia en un único archivo CMF (13,0 GB) que contiene una versión destilada y cuantizada a 4 bits del modelo de generación de vídeo con audio MiniMax-H3, reducido a 17 000 millones de parámetros (42 bloques, FFN más estrecha) y destilado a seis pasos de muestreo mediante MeanFlow. Lo publica el usuario infosave dentro del ecosistema cortiq, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning.

El paquete agrupa el DiT cuantizado a 4 bits, el codificador de prompts Qwen3-VL-4B (también a 4 bits, con su torre de visión y ClipProj), el VAE de vídeo y el decodificador de audio estéreo. El resultado es un pipeline completo de texto-a-vídeo-con-audio y de referencia-a-vídeo (Ref2VA) que cabe entero en una GPU de 12 GB, con soporte para CUDA, Vulkan y Metal desde el mismo archivo.

Su relevancia actual radica en que permite ejecutar generación de vídeo con audio en hardware de consumo (RTX 3060 de 12 GB) en tiempos de decenas de segundos para clips cortos, algo que habitualmente requiere GPUs de centro de datos. El modelo base es H3-Tiny/MiniMax-H3-Tiny-ComfyUI y la licencia es la comunidad de MiniMax (minimax-h3-community).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con destilacion MeanFlow; codificador de texto Qwen3-VL-4B con torre de vision y ClipProj; VAE de video y decodificador de audio estereo |
| Parametros totales | 17 000 millones (42 bloques, FFN reducida) en el DiT; el paquete completo pesa 13,0 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (DiT y codificador de prompts) |
| Idiomas soportados | no disponibles (prompts de ejemplo en ingles) |
| Licencia | minimax-h3-community (etiquetada como "other") |
| Formato de pesos | CMF (archivo unico para el motor cortiq) |

## Arquitectura y entrenamiento

El componente principal es un diffusion transformer (DiT) de 17 000 millones de parámetros obtenido al podar MiniMax-H3 a 42 bloques con una FFN más estrecha, y posteriormente destilado a seis pasos de muestreo (funciona con cuatro o más) mediante MeanFlow. En MeanFlow el modelo predice la velocidad media de cada paso y lee tanto el punto de inicio como el punto final del paso, lo que reduce drásticamente el número de evaluaciones del DiT necesarias para generar un clip.

El paquete integra además un codificador de prompts Qwen3-VL-4B cuantizado a 4 bits, con su torre de visión y ClipProj para procesar imágenes de referencia, un VAE de vídeo y un decodificador de audio estéreo. La destilación se aplica al checkpoint `minimax_h3_tiny_17b_fewstep_ref2va_bf16.safetensors` del modelo base H3-Tiny/MiniMax-H3-Tiny-ComfyUI. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con pista de audio estéreo sincronizada.
- Generación de vídeo condicionada por imágenes de referencia (Ref2VA): las imágenes se nombran en el prompt como `<Picture 1>`, `<Picture 2>`, etc., y conservan su relación de aspecto.
- Generación de audio asociado al vídeo (text-to-audio-video), con salida en AVI MJPEG y WAV estéreo.
- Muestreo en pocos pasos: seis pasos por defecto, cuatro para mayor velocidad y ocho para añadir detalle.
- Control de resolución (múltiplos de 32, 512×288 por defecto; entrenado con lado corto de 768), número de fotogramas (a 24 fps, redondeado a 17k + 5: 39, 56, 73…) y semilla.
- Ejecución multiplataforma desde el mismo archivo: CUDA, Vulkan (NVIDIA, AMD, Intel) y Metal (macOS).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es un generador de vídeo, no un LLM conversacional.

## Casos de uso

- Creación rápida de clips publicitarios o para redes sociales: con 512×288 y 39 fotogramas en 24 s (4 pasos) en una RTX 3060, el modelo permite iterar sobre ideas de guion y estilo sin salir de una GPU de consumo.
- Prototipado de escenas con personajes consistentes mediante Ref2VA: se aportan dos o tres imágenes de referencia (personaje y entorno) y el prompt describe la acción, manteniendo la identidad visual entre planos.
- Generación de vídeo con narración o ambiente sonoro para vídeos explicativos: el decodificador de audio estéreo produce la banda sonora junto al clip, evitando un pipeline separado de TTS o de síntesis de ambiente.
- Previsualización de storyboards en producción audiovisual: a 768×448 y 73 fotogramas (3 s) en 145 s, sirve para validar encuadres y ritmo antes de un render de mayor calidad.
- Contenido educativo o divulgativo de bajo presupuesto: la combinación de texto-a-vídeo y audio en un solo archivo simplifica el despliegue en equipos modestos sin infraestructura cloud.
- Integración en herramientas de escritorio o scripts en Rust: al ser un archivo CMF consumido por `cortiq animate`, se puede invocar desde CLI en pipelines automatizados de generación por lotes (por ejemplo, variaciones con distintas semillas).
- Evaluación e investigación sobre destilación MeanFlow: el paquete permite reproducir los tiempos de denoising por paso y comparar 4, 6 y 8 pasos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí incluye mediciones de velocidad de inferencia en una RTX 3060 (12 GB, limitada a 120 W) con Core i9-11900K y CUDA:

| Clip | Pasos | Referencias | Prompt + imagenes | Denoising | Decoder video | Decoder audio | Total | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 512×288, 39 fotogramas | 4 | — | 1,0 s | 13,6 s | 7,1 s | 1,7 s | 24,1 s | 10,5 GiB |
| 512×288, 39 fotogramas | 6 | — | 1,0 s | 20,1 s | 7,1 s | 1,7 s | 30,4 s | 10,5 GiB |
| 512×288, 39 fotogramas | 4 | 2 | 5,2 s | 17,9 s | 7,0 s | 1,7 s | 32,5 s | 10,7 GiB |
| 512×288, 39 fotogramas | 6 | 2 | 5,1 s | 26,3 s | 7,0 s | 1,7 s | 40,9 s | 10,7 GiB |
| 768×448, 73 fotogramas (3 s) | 6 | 2 | 12,7 s | 109,0 s | 18,8 s | 3,0 s | 144,7 s | 11,4 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 10,5 GiB en el caso más ligero (512×288, 39 fotogramas, sin referencias) y hasta 11,4 GiB en el caso más exigente medido (768×448, 73 fotogramas, 2 referencias).
- GPU recomendadas: el autor demuestra funcionamiento en RTX 3060 de 12 GB; por el consumo de VRAM, cualquier GPU con 12 GB o más debería ser suficiente. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB como la RTX 3060; el título de la model card indica explícitamente "a 12 GB card".
- Opciones de despliegue: motor `cortiq` (Rust), con backend CUDA (`--features cuda`, `CMF_GPU=cuda`), Vulkan (`CMF_GPU=1`) en NVIDIA, AMD e Intel, y Metal en macOS. Binarios precompilados para Linux, macOS y Windows en la página de releases del repositorio cmf. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, 24,1 s para un clip de 512×288 y 39 fotogramas con 4 pasos, y 144,7 s para 768×448 con 73 fotogramas y 6 pasos, en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Tiny-FewStep-cmf (este) | 17 000 M (DiT, 4 bits) + Qwen3-VL-4B | no disponible | 24,1 s (512×288, 39 f, 4 pasos) en RTX 3060 | minimax-h3-community | Hugging Face, motor cortiq |
| MiniMax-H3 Turbo (infosave/MiniMax-H3-Turbo-cmf) | no disponible | no disponible | mencionado en la model card como archivo pequeño alternativo; sin cifras completas en la informacion disponible | no disponible | Hugging Face |
| H3-Tiny/MiniMax-H3-Tiny-ComfyUI (modelo base) | 17 000 M en bf16 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de generación de vídeo de la misma categoría (por ejemplo, otros text-to-video open source); los únicos puntos de referencia son el modelo base y la variante Turbo del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de generación de vídeo, cabe esperar sesgos heredados del dataset de entrenamiento del modelo base, no detallado.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir anatomías, físicas o coherencia temporal incorrectas, especialmente en clips largos o con muchas referencias.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados; los ejemplos de la model card están en inglés. La resolución de entrenamiento es de lado corto 768, por lo que resoluciones muy distintas pueden degradar la calidad.
- Restricciones de licencia: la licencia es minimax-h3-community (etiquetada como "other"), con un archivo LICENSE en el repositorio; es necesario revisar sus términos antes de cualquier uso comercial.
- Caveats para producción: el paquete depende del motor cortiq (versión 0.9.17 o posterior) y del formato CMF, lo que limita la portabilidad frente a formatos estándar como safetensors o GGUF. Los fotogramas deben ser de la forma 17k + 5 y las dimensiones múltiplos de 32. Las mediciones de rendimiento proceden de una única configuración (RTX 3060 limitada a 120 W), por lo que no deben extrapolarse sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/MiniMax-H3-Tiny-FewStep-cmf
- Modelo base: https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI
- Variante Turbo del mismo autor: https://huggingface.co/infosave/MiniMax-H3-Turbo-cmf
- Repositorio del motor CMF/cortiq: https://github.com/infosave2007/cmf
- Página de releases (binarios precompilados): https://github.com/infosave2007/cmf/releases
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Ejemplo Ref2VA con audio (mp4): https://huggingface.co/infosave/MiniMax-H3-Tiny-FewStep-cmf/resolve/main/samples/frog_ref2va_768x448.mp4
- Ejemplo texto-a-vídeo-audio 4 pasos (mp4): https://huggingface.co/infosave/MiniMax-H3-Tiny-FewStep-cmf/resolve/main/samples/frog_t2va_4step_512x288.mp4
