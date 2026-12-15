# Drmoll1753/Un

## Resumen

`Drmoll1753/Un` es un repositorio de cuantizaciones GGUF y safetensors del modelo de generación de imágenes Qwen-Image-2.1, desarrollado originalmente por Qwen (Alibaba). El repositorio, publicado por el usuario Drmoll1753, empaqueta los pesos del modelo base en múltiples precisiones (BF16, FP8, INT8, NVFP4, MLX 4/6/8-bit y cuantizaciones GGUF Q4_0 a Q8_0) junto con los componentes auxiliares necesarios para su uso en ComfyUI: un text encoder Qwen3VL de 8B y un VAE propio.

El modelo resuelve la necesidad de ejecutar generación text-to-image de alta calidad en hardware local con memoria limitada, ofreciendo variantes desde 4,15 GB (Q4_0) hasta 14,23 GB (BF16). La variante "Uncensored" elimina las restricciones de contenido del modelo original, lo que lo hace relevante para usuarios que necesitan generar imágenes sin filtros de seguridad en entornos controlados.

El repositorio tiene un tamaño total de 105,2 GB, cuenta con 7.115.124.736 parámetros según los metadatos del Hub, y está orientado a su uso con ComfyUI mediante el nodo ComfyUI-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion text-to-image basado en Qwen-Image-2.1) |
| Parametros totales | 7.115.124.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo en la documentación disponible. Se trata de un modelo de difusión para generación de imágenes a partir de texto (pipeline `text-to-image`), derivado de Qwen/Qwen-Image-2.1. El repositorio incluye un text encoder basado en Qwen3VL de 8B parámetros (en BF16 o INT8) y un VAE específico de Qwen-Image-2.1, lo que indica que el pipeline completo combina un encoder multimodal de texto/visión con un modelo de difusión y un decodificador VAE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La variante "Uncensored" sugiere que se ha realizado algún tipo de ajuste o fine-tuning para eliminar las restricciones de contenido del modelo original, pero no se documenta el procedimiento.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) de alta calidad.
- Ejecución local mediante ComfyUI con el nodo ComfyUI-GGUF.
- Múltiples niveles de cuantización para adaptarse a distintos presupuestos de memoria (desde 4,15 GB hasta 14,23 GB).
- Variante "Uncensored" sin filtros de contenido.
- Soporte de text encoder multimodal Qwen3VL de 8B, que permite prompts complejos.
- Compatibilidad con Apple Silicon mediante variantes MLX (4-bit, 6-bit, 8-bit).
- Compatibilidad con GPUs NVIDIA mediante NVFP4 e INT8 ConvRot.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de ilustraciones para proyectos creativos personales: el modelo permite crear imágenes a partir de descripciones textuales en un equipo local con GPU de consumo, usando la cuantización Q4_K_M (4,60 GB) para un equilibrio entre calidad y tamaño.
- Prototipado rápido de conceptos visuales en diseño: con la variante Q8_0 (7,59 GB) se obtiene mayor fidelidad para iterar sobre ideas antes de producir assets finales.
- Creación de contenido para entornos de investigación sin restricciones de contenido: la variante "Uncensored" permite generar imágenes que el modelo original rechazaría, útil en estudios académicos sobre sesgos o contenido sensible.
- Integración en pipelines de ComfyUI para automatización de flujos de trabajo gráficos: el repositorio incluye todos los componentes (transformer, text encoder, VAE) listos para su uso en nodos de ComfyUI.
- Despliegue en Apple Silicon mediante MLX: las variantes MLX 4-bit (4,00 GB) y 6-bit (5,78 GB) permiten ejecutar el modelo en Macs con memoria unificada.
- Generación de imágenes en entornos con VRAM limitada: la variante NVFP4 (4,20 GB) está optimizada para GPUs NVIDIA con soporte de FP4.
- Experimentación con cuantizaciones extremas: la variante Q4_0 (4,15 GB) permite probar el modelo en GPUs de gama media con 6-8 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) pero no se proporcionan los datos numéricos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 GB (Q4_0) y 14 GB (BF16) solo para el transformer de difusión; hay que sumar el text encoder (9,35 GB en INT8 o 17,53 GB en BF16) y el VAE (676 MB).
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para BF16; RTX 3090/4080 para cuantizaciones Q8_0/Q6_K; RTX 3060/4060 para Q4_K_M o Q4_0.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M (4,60 GB) o Q4_0 (4,15 GB) en GPUs con 8 GB o más de VRAM, siempre que el text encoder se use en INT8.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork de leejet), y variantes MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drmoll1753/Un (Qwen-Image-2.1 Uncensored GGUF) | 7.115.124.736 | No disponible | qwen-research | Hugging Face, ComfyUI |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | qwen-research | Hugging Face |
| abenzerps/Qwen-Image-2.1-Uncensored-GGUF | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia `qwen-research` restringe el uso comercial; es necesario revisar los términos completos antes de usar el modelo en producción.
- La variante "Uncensored" elimina filtros de contenido, lo que puede generar imágenes inapropiadas o dañinas; su uso debe limitarse a entornos controlados y con supervisión.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar imágenes que no se corresponden fielmente con el prompt.
- No se documentan sesgos conocidos ni limitaciones de idioma, pero al ser un modelo basado en Qwen es probable que tenga mejor rendimiento en inglés y chino.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es un artefacto reciente o poco validado por la comunidad.
- El tamaño total del repo (105,2 GB) puede ser problemático para su descarga y almacenamiento.
- No se proporcionan datos de benchmarks numéricos, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia "other" con nombre "qwen-research" puede tener cláusulas específicas no detalladas en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Drmoll1753/Un
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio relacionado (abenzerps): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork de leejet): https://github.com/leejet/ComfyUI-GGUF
