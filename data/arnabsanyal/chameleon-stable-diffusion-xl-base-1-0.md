# arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0

## Resumen

Chameleon para Stable Diffusion XL no es un modelo generativo nuevo, sino un conjunto de artefactos de calibración para cuantización post-entrenamiento (PTQ) del checkpoint público `stabilityai/stable-diffusion-xl-base-1.0`. Lo publica Arnab Sanyal (con Sandeep Chinchali) como material complementario del artículo *Chameleon: Dynamic Format Adapter for Efficient Diffusion* (arXiv 2609.33496, ICLR 2027). El repositorio no contiene pesos: contiene dos ficheros JSON (18 MB cada uno) que registran, para cada canal de salida de 372 capas convolucionales y lineales del UNet, el formato numérico elegido por la calibración, más una tabla de búsqueda de formatos de activación por capa y por bucket de timestep.

La innovación es que Chameleon mantiene fija la anchura de bits y elige el formato numérico por canal: a 8 bits puede escoger entre INT8 simétrico, INT8 asimétrico y MXINT8; a 4 bits, entre INT4 simétrico, INT4 asimétrico, NF4, FP4 E2M1, MXINT4 y MXFP4, dejando en FP16 los canales donde ningún formato alcanza 20 dB de SNR. Las activaciones se enrutan entre INT8 asimétrico, FP8 E4M3 y FP8 E5M2 según la curtosis y el SNR de difusión, y las skip connections del UNet usan MXFP8.

Es relevante porque permite reproducir las filas W8A8 y W4A8 de la Tabla 1 del artículo sin recalibrar, con un resultado llamativo: a 4 bits de pesos, Chameleon obtiene FID 14.43 frente a 21.41 de Q-Diffusion y 21.82 de PTQ4DM, acercándose al FID 16.16 del modelo en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (SDXL base 1.0); este repo aporta artefactos de cuantización, no pesos |
| Parametros totales | No disponible en la información proporcionada (corresponde al checkpoint base SDXL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; resolución de salida 1024x1024 en los experimentos) |
| Tipos de cuantizacion | W8A8 y W4A8; pesos en INT8-sym, INT8-asym, MXINT8, INT4-sym, INT4-asym, NF4, FP4 E2M1, MXINT4, MXFP4 y FP16; activaciones en INT8-asym, FP8 E4M3, FP8 E5M2 y MXFP8; skip connections en MXFP8 |
| Idiomas soportados | en |
| Licencia | MIT (el checkpoint base conserva su propia licencia) |
| Formato de pesos | JSON de calibración (no contiene pesos; los pesos se descargan del repo base `stabilityai/stable-diffusion-xl-base-1.0`) |

## Arquitectura y entrenamiento

El modelo subyacente es el UNet de Stable Diffusion XL base 1.0, un modelo de difusión latent text-to-image. Chameleon actúa como adaptador dinámico de formato: durante la calibración (128 muestras, 10 buckets de timestep, SNR mínimo de 20 dB) se analiza cada canal de salida de 372 capas convolucionales y lineales y se elige el formato numérico que mejor reconstruye ese canal dentro de la anchura de bits fijada. Las proyecciones Q/K/V de atención y las convoluciones stem y head permanecen en FP16.

Sobre 994.880 canales de salida, en W8A8 se elige MXINT8 para todos menos un canal (INT8-asym). En W4A8 la distribución es MXINT4 82,8 %, MXFP4 8,5 %, NF4 1,2 %, INT4-asym en 24 canales y FP16 en el 7,6 % restante. Para las activaciones, de las 3.720 entradas (capa, bucket), 2.266 usan FP8 E5M2, 1.240 FP8 E4M3, 124 INT8-asym y las 90 correspondientes a las nueve capas de skip connection usan MXFP8. No hay entrenamiento ni fine-tuning: es cuantización post-entrenamiento pura, y el repositorio no publica pesos nuevos, solo los registros de decisión de la calibración.

## Capacidades

- Generación de imágenes text-to-image a 1024x1024 mediante el checkpoint base SDXL cuantizado con los artefactos de Chameleon.
- Cuantización selectiva por canal con selección automática de formato numérico (mixed-format) a 8 y 4 bits.
- Enrutado dinámico de formato de activación por bucket de timestep según curtosis y SNR de difusión.
- Reproducción determinista de las filas W8A8 y W4A8 de la Tabla 1 del artículo sin recalibrar.
- Inferencia con 50 pasos de muestreo y guidance scale 7,5 (configuración de los experimentos publicados).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de texto a imagen.

## Casos de uso

