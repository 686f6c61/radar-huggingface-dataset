# AtomicChat/FLUX-3-Image-Klein-GGUF

## Resumen

AtomicChat/FLUX-3-Image-Klein-GGUF es una cuantización en formato GGUF del modelo FLUX 3 Image Klein de Black Forest Labs, un modelo de generación y edición de imágenes de 5.600 millones de parámetros. El modelo original está destilado para funcionar en 16 pasos con CFG 1, y admite tanto texto a imagen como edición con una o hasta diez imágenes de referencia en un único modelo. Esta versión GGUF está pensada para ejecutarse localmente con stable-diffusion.cpp y ComfyUI-GGUF, e incluye el codificador de texto Qwen3-VL-4B y el autoencoder en el mismo repositorio.

La relevancia de esta publicación reside en su metodología de cuantización: AtomicChat genera su propia matriz de importancia (imatrix) a partir de los pesos BF16 publicados y mide la degradación perceptual frente al original con LPIPS, SSIM y PSNR sobre 48 captions y 2 semillas. El resultado es que su variante AD-Q5_K (4,44 GB) queda un 14 % más cerca de la imagen BF16 que UD-Q5_K_XL de unsloth, y AD-Q4_K (3,65 GB) un 21 % más cerca que Q4_K_M, con un tamaño menor.

El repositorio acumula 156.787 descargas y 31 likes desde su creación el 20 de octubre de 2026, con actualización el 30 de diciembre de 2026. La licencia es la flux-kommunity-license, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto a imagen y edición (familia FLUX 3), destilado a 16 pasos con CFG 1 |
| Parametros totales | 5.548.681.984 (aproximadamente 5,6B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no se especifica ventana de tokens) |
| Tipos de cuantizacion | GGUF: Q8_0, AD-Q5_K, AD-Q4_K (archivos propios); se comparan también UD-Q5_K_XL, Q4_K_M, UD-Q3_K_XL y UD-Q2_K_XL de terceros |
| Idiomas soportados | No disponibles (el codificador de texto es Qwen3-VL-4B; se evalúan captions con texto en chino) |
| Licencia | flux-kommunity-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF (compatible con stable-diffusion.cpp y ComfyUI-GGUF); pesos originales en BF16 |

## Arquitectura y entrenamiento

El modelo base es FLUX 3 Image Klein de Black Forest Labs, un modelo de difusión de 5,6B de parámetros que unifica generación a partir de texto y edición de imagen. Admiten generación simple, edición con una imagen de referencia y edición con hasta diez imágenes de referencia. El modelo está destilado para converger en 16 pasos de muestreo con CFG 1, lo que reduce el coste de inferencia frente a los modelos de difusión no destilados.

Esta publicación no reentrena el modelo: toma los pesos BF16 publicados por Black Forest Labs y los cuantiza a GGUF generando una matriz de importancia propia (imatrix) en lugar de reutilizar la de otro autor. La validación se hizo sobre 48 captions y 2 semillas con el mismo ruido inicial que los pesos BF16, midiendo LPIPS, SSIM y PSNR por archivo. Según la model card, el render BF16 es determinista (LPIPS 0,0004 entre dos renders idénticos), de modo que toda la distancia medida atribuye a la cuantización. El pipeline completo requiere además el codificador de texto Qwen3-VL-4B (en `text_encoders/`) y el autoencoder (en `vae/`), ambos incluidos en el repo, y un prompt upsampler publicado en un repositorio aparte (FLUX-3-Image-Klein-pup-GGUF).

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image).
- Edición de imagen con una referencia y con hasta diez referencias simultáneas.
- Destilación a 16 pasos con CFG 1, lo que permite inferencia rápida en hardware de consumo.
- Renderizado de texto dentro de la imagen, incluido texto en chino (evaluado en 8 captions específicas, con LPIPS de 0,011 a 0,070 según la cuantización).
- Ejecución local y offline mediante stable-diffusion.cpp y ComfyUI-GGUF.
- Integración con un prompt upsampler que expande los prompts antes del muestreo.
- Variantes de codificador de texto y upsampler sin filtro de contenido (repositorios TE-Uncensored-GGUF y pup-Uncensored-GGUF de AtomicChat); la model card indica que el pipeline abierto de Klein no incorpora filtro de contenido.

## Casos de uso

