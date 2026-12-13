# chenjiaj109550158/AbsorbQuant-NVFP4

## Resumen

AbsorbQuant-NVFP4 es una colección de checkpoints pre-cuantizados a 4 bits (tanto pesos como activaciones, W4A4) para transformers de difusión orientados a text-to-image. No es un modelo generativo original, sino un conjunto de artefactos de cuantización producidos por el método AbsorbQuant, que combina descomposición low-rank con métrica H, una rama fp16 de rango 32 sobre la entrada cruda y un residuo NVFP4 cuantizado con GPTQ, ejecutándose sobre el kernel real `gemm_w4a4` de nunchaku.

El repositorio agrupa seis modelos base distintos: PixArt-Sigma-XL-2-1024, SANA-1.6B, SDXL-Turbo, SDXL-Base-1.0, FLUX.1-schnell y FLUX.1-dev. Cada checkpoint se distribuye en dos recetas: la versión v2 (selección de suavizado derivada con búsqueda) y la release lam0.1-v4 (receta search-free, con λ fijado en 0.1 y α elegido por tipo de capa a partir de tablas SSE). El interés práctico reside en reducir el coste de memoria y cómputo de la inferencia de difusión manteniendo la fidelidad respecto a las referencias de 16 bits.

La relevancia actual viene de que la cuantización W4A4 en transformers de difusión sigue siendo un problema abierto: las activaciones presentan valores atípicos severos que degradan los esquemas naive. AbsorbQuant aborda esto con una rama de bajo rango en fp16 que absorbe la parte difícil, dejando al residuo NVFP4 una distribución más tratable. El repositorio ocupa 64,6 GB e incluye procedencia, mapas α por tipo de capa y digests verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers de difusión (DiT/UNet según modelo base) cuantizados W4A4; método AbsorbQuant con rama low-rank fp16 rango 32 y residuo NVFP4 con GPTQ |
| Parametros totales | No disponible (depende del modelo base: SANA-1.6B, PixArt-Sigma-XL-2, SDXL, FLUX.1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos text-to-image; resolución 1024 px en PixArt-Sigma y FLUX) |
| Tipos de cuantizacion | W4A4 NVFP4 (pesos y activaciones a 4 bits en formato NVFP4) más rama fp16 de rango 32 |
| Idiomas soportados | No disponible (condicionamiento textual vía el codificador del modelo base) |
| Licencia | other, `per-base-model` (ver LICENSE_NOTE; hereda la licencia de cada modelo base) |
| Formato de pesos | `.pt` (PixArt-Sigma, SANA, SDXL) y `.safetensors` (FLUX.1-schnell, FLUX.1-dev) |

## Arquitectura y entrenamiento

El método AbsorbQuant sigue un enfoque decompose-first: se separa la contribución de bajo rango de la matriz de pesos mediante SVD con métrica H y damping λ, se materializa esa parte como una rama fp16 de rango 32 aplicada sobre la entrada sin cuantizar, y el residuo restante se cuantiza a NVFP4 con GPTQ. El resultado se ejecuta con el kernel `gemm_w4a4` de nunchaku, de modo que la inferencia es realmente de 4 bits en pesos y activaciones, no una emulación.

La release lam0.1-v4 elimina la búsqueda de hiperparámetros en generación de imágenes: λ queda fijado en 0.1 y la fuerza de suavizado α se elige por tipo de capa (attn1_out, attn1_qkv, attn2_out, attn2_q, ffn_down, ffn_up en SDXL/PixArt/SANA; proyecciones double y single en FLUX) a partir de tablas de SSE por capa sobre qdiff-128. La calibración usa cachés y covarianzas v4 de sala limpia. Cada carpeta incluye PROVENANCE.md, el mapa α por tipo (`alpha_map_per_type.json`), el registro de selección (`select_sse.json`) y sidecars del builder. La reconstrucción es reproducible a nivel de métrica desde los mismos inputs de calibración, y bit-exacta en la misma máquina.

## Capacidades

- Generación de imágenes text-to-image mediante los seis modelos base cubiertos (PixArt-Sigma, SANA-1.6B, SDXL-Turbo, SDXL-Base, FLUX.1-schnell y FLUX.1-dev).
- Inferencia acelerada con pesos y activaciones a 4 bits sobre el kernel nunchaku `gemm_w4a4`.
- Preservación de fidelidad respecto a las referencias de 16 bits, medida en PSNR, LPIPS, SSIM y FID.
- Soporte de las variantes turbo/schnell (SDXL-Turbo, FLUX.1-schnell) para generación en pocos pasos.
- Verificación de integridad mediante digests de contenido (`verify.py`).
- Reproducibilidad de la receta de cuantización desde cero (`scripts/from_scratch/sse.sh`).
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Despliegue de SDXL-Turbo en GPU de consumo: el checkpoint NVFP4 de 1,77 GB permite servir generación en pocos pasos con una huella de memoria muy inferior a la del modelo en 16 bits, adecuado para demos interactivas.
- Generación de imágenes de alta resolución con FLUX.1-dev: el checkpoint de 7,04 GB reduce el coste de memoria del transformer, lo que facilita ejecutarlo en GPUs de 24 GB con cuantización W4A4 y mantener calidad cercana a la referencia.
- Pipelines de producción con FLUX.1-schnell: al ser un modelo rápido y con licencia permisiva en su base, el checkpoint cuantizado encaja en servicios de generación por lotes donde el throughput y la memoria por instancia son críticos.
- Investigación en cuantización de difusión: los artefactos incluyen mapas α, registros de selección y digests, lo que permite reproducir experimentos y comparar recetas (v2 frente a lam0.1-v4) de forma controlada.
- Prototipado con SANA-1.6B: su checkpoint de 861 MB es el más ligero de la familia y sirve para iterar rápidamente en entornos con VRAM limitada.
- Evaluación comparativa de kernels: al ejecutarse sobre `gemm_w4a4` de nunchaku, permite medir latencia y fidelidad reales de W4A4 frente a SVDQuant+GPTQ en las mismas referencias de 16 bits.
- Integración en herramientas de imagen con PixArt-Sigma: el checkpoint de 340 MB facilita incorporar generación 1024 px en aplicaciones donde el presupuesto de memoria es ajustado.