- Despliegue de SDXL en GPUs con memoria limitada: aplicar los artefactos W4A8 reduce el peso del UNet a 4 bits por parámetro en el 92,4 % de los canales, manteniendo un FID de 14,43 cercano al FP16 (16,16), lo que permite servir generación 1024x1024 en hardware donde FP16 no cabe.
- Reproducción de investigación en cuantización de modelos de difusión: los JSON permiten replicar exactamente las cifras de la Tabla 1 del artículo sin ejecutar la fase de calibración, útil para comparar métodos PTQ con condiciones idénticas.
- Evaluación de técnicas de microscaling (MXINT8, MXINT4, MXFP4, MXFP8) en pipelines de difusión: los ficheros documentan qué formato gana en cada capa, sirviendo de referencia para diseñar esquemas de cuantización propios.
- Generación de imágenes en producción con requisitos de latencia: al reducir el ancho de banda de memoria de los pesos, la inferencia con 50 pasos y CFG 7,5 puede ejecutarse con menor coste por imagen que el checkpoint FP16.
- Benchmarking de calidad percibida frente a FID/CLIP: el dataset `arnabsanyal/chameleon-coco-samples` incluye las imágenes generadas en los splits `sdxl_chameleon_w8a8`, `sdxl_chameleon_w4a8` y `sdxl_fp16` para inspección cualitativa.
- Integración en pipelines de compresión de modelos: el formato JSON de decisión por canal puede consumirse como especificación para implementar kernels de cuantización mixta en runtimes propios.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del artículo: 50 pasos, CFG 7,5, 1024x1024, clean-FID frente a COCO-2014 val y CLIP score frente a las captions generadoras, sobre 24.576 imágenes por fila.

| Metodo | Bits | FID ↓ | CLIP ↑ |
|---|---|---:|---:|
| FP16 | W16A16 | 16.16 | 26.88 |
| Q-Diffusion | W8A8 | 14.70 | 26.77 |
| PTQ4DM | W8A8 | 14.65 | 26.68 |
| Chameleon | W8A8 | 14.23 | 26.70 |
| Q-Diffusion | W4A8 | 21.41 | 26.27 |
| PTQ4DM | W4A8 | 21.82 | 26.21 |
| Chameleon | W4A8 | 14.43 | 26.64 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del checkpoint base SDXL y de la implementación de los kernels de cuantización mixta.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el artículo no detalla el hardware usado en los experimentos.
- Opciones de despliegue: el repositorio oficial de código (`github.com/arnabsanyal/Chameleon`) incluye `src/sdxl-chameleon/generation/chameleon_generation.py` con flags `--weight-bits`, `--load-weights`, `--num-samples`, `--num-inference-steps`, `--guidance-scale` y `--batch-size`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Bits | FID ↓ | CLIP ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Chameleon (SDXL) | W8A8 | 14.23 | 26.70 | MIT | JSON de calibración en HF |
| Q-Diffusion (SDXL) | W8A8 | 14.70 | 26.77 | no disponible | método de referencia |
| PTQ4DM (SDXL) | W8A8 | 14.65 | 26.68 | no disponible | método de referencia |
| Chameleon (SDXL) | W4A8 | 14.43 | 26.64 | MIT | JSON de calibración en HF |
| Q-Diffusion (SDXL) | W4A8 | 21.41 | 26.27 | no disponible | método de referencia |
| PTQ4DM (SDXL) | W4A8 | 21.82 | 26.21 | no disponible | método de referencia |
| SDXL base 1.0 | W16A16 | 16.16 | 26.88 | licencia propia de Stability AI | checkpoint público en HF |

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin el checkpoint base `stabilityai/stable-diffusion-xl-base-1.0` y el código de Chameleon los ficheros JSON no son utilizables por sí solos.
- Los ficheros se regeneraron desde el código publicado porque los de las ejecuciones originales no se conservaron; las imágenes generadas muestran las mismas escenas pero no son idénticas byte a byte a las de la Tabla 1.
- Solo se soporta inglés (`en`) como idioma de prompts.
- La cuantización cubre 372 capas; las proyecciones Q/K/V de atención y las convoluciones stem y head permanecen en FP16, por lo que el ahorro no es total.
- El 7,6 % de los canales en W4A8 permanece en FP16 al no alcanzar 20 dB de SNR con ningún formato de 4 bits, lo que reduce el ahorro efectivo.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; hereda los del checkpoint base SDXL.
- La licencia MIT cubre los artefactos de calibración, pero el checkpoint base se rige por su propia licencia, que debe revisarse para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño de repo 0.0 GB, coherente con que solo contiene JSON y metadatos.
- La publicación referencia ICLR 2027 y arXiv 2609.33496, fechas posteriores a la creación del repositorio (2026-12-18); conviene verificar la vigencia de los enlaces antes de citarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0
- Checkpoint base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Artículo (arXiv): https://arxiv.org/abs/2609.33496
- OpenReview (ICLR 2027): https://openreview.net/forum?id=mRLcwDPSTy
- Página del proyecto: https://arnabsanyal.com/iclr2027/chameleon.html
- Código (GitHub): https://github.com/arnabsanyal/Chameleon
- Colección en Hugging Face: https://huggingface.co/collections/arnabsanyal/chameleon-6b24f227116c0ba77d4fa619
- Dataset de muestras COCO: https://huggingface.co/datasets/arnabsanyal/chameleon-coco-samples
- Fichero W8A8: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0/blob/main/w8a8/chameleon_sdxl_w8a8.json
- Fichero W4A8: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0/blob/main/w4a8/chameleon_sdxl_w4a8.json
