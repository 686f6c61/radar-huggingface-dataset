# Dr8g0nZ/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-Abenzerps-GGUF es una recopilación de cuantizaciones GGUF y safetensors del modelo de generación de imágenes Qwen/Qwen-Image-2.1, publicada por el usuario Dr8g0nZ (con enlaces a archivos alojados en el repositorio de abenzerps). El modelo base, desarrollado por Alibaba Qwen, es un modelo de difusión texto-a-imagen que emplea un codificador de texto Qwen3-VL de 8.000 millones de parámetros y un VAE propio, con un transformador de difusión de aproximadamente 7.115 millones de parámetros según los metadatos del Hub.

La variante "Uncensored" elimina o relaja las restricciones de contenido del modelo original, y esta ficha distribuye versiones cuantizadas (BF16, FP8, INT8 ConvRot, NVFP4, MLX 4/6/8 bits y GGUF Q4_0 a Q8_0) pensadas para ejecución local en ComfyUI mediante el nodo ComfyUI-GGUF. Su relevancia radica en que permite ejecutar un modelo de difusión de última generación en GPUs de consumo con cuantizaciones de 4 a 8 bits, reduciendo el peso del transformador de difusión de 14,23 GB (BF16) a 4,15 GB (Q4_0).

El repositorio ocupa 105,2 GB e incluye los archivos auxiliares necesarios (codificador de texto Qwen3-VL 8B en BF16 o INT8 y VAE en BF16). La licencia declarada es `qwen-research`, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen con transformador de difusión y codificador de texto Qwen3-VL 8B (arquitectura exacta no disponible) |
| Parametros totales | 7.115.124.736 (transformador de difusión, según metadatos del Hub); el codificador de texto Qwen3-VL 8B añade ~8.000 millones |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen-Image-2.1 es un modelo de difusión texto-a-imagen. La información disponible indica que emplea un transformador de difusión de 7.115 millones de parámetros como componente principal, acompañado de un codificador de texto basado en Qwen3-VL de 8.000 millones de parámetros (distribuido en BF16, 17,53 GB, o INT8 ConvRot, 9,35 GB) y un VAE en BF16 de 676 MB. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta publicación es la cuantización del transformador de difusión a múltiples precisiones para ejecución local: desde BF16 (14,23 GB) hasta Q4_0 (4,05 GB en la variante base y 4,15 GB en la variante "uncensored"). La variante "Uncensored" modifica los pesos del modelo base para relajar las restricciones de contenido, aunque no se documenta la metodología exacta de ese proceso. La cuantización INT8 ConvRot y NVFP4 son formatos de baja precisión orientados a GPUs modernas con aceleración de tensor cores.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), según la etiqueta `pipeline_tag` del Hub.
- Integración con ComfyUI mediante el nodo `Unet Loader (GGUF)` y el fork `leejet/ComfyUI-GGUF`, que añade soporte nativo para la arquitectura `ModelQwenImage`.
- Uso de codificador de texto Qwen3-VL 8B, lo que sugiere capacidad de comprensión de prompts complejos y posiblemente multimodales (no confirmado en la información disponible).
- Variante "Uncensored" con restricciones de contenido relajadas respecto al modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos especiales, al tratarse de un modelo de generación de imágenes.

## Casos de uso

