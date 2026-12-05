# Jundot/clef-flash-oQ8e

## Resumen

clef-flash-oQ8e es una cuantización mixta de precisión del modelo Cloudflare/clef-flash, un modelo de decisión de 9B parámetros post-entrenado a partir de Qwen/Qwen3.5-9B. El modelo original resuelve un problema específico: dado un estado y un esquema de preguntas tipadas, devuelve una probabilidad para cada opción permitida de cada pregunta en un único pase hacia delante. Esta versión, publicada por el usuario Jundot bajo el identificador Jundot/clef-flash-oQ8e, aplica la técnica oQ (oMLX v0.8.0) para reducir el peso del checkpoint manteniendo una precisión efectiva de 8.955 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de decisión multimodal con backbone de lenguaje, codificador de visión y cabeza de esquema conjunta en hardware con menos memoria que el modelo original en BF16, gracias a una distribución de bits guiada por sensibilidad medida por capa. El checkpoint está pensado para servirse mediante el endpoint POST /v1/systemone de oMLX, no como un modelo generativo de texto convencional.

Arquitectónicamente combina el backbone de lenguaje de Qwen3.5-9B (8.954B parámetros lógicos), un codificador de visión (0.456B) y una cabeza de esquema conjunta (0.122B), sumando 9.532B parámetros lógicos y 9.409.813.744 parámetros reales en safetensors. El contexto, los idiomas y los detalles de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone de lenguaje Qwen3.5-9B, codificador de visión y cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 9.409.813.744 (safetensors); 9.532B lógicos según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e mixta: affine 8-bit grupo 64 (93.927% de los pesos) + BF16 (6.073%); 8.501 bits/peso en backbone, 8.955 bits/peso en el checkpoint completo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más joint_head.safetensors y joint_head_config.json |
| Libreria | mlx |
| Tamano del repo | 10.7 GB (9.937 GiB de pesos) |
| Pipeline | image-text-to-text |
| Modelo base | Cloudflare/clef-flash (relación: quantized) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Cloudflare/clef-flash, que a su vez es un post-entrenamiento de Qwen/Qwen3.5-9B orientado a decisión estructurada. La arquitectura conserva tres componentes: el backbone de lenguaje de Qwen3.5-9B (8.954B parámetros lógicos, almacenado en 9.514 GB), un codificador de visión (0.456B parámetros, 0.912 GB) y una cabeza de esquema conjunta (0.122B parámetros, 0.244 GB) que produce probabilidades sobre las opciones permitidas de cada pregunta tipada en un solo pase. La cabeza conjunta se copia sin modificar del modelo fuente (joint_head.safetensors y joint_head_config.json).

La innovación técnica de esta ficha es el proceso de cuantización oQ8e implementado en oMLX v0.8.0. Asigna bits según la sensibilidad medida por capa, redondea cada grupo con una matriz de importancia (128 muestras × 512 tokens) y aplica un reajuste ponderado de escala y sesgo por mínimos cuadrados. El resultado es una mezcla de affine 8-bit con grupo 64 para el 93.927% de los pesos lógicos y BF16 para el 6.073% restante, con 8.501 bits/peso efectivos en el backbone y 8.955 en el total. La model card indica que la versión actual (actualizada el 2026-11-19) incorpora un refinamiento del redondeo oQe que reduce el error de cuantización al mismo tamaño y velocidad. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Decisión estructurada: dado un estado y un esquema de preguntas tipadas, devuelve una probabilidad para cada opción permitida de cada pregunta en un único pase hacia delante.
- Procesamiento multimodal image-text-to-text: integra un codificador de visión de 0.456B parámetros para incorporar entradas visuales junto al estado textual.
- Backbone de lenguaje Qwen3.5-9B con capacidad de razonamiento y comprensión de texto heredada del modelo base.
- Salida probabilística calibrada por opción, adecuada para sistemas de decisión que requieren incertidumbre explícita.
- Servicio mediante el endpoint POST /v1/systemone de oMLX, orientado a integración como motor de decisión.
- Soporte de tool calling, agentes multi-paso, modo thinking, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de decisiones en pipelines de negocio: el modelo recibe un estado (por ejemplo, datos de un pedido) y un esquema de preguntas tipadas (categoría, prioridad, acción), devolviendo probabilidades por opción que permiten umbrales de confianza y revisión humana.
- Triaje automatizado con entrada visual: al incorporar un codificador de visión, puede clasificar imágenes junto a metadatos textuales y emitir decisiones probabilísticas sobre categorías permitidas.
- Sistemas de recomendación con opciones restringidas: dado un perfil y un catálogo de acciones permitidas, genera una distribución de probabilidad sobre cada opción, útil para selección con exploración controlada.
- Moderación de contenido asistida: el esquema de preguntas tipadas permite definir etiquetas (aceptable, revisar, bloquear) y obtener probabilidades por clase para priorizar la cola de revisión.
- Extracción de campos estructurados con incertidumbre: en lugar de una cadena de texto, el modelo devuelve probabilidad por cada valor permitido de cada campo, facilitando la validación automática en pipelines de datos.
- Despliegue en estaciones de trabajo Apple Silicon: al estar en formato MLX con 8.955 bits/peso y 9.937 GiB de pesos, puede servirse en hardware de memoria unificada de 16-24 GB mediante oMLX para prototipos y entornos de desarrollo.
- Automatización de decisiones en agentes: integrado como componente de un agente, el modelo puede resolver subdecisiones discretas con salida probabilística que el orquestador use para ramificar el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9.937 GiB solo para pesos; con overhead de runtime MLX, se recomienda un mínimo de 12-16 GB de memoria unificada o VRAM.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M-series Pro/Max/Ultra) al ser un checkpoint MLX; no se documenta soporte para CUDA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; en GPUs NVIDIA de consumo no hay soporte MLX documentado.
- Opciones de despliegue: oMLX v0.8.0 o superior, sirviendo el checkpoint mediante POST /v1/systemone. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jundot/clef-flash-oQ8e | 9.409.813.744 reales (9.532B lógicos) | No disponible | safetensors MLX (8.955 bits/peso) | Apache-2.0 | Hugging Face, 159 descargas, 1 like |
| Cloudflare/clef-flash | No disponible en la información proporcionada | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.5-9B | 9B (aproximado) | No disponible | No disponible | No disponible | Hugging Face (modelo de origen del backbone) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para decisión estructurada con esquema de preguntas tipadas, no como generador de texto libre; usarlo fuera de ese paradigma puede producir salidas no válidas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de robustez en la información disponible.
- La longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar comportamiento en contextos largos o en castellano.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar el archivo LICENSE del repositorio y las condiciones del modelo base Cloudflare/clef-flash.
- El checkpoint está en formato MLX y depende de oMLX v0.8.0 o superior; no es directamente portable a otros runtimes sin conversión.
- La model card advierte que la versión actual (2026-11-19) re-cuantiza con un redondeo oQe refinado; copias anteriores deben descargarse de nuevo para obtener la misma precisión.
- El endpoint POST /v1/systemone es específico de oMLX, lo que limita la integración con stacks de servicio convencionales.
- No se documentan requisitos de memoria para lotes grandes ni latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/clef-flash-oQ8e
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request oQe: https://github.com/jundot/omlx/pull/4930
- Pull request refinamiento oQe: https://github.com/jundot/omlx/pull/5292
