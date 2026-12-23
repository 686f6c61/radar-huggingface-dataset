# infosave/FastH3-4-step-Preview-v1-VSA-cmf

## Resumen

FastH3-4-step-Preview-v1-VSA-cmf es un paquete cuantizado en formato CMF del modelo de generación de vídeo y audio FastH3 (versión 4-step, con atención dispersa en vídeo y entrenamiento DataFree), desarrollado originalmente por FastVideo a partir de MiniMax-H3 y redistribuido por el usuario infosave para el motor de inferencia en Rust `cortiq`. El modelo resuelve la generación conjunta de vídeo y audio estéreo a partir de una descripción textual en cuatro pasos de denoising del transformer (DiT), empleando atención dispersa sobre bloques de tokens de vídeo de 4×4×4.

Su relevancia radica en el empaquetado: un único archivo CMF que incluye el DiT cuantizado a 4 bits, el codificador de prompts (Qwen3-VL en versión 32B o 4B+ClipProj, ambos a 4 bits) y los decodificadores de vídeo y audio, ejecutable sin Python ni frameworks de aprendizaje automático sobre una única GPU de 24 GB (RTX A5000) con backend CUDA, Vulkan o Metal. Frente al release original, que apunta a cuatro GPU B200, este paquete reduce el requisito a una sola tarjeta gráfica de consumo profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con atención dispersa en vídeo (VSA), codificador de prompts Qwen3-VL y decodificadores de vídeo y audio estéreo |
| Parámetros totales | no disponible (repo de 41,1 GB; archivo principal de 26,05 GB o 14,98 GB según variante) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (DiT y codificador de prompts); modulación de timestep almacenada como curva de rango 9 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (con restricciones territoriales y política de uso aceptable) |
| Formato de pesos | CMF (archivo único para el motor `cortiq`) |

## Arquitectura y entrenamiento

El modelo deriva de MiniMax-H3, destilado a cuatro pasos del transformer (few-step) y entrenado con atención dispersa en vídeo (VSA): cada bloque de tokens de vídeo de 4×4×4 atiende únicamente al 10 % de los bloques de vídeo con mayor puntuación, además de todos los tokens de texto y audio. El entrenamiento es de tipo DataFree, según el nombre del modelo base. El paquete incluye el DiT con sus puertas de atención dispersa entrenadas, el codificador de prompts Qwen3-VL (32B o 4B con ClipProj) y los decodificadores de vídeo y audio estéreo.

La redistribución modifica los pesos originales: el DiT se recuantiza a 4 bits y la modulación de timestep se almacena como curva de rango 9. La inferencia se ejecuta en el motor `cortiq`, escrito en Rust, sin Python ni framework de ML, con soporte para CUDA, Vulkan y Metal. La atención dispersa se ejecuta en GPU tal como fue entrenada la estudiante; desactivarla (`CMF_VSA=0`) degrada la imagen hacia el final del clip y aumenta el tiempo de denoising (204 s frente a 115,6 s en el clip de 5 s).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución configurable en múltiplos de 32 píxeles y reproducción a 24 fps.
- Generación conjunta de audio estéreo sincronizado con el vídeo (text-to-audio-video).
- Denoising en cuatro pasos del transformer (few-step), con selección de semilla mediante `--seed`.
- Atención dispersa entrenada (VSA) con control de dispersión (`CMF_VSA_SPARSITY=0.8` mantiene el 20 % de bloques en lugar del 10 %).
- Ejecución multiplataforma en GPU: CUDA (NVIDIA), Vulkan y Metal (Apple).
- Codificación de prompts con Qwen3-VL (32B o 4B+ClipProj), ambos a 4 bits.
- Salida en MJPEG AVI con pista de audio estéreo integrada y archivo WAV separado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips cortos con sonido para redes sociales: el modelo produce clips de 5 s a 1344×768 con audio estéreo en 194 s sobre una RTX A5000, adecuado para prototipado rápido de contenido audiovisual.
- Previsualización rápida de escenas: a 512×288 y 39 fotogramas el clip se genera en 22 s (CUDA), lo que permite iterar sobre prompts antes de renderizar a resolución completa.
- Creación de vídeo con efectos de sonido descriptivos: el prompt puede incluir eventos sonoros ("the dog barks twice") que el modelo sintetiza en la pista de audio estéreo junto al vídeo.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: el paquete CMF elimina la necesidad de Python y de un stack de ML, ejecutándose con `cortiq animate` sobre CUDA, Vulkan o Metal.
- Renderizado en equipos Apple con Metal: la variante `fasth3-clipproj4b-q4tp.cmf` genera un clip de 39 fotogramas a 512×288 en 179 s sobre un M4 de 24 GB.
- Integración en pipelines de generación de contenido automatizada: la interfaz de línea de comandos (`cortiq animate`) con parámetros de prompt, resolución, número de fotogramas y semilla facilita la automatización por lotes.
- Investigación sobre atención dispersa en modelos de difusión: las variables `CMF_VSA` y `CMF_VSA_SPARSITY` permiten comparar atención dispersa frente a atención completa en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Clip | Codificador de prompt | Denoising | Decodificador de vídeo | Decodificador de audio | Total | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|
| 512×288, 39 frames (CUDA, A5000) | 2,7 s | 10,1 s | 3,7 s | 4,2 s | 22 s | 13,7 GB |
| 1344×768, 124 frames (CUDA, A5000) | 2,7 s | 115,6 s | 52,6 s | 11,8 s | 194 s | 17,3 GB |
| 512×288, 39 frames (Vulkan, A5000) | 3,5 s | 10,4 s | 5,6 s | 4,3 s | 26 s | 12,6 GB |
| 1344×768, 124 frames (Vulkan, A5000) | 5,8 s | 182,8 s | 78,7 s | 14,1 s | 294 s | 20,6 GB |
| 512×288, 39 frames (Metal, M4 24 GB, variante 4B) | 0,6 s | 128,5 s | 47,2 s | 2,2 s | 179 s | no disponible |

