# MikeM10/MOSS-Image-SFT-GGUF

## Resumen

MOSS-Image-SFT-GGUF es una versión cuantizada en formato GGUF del modelo de generación de imágenes a partir de texto MOSS-Image-SFT, desarrollado por OpenMOSS y cuantizado por MikeM10 siguiendo la metodología Unsloth Dynamic 2.0. El modelo base es un transformer de difusión de 5.082.308.624 parámetros (aproximadamente 5,1 mil millones) entrenado con supervisión fina (SFT) a partir de MOSS-Image-Base, y está diseñado para generar imágenes de 1024x1024 píxeles a partir de indicaciones en lenguaje natural, secuencias de etiquetas y diseños JSON que controlan la colocación de texto y la disposición de objetos.

La relevancia de esta versión GGUF radica en que permite ejecutar el transformer de difusión en hardware de consumo mediante cuantizaciones mixtas de precisión (UD-Q3_K_XL hasta Q8_0), con tamaños que van desde 2,84 GB hasta 5,48 GB, frente a los 10,17 GB del archivo BF16. El modelo no incluye el VAE ni el tokenizador en estos archivos: solo contiene el transformer, y requiere el codificador de texto Qwen3.5-9B en formato GGUF, además del VAE y el tokenizador del repositorio FP8 del mismo autor.

La ficha se centra en la versión cuantizada GGUF, aunque incluye información del modelo base MOSS-Image-SFT cuando resulta relevante para entender capacidades y requisitos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (text-to-image) |
| Parámetros totales | 5.082.308.624 (aproximadamente 5,1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | UD-Q3_K_XL, Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo transformer; VAE y tokenizador en safetensors/JSON desde el repositorio FP8) |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Pipeline | text-to-image |
| Tamaño del repositorio | 33,6 GB (incluye todos los archivos de cuantización) |
| Codificador de texto requerido | Qwen3.5-9B en GGUF (Q8_0 recomendado) |
| Resolución nativa | 1024x1024 |
| Pasos de inferencia por defecto | 50 |
| CFG por defecto | 3,0 |
| Shift por defecto | 5 |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un transformer de difusión para generación de imágenes a partir de texto, derivado de MOSS-Image-Base mediante ajuste supervisado (SFT). La arquitectura sigue el paradigma de difusión latente con un transformer como denoiser, y el pipeline de inferencia admite indicaciones en lenguaje natural, secuencias de etiquetas y diseños JSON para controlar la colocación de texto y la disposición de objetos. El modelo base fue entrenado por OpenMOSS; no se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización GGUF se realizó con la metodología Unsloth Dynamic 2.0, que asigna tipos de precisión mixta por capa según un escaneo de sensibilidad medido. Los archivos UD- combinan capas en diferentes precisiones para minimizar la pérdida de calidad respecto al modelo BF16. El modelo es sensible a cambios numéricos mínimos: según la model card, modificar un solo paso de redondeo bf16 en una capa ya desplaza las imágenes generadas en 0,041 LPIPS de media. Esto implica que las diferencias cercanas a ese nivel corresponden a cambios de composición más que a pérdida de calidad.

## Capacidades

- Generación de imágenes a partir de texto en inglés y chino, con resolución nativa de 1024x1024.
- Control de la colocación de texto y la disposición de objetos mediante diseños JSON y secuencias de etiquetas.
- Generación de texto legible dentro de las imágenes (por ejemplo, letreros de tienda con texto definido).
- Renderizado de escenas complejas con múltiples objetos y descripciones largas.
- Ejecución en CPU, Mac y GPU mediante stable-diffusion.cpp (compilaciones master-975 o posteriores) y Unsloth Studio.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades fuera de la generación de imágenes.

## Casos de uso

- Generación de imágenes para publicidad y marketing: el modelo puede producir imágenes de 1024x1024 con texto legible integrado (por ejemplo, letreros de tienda) gracias a su soporte de diseños JSON y secuencias de etiquetas, lo que permite controlar la colocación exacta del texto.
- Creación de ilustraciones para contenido editorial: con la cuantización UD-Q4_K_XL (3,42 GB) se obtiene un equilibrio entre calidad (LPIPS 0,213 frente a bf16) y requisitos de memoria, adecuado para equipos de redacción que generan ilustraciones bajo demanda.
- Prototipado rápido en estaciones de trabajo sin GPU dedicada: la versión UD-Q3_K_XL (2,84 GB) o Q4_K_M (3,20 GB) puede ejecutarse en CPU mediante stable-diffusion.cpp, permitiendo generar borradores de imágenes en portátiles o servidores sin aceleración gráfica.
- Generación de maquetas de interfaz y diseños con disposición controlada: el soporte de JSON layouts permite especificar la posición de objetos y texto, útil para generar maquetas visuales de carteles, pósters o pantallas.
- Producción de imágenes de alta fidelidad en GPU de consumo: la cuantización Q8_0 (5,48 GB, LPIPS 0,054) ofrece resultados muy cercanos a bf16 y cabe en GPUs con 8 GB o más de VRAM, adecuada para estudios de diseño que necesitan calidad casi de referencia sin acceso a hardware profesional.
- Integración en pipelines de generación automatizada: al ejecutarse con stable-diffusion.cpp mediante línea de comandos (sd-cli), el modelo puede integrarse en scripts de generación por lotes con semillas fijas y parámetros reproducibles (CFG 3,0, 50 pasos, shift 5).

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de las cuantizaciones frente al transformer bf16 (LPIPS con AlexNet, menor es mejor; SSIM, mayor es mejor), evaluadas con la misma indicación, semilla, ruido inicial y embeddings de texto bf16, a 1024x1024, 50 pasos, CFG 3, sobre 12 indicaciones (8 generales y 4 reservadas: retrato en primer plano, letrero de tienda con texto, manos doblando origami y descripción larga de escena). Los pesos GGUF se dequantizaron en el pipeline de referencia, por lo que la tabla mide solo el efecto de los pesos.

