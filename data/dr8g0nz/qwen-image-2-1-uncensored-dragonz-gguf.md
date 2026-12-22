# Dr8g0nZ/Qwen-Image-2.1-Uncensored-DRAGONZ-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-DRAGONZ-GGUF es una recopilación de cuantizaciones GGUF y otros formatos derivadas del modelo de generación de imagen a texto (text-to-image) Qwen/Qwen-Image-2.1, publicada por el usuario Dr8g0nZ. El modelo base lo desarrolla el equipo Qwen de Alibaba, y esta variante se presenta como "uncensored", es decir, sin los filtros de contenido del modelo original, empaquetada para su uso en ComfyUI mediante el nodo ComfyUI-GGUF.

El repositorio incluye el transformer de difusión en múltiples precisiones (de BF16 a Q4_0), además de los modelos auxiliares necesarios para la inferencia completa: el codificador de texto Qwen3-VL de 8 mil millones de parámetros en BF16 e INT8, y el VAE en BF16. El peso completo del transformer según los metadatos del Hub es de 7.115.124.736 parámetros, y el repositorio ocupa 105,2 GB en total.

Su relevancia actual radica en que permite ejecutar generación de imagen de alta calidad en hardware de consumo mediante cuantización GGUF (la variante Q4_K_M ocupa 4,60 GB), integrándose en el flujo de trabajo estándar de ComfyUI. No obstante, la licencia qwen-research y la ausencia de filtros de contenido plantean restricciones importantes para uso comercial y productivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de imagen (text-to-image), basado en Qwen/Qwen-Image-2.1 |
| Parámetros totales | 7.115.124.736 (transformer de difusión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit/6-bit/8-bit, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo de difusión text-to-image. Esta publicación no aporta detalles sobre la arquitectura interna del transformer de difusión, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta (decodificación especulativa, atención lineal, etc.).

La model card indica únicamente que las cuantizaciones se han generado a partir de los pesos base originales del modelo upstream ("using the original upstream base weights"), es decir, sin un reentrenamiento adicional documentado. La etiqueta "uncensored" sugiere la eliminación o neutralización de los filtros de contenido del modelo original, pero el repositorio no describe el procedimiento seguido para ello. El repositorio incluye además un codificador de texto Qwen3-VL de 8B (BF16 e INT8 ConvRot) y un VAE en BF16, necesarios para la inferencia en ComfyUI.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (pipeline text-to-image).
- Integración nativa con ComfyUI mediante el nodo Unet Loader (GGUF) y ComfyUI-GGUF.
- Codificación de prompts mediante el codificador de texto Qwen3-VL 8B, con variantes BF16 e INT8 para reducir memoria.
- Funcionamiento local en hardware de consumo gracias a las cuantizaciones GGUF de 4 a 8 bits.
- Variantes adicionales en safetensors para FP8, INT8 ConvRot, NVFP4 y MLX (4, 6 y 8 bits), orientadas a distintos backends y plataformas (incluido Apple Silicon con MLX).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (es un modelo de generación de imagen).

## Casos de uso

- Generación de ilustraciones en local con ComfyUI: el usuario carga la cuantización Q4_K_M (4,60 GB) en el nodo Unet Loader (GGUF) junto con el codificador Qwen3-VL y el VAE, y obtiene imágenes sin depender de servicios en la nube.
- Prototipado rápido de conceptos visuales: la variante Q4_0 (4,15 GB) permite iterar sobre prompts en GPUs de consumo con baja VRAM, sacrificando algo de calidad frente a Q8_0 o BF16.
- Flujos de trabajo artísticos sin restricciones de contenido: al tratarse de una variante "uncensored", se orienta a la generación de contenido que el modelo original podría rechazar; debe usarse con responsabilidad legal y ética.
- Investigación sobre cuantización de modelos de difusión: el repositorio ofrece un conjunto amplio de precisiones (BF16, FP8, INT8, NVFP4, MLX 4/6/8-bit, Q8_0 a Q4_0) que permite comparar calidad frente a tamaño de forma controlada.
- Despliegue en Apple Silicon: las variantes MLX 4-bit (4,00 GB) y 6-bit (5,78 GB) están pensadas para ejecución en chips Apple con el stack MLX.
- Integración en pipelines de generación por lotes en ComfyUI: el formato GGUF y los nodos estándar permiten automatizar la generación de imágenes en scripts o flujos de trabajo reutilizables.

## Benchmarks y rendimiento

La model card incluye una imagen de referencia (`assets/Qwen-Image-2.1-Benchmark.png`) con resultados de benchmark del modelo base, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks en texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para el transformer de difusión según cuantización: Q4_0 4,15 GB; Q4_K_M 4,60 GB; Q5_K_M 5,22 GB; Q6_K 5,88 GB; Q8_0 7,59 GB; BF16 14,23 GB.
- A estos pesos hay que sumar el codificador de texto: Qwen3-VL 8B en BF16 (17,53 GB) o INT8 ConvRot (9,35 GB, recomendado para menor memoria), y el VAE (676 MB).
- GPU recomendadas: no disponibles explícitamente; por tamaño, las cuantizaciones Q4 a Q8 caben en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs profesionales A100/H100 para BF16.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o Q4_0 y el codificador en INT8 (en torno a 14 GB combinados, ajustable según resolución y batch).
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork leejet/ComfyUI-GGUF, con soporte nativo de Qwen-Image 2.1); variantes MLX para Apple Silicon; safetensors FP8/INT8/NVFP4 para backends compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. La comparativa se limita a los formatos y tamaños del propio repositorio:

| Variante | Formato | Tamaño | Uso previsto |
|---|---|---|---|
| Qwen-Image-2.1 UC BF16 | GGUF | 14,23 GB | Máxima calidad, VRAM alta |
| Qwen-Image-2.1 UC Q8_0 | GGUF | 7,59 GB | Alta calidad, VRAM media |
| Qwen-Image-2.1 UC Q4_K_M | GGUF | 4,60 GB | Equilibrio recomendado |
| Qwen-Image-2.1 UC Q4_0 | GGUF | 4,15 GB | Mínimo consumo |
| Qwen-Image-2.1 UC NVFP4 | safetensors | 4,20 GB | Backends NVFP4 |
| Qwen-Image-2.1 UC MLX 4-bit | safetensors | 4,00 GB | Apple Silicon |

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue productivo.
- La variante "uncensored" elimina los filtros de contenido del modelo original, lo que implica riesgos legales y éticos si se usa para generar contenido dañino o prohibido.
- Riesgo de alucinación visual: como todo modelo de difusión, puede producir artefactos, incoherencias anatómicas o texto ilegible en las imágenes; no hay datos de benchmarks en texto para cuantificarlo.
- No se documentan sesgos conocidos ni el procedimiento exacto de "uncensoring", lo que dificulta evaluar su comportamiento.
- Idiomas soportados no disponibles; se desconoce el rendimiento multilingüe del codificador de texto.
- La cuantización GGUF degrada la calidad frente a BF16; la model card recomienda Q4_K_M como equilibrio, pero no cuantifica la pérdida.
- Requiere instalar el fork leejet/ComfyUI-GGUF; el fork antiguo city96/ComfyUI-GGUF puede fallar con el error "Unknown model architecture!".
- El repositorio ocupa 105,2 GB; descargar solo los archivos necesarios para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen-Image-2.1-Uncensored-DRAGONZ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de referencia de cuantizaciones (enlaces de la model card): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork con soporte Qwen-Image 2.1): https://github.com/leejet/ComfyUI-GGUF
