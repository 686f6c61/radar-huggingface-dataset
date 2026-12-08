# cpral/HomeIMG-641M-PL-EN-epoch19

## Resumen

HomeIMG-641M-PL-EN-epoch19 es un generador de imágenes texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario independiente cpral, entrenado desde cero en ocho tarjetas gráficas domésticas. El sistema se compone de un denoiser DiT de 641 millones de parámetros condicionado por un modelo de lenguaje MoE congelado (Poziomka-Baza, 4B, con unos 450M de parámetros activos) a través de un refiner entrenable de 72,1M. Genera imágenes de 256×256 píxeles y está pensado como experimento de entrenamiento de difusión a pequeña escala con recursos de consumo.

El modelo es la decimonovena época de una familia de iteraciones: quince épocas monolingües en inglés sobre el predecesor HomeIMG-641M-epoch15 y cuatro épocas bilingües adicionales con el nuevo codificador de texto. Su relevancia radica en demostrar que un pipeline de difusión con flow matching y arquitectura transformer puede entrenarse de forma reproducible en hardware asequible, manteniendo una calidad casi equivalente entre prompts polacos y ingleses (FD-DINOv2 de 29,29 frente a 28,90).

La ficha describe un modelo de nicho, con 39 descargas y sin datos de benchmarks estándar publicados, orientado a investigación y experimentación más que a producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flow matching rectificado; denoiser de 6 bloques, anchura 2560, 20 cabezas (128), SwiGLU 6912, self-attention con RoPE 2D y QK-norm, cross-attention a texto (anchura 1280), adaLN-single estilo PixArt; refiner transformer de 4 bloques; codificador de texto MoE congelado |
| Parámetros totales | 641.104.896 (denoiser); refiner adicional de 72,1M; codificador de texto Poziomka-Baza de 4B (congelado) |
| Parámetros activos | Codificador de texto: ~450M activos (8 de 32 expertos por token); denoiser denso |
| Longitud de contexto | Hasta 255 tokens de prompt (refiner) |
| Tipos de cuantización | Pesos de expertos del codificador de texto en int8 (escala por experto y columna, multiplicaciones en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline AuroraIMG2Pipeline con custom_code) |

## Arquitectura y entrenamiento

El denoiser es un transformer de difusión de 641,1M de parámetros que opera sobre latentes de 128×16×16 con un token por píxel de latente (rejilla 16×16). Cada uno de sus seis bloques combina self-attention con RoPE 2D y QK-norm, cross-attention hacia las características de texto y una MLP SwiGLU, con el condicionamiento temporal inyectado mediante adaLN-single al estilo de PixArt. El codificador de texto es Poziomka-Baza, un modelo de lenguaje MoE tipo BailingMoeV2 de 16 capas y anchura 2048 con 128 expertos (8 de 32 activos por token), congelado durante el entrenamiento y con pesos de expertos en int8. Un refiner de 72,1M (proyección 2048→1280, cuatro bloques transformer bidireccionales, RoPE 1D, SwiGLU 3456, RMSNorm y prompt vacío aprendido para CFG) adapta las características textuales. El decodificador VAE de FLUX.2 small permanece congelado.

El entrenamiento parte del denoiser de HomeIMG-641M-epoch15 (pesos EMA, 15 épocas en inglés) y emplea el dataset QLNI/FLUX-Reason-6M-flux2-latents con 5,88 millones de imágenes, usando un caption aleatorio por imagen y sustituyendo el 50% por traducciones al polaco (cpral/FLUX-Reason-6M-captions-pl, generadas con Index-Translate-2B; ~0,3% de traducciones defectuosas reemplazadas por el original inglés). La etapa 1 congela el denoiser y entrena solo el refiner durante 1 época (5.743 pasos × 1024, ~650 imágenes/s, ~2,5 h); la etapa 2 entrena el modelo completo durante 4 épocas (22.972 pasos × 1024, ~23,5 millones de muestras, ~11,8 millones de prompts polacos, ~385 imágenes/s, ~17 h). El objetivo es rectified flow con `z_t = (1−t)·x + t·ε`, blanco `ε − x`, MSE y t ~ logit-normal(0, 1), con un 10% de prompts sustituidos por vacío. El optimizador es MuLoCo.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 píxeles.
- Comprensión de prompts en polaco e inglés con calidad casi paritaria (FD-DINOv2 29,29 en PL frente a 28,90 en EN).
- Generación determinista mediante control de semilla, con pares de imágenes que comparten el mismo ruido inicial.
- Soporte de classifier-free guidance (CFG) con prompt vacío aprendido.
- Muestreo por pasos de Euler (ejemplos publicados con 50 pasos y CFG 3,0).
- Condicionamiento de texto de hasta 255 tokens de prompt.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Investigación en difusión a pequeña escala: permite reproducir y estudiar el efecto de cambiar el codificador de texto (de Slayer149 a Poziomka) manteniendo fijo el denoiser, útil para experimentos académicos sobre condicionamiento textual.
- Evaluación de modelos bilingües de generación de imágenes: sirve como banco de pruebas para medir la brecha de calidad entre prompts polacos e ingleses con métricas reproducibles (FD-DINOv2, val/loss).
- Docencia y formación: su tamaño (641M) y su entrenamiento en ocho GPU domésticas lo hacen adecuado para explicar pipelines de flow matching y arquitecturas DiT en cursos prácticos.
- Prototipado rápido de ilustraciones de baja resolución: útil para generar bocetos o composiciones de 256×256 en entornos con recursos limitados antes de recurrir a modelos mayores.
- Pruebas de integración con diffusers: al exponer un pipeline personalizado (AuroraIMG2Pipeline), permite validar flujos de carga, custom_code y despliegue con la librería.
- Experimentación con cuantización int8 en el codificador de texto: sirve para estudiar el impacto de pesos de expertos en int8 sobre la calidad de la imagen generada.
- Generación de variaciones controladas por semilla: el control determinista del ruido facilita comparaciones A/B entre prompts o configuraciones de muestreo.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas internas (FD-DINOv2 y val/loss) sobre 4.096 captions reservados, con 50 pasos de Euler, CFG 3,0 y semillas fijas. No son comparables con FD-DINOv2 de publicaciones.

