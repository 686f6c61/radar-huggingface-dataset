# infosave/MiniMax-H3-Turbo-cmf

## Resumen

MiniMax-H3-Turbo-cmf es una cuantización en formato CMF (Container Model Format) del modelo de generación de vídeo y audio MiniMax-H3, publicado por el usuario infosave. El modelo original, desarrollado por MiniMax y distribuido a través de Comfy-Org, es un transformer de difusión (DiT) capaz de generar vídeo y audio estéreo sincronizado a partir de un único prompt de texto. Esta versión integra además el Turbo LoRA de larryvrh, que reduce el muestreo a cuatro pasos, y empaqueta todo el pipeline (DiT, codificador de prompts Qwen3-VL, decodificador VAE de vídeo y vocoder de audio) en un único archivo con memoria mapeada.

La relevancia de esta ficha radica en su enfoque de despliegue: frente a los 124,4 GB repartidos en cuatro archivos más una instalación de ComfyUI que requiere la versión de referencia, esta cuantización ofrece archivos de entre 13,2 y 23,9 GB que se ejecutan sobre `cortiq`, un binario en Rust sin framework de ML subyacente. El modelo completo cuenta con 47,83 mil millones de parámetros y 2.361 tensores, y está pensado para generar clips de vídeo con audio sincronizado en GPUs de consumo y profesionales.

La ficha describe la versión cuantizada a 4 bits (q4tp) y 8 bits (q8_2f) del modelo base, con variantes que incluyen o excluyen el codificador de visión para keyframes (fl2va) y distintas configuraciones del codificador de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con codificador de prompts Qwen3-VL, VAE de vídeo y vocoder de audio |
| Parametros totales | 47,83 B (2.361 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (q4tp), 8 bits (q8_2f, int8 de dos campos), 2 bits (q2tp, publicado como no recomendado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Container Model Format), archivo único con memoria mapeada |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de difusión que desruida vídeo y audio de forma conjunta en una única secuencia empaquetada, con dos planificaciones de flujo (flow schedules). El pipeline completo incluye un codificador de prompts basado en Qwen3-VL (con torre de visión para keyframes), un decodificador VAE para vídeo y un vocoder para audio estéreo. El Turbo LoRA de larryvrh se ha fusionado en los pesos, de modo que el archivo resultante es directamente el modelo de cuatro pasos.

La cuantización CMF empaqueta todos los componentes en un solo archivo: el DiT, el codificador Qwen3-VL, el VAE de vídeo y el vocoder de audio. Las variantes `clipproj4b` sustituyen el codificador de 32B por uno de 4B con una proyección ClipProj, reduciendo el tamaño del archivo de 23,9 GB a 13,2 GB. La variante `q8_2f` emplea cuantización int8 de dos campos (`w = q·row[o]·col[i]`) para mayor fidelidad de pesos, aunque carece de los kernels fusionados de q4tp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 512×288 y clips de 39 frames en los ejemplos publicados.
- Generación de audio estéreo sincronizado con el vídeo en el mismo transformer.
- Generación de vídeo condicionada por keyframes (first-frame y last-frame) en las variantes `fl2va`, con entrada en formato P6 PPM.
- Muestreo en cuatro pasos gracias al Turbo LoRA fusionado.
- Codificación de prompts con Qwen3-VL, incluyendo torre de visión para imágenes de condicionamiento.
- Ejecución sobre CUDA, Vulkan y Metal mediante el runtime `cortiq`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Generación rápida de clips de vídeo con audio para prototipado creativo: con cuatro pasos de muestreo y un archivo de 13,2 GB, se pueden renderizar clips de 512×288 y 39 frames en 19,5 s sobre CUDA en una RTX A5000, lo que permite iterar sobre prompts en un flujo de trabajo de diseño.
- Animación de keyframes en producción audiovisual: las variantes `fl2va` aceptan un primer y último frame, lo que permite interpolar movimientos entre dos imágenes de referencia para crear transiciones o animaciones de storyboard.
- Generación de vídeo con sonido sincronizado para redes sociales: el modelo produce vídeo y audio estéreo en una sola pasada, adecuado para crear clips cortos con efectos de sonido o ambiente sin pipeline de audio separado.
- Despliegue en estaciones de trabajo con GPU de consumo: el archivo `clipproj4b-q4tp` de 13,16 GB cabe en GPUs de 16–20 GB de VRAM con un pico de 15,1 GB, lo que permite ejecutar el modelo completo en una RTX 4090 o similar sin paginación a memoria del sistema.
- Integración en pipelines sin Python: al ejecutarse sobre `cortiq`, un binario en Rust, el modelo puede integrarse en entornos de producción donde no se desea una instalación de ComfyUI ni dependencias de frameworks de ML.
- Evaluación de cuantizaciones para investigación: las distintas variantes (q4tp, q8_2f, clipproj4b) permiten comparar fidelidad de pesos y calidad de condicionamiento con imágenes, con la advertencia de que la proyección ClipProj se ajustó sobre activaciones de encoder solo de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son tiempos de inferencia medidos por el autor: en una RTX A5000, un clip de 512×288 y 39 frames se renderiza en 19,5 s sobre CUDA y 25,8 s sobre Vulkan, y en 22,4 s dentro de 4 GB de memoria de la tarjeta.

## Requisitos de hardware

- VRAM estimada: 24 GB o más para los archivos `q4tp` de 23,5–23,9 GB; 16–20 GB para el archivo `clipproj4b-q4tp` de 13,16 GB (pico de 15,1 GB); 16–24 GB para `clipproj4b-fl2va-q4tp` de 14,48 GB; 32 GB o más para `q8_2f` de 26,90 GB.
- GPUs recomendadas: RTX A5000 (mediciones del autor), RTX 4090 para la variante compacta, y GPUs de 24 GB o más para las variantes completas.
- Cabe en GPU de consumo: sí, la variante `clipproj4b-q4tp` cabe en GPUs de 16–20 GB como la RTX 4090.
- Opciones de despliegue: runtime `cortiq` (binario en Rust, instalable con `cargo install cortiq-cli` o desde releases precompilados para Linux x86-64), con backends CUDA, Vulkan y Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,5 s por clip de 39 frames a 512×288 en RTX A5000 sobre CUDA; 25,8 s sobre Vulkan; 22,4 s con 4 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Turbo-cmf (esta ficha) | 47,83 B | no disponible | 19,5 s/clip en RTX A5000 (CUDA) | Apache 2.0 | Hugging Face, formato CMF |
| MiniMax-H3 (referencia Comfy-Org) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 124,4 GB en 4 archivos + ComfyUI |
| MiniMax-H3-Turbo-LoRA (larryvrh) | no disponible | no disponible | no disponible | no disponible | Hugging Face, LoRA |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La variante `q2tp` de dos bits está publicada como un callejón sin salida y el autor desaconseja renderizar con ella.
- La proyección ClipProj de la variante compacta `clipproj4b-fl2va` se ajustó sobre activaciones de encoder solo de texto; con imagen en el prompt, la calidad de condicionamiento en escenas complejas sigue en evaluación frente a los archivos `fl2va` con encoder completo.
- La variante `q8_2f` carece de los kernels fusionados de q4tp, lo que puede afectar al rendimiento.
- La ruta `ref2va` del release original no está portada.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del LoRA original.
- El runtime `cortiq` requiere Rust 1.85+ si se instala desde crates.io; los binarios precompilados son para Linux x86-64.
- Los keyframes deben introducirse en formato binario P6 PPM.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/MiniMax-H3-Turbo-cmf
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Turbo LoRA de larryvrh: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-LoRA
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases/latest
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