- Generación de ilustraciones para proyectos personales en local: el modelo puede ejecutarse en ComfyUI con la cuantización Q4_K_M (4,60 GB) en GPUs de consumo, permitiendo generar imágenes sin depender de servicios en la nube.
- Prototipado de pipelines de diseño gráfico: la integración con ComfyUI permite encadenar nodos de preprocesado, generación y postprocesado para flujos de trabajo de diseño iterativo.
- Investigación sobre cuantización de modelos de difusión: las múltiples variantes (BF16, FP8, INT8, NVFP4, MLX, GGUF Q4-Q8) permiten comparar calidad frente a tamaño en un mismo modelo base.
- Generación de contenido creativo sin filtros: la variante "Uncensored" está orientada a usuarios que necesitan prompts que el modelo base rechazaría, en contextos de investigación artística o creación de contenido para adultos (con las advertencias legales correspondientes).
- Evaluación de modelos de difusión en entornos con VRAM limitada: las cuantizaciones Q4_0 (4,15 GB) y MLX 4-bit (4,00 GB) permiten ejecutar el modelo en GPUs de 8 GB o menos, aunque con pérdida de calidad respecto a BF16.
- Despliegue en macOS con Apple Silicon: las variantes MLX (4, 6 y 8 bits) están específicamente formatadas para el framework MLX de Apple, permitiendo ejecución nativa en chips M-series.
- Benchmarking de calidad de cuantización: el repositorio incluye una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) que permite comparar visualmente la calidad de las distintas cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El repositorio incluye una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) que no se ha podido analizar en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformador de difusión): 4,00 GB (MLX 4-bit) a 14,23 GB (BF16). A esto hay que sumar el codificador de texto: 17,53 GB en BF16 o 9,35 GB en INT8 ConvRot, y el VAE (676 MB).
- VRAM total estimada con codificador INT8: aproximadamente 14 GB (Q4_K_M + INT8 + VAE) hasta 24 GB (BF16 + INT8 + VAE).
- VRAM total estimada con codificador BF16: aproximadamente 22 GB (Q4_K_M + BF16 + VAE) hasta 32 GB (BF16 + BF16 + VAE).
- GPU recomendadas: NVIDIA A100/H100 para BF16 sin compromisos; RTX 4090 (24 GB) para Q8_0 o Q6_K con codificador INT8; RTX 3090/4080 (16-24 GB) para Q5_K_M o Q4_K_M con codificador INT8.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_0/Q4_K_M y codificador INT8 en GPUs de 12-16 GB; en GPUs de 8 GB es ajustado y puede requerir offloading.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork `leejet`), MLX para Apple Silicon (variantes MLX), y presumiblemente llama.cpp/diffusers para los GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros (difusión) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1 (base) | 7.115 M | no disponible | benchmark visual en repo | qwen-research | Hugging Face |
| Qwen-Image-2.1-Uncensored-Abenzerps-GGUF | 7.115 M | no disponible | no disponible | qwen-research | Hugging Face (este repo) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa se limita al modelo base frente a esta variante cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una variante "Uncensored", es previsible que el modelo genere contenido que el base rechazaría, con los riesgos legales y éticos asociados.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; en generación de imágenes, el riesgo es de artefactos visuales y prompts mal interpretados, especialmente en cuantizaciones agresivas (Q4_0, MLX 4-bit).
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia `qwen-research` restringe el uso comercial. Cualquier despliegue en producción requiere revisar los términos de la licencia del modelo base Qwen/Qwen-Image-2.1.
- Caveat importante: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, lo que sugiere que es una publicación reciente y sin validación comunitaria. Los enlaces de la model card apuntan al repositorio de `abenzerps`, no al de `Dr8g0nZ`, lo que puede indicar que este último es un espejo o una copia.
- La cuantización Q4_0 y MLX 4-bit pueden degradar significativamente la calidad de imagen; se recomienda Q4_K_M como equilibrio.
- El fork `leejet/ComfyUI-GGUF` es necesario para el soporte de `ModelQwenImage`; el fork `city96/ComfyUI-GGUF` puede fallar con el error `Unknown model architecture!`.
- No se documenta la metodología de la modificación "Uncensored", lo que impide evaluar su reproducibilidad o seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de archivos referenciado en la model card: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork con soporte Qwen-Image 2.1): https://github.com/leejet/ComfyUI-GGUF
- Benchmark visual: https://huggingface.co/Dr8g0nZ/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF/blob/main/assets/Qwen-Image-2.1-Benchmark.png