## Benchmarks y rendimiento

Evaluación final sobre 5000 imágenes (MJHQ-5000 y sDCI-5000), comparando contra las librerías archivadas SVDQuant+GPTQ y SVDQuant oficial sobre las mismas referencias de 16 bits. La columna de victorias indica PSNR/LPIPS/SSIM/FID-ref/FID-GT.

| Modelo | MJHQ-5000 | sDCI-5000 |
|---|---|---|
| SDXL-Turbo | +0,48 dB, 5/5 | +0,53 dB, 4/5 |
| PixArt-Σ | +0,16 dB, 3/5 | +0,18 dB, 5/5 |
| SANA-1.6B | +0,15 dB, 4/5 | +0,18 dB, 5/5 |
| SDXL-Base | +1,42 dB, 5/5 | +1,31 dB, 5/5 |
| FLUX.1-schnell (vs SVDQuant oficial) | +0,09 dB, 4/5 | −0,04 dB, 1/5 (empate) |
| FLUX.1-dev | pendiente | pendiente |

No se han publicado resultados de benchmarks de calidad de imagen subjetiva ni métricas de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base y del resto de componentes (codificador de texto, VAE). Los checkpoints del transformer ocupan entre 340 MB (PixArt-Sigma v4) y 7,04 GB (FLUX.1-dev v4); a ello hay que sumar los pesos del codificador y del VAE del modelo base.
- GPU recomendadas: se menciona una RTX 5090 para la rederivación de recetas, lo que confirma soporte de NVFP4 en Blackwell. Para FLUX.1-dev/schnell se requiere una GPU con soporte NVFP4 y memoria suficiente; para SDXL y SANA bastan GPUs de gama media-alta.
- GPU de consumo: SDXL-Turbo, SDXL-Base, PixArt-Sigma y SANA-1.6B caben en GPUs de consumo con los checkpoints de 340 MB a 1,77 GB, sumando el resto de componentes del pipeline.
- Despliegue: kernel `gemm_w4a4` de nunchaku; scripts propios `download.py`, `verify.py` y `from_scratch/sse.sh`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Bits (pesos/activaciones) | Licencia | Disponibilidad |
|---|---|---|---|---|
| AbsorbQuant-NVFP4 | Low-rank fp16 + residuo NVFP4 con GPTQ | 4/4 | per-base-model | Hugging Face, repo de 64,6 GB |
| SVDQuant+GPTQ (archivado) | SVD + GPTQ sobre NVFP4 | 4/4 | según base | Usado como baseline en la evaluación |
| SVDQuant oficial | SVD + cuantización NVFP4 | 4/4 | según base | Librería oficial de nunchaku |
| Modelos base en 16 bits | Sin cuantizar | 16/16 | según base | Referencia de fidelidad |

AbsorbQuant reporta mejoras de PSNR de entre +0,09 dB y +1,42 dB frente al baseline más fuerte en MJHQ-5000, con un empate en sDCI-5000 para FLUX.1-schnell. No se dispone de comparación con otras técnicas de cuantización W4A4 para difusión en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el pipeline del modelo base correspondiente (codificador de texto, VAE, scheduler) para funcionar.
- La licencia es `other` con nombre `per-base-model`: cada checkpoint hereda las restricciones del modelo base, y FLUX.1-dev tiene licencia no comercial. Es imprescindible revisar LICENSE_NOTE antes de uso comercial.
- FLUX.1-dev no tiene resultados de evaluación publicados (pendientes), por lo que su fidelidad no está verificada en la información disponible.
- En sDCI-5000, FLUX.1-schnell empata o pierde en varias métricas frente a SVDQuant oficial (−0,04 dB y 1/5 victorias), lo que indica que la ventaja no es universal.
- Los checkpoints v1 no son reproducibles desde el código actual de `main`; solo las recetas v2 y v4 lo son.
- La reproducibilidad bit-exacta requiere los mismos inputs de calibración y la misma máquina; en otra máquina solo se garantiza reproducibilidad a nivel de métrica.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni informes independientes de sesgos o alucinaciones visuales.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe; dependen enteramente del codificador de texto del modelo base.
- El tamaño del repo (64,6 GB) implica una descarga considerable; se recomienda usar `download.py` para obtener solo el checkpoint necesario.

## Enlaces

- Hugging Face: https://huggingface.co/chenjiaj109550158/AbsorbQuant-NVFP4
- Repositorio de código y método: https://github.com/chenjiaj109550158/AbsorbQuant
- Nota de licencia: https://huggingface.co/chenjiaj109550158/AbsorbQuant-NVFP4/blob/main/LICENSE_NOTE
- Documentación de selección de α: `docs/ALPHA_SELECTION_SSE.md` (en el repositorio de GitHub)
- Modelos base: https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS, https://huggingface.co/Lawrence-cj/Sana_1600M_1024px_BF16_diffusers_ch5632, https://huggingface.co/stabilityai/sdxl-turbo, https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0, https://huggingface.co/black-forest-labs/FLUX.1-schnell, https://huggingface.co/black-forest-labs/FLUX.1-dev