## Requisitos de hardware

- VRAM estimada: 13,7 GB de pico a 512×288 y 17,3 GB a 1344×768 en CUDA con `fasth3-q4tp.cmf`; 12,6 GB y 20,6 GB respectivamente en Vulkan. Ambas variantes (26,05 GB y 14,98 GB) requieren la misma memoria de GPU, ya que las etapas se ejecutan secuencialmente.
- GPU recomendadas: RTX A5000 (24 GB) como referencia medida; el release original apunta a cuatro B200, pero este paquete está diseñado para una sola tarjeta de 24 GB.
- Cabe en GPU de consumo con al menos 24 GB de VRAM (p. ej., RTX 3090/4090 de 24 GB); no se documenta funcionamiento en tarjetas de 16 GB o menos.
- Opciones de despliegue: motor `cortiq` (Rust) con `cargo install cortiq-cli --features cuda` para NVIDIA, `CMF_GPU=1` para Vulkan y backend Metal en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22 s para un clip de 39 fotogramas a 512×288 y 194 s para 124 fotogramas a 1344×768 en RTX A5000 con CUDA; 179 s para 39 fotogramas a 512×288 en Apple M4 con Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastH3-4-step-Preview-v1-VSA-cmf (este) | no disponible (4 bits, archivo de 26,05 GB) | no disponible | 22 s / 194 s en RTX A5000 (CUDA) | MiniMax H3 Community | Hugging Face, motor `cortiq` |
| FastVideo/FastVideo-FastH3-4-step-Preview-v1-VSA-DataFree | no disponible | no disponible | Requiere cuatro B200 según el autor | MiniMax H3 Community | Hugging Face |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax H3 Community | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para una comparación cuantitativa más completa.

## Limitaciones y advertencias

- Licencia MiniMax H3 Community: incluye restricciones territoriales y política de uso aceptable; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El repositorio no está hecho ni respaldado por FastVideo ni por MiniMax; los pesos están modificados (DiT recuantizado a 4 bits y modulación de timestep como curva de rango 9).
- Desactivar la atención dispersa (`CMF_VSA=0`) degrada la calidad de la imagen hacia el final del clip y aumenta el tiempo de denoising; la estudiante fue entrenada con atención dispersa.
- La atención dispersa por defecto descarta el 90 % de los bloques de vídeo, lo que puede afectar a detalles de movimiento o coherencia temporal en escenas complejas.
- Resolución limitada a múltiplos de 32 píxeles y reproducción fija a 24 fps.
- No se documentan idiomas soportados ni sesgos conocidos; el riesgo de alucinación en la correspondencia entre prompt, vídeo y audio no está cuantificado.
- El tamaño del repo (41,1 GB) y del archivo principal (26,05 GB) exigen espacio en disco y RAM considerables; la variante de 14,98 GB reduce la descarga en 11 GB con resultados visuales equivalentes según el autor.
- Requiere GPU con al menos 24 GB de VRAM para el pico documentado; no hay datos de funcionamiento en hardware inferior.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/FastH3-4-step-Preview-v1-VSA-cmf
- Modelo base: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-VSA-DataFree
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Muestra de vídeo con audio: https://huggingface.co/infosave/FastH3-4-step-Preview-v1-VSA-cmf/resolve/main/samples/beach_full.mp4
- Comparativa de variantes: https://huggingface.co/infosave/FastH3-4-step-Preview-v1-VSA-cmf/resolve/main/samples/ab_full.mp4 y https://huggingface.co/infosave/FastH3-4-step-Preview-v1-VSA-cmf/resolve/main/samples/ab_clip.mp4
- Comparativa atención dispersa vs. completa: https://huggingface.co/infosave/FastH3-4-step-Preview-v1-VSA-cmf/resolve/main/samples/vsa_vs_full_attention.png
