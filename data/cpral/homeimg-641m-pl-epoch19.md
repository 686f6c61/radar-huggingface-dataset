# cpral/HomeIMG-641M-PL-epoch19

## Resumen

HomeIMG-641M-PL-EN-epoch19 es un generador de imágenes texto-a-imagen bilingüe (polaco e inglés) de resolución 256×256, desarrollado por el usuario independiente cpral y entrenado desde cero en ocho tarjetas gráficas domésticas. El modelo combina un denoiser DiT de 641,1 millones de parámetros con un codificador de texto congelado (Poziomka-Baza, un MoE de 4B de parámetros con unos 450M activos) y un refiner entrenable de 72,1M que adapta las representaciones textuales al denoiser.

La relevancia del modelo es fundamentalmente metodológica: demuestra que es posible entrenar un difusor bilingüe funcional con recursos de consumo, reutilizando un modelo de lenguaje propio como codificador de texto y congelándolo para abaratar el entrenamiento. Es la decimonovena época de una serie evolutiva que partió de un modelo solo en inglés (HomeIMG-641M-epoch15) y añadió capacidades en polaco mediante cuatro épocas adicionales con prompts traducidos.

El modelo usa flow matching (rectified flow) sobre latentes de 128×16×16 del decodificador FLUX.2, con 255 tokens máximos de prompt. La calidad en polaco es prácticamente equivalente a la inglesa según la métrica FD-DINOv2 (29,29 frente a 28,90). Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flow matching; denoiser de 6 bloques, anchura 2560, 20 cabezas de 128, SwiGLU 6912, self-attention con RoPE 2D y QK-norm, cross-attention a texto (anchura 1280), adaLN-single estilo PixArt |
| Parametros totales | 641.104.896 (denoiser); refiner adicional de 72,1M; codificador de texto congelado de ~4B (MoE, ~450M activos) |
| Parametros activos | ~450M en el codificador de texto MoE (8 de 32 expertos activos por token); el denoiser es denso |
| Longitud de contexto | Hasta 255 tokens de prompt (refiner) |
| Tipos de cuantizacion | Pesos de expertos del codificador de texto en int8 (escala por experto y columna, multiplicaciones en bf16); no se documentan cuantizaciones adicionales para el denoiser |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline AuroraIMG2Pipeline) |

## Arquitectura y entrenamiento

El denoiser es un transformer de difusión de 641,1M de parámetros que opera sobre latentes de 128×16×16 (un token por píxel de latente, rejilla 16×16). Cada uno de sus seis bloques incluye self-attention con RoPE 2D y QK-norm, cross-attention hacia las representaciones de texto y una MLP SwiGLU; la información temporal se inyecta mediante adaLN-single al estilo PixArt. El codificador de texto es Poziomka-Baza, un modelo de lenguaje MoE con arquitectura BailingMoeV2 (16 capas de anchura 2048, 128 expertos, 8 de 32 activos por token), congelado durante todo el entrenamiento; sus pesos de expertos se almacenan en int8. Un refiner de 72,1M (proyección 2048→1280, cuatro bloques transformer bidireccionales con RoPE 1D y SwiGLU 3456) adapta la salida del codificador al denoiser y aporta un embedding de prompt vacío aprendido para CFG. El decodificador FLUX.2 small permanece congelado.

El entrenamiento parte del denoiser de HomeIMG-641M-epoch15 (pesos EMA, 15 épocas en inglés con Slayer149) y añade un codificador de texto nuevo. Los datos son 5,88 millones de imágenes de QLNI/FLUX-Reason-6M-flux2-latents, con un caption aleatorio por imagen y un 50% de los casos traducidos al polaco mediante Index-Translate-2B (aproximadamente un 0,3% de traducciones defectuosas sustituidas por el original inglés). La etapa 1 (una época, 5.743 pasos × 1024) congela el denoiser y entrena solo el refiner a ~650 imágenes/s durante ~2,5 horas; la etapa 2 (cuatro épocas, 22.972 pasos × 1024, unos 23,5 millones de muestras, de las cuales ~11,8 millones con prompt polaco) entrena el modelo completo a ~385 imágenes/s durante ~17 horas. El objetivo es rectified flow con `z_t = (1−t)·x + t·ε`, pérdida MSE sobre `ε − x`, t muestreado de una logit-normal(0,1) y un 10% de prompts sustituidos por el vacío. Se usa el optimizador MuLoCo (variante de DiLoCo).

## Capacidades

- Generación de imágenes texto-a-imagen a 256×256 píxeles con prompts en polaco e inglés.
- Comprensión de prompts descriptivos con composición de escena, iluminación, estilo artístico (fotografía, acuarela, arte digital) y texto corto en la imagen (por ejemplo, letreros de neón).
- Calidad bilingüe casi paritaria: FD-DINOv2 de 28,90 en inglés y 29,29 en polaco sobre los mismos prompts traducidos.
- Generación determinista mediante semillas fijas y control de adherencia al prompt mediante classifier-free guidance (CFG 3,0 recomendado).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es exclusivamente un modelo de difusión para imágenes.
- No dispone de capacidades de visión, audio ni generación de vídeo.
- El pipeline de diffusers asociado es AuroraIMG2Pipeline.

## Casos de uso