- Generación de ilustraciones y assets para desarrollo de producto: el modelo admite generación directa en 16 pasos con CFG 1, por lo que un equipo puede producir variantes de concepto en local sin dependencia de API externa y con el peso Q4_K (3,65 GB) en una GPU de consumo.
- Edición iterativa de imágenes con referencias: al admitir hasta diez imágenes de referencia, resulta adecuado para mantener consistencia de personaje o de estilo entre distintos encuadres sin reentrenar nada.
- Maquetación con texto legible incrustado: los benchmarks del repo miden específicamente texto en chino, y el archivo Q8_0 conserva 0,011 de LPIPS en esas captions, lo que permite cartelería y mockups con tipografía.
- Prototipado de pipelines de difusión en investigación: el repositorio publica las métricas por archivo y el dataset de renders, así que sirve como referencia reproducible para comparar esquemas de cuantización propios contra LPIPS/SSIM/PSNR.
- Despliegue en escritorio y aplicaciones offline: el formato GGUF y la compatibilidad con stable-diffusion.cpp permiten integrarlo en aplicaciones locales como Atomic Chat o en un servidor ComfyUI sin conexión.
- Evaluación de calidad de cuantización en producción: el repositorio proporciona la tabla de compensaciones tamaño-fidelidad (Q8_0 5,99 GB con LPIPS 0,014 frente a AD-Q4_K 3,65 GB con LPIPS 0,081), lo que permite elegir el archivo según el presupuesto de memoria y la tolerancia perceptual del caso de uso.
- Generación por lotes en GPU con VRAM limitada: por debajo de 3,6 GB la model card orienta a los archivos UD-Q3_K_XL y UD-Q2_K_XL de unsloth, por lo que el repo documenta una ruta concreta para equipos con 6-8 GB de VRAM.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a los pesos BF16 (48 captions × 2 semillas, mismo ruido inicial). LPIPS mide distancia perceptual (más bajo es mejor); "vs. new seed" normaliza contra la distancia de los pesos BF16 al cambiar de semilla (LPIPS 0,530 = 100 %).

| Archivo | Tamano en disco | LPIPS [IC 95 %] | vs. nueva semilla | SSIM | PSNR | texto (zh) |
|---|---:|---|---:|---:|---:|---:|
| BF16 | 11,10 GB | 0 (idéntico) | 0 % | 1,000 | — | 0 |
| Q8_0 | 5,99 GB | 0,014 [0,011; 0,017] | 3 % | 0,982 | 34,4 dB | 0,011 |
| AD-Q5_K | 4,44 GB | 0,038 [0,032; 0,044] | 7 % | 0,954 | 28,8 dB | 0,033 |
| AD-Q4_K | 3,65 GB | 0,081 [0,069; 0,095] | 15 % | 0,903 | 24,4 dB | 0,070 |

Comparación con terceros indicada en la model card:

| Archivo | Tamano en disco | LPIPS [IC 95 %] | Referencia de AtomicChat |
|---|---:|---|---|
| leejet Q8_0 | 6,15 GB | 0,016 [0,012; 0,021] | Q8_0 propio, 5,99 GB |
| UD-Q5_K_XL (unsloth) | Menor que AD-Q5_K | No disponible en el texto extraído | AD-Q5_K queda un 14 % más cerca de BF16 |
| Q4_K_M (unsloth) | Menor que AD-Q4_K | No disponible en el texto extraído | AD-Q4_K queda un 21 % más cerca de BF16 |
| AD-Q4_K como codificador de texto | Mismo tamaño que Q4_K_M | No disponible en el texto extraído | 21 % más cerca que Q4_K_M |

