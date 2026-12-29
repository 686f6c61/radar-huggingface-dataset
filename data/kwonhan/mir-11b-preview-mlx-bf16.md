# kwonhan/MIR-11B-preview-MLX-BF16

## Resumen

MIR-11B-preview-MLX-BF16 es una conversión a MLX en precisión BF16 del modelo lablup/MIR-11B-preview, publicada por el usuario kwonhan en Hugging Face. Se trata de un modelo de generación de texto de aproximadamente 11.863 millones de parámetros con arquitectura DeepSeek V4, orientado a casos de uso conversacionales y distribuido con licencia Apache 2.0. Su principal valor añadido frente al checkpoint original es el formato MLX, pensado para ejecución eficiente en hardware de Apple (chips de la serie M) mediante la librería mlx-vlm.

El modelo está etiquetado como multimodal en el ecosistema MLX (mlx-vlm) y soporta los idiomas coreano (ko) e inglés (en). El repositorio tiene un tamaño de 23,8 GB, coherente con un checkpoint BF16 sin cuantización de casi 12.000 millones de parámetros, y el acceso está restringido: requiere aceptar las condiciones de uso en Hugging Face antes de descargarlo.

No hay información pública en la ficha del Hub sobre el número de tokens de entrenamiento, datos de preentrenamiento, procesos de alineación (RLHF/DPO) ni resultados de benchmarks. La ficha siguiente recoge únicamente los datos verificables de los metadatos del repositorio y marca como «no disponible» todo lo que no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4 (transformer, gestión de contexto y detalles internos no disponibles) |
| Parametros totales | 11.863.546.177 (≈11,86 M) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx-vlm) |

## Arquitectura y entrenamiento

El repositorio se etiqueta con la arquitectura `deepseek_v4`, lo que indica que el modelo base lablup/MIR-11B-preview emplea la familia arquitectónica DeepSeek V4. Los metadatos del Hub no detallan el número de capas, dimensiones ocultas, cabeceras de atención, tamaño de vocabulario ni mecanismos específicos de atención. Tampoco se indica si el modelo es denso o mixture-of-experts, aunque el recuento de parámetros totales (11,86 M) se corresponde con un modelo de tamaño medio.

KR  En esta conversión, realizada con `mlx-vlm`, los pesos se reempaquetan al formato MLX en BF16 sin pérdida de precisión respecto al checkpoint original. No se dispone de información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni sobre técnicas de alineación como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y uso conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades multimodales inferidas de la librería `mlx-vlm` y del tag asociado; los detalles concretos de entrada de imagen no están documentados en la ficha.
- Soporte de coreano e inglés según los metadatos de idioma.
- Capacidades de tool calling, razonamiento multi-paso o modo de razonamiento (etiquetas think): no disponible.
- Capacidades de código, matemáticas o audio: no disponible.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo está etiquetado como conversacional y soporta ambos idiomas, por lo que puede usarse como base para chats multi-turno en esos mercados lingüísticos.
- Desarrollo local en Mac con Apple Silicon: al estar en formato MLX BF16, puede ejecutarse directamente con la librería mlx-vlm sin necesidad de GPU NVIDIA, lo que facilita prototipado e investigación en estaciones de trabajo con chips M.
- Evaluación comparativa en investigación: permite reproducir el comportamiento del checkpoint original lablup/MIR-11B-preview en entornos Apple para análisis de calidad, antes de decidir un despliegue en producción.
- Base para cuantizaciones posteriores: al ser un checkpoint BF16 sin cuantizar, sirve como origen para generar versiones cuantizadas (int4/int8) con MLX y reducir requisitos de memoria.
- Pipelines de procesamiento de lenguaje en entornos con restricciones de GPU: la ejecución unificada en memoria de Apple Silicon permite integrar el modelo en flujos de trabajo sin infraestructura CUDA.
- Investigación multilingüe coreano-inglés: el soporte de ambos idiomas lo hace adecuado para tareas de traducción asistida, resumen o clasificación en esos dos idiomas, con validación previa de su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada en BF16: aproximadamente 23,7 GB solo para los pesos (11,86 M × 2 bytes), más overhead de activaciones y contexto, lo que en la práctica requiere del orden de 26-30 GB de memoria unificada o superior.
- Recomendado para Apple Silicon de gama alta: configuraciones de memoria unificada de 32 GB o más (M2 Max, M3 Max, M4 Max, M2/M3/M4 Ultra).
- En GPUs NVIDIA: con 24 GB solo cabría en BF16 ajustando contexto al mínimo; para BF16 cómodo se recomiendan 32-40 GB (RTX 6000 Ada, A100 40 GB/80 GB, H100).
- Cabe en GPU de consumo en cuantizaciones menores (int8/int4) tras conversión, no en la versión BF16 estándar de 24 GB.
- Opciones de despliegue: mlx-vlm (nativo para este checkpoint), mlx_lm si el modelo fuese solo texto; vLLM, llama.cpp, Ollama o TGI requerirían conversión previa desde safetensors, no disponibles en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MIR-11B-preview-MLX-BF16 | ≈11,86 M | No disponible | Apache 2.0 | safetensors MLX BF16 | Gated en Hugging Face |
| lablup/MIR-11B-preview (base) | No disponible en la ficha, previsiblemente ≈11,86 M | No disponible | Apache 2.0 | safetensors | Según repositorio base |
| Otras alternativas de ≈11B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al propio modelo base porque no se dispone en la información proporcionada de otros modelos de la misma categoría. Cualquier comparación con modelos de ~11B de la familia DeepSeek u otros sería especulativa y no se incluye.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Documentación mínima: no hay model card con detalles de entrenamiento, contexto, benchmarks ni limitaciones conocidas; hay que remitirse al repositorio base lablup/MIR-11B-preview.
- Idiomas limitados a coreano e inglés: el español no está listado, por lo que su rendimiento en castellano no está garantizado.
- Riesgo de alucinación estándar en modelos generativos; no hay evaluación publicada en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar los términos del modelo base por si impusiéramos restricciones adicionales; no consta que las haya.
- Conversión MLX: el rendimiento puede variar frente al checkpoint original en PyTorch; se recomienda validar calidad antes de producción.
- Detalles de visión: la librería `mlx-vlm` sugiere capacidades multimodales, pero no hay documentación que confirme el tipo de entrada ni su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kwonhan/MIR-11B-preview-MLX-BF16
- Modelo base: https://huggingface.co/lablup/MIR-11B-preview
