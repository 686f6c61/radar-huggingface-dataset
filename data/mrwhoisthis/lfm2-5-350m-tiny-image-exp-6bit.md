# mrwhoisthis/LFM2.5-350M-Tiny-Image-Exp-6bit

## Resumen
LFM2.5-350M-Tiny-Image-Exp-6bit es una versión cuantizada a 6 bits del modelo experimental de generación de imágenes texto-a-imagen LFM2.5-350M-Tiny-Image-Exp, publicado por el usuario mrwhoisthis y derivado a su vez del modelo base compartido por m3at. El modelo genera imágenes de 256x256 píxeles a partir de frases en inglés en tres pasos de denoising, y esta variante reduce el tamaño del repositorio de 1,90 GB a 0,81 GB mediante cuantización de pesos a 6 bits.

La cuantización se aplica únicamente a `ema.safetensors` (las matrices grandes), manteniendo en bfloat16 las capas dependientes del paso (`time`, `modulation`, `position`, `patch`, `table`), las normalizaciones, kernels y sesgos. El modelo fue creado para Microtome, una herramienta de inspección de modelos pequeños en el navegador, no para uso productivo como generador de imágenes.

La relevancia reside en que demuestra que una cuantización agresiva (6 bits con escalas y sesgos por grupo de 64 números al estilo MLX) conserva la estructura semántica de las imágenes generadas, con un PSNR mediano de 34 dB respecto al modelo original, a costa de pérdida de detalle fino. Es exclusivamente experimental y no se ha reentrenado nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer text-to-image (base: LFM2.5-350M + decoder derivado de TAEF2) |
| Parametros totales | 350 millones (según nombre del modelo base LFM2.5-350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (grupos de 64 con scale y bias en bfloat16, estilo MLX) en `ema.safetensors`; resto en 16 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0); decoder bajo MIT (TAEF2) |
| Formato de pesos | safetensors (`ema.safetensors`, `decoder.safetensors`) + `config.json`, `sampling.json` |

## Arquitectura y entrenamiento
Se trata de una variante cuantizada de un modelo experimental de generación texto-a-imagen construido sobre LiquidAI/LFM2.5-350M (modelo de lenguaje de 350M parámetros de Liquid AI), al que se acopla un decoder derivado de madebyollin/taef2 (licencia MIT). El pipeline genera imágenes de 256x256 píxeles a partir de texto en inglés en tres pasos de denoising.

La modificación de esta versión consiste en la cuantización a 6 bits de las matrices grandes de `ema.safetensors`, agrupando 64 valores con un scale y un bias en bfloat16 (esquema equivalente al que utiliza MLX, produciendo tensores `weight`, `scales` y `biases`). Las capas sensibles a la precisión numérica (`time`, `modulation`, `position`, `patch`, `table`), así como normalizaciones, kernels y sesgos, se mantuvieron en 16 bits. No se realizó ningún reentrenamiento ni ajuste fino; los pesos cuantizados se derivaron de la revisión `c794d947` del modelo original. `decoder.safetensors`, `sampling.json` y `LICENSE` son copias exactas del original.

## Capacidades
- Generación texto-a-imagen en inglés con resoluciones fijas de 256x256 píxeles y muestreo en tres pasos.
- Correspondencia con la semántica del prompt: mantiene los objetos y su disposición espacial equivalentes al modelo original.
- Inferencia en cuantización de 6 bits (menor huella de memoria) con calidad de detalle fino reducida respecto al original.
- No incluye tool calling, function calling ni soporte de agentes.
- No incluye modo thinking, visión de entrada ni audio.
- No soporta multiidioma: únicamente inglés.

