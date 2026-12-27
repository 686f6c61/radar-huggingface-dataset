# image2garment/I2G-Attributes-Qwen3.5-9B

## Resumen

I2G-Attributes-Qwen3.5-9B es un adaptador LoRA publicado por el proyecto image2garment sobre el modelo base Qwen/Qwen3.5-9B. Está orientado a la estimación de atributos de tejidos y materiales a partir de imágenes y texto (pipeline image-text-to-text), un dominio muy específico dentro del análisis de prendas de vestir. El repositorio pesa 0,2 GB, coherente con un adaptador PEFT y no con un modelo completo de 9B parámetros.

El modelo resuelve la tarea de inferir atributos textiles (tipo de tejido, material, propiedades visuales) a partir de entradas multimodales, lo que lo hace útil en flujos de etiquetado automático de catálogo, moderación de marketplace o enriquecimiento de fichas de producto. Su relevancia actual es limitada: se trata de un adaptador experimental con 2 descargas y 0 likes, publicado el 26 de diciembre de 2026 y actualizado un día después, lo que sugiere un lanzamiento muy reciente y sin validación comunitaria.

La ficha se elabora con la información disponible en Hugging Face; no se han encontrado papers, benchmarks ni documentación técnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; modelo base 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (research-only) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA en formato PEFT almacenado en safetensors, que se aplica sobre el modelo base Qwen/Qwen3.5-9B. El pipeline declarado es image-text-to-text, lo que implica que el modelo base es multimodal (visión y lenguaje) y el adaptador especializa la salida hacia atributos de tejidos y materiales. No se especifica rango de LoRA, módulos objetivo, hiperparámetros de entrenamiento ni el conjunto de datos utilizado.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá del propio ajuste LoRA. Tampoco se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) orientada a la descripción de atributos textiles.
- Estimación de material y tejido a partir de entradas visuales, según los tags del repositorio (fabric, textile, material-estimation).
- Integración con el modelo base Qwen3.5-9B, por lo que hereda las capacidades multimodales del base en la medida en que el adaptador no las degrade.
- Soporte de tool calling: no disponible de forma explícita; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; depende del modelo base.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): visión implícita por el pipeline; no se declaran otras.

## Casos de uso

- Etiquetado automático de catálogo de moda: dado un conjunto de imágenes de producto, el adaptador infiere atributos de tejido y material para poblar fichas de e-commerce sin intervención manual.
- Moderación y control de calidad en marketplaces: detectar discrepancias entre la descripción textual del vendedor y el material real visible en la imagen.
- Enriquecimiento de bases de datos textiles: asignar metadatos estructurados (tipo de fibra, acabado) a imágenes históricas de archivo para facilitar búsqueda y filtrado.
- Recomendación de producto basada en material: usar los atributos inferidos como features en un sistema de recomendación que filtre por composición textil.
- Clasificación para logística y reciclaje: estimar la composición probable de prendas en flujos de clasificación textil, como apoyo a decisores humanos.
- Investigación en visión por computador aplicada a moda: servir como punto de partida para fine-tuning adicional o como baseline en experimentos de estimación de atributos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,2 GB; el modelo base Qwen3.5-9B requiere aproximadamente 18-20 GB en fp16/bf16 y en torno a 6-8 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090 (24 GB) suficiente para el base en fp16 o cuantizado.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 3090/4090) en fp16 y en GPUs de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: PEFT con Transformers; el adaptador puede fusionarse con el base para servir con vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documenta compatibilidad específica con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para una comparativa fiable. El adaptador es específico de un dominio (atributos textiles) y no se han identificado alternativas equivalentes en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| I2G-Attributes-Qwen3.5-9B | LoRA sobre 9B | no disponible | research-only | gated en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia research-only: no se permite uso comercial sin autorización expresa; cualquier despliegue en producción requiere revisar los términos del repositorio.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que limita su distribución automatizada.
- Sesgos conocidos: no documentados; al ser un adaptador sobre un modelo base multimodal, hereda los sesgos de Qwen3.5-9B.
- Riesgo de alucinación: no evaluado; la estimación de materiales a partir de imágenes tiene riesgo intrínseco de error en tejidos visualmente similares.
- Limitaciones de contexto e idioma: no declaradas; la ausencia de idiomas soportados impide garantizar cobertura multilingüe.
- Madurez: 2 descargas y 0 likes; sin benchmarks ni documentación de entrenamiento, no es recomendable para producción sin validación propia.
- Caveat de producción: al ser un adaptador LoRA, requiere cargar el modelo base Qwen3.5-9B, lo que incrementa los requisitos de infraestructura frente a lo que sugiere el tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/image2garment/I2G-Attributes-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/image2garment