| Archivo | Tamaño | Bits por peso | LPIPS vs bf16 (media) | LPIPS vs bf16 (máx.) | SSIM vs bf16 |
|---|---|---|---|---|---|
| MOSS-Image-SFT-UD-Q3_K_XL.gguf | 2,84 GB | 4,47 | 0,281 | 0,493 | 0,713 |
| MOSS-Image-SFT-Q4_K_M.gguf | 3,20 GB | 5,04 | 0,294 | 0,466 | 0,714 |
| MOSS-Image-SFT-UD-Q4_K_XL.gguf | 3,42 GB | 5,38 | 0,213 | 0,412 | 0,780 |
| MOSS-Image-SFT-UD-Q5_K_XL.gguf | 3,95 GB | 6,22 | 0,121 | 0,358 | 0,862 |
| MOSS-Image-SFT-UD-Q6_K_XL.gguf | 4,53 GB | 7,13 | 0,106 | 0,354 | 0,883 |
| MOSS-Image-SFT-Q8_0.gguf | 5,48 GB | 8,63 | 0,054 | 0,202 | 0,939 |
| MOSS-Image-SFT-BF16.gguf | 10,17 GB | 16,00 | 0,000 | 0,000 | 1,000 |

Además, a través de stable-diffusion.cpp y evaluado frente a su propia renderización bf16 en las 4 indicaciones reservadas, se obtuvieron estos valores de LPIPS: Q8_0 0,109; UD-Q4_K_XL 0,188; Q4_K_M 0,347; UD-Q3_K_XL 0,336.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el transformer: entre 2,84 GB (UD-Q3_K_XL) y 5,48 GB (Q8_0) solo para los pesos; hay que sumar el codificador de texto Qwen3.5-9B en GGUF Q8_0 (tamaño no disponible en la información proporcionada) y el VAE.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. La model card indica que funciona en CPU, Mac y GPU mediante stable-diffusion.cpp (master-975 o posterior) y Unsloth Studio.
- Cabe en GPU de consumo: sí, las cuantizaciones UD-Q3_K_XL a Q8_0 (2,84 a 5,48 GB) son compatibles con GPUs de consumo, aunque el codificador de texto Qwen3.5-9B añade requisitos adicionales de memoria.
- Opciones de despliegue: Unsloth Studio (motor stable-diffusion.cpp incluido) y stable-diffusion.cpp mediante sd-cli. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.
- En una GPU CUDA, Unsloth Studio utiliza por defecto el archivo INT8-ConvRot del repositorio unsloth/MOSS-Image-SFT-FP8 (LPIPS 0,058) en lugar de los GGUF.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (text-to-image de aproximadamente 5B parámetros) en la documentación proporcionada. La única comparación interna disponible es entre las distintas cuantizaciones del propio modelo, detallada en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta específicamente; como modelo generativo de imágenes, puede producir contenido visual inexacto o no solicitado.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino como idiomas soportados.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft.
- Los archivos GGUF contienen únicamente el transformer; es obligatorio descargar el VAE, el tokenizador y el codificador de texto Qwen3.5-9B por separado desde los repositorios indicados.
- El modelo es muy sensible a cambios numéricos mínimos: variaciones de 0,041 LPIPS ya se producen al cambiar un solo paso de redondeo bf16 en una capa, por lo que las diferencias cercanas a ese umbral deben interpretarse como cambios de composición y no como pérdida de calidad.
- Las cuantizaciones Q4_K_M y UD-Q3_K_XL presentan una degradación notable (LPIPS 0,294 y 0,281 respectivamente) frente a bf16; se recomienda UD-Q4_K_XL o superior para resultados de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- No se dispone de información sobre latencia, throughput ni requisitos exactos de VRAM del codificador de texto.

## Enlaces

- Repositorio Hugging Face de la versión GGUF: https://huggingface.co/MikeM10/MOSS-Image-SFT-GGUF
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio FP8 con VAE y tokenizador: https://huggingface.co/unsloth/MOSS-Image-SFT-FP8
- Codificador de texto Qwen3.5-9B GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Unsloth (GitHub): https://github.com/unslothai/unsloth/
- Documentación de Unsloth Dynamic 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs
- stable-diffusion.cpp (GitHub): https://github.com/leejet/stable-diffusion.cpp
- Discord de Unsloth: https://discord.gg/unsloth
- Documentación de Unsloth: https://docs.unsloth.ai/
- Artículo arXiv referenciado en los tags: arxiv:2610.23374