| Modelo | Codificador de texto | val/loss | FD-DINOv2 (EN) | FD-DINOv2 (PL) |
|---|---|---|---|---|
| HomeIMG-641M-epoch15 (WSM) | Slayer149 + refiner 35,7M | 0,6297 | 27,66 | no disponible |
| HomeIMG-641M-PL-EN-stage1 (EMA) | Poziomka + refiner 72,1M | 0,6316 | no disponible | no disponible |
| HomeIMG-641M-PL-EN-epoch19, pesos EMA | Poziomka + refiner 72,1M | 0,6284 | 29,25 | 29,82 |
| HomeIMG-641M-PL-EN-epoch19 (este repo, WSM) | Poziomka + refiner 72,1M | 0,6277 | 28,90 | 29,29 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el denoiser (641M) y el refiner (72,1M) en bf16 ocupan en torno a 1,5 GB; el codificador de texto Poziomka-Baza de 4B con expertos en int8 añade varios GB. El repositorio pesa 7,4 GB, por lo que se recomienda al menos 8-12 GB de VRAM para cargar el pipeline completo en precisión mixta.
- GPU recomendadas: A100 o H100 para lotes grandes y máxima velocidad; RTX 4090 (24 GB) para inferencia cómoda con margen.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y tarjetas con 12 GB o más, dado el tamaño moderado del denoiser y el uso de int8 en el codificador de texto.
- Opciones de despliegue: diffusers con el pipeline personalizado AuroraIMG2Pipeline (custom_code); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un pipeline de difusión de este tipo.
- Latencia y throughput: no disponibles para inferencia; el autor solo reporta velocidades de entrenamiento (~650 imágenes/s en etapa 1 y ~385 imágenes/s en etapa 2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| HomeIMG-641M-PL-EN-epoch19 | 641M (denoiser) + 72,1M (refiner) + 4B (codificador congelado) | 255 tokens de prompt; 256×256 px | Apache 2.0 | Hugging Face, 39 descargas |
| HomeIMG-641M-epoch15 | 641M (denoiser) + 35,7M (refiner) | 256×256 px; solo inglés | Apache 2.0 (según repo base) | Hugging Face |
| HomeIMG-641M-PL-EN-stage1 | 641M (denoiser) + 72,1M (refiner) | 256×256 px; bilingüe | Apache 2.0 (según repo base) | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de difusión de referencia (por ejemplo, familias SD o FLUX) en la información proporcionada; la comparación con esos modelos no está disponible.

## Limitaciones y advertencias

- Resolución limitada a 256×256 píxeles, insuficiente para la mayoría de aplicaciones comerciales de imagen.
- Solo soporta polaco e inglés; otros idiomas no están cubiertos.
- Ventana de prompt de 255 tokens, que restringe descripciones muy largas o detalladas.
- El autor reconoce un empeoramiento de FD-DINOv2 de ~1,2 en prompts ingleses respecto al modelo predecesor, atribuido al reparto del entrenamiento entre dos idiomas y a las menos épocas del nuevo codificador de texto (5 frente a 15).
- ~0,3% de las traducciones al polaco del dataset estaban marcadas como defectuosas y se sustituyeron por el original inglés, lo que puede introducir sesgos menores en la distribución de captions.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión pequeños entrenados con recursos limitados; no se documentan evaluaciones de sesgo demográfico ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con soporte comunitario mínimo (0 likes, 39 descargas); no hay evidencia de validación en producción.
- El pipeline requiere custom_code (AuroraIMG2Pipeline), lo que añade una dependencia de código no estándar en diffusers y puede complicar la reproducibilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-epoch19
- Modelo predecesor (inglés): https://huggingface.co/cpral/HomeIMG-641M-epoch15
- Etapa 1 bilingüe: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-stage1
- Codificador de texto Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper FD-DINOv2 (Stein et al. 2023): https://arxiv.org/abs/2306.04675
- Paper de referencia adicional (arXiv 2507.17634): https://arxiv.org/abs/2507.17634
