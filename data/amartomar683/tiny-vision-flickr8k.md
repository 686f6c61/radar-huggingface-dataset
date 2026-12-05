# amartomar683/tiny-vision-flickr8k

## Resumen

tiny-vision (Flickr8k, v0.1) es un modelo de generación de descripciones de imágenes (image captioning) de aproximadamente 23,5 millones de parámetros entrenado completamente desde cero, sin pesos preentrenados, por el desarrollador amartomar683. Está pensado como el primer checkpoint de un proyecto más amplio llamado tiny-vision, cuyo objetivo es ofrecer un modelo de visión pequeño que pueda integrarse en cualquier modelo de lenguaje: hoy como texto (descripciones y líneas temporales de vídeo) y en el futuro como embeddings mediante adaptadores específicos por LLM.

El modelo combina un codificador visual de tipo Vision Transformer (ViT) con un decodificador de subtítulos basado en transformer prefix-LM de 6 capas, ambos de 384 dimensiones. Se entrenó sobre el split de entrenamiento de Flickr8k (6.000 imágenes con 5 descripciones cada una) durante 6.000 pasos en una GPU Apple M5 en unos 42 minutos, alcanzando una pérdida de validación de 2,80 en el mejor checkpoint (paso 3.000).

Es relevante ahora como ejemplo de modelo de visión extremadamente compacto y reproducible: cabe en cualquier equipo, se ejecuta en CPU de portátil y se distribuye con licencia Apache-2.0. No obstante, el propio autor lo marca como experimental y recomienda usar la versión v1.0 (amartomar683/tiny-vision), con una puntuación CIDEr aproximadamente 19 veces superior (0,061 frente a 1,145 en modo greedy) y 54 ms por imagen en CPU de portátil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) + adaptador MLP + decodificador transformer prefix-LM |
| Parámetros totales | 23.563.392 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decodificador con vocabulario a nivel de palabra de 4.461 palabras; longitud máxima no especificada) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | inglés únicamente (vocabulario a nivel de palabra) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El codificador visual es un ViT con entrada de 224 píxeles, parches de 16 píxeles, 384 dimensiones, 6 capas y 6 cabezas de atención, con RMSNorm, activación SwiGLU y posiciones 2D seno-coseno fijas. Aplica un pooling de tokens 2×2 que reduce la secuencia a 49 tokens por fotograma. Un adaptador MLP de 2 capas (384 → 384) conecta el codificador con un decodificador de subtítulos de 6 capas, 384 dimensiones, transformer prefix-LM con embeddings atados y vocabulario a nivel de palabra de 4.461 términos. Para vídeo, se muestrean fotogramas a lo largo del tiempo, se describen individualmente y se fusionan en una línea temporal con marcas de tiempo.

El entrenamiento se realizó íntegramente desde cero sobre el split de entrenamiento de Flickr8k (6.000 imágenes × 5 descripciones), durante 6.000 pasos con batch de 64, optimizador AdamW (lr 3e-4, schedule coseno), autocast en bfloat16 y GPU Apple M5, en aproximadamente 42 minutos. El mejor checkpoint fue el paso 3.000, con pérdida de validación de 2,80; los pasos posteriores mostraron sobreajuste. No se documenta uso de RLHF, DPO ni datos adicionales.

## Capacidades

- Generación de descripciones de imágenes en inglés a partir de una fotografía.
- Descripción de vídeo mediante muestreo de fotogramas y fusión en una línea temporal con marcas de tiempo.
- Reconocimiento aproximado del tipo de escena (nieve, hierba, agua, exteriores).
- Integración como servidor MCP con las herramientas `caption_image` y `describe_video`, para que clientes MCP puedan procesar imágenes y vídeo.
- Ejecución en CPU de portátil gracias a su tamaño reducido (24M de parámetros).
- No dispone de tool calling genérico, razonamiento multi-paso, matemáticas, código, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés; las palabras fuera del vocabulario se sustituyen por `<unk>`.

## Casos de uso

- Etiquetado automático de imágenes en experimentos de investigación: el modelo permite generar descripciones aproximadas de fotografías de escenas exteriores para prototipos de pipelines de visión-lenguaje, con la ventaja de que se entrena y ejecuta en hardware modesto.
- Generación rápida de metadatos en herramientas MCP: al exponerse como servidor MCP, un asistente puede invocar `caption_image` para obtener una descripción textual de una imagen local y mostrarla o indexarla, sin necesidad de GPU.
- Resumen aproximado de vídeo en local: mediante `describe_video` con muestreo de fotogramas (por ejemplo `--every 2`), se obtiene una línea temporal con marcas de tiempo útil para previsualizar el contenido de un clip antes de un análisis más profundo.
- Docencia y reproducción de experimentos: al estar entrenado desde cero y con código abierto, sirve como ejemplo didáctico de arquitectura ViT + decoder para tareas de captioning en cursos de aprendizaje profundo.
- Pruebas de integración de pipelines de visión: su reducido tamaño (0,1 GB de repositorio) permite incluirlo como dependencia ligera en tests automatizados que verifiquen el flujo imagen → texto sin coste de infraestructura.
- Filtrado preliminar de imágenes en colecciones pequeñas: puede clasificar de forma aproximada escenas al aire libre (nieve, hierba, agua) para triaje manual posterior, asumiendo que los sujetos pueden ser incorrectos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Pérdida de validación (mejor checkpoint, paso 3.000) | 2,80 |
| CIDEr (modo greedy) | 0,061 |
| Latencia por imagen en CPU de portátil | no disponible para esta versión (la v1.0 reporta 54 ms) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única comparación documentada es interna: la v1.0 alcanza CIDEr 1,145 frente a 0,061 de esta v0.1.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precisión completa (23,5M de parámetros); en la práctica el modelo cabe en memoria unificada o RAM de cualquier equipo.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se realizó en una GPU Apple M5 y la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU de portátil.
- Opciones de despliegue: script `caption.py` del repositorio oficial (con `uv`), servidor MCP `mcp_server.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para esta versión; la v1.0 reporta 54 ms por imagen en CPU de portátil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CIDEr (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-vision-flickr8k (v0.1) | 23,5M | no disponible | 0,061 | Apache-2.0 | Hugging Face |
| tiny-vision (v1.0) | no disponible | no disponible | 1,145 | Apache-2.0 | Hugging Face |
| Otros modelos de captioning pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con la versión v1.0 del mismo proyecto, que supera ampliamente a esta v0.1 en calidad de descripción. No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con 6.000 imágenes: frecuentemente identifica mal el sujeto y recurre a frases comunes ("a man in a blue shirt", "a dog jumps over a hurdle").
- Contenido fuera de la distribución de Flickr8k (interiores, comida, texto, capturas de pantalla, animales distintos de perros) produce descripciones seguras pero incorrectas.
- Solo inglés y vocabulario a nivel de palabra: las palabras desconocidas se convierten en `<unk>`.
- En vídeo, los fotogramas se describen de forma independiente, sin comprensión del movimiento.
- Riesgo elevado de alucinación en escenas no representadas en el dataset de entrenamiento.
- Licencia Apache-2.0 para código y pesos, pero el dataset Flickr8k procede de Flickr y se recopiló para uso en investigación; conviene revisar sus términos antes de cualquier uso comercial.
- El propio autor recomienda usar la v1.0 para producción y mantener esta v0.1 solo como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amartomar683/tiny-vision-flickr8k
- Versión v1.0 recomendada: https://huggingface.co/amartomar683/tiny-vision
- Repositorio de código: https://github.com/amar683/tiny-vision
- Dataset Flickr8k: https://huggingface.co/datasets/jxie/flickr8k