- Prototipado rápido de conceptos visuales: con 641M de parámetros y resolución 256×256, el modelo genera bocetos en segundos en una GPU de consumo, útil para explorar direcciones de diseño antes de pasar a un modelo mayor.
- Generación de imágenes para aplicaciones en polaco: permite construir interfaces donde el usuario escribe en polaco sin pasar por traducción intermedia, con una calidad prácticamente idéntica a la del inglés.
- Investigación en entrenamiento de difusores con recursos limitados: sirve como referencia reproducible de un pipeline completo (codificador de texto congelado, refiner entrenable, flow matching) ejecutable en ocho GPU domésticas.
- Generación de ilustraciones para contenido editorial o educativo de baja resolución: adecuado para miniaturas, iconos o material de borrador donde 256×256 es suficiente.
- Experimentación con codificadores de texto alternativos: al usar un LLM MoE propio como codificador congelado, permite estudiar el efecto del refiner y del idioma del codificador en la calidad final.
- Creación de datasets sintéticos de imágenes pequeñas: la generación por lotes a ~385 imágenes/s en entrenamiento sugiere un throughput alto en inferencia, útil para aumentar datos de entrenamiento de otros modelos.
- Pruebas de pipelines de diffusers con modelos personalizados: el uso de AuroraIMG2Pipeline y de un decodificador FLUX.2 permite validar integraciones antes de migrar a modelos de mayor tamaño.

## Benchmarks y rendimiento

Datos publicados en la model card. FD-DINOv2 (menor es mejor) calculado sobre 4096 captions reservados, 50 pasos de Euler, CFG 3,0 y semillas fijas; val/loss es el MSE de velocidad sobre los mismos 4096 imágenes con ruido y t fijos. Las columnas PL usan los mismos prompts traducidos al polaco.

| Modelo | Codificador de texto | val/loss | FD-DINOv2 (EN) | FD-DINOv2 (PL) |
|---|---|---|---|---|
| HomeIMG-641M-epoch15 (WSM) | Slayer149 + refiner 35,7M | 0,6297 | 27,66 | no disponible |
| HomeIMG-641M-PL-EN-stage1 (EMA) | Poziomka + refiner 72,1M | 0,6316 | no disponible | no disponible |
| HomeIMG-641M-PL-EN-epoch19, pesos EMA | Poziomka + refiner 72,1M | 0,6284 | 29,25 | 29,82 |
| HomeIMG-641M-PL-EN-epoch19 (este repo, WSM) | Poziomka + refiner 72,1M | 0,6277 | 28,90 | 29,29 |

El autor advierte que estos valores no son comparables con los FD-DINOv2 publicados en artículos, al usar una referencia y un decodificador propios. Respecto al modelo solo en inglés, la val/loss baja pero el FD-DINOv2 empeora ~1,2 puntos en inglés, atribuido a que la mitad del entrenamiento fue en polaco y el nuevo codificador de texto solo vio 5 épocas frente a 15.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,4 GB en safetensors (incluye denoiser, refiner y pesos del codificador en int8); en bf16 el conjunto cabe holgadamente en 16 GB de VRAM, y con cuantización adicional del denoiser podría reducirse por debajo de 8 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para inferencia cómoda; el entrenamiento original se realizó en ocho tarjetas domésticas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090, RTX 4080 y posiblemente en GPUs de 12 GB con cuantización; no se documentan requisitos mínimos exactos.
- Opciones de despliegue: diffusers con AuroraIMG2Pipeline (requiere `trust_remote_code` por el tag custom_code); no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: no se publican cifras de inferencia; durante el entrenamiento se alcanzaron ~650 imágenes/s (etapa 1) y ~385 imágenes/s (etapa 2) en ocho GPU, valores no trasladables directamente a inferencia monousuario.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos en la información proporcionada. Los únicos puntos de referencia son las versiones anteriores de la misma familia:

| Modelo | Parámetros | Idiomas | Contexto de prompt | Licencia | Estado |
|---|---|---|---|---|---|
| HomeIMG-641M-PL-EN-epoch19 | 641M (denoiser) + 72,1M refiner + ~4B codificador | pl, en | 255 tokens | Apache 2.0 | disponible |
| HomeIMG-641M-epoch15 | 641M + refiner 35,7M + codificador Slayer149 | en | no disponible | Apache 2.0 | disponible |
| HomeIMG-641M-PL-EN-stage1 | 641M + refiner 72,1M + Poziomka | pl, en | no disponible | Apache 2.0 | disponible |

Comparativas con modelos de la misma categoría (por ejemplo, difusores de 256×256 de otros autores) no están disponibles en la información consultada.

## Limitaciones y advertencias

- Resolución fija de 256×256: no apta para producción que requiera detalle fino o imágenes de alta resolución sin un paso de upscaling posterior.
- El propio autor reconoce un empeoramiento de ~1,2 puntos en FD-DINOv2 en inglés respecto al modelo anterior, atribuido al entrenamiento bilingüe y al menor número de épocas del nuevo codificador de texto.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir texto ilegible en letreros, anatomías incorrectas o composiciones incoherentes, especialmente con prompts complejos.
- Sesgos de los datos: entrenado sobre FLUX-Reason-6M, cuyos sesgos demográficos, culturales y estilísticos se heredan; no se documenta ninguna mitigación.
- Cobertura lingüística limitada a polaco e inglés; otros idiomas no están soportados y probablemente degraden la calidad.
- Las traducciones al polaco se generaron automáticamente (Index-Translate-2B), con ~0,3% marcadas como defectuosas y sustituidas por el original inglés; puede quedar ruido residual en los datos.
- Ventana de prompt de 255 tokens: prompts largos se truncan, lo que puede perder detalles relevantes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; el tag custom_code obliga a ejecutar código del repositorio con `trust_remote_code`, lo que implica riesgos de seguridad en entornos no controlados.
- Modelo de nicho con 39 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y validación externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-epoch19
- Modelo base anterior: https://huggingface.co/cpral/HomeIMG-641M-epoch15
- Etapa 1 bilingüe: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-stage1
- Codificador de texto Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper FD-DINOv2 (Stein et al. 2023): https://arxiv.org/abs/2306.04675
- Paper referenciado en los tags (arXiv 2507.17634): https://arxiv.org/abs/2507.17634
