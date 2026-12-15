# alphaedge-ai/siglip2-base-patch16-512-san-32768

## Resumen

`siglip2-base-patch16-512-san-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, especializada en sánscrito (`sa`) mediante reducción del vocabulario. El autor del derivado es `alphaedge-ai`, que aplica la técnica de trimming documentada por Hugging Face para recortar el vocabulario original de 256.000 tokens hasta 32.768, eliminando los tokens poco relevantes para el idioma objetivo.

El resultado es un modelo un 45,62% más pequeño en parámetros (204.381.698 frente a 375.823.874 del original) y con un 87,20% menos de vocabulario, lo que reduce la huella de memoria y el tamaño del repositorio (0,8 GB). Mantiene la tarea de `zero-shot-image-classification` y la librería `sentence-transformers`, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite desplegar un codificador SigLIP 2 en entornos con recursos limitados para tareas de clasificación de imágenes sin entrenamiento y similitud texto-imagen en sánscrito, aunque a costa de perder cobertura multilingüe fuera de ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en transformer, patch 16, resolución 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los tags del Hub) |
| Idiomas soportados | sánscrito (`sa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`, un codificador visión-lenguaje con parches de 16x16 y resolución de entrada de 512 píxeles, descrito en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features"). SigLIP 2 emplea una función de pérdida sigmoide en lugar de softmax para el alineamiento imagen-texto, lo que facilita el entrenamiento con pares independientes y mejora el rendimiento en tareas de recuperación y clasificación zero-shot.

Sobre ese base, `alphaedge-ai` aplica la técnica de trimming: se minaron 14.725 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en sánscrito y recortar el vocabulario de 256.000 a 32.768 entradas. No se especifican en la información disponible detalles sobre el proceso de reentrenamiento posterior al recorte, ni datos sobre RLHF/DPO (no aplica a un codificador de embeddings).

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas en sánscrito a una imagen sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings de imágenes y textos para calcular similitudes coseno mediante `sentence-transformers`.
- Recuperación multimodal: búsqueda de imágenes a partir de descripciones textuales en sánscrito y viceversa.
- Codificación de características visuales densas (heredadas de SigLIP 2).
- Soporte multilingüe limitado al sánscrito tras el recorte de vocabulario.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en sánscrito: usar el pipeline `zero-shot-image-classification` para asignar categorías definidas por el usuario sin reentrenamiento, aprovechando que el vocabulario recortado está optimizado para ese idioma.
- Búsqueda visual en colecciones documentales en sánscrito: indexar imágenes (manuscritos, ilustraciones, arte) y recuperarlas mediante consultas textuales en sánscrito usando los embeddings de `sentence-transformers`.
- Moderación de contenido con etiquetas en sánscrito: clasificar imágenes frente a un conjunto de etiquetas candidatas predefinidas en un pipeline de revisión.
- Sistemas de accesibilidad y catalogación: generar metadatos descriptivos en sánscrito para imágenes de archivos y bibliotecas digitales.
- Despliegue en entornos con recursos limitados: al ser un 45,62% más pequeño que el original, cabe en GPUs de gama media y en CPU para inferencia por lotes, reduciendo costes de infraestructura.
- Investigación en visión-lenguaje para lenguas clásicas: servir como base para experimentos de alineamiento multimodal en sánscrito con un modelo ligero y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo podado "debería comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas de MMLU, ImageNet zero-shot ni métricas de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8-1,5 GB en precisión completa (fp32) considerando 204 millones de parámetros; aproximadamente 0,4-0,8 GB en fp16/bf16. No se dispone de cifras oficiales de cuantización.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`, y exportación a otros formatos no especificada en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-san-32768` | 204.381.698 | 32.768 | sánscrito | Apache 2.0 | zero-shot-image-classification |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingüe | Apache 2.0 | zero-shot-image-classification |
| Otros derivados trimmed de SigLIP 2 | no disponible | no disponible | por idioma | Apache 2.0 | zero-shot-image-classification |

La comparativa directa con el modelo original muestra la reducción del 45,62% en parámetros y del 87,20% en vocabulario, a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no relevantes para el sánscrito, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado métricas de evaluación que confirmen el rendimiento tras el trimming; la afirmación de que "debería comportarse de forma similar" no está respaldada con datos en la información disponible.
- Al ser un codificador de embeddings y no un modelo generativo, no produce texto ni razonamiento; su uso se limita a tareas de clasificación y similitud.
- Riesgo de sesgos heredados del modelo base SigLIP 2 y de los datos de minería (`lbourdois/fineweb-2-trimming`), no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minería.
- El modelo tiene muy pocas descargas (27) y ningún "like", lo que indica una validación comunitaria escasa; para producción se recomienda evaluar con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-san-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