## Casos de uso
- Inspección y visualización de modelos en el navegador: utilización con Microtome para explorar la estructura interna de un modelo pequeño cuantizado a 6 bits sin necesidad de grandes recursos de GPU.
- Investigación educativa sobre cuantización de modelos: comparar el efecto de la cuantización a 6 bits frente al original usando los datos de PSNR (34 dB mediano) como caso de estudio reproducible.
- Experimentación académica en generación texto-a-imagen de baja resolución (256x256): servir como base para prototipos rápidos de demos didácticas que no necesitan calidad fotográfica.
- Benchmark de cuantización 6-bit estilo MLX: validar pipelines de cuantización alternativos (scales/biases por grupo de 64) frente a esquemas GGUF o AWQ / GPTQ sobre modelos pequeños.
- Prototipado rápido de pipelines de difusión con tres pasos: probar arquitecturas de denoising muy eficientes en número de iteraciones antes de escalar a modelos mayores.
- Demostraciones interactivas locales en WebGPU: aprovechar el tamaño reducido (0,81 GB) para pruebas de ejecución en navegador con etiqueta webgpu, sin uso productivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de generación (FID, CLIPScore, etc.) en la información disponible. Los únicos datos cuantitativos son la evaluación de fidelidad frente al original: sobre 50 frases, la diferencia media de color por píxel es de 2,5 sobre 255 (máximo 4,0), con PSNR mediano de 34 dB y mínimo de 29 dB.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,81 GB para los pesos en 6 bits, más overhead del decoder y del tokenizador; con el tamaño reducido cabe holgadamente en cualquier GPU con más de 1-2 GB de VRAM.
- GPU recomendadas: no se indica una GPU específica; por tamaño cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs integradas de clase Apple Silicon.
- Cabe en GPUs consumer: sí, sin datos concretos de memoria mínima exacta; el tamaño del repo es 0,81 GB.
- Opciones de despliegue: el código del modelo original (recomendado por el autor) no lee pesos comprimidos, por lo que no ejecuta esta variante; esta copia está orientada a Microtome. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Calidad frente a este | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-Tiny-Image-Exp (original) | 350M | 256x256, 3 pasos | Mejor (pesos 16 bits, PSNR de referencia) | LFM 1.0 | Hugging Face, con código de ejecución y ejemplos |
| LFM2.5-350M-Tiny-Image-Exp-6bit (este) | 350M | 256x256, 3 pasos | Referencia | LFM 1.0 | Hugging Face; sin código de ejecución incluido |
| LiquidAI/LFM2.5-350M (base de texto) | 350M | No disponible | No comparable (genera texto, no imagen) | LFM 1.0 | Hugging Face |

## Limitaciones y advertencias
- Es un experimento de una sola persona, no un producto terminado; el propio autor lo describe como tal.
- No puede escribir texto legible en las imágenes, pierde el conteo de objetos y olvida elementos cuando el prompt contiene muchos objetos.
- El código original no puede cargar los pesos comprimidos de esta versión: requiere Microtome u otro lector que soporte el formato de cuantización.
- El tokenizador de LFM2.5-350M no está incluido en el repositorio y debe obtenerse por separado.
- La licencia LFM Open License v1.0 prohíbe uso comercial a quien tenga ingresos anuales iguales o superiores a 10 millones de dólares; comprobar el texto completo antes de usos comerciales.
- El decoder y sus pesos derivan de TAEF2 (MIT, Copyright (c) 2023 Ollin Boer Bohan), por lo que conviene conservar el aviso correspondiente.
- No hay datos publicados de benchmarks de calidad (FID, CLIPScore), latencia o throughput.
- Idiomas restringidos al inglés.
- Repositorio sin descargas ni validación de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/mrwhoisthis/LFM2.5-350M-Tiny-Image-Exp-6bit
- Modelo original: https://huggingface.co/m3at/LFM2.5-350M-Tiny-Image-Exp
- Modelo base Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M
- Decoder TAEF2: https://huggingface.co/madebyollin/taef2
- Herramienta Microtome: https://microtome.ai
- Biblioteca MLX (referencia de cuantización): https://github.com/ml-explore/mlx
