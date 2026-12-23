# infosave/primal_vae-cmf

## Resumen

`infosave/primal_vae-cmf` es un paquete de conversión del VAE Primal de Ostris, un autoencoder convolucional determinista que comprime una imagen 2× espacialmente en latentes de 1 o 2 canales con distribución normal estándar (sin factores de escala ni desplazamiento). El modelo original ha sido convertido por el autor `infosave` al formato CMF, un contenedor de pesos diseñado para `cortiq`, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de machine learning.

La relevancia de esta ficha radica en que permite ejecutar el VAE completo (codificación y decodificación) en GPU mediante Vulkan/DX12, CUDA o Metal, o bien en CPU, con una única submission y con binarios nativos para Linux, macOS y Windows. El modelo tiene 80 millones de parámetros y se distribuye en dos variantes: `primal_vae_2x2.cmf` (latente de 2 canales a 2×, equivalente a la disposición de 32 canales a 8× tras patchify por 4, usada por Flux.2) y `primal_vae_2x1.cmf` (latente de 1 canal a 2×, equivalente a la disposición de 16 canales a 8× de Flux.1).

No es un modelo de lenguaje: es un componente de compresión de imagen pensado para integrarse en pipelines de difusión latente, y su interés está en la portabilidad del runtime y en la fidelidad numérica respecto al original en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional determinista (VAE sin muestreo estocástico) |
| Parametros totales | 80 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Kernels de convolución en 16 bits; sesgos y pesos de normalización en precisión exacta |
| Idiomas soportados | en, ru, zh (según metadatos de la model card; aplica a la documentación, no al modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (contenedor propio de cortiq); los pesos originales están en safetensors |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional determinista derivado de `ostris/primal_vae`. Comprime la imagen 2× en cada dimensión espacial y produce latentes de 1 o 2 canales cuyos valores ya siguen una distribución N(0, 1) por imagen y canal, de modo que no requieren factores de escala o desplazamiento. Aplicando `pixel_unshuffle` (patchify por 4) sobre el latente se obtiene la rejilla de tokens de 8× con 16 canales (disposición de Flux.1) o 32 canales (disposición de Flux.2).

La conversión a CMF sustituye los kernels de convolución por versiones de 16 bits manteniendo sesgos y pesos de normalización en precisión exacta. Según la model card, frente al modelo original en float32 ejecutado en PyTorch sobre las mismas imágenes, las reconstrucciones coinciden en PSNR hasta 0,01 dB y los latentes difieren como máximo un 0,14 % de su rango. No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens ni si se emplearon técnicas de ajuste por preferencias, por lo que esos detalles se consideran no disponibles.

## Capacidades

- Codificación de imagen a latente: transforma una imagen RGB en un tensor float32 de forma `[1, C, H/2, W/2]` con C = 1 o 2, distribuido como N(0, 1).
- Decodificación de latente a imagen: reconstruye la imagen a partir de un latente `[1, C, h, w]` o `[C, h, w]`, con tamaño de salida igual al del latente multiplicado por 2.
- Modo roundtrip: codifica y decodifica en una sola pasada e imprime el PSNR de la reconstrucción.
- Ejecución íntegra en GPU en una única submission: Vulkan/DX12 en NVIDIA, AMD e Intel; CUDA en NVIDIA; Metal en Apple silicon; y fallback a CPU con `CMF_GPU=0`.
- Compatibilidad con pipelines de difusión latente: los latentes se pueden alimentar directamente a un modelo de difusión o patchificar por 4 para la rejilla de 8× de Flux.1 y Flux.2.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; no es un modelo multimodal en el sentido de entrada de texto.

## Casos de uso

- Integración en pipelines de difusión latente con Flux.1 o Flux.2: el modelo actúa como VAE de codificación y decodificación, y su latente de 1 o 2 canales a 2× se patchifica por 4 para obtener la rejilla de 16 o 32 canales a 8× que esperan esos modelos.
- Despliegue en entornos sin Python: al ejecutarse con `cortiq`, un binario Rust con binarios precompilados para Linux, macOS y Windows, permite incorporar la compresión de imagen a servicios o herramientas de escritorio donde no se quiere arrastrar PyTorch.
- Procesamiento por lotes en GPU de escritorio o portátil: con Metal en Apple M4 se codifica una imagen de 1024×1024 en 1,27 s y se decodifica en 1,23 s, lo que hace viable el preprocesado de conjuntos de imágenes en equipos sin GPU dedicada NVIDIA.
- Servicios de generación de imagen en producción con CUDA: en una RTX A5000, la codificación de 1024×1024 tarda 0,25 s y la decodificación 0,12 s, cifras adecuadas para un servicio interactivo que deba convertir imágenes de entrada a latentes antes de la difusión.
- Verificación de fidelidad en pipelines de investigación: el modo `roundtrip` imprime el PSNR, lo que permite comprobar la calidad de reconstrucción sobre imágenes propias y comparar con el VAE original en PyTorch (diferencias de hasta 0,01 dB en PSNR según la model card).
- Generación de latentes normalizados para entrenamiento o análisis: al producir latentes ya distribuidos como N(0, 1) sin escalado, se pueden usar directamente como objetivos de entrenamiento o como entradas de modelos de difusión sin pasos de normalización adicionales.
- Auditoría de integridad de artefactos: los ficheros CMF incluyen sumas SHA-256 publicadas (`primal_vae_2x2.cmf.sha256`), lo que permite verificar la integridad de los pesos antes de desplegarlos en producción.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar de visión (como FID, LPIPS o PSNR sobre conjuntos de referencia), pero sí incluye PSNR de reconstrucción sobre tres imágenes de la propia tarjeta y tiempos de ejecución medidos con `cortiq`.

| Fichero | Latente | Tamano | PSNR en las tres imagenes de la model card |
|---|---|---:|---|
| `primal_vae_2x2.cmf` | 2 canales a 2× | 160 948 224 B (161 MB) | 37,5 / 27,1 / 27,4 dB |
| `primal_vae_2x1.cmf` | 1 canal a 2× | 160 944 128 B (161 MB) | 32,1 / 22,1 / 21,3 dB |

Tiempos de codificación / decodificación con `cortiq`:

| Dispositivo | 512×512 | 1024×1024 |
|---|---:|---:|
| NVIDIA A40 (Vulkan, cortiq 0.8.51) | 0,20 s / 0,08 s | 0,40 s / 0,29 s |
| Apple M4 (Metal, cortiq 0.8.51) | 0,34 s / 0,32 s | 1,27 s / 1,23 s |
| CPU sobre host A40 (cortiq 0.8.51) | 3,9 s / 3,6 s | 13,3 s / 12,6 s |
| NVIDIA RTX A5000 (CUDA, cortiq 0.8.84) | 0,13 s / 0,04 s | 0,25 s / 0,12 s |

## Requisitos de hardware

- VRAM estimada: no se indica de forma explícita en la información disponible. El tamaño del fichero de pesos es de 161 MB por variante, por lo que la huella en memoria es reducida; la memoria adicional depende de la resolución de la imagen procesada.
- GPU recomendadas: NVIDIA A40 y RTX A5000 con resultados publicados; cualquier GPU NVIDIA compatible con Vulkan/DX12 o CUDA; GPU AMD e Intel vía Vulkan/DX12; Apple silicon vía Metal (medido en M4).
- GPU de consumo: no se publican mediciones en tarjetas de consumo como RTX 4090, pero el tamaño de pesos (161 MB) y los tiempos en A5000 y M4 sugieren que cabe sin problema en cualquier GPU de consumo con soporte Vulkan o CUDA.
- Opciones de despliegue: `cortiq-cli` (Rust), instalable con `cargo install cortiq-cli` o mediante binarios precompilados para Linux, macOS y Windows; soporte de CPU con `CMF_GPU=0`; CUDA con `cargo install cortiq-cli --features cuda` y `CMF_GPU=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ver la tabla de benchmarks; los tiempos indicados corresponden a una carga de pesos previa y a una única submission en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / latente | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| `infosave/primal_vae-cmf` | VAE convolucional determinista | 80 M | Latente de 1 o 2 canales a 2× | Apache-2.0 | CMF / cortiq (Rust) |
| `ostris/primal_vae` | VAE convolucional determinista | 80 M | Latente de 1 o 2 canales a 2× | Apache-2.0 | safetensors / PyTorch |
| VAE de Flux.1 | VAE de difusión latente | No disponible | 16 canales a 8× | No disponible | safetensors / PyTorch |

La comparación directa más relevante es con el modelo original `ostris/primal_vae`, del que este paquete es una cuantización y conversión de formato: misma arquitectura, mismos 80 M de parámetros y misma licencia Apache-2.0, con la diferencia de que este se ejecuta en `cortiq` sin Python y con kernels de 16 bits. Frente a los VAE de Flux.1 y Flux.2, el latente de Primal VAE se obtiene a 2× y se patchifica por 4 para alcanzar la rejilla de 8×, por lo que no es un reemplazo directo sin adaptar el pipeline. No se dispone de datos comparativos de rendimiento frente a otros VAE en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal de texto: no genera texto, no hace razonamiento, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es incorrecta.
- Restricción de tamaño de imagen: los lados de la imagen deben ser múltiplos de 16, según la model card.
- Calidad de reconstrucción desigual: el PSNR sobre las tres imágenes publicadas varía entre 37,5 dB y 21,3 dB según la variante y la imagen, lo que indica que la fidelidad depende del contenido y de si se usa el latente de 1 o 2 canales; la variante `2x1` es notablemente peor en reconstrucción.
- Precisión reducida en kernels: las convoluciones se ejecutan en 16 bits, con sesgos y pesos de normalización exactos; la model card reporta diferencias de hasta 0,14 % del rango en los latentes frente al original float32, lo que puede ser relevante en pipelines sensibles a la precisión numérica.
- Dependencia de un runtime concreto: el formato CMF solo se ejecuta con `cortiq` (versión 0.8.51 o posterior), un proyecto del mismo autor; no hay soporte documentado para PyTorch, ONNX u otros runtimes.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales, pero conviene revisar los términos del modelo base `ostris/primal_vae`.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque al ser un autoencoder de imagen puede heredar sesgos del conjunto de entrenamiento del modelo original, que no se detalla.
- Advertencia de producción: la model card no documenta el dataset de entrenamiento ni métricas de calidad perceptual (FID, LPIPS), por lo que la evaluación sobre dominios propios es responsabilidad del usuario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/infosave/primal_vae-cmf
- Modelo base: https://huggingface.co/ostris/primal_vae
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq (binarios precompilados): https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