La model card señala además que, por debajo de 3,6 GB, los archivos UD-Q3_K_XL y UD-Q2_K_XL de unsloth son iguales o mejores que los mejores layouts propios, y que los archivos de imagen también cargan en ComfyUI mediante ComfyUI-GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,0 GB e incluye imagen, codificador de texto Qwen3-VL-4B y VAE; los pesos de imagen son 11,10 GB en BF16, 5,99 GB en Q8_0, 4,44 GB en AD-Q5_K y 3,65 GB en AD-Q4_K. A ello hay que sumar el codificador de texto Qwen3-VL-4B y el VAE, cuyos tamaños por archivo no se detallan en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada (no se especifica modelo de GPU en la model card).
- Cabe en GPU de consumo: la model card no lo afirma explícitamente, pero publica archivos de 3,65 GB y 4,44 GB para el modelo de imagen y remite a archivos de 3,3 GB y 2,6 GB para presupuestos menores, lo que es coherente con equipos de 8-12 GB de VRAM una vez sumados codificador y VAE.
- Opciones de despliegue: stable-diffusion.cpp (runtime principal) y ComfyUI mediante ComfyUI-GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. La model card no publica tiempos por imagen ni imágenes por segundo; el coste de muestreo sí es acotado por construcción (16 pasos, CFG 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat FLUX-3-Image-Klein-GGUF Q8_0 | 5,6B | 16 pasos, CFG 1 | LPIPS 0,014; SSIM 0,982; PSNR 34,4 dB | flux-kommunity-license | GGUF, 5,99 GB |
| AtomicChat AD-Q5_K | 5,6B | 16 pasos, CFG 1 | LPIPS 0,038; SSIM 0,954; PSNR 28,8 dB | flux-kommunity-license | GGUF, 4,44 GB |
| AtomicChat AD-Q4_K | 5,6B | 16 pasos, CFG 1 | LPIPS 0,081; SSIM 0,903; PSNR 24,4 dB | flux-kommunity-license | GGUF, 3,65 GB |
| leejet Q8_0 (FLUX 3 Klein) | 5,6B | 16 pasos, CFG 1 | LPIPS 0,016 [0,012; 0,021] | flux-kommunity-license | GGUF, 6,15 GB |
| unsloth UD-Q5_K_XL / Q4_K_M | 5,6B | 16 pasos, CFG 1 | Un 14 % y un 21 % más lejos de BF16, respectivamente, según AtomicChat | flux-kommunity-license | GGUF |
| unsloth UD-Q3_K_XL / UD-Q2_K_XL | 5,6B | 16 pasos, CFG 1 | Iguales o mejores que los layouts propios por debajo de 3,6 GB, según AtomicChat | flux-kommunity-license | GGUF, 3,3 GB y 2,6 GB |

No se dispone de comparación con modelos de otra familia (por ejemplo, otros texto-a-imagen de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación visual: inherente a los modelos de difusión; los prompts mal especificados o ambiguos pueden producir detalles incoherentes. La model card no cuantifica este riesgo.
- Limitaciones de idioma: los idiomas soportados figuran como no disponibles; la evaluación de texto incrustado solo cubre captions en chino (8 captions).
- Dependencias del pipeline: el modelo de imagen no funciona solo; requiere el codificador de texto Qwen3-VL-4B, el VAE y, según la model card, un prompt upsampler alojado en otro repositorio. Una omitida o mal versionada afecta al resultado.
- Codificador de texto: la model card advierte de que el codificador "mueve la imagen tanto como el modelo de imagen"; sustituirlo por una cuantización peor degrada el resultado aunque el archivo de imagen sea de alta calidad.
- Licencia: flux-kommunity-license es una licencia "other" distinta de una licencia de código abierto permisiva; debe revisarse el archivo LICENSE.md antes de usar el modelo comercialmente o en productos distribuidos.
- Cuantización por debajo de 3,6 GB: el propio autor no publica archivos por debajo de AD-Q4_K y remite a archivos de unsloth, por lo que no hay garantía de calidad propia en ese rango.
- Filtro de contenido: la model card indica que el pipeline abierto de Klein no incorpora filtro de contenido; las variantes "uncensored" del codificador y del upsampler existen precisamente por eso. En despliegues de cara al usuario final, la moderación de prompts y salidas debe implementarse fuera del modelo.
- Reproducibilidad: las cifras LPIPS/SSIM/PSNR dependen del runtime concreto (stable-diffusion.cpp), la GPU y la versión del binario usados, que la model card no detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-GGUF
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Dataset de renders y métricas: https://huggingface.co/datasets/AtomicChat/FLUX-3-Image-Klein-GGUF-metrics
- Prompt upsampler GGUF: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-GGUF
- Codificador de texto sin filtro de contenido: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF
- Upsampler sin filtro de contenido: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF
- Runtime stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Aplicación Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_flux3_klein&utm_content=bullet_app
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Comunidad en Discord: https://discord.gg/8wGSsvmg4V
- Cuenta en X: https://x.com/atomic_chat_hq
