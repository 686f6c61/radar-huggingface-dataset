# fengraoyaoshi/HMH-AntVision-1.0

## Resumen

HMH-AntVision-1.0 es un clasificador de imagen de grano fino para especies de hormigas (familia Formicidae) desarrollado por el usuario fengraoyaoshi. Se trata de un fine-tuning del backbone ViT-H/14 de Google (`google/vit-huge-patch14-224-in21k`) con una cabeza principal de 900 clases de especie y una cabeza auxiliar de 135 géneros, entrenado sobre fotografías de grado investigación procedentes de iNaturalist.

El modelo resuelve un problema de clasificación visual de cola larga (long-tail): 900 especies con un mínimo de 11 imágenes en la clase más rara, sobre un total de 96.142 imágenes tras filtrado con CLIP para eliminar nidos, manos, hábitats y otras escenas no relevantes. Su relevancia radica en que combina una política de visualización con umbral de confianza (especie, género o incierto) y métricas publicadas tanto en el conjunto de test de iNaturalist como en un subconjunto fuera de distribución de AntWeb.

Con 632.090.635 parámetros (0,632B), entrada RGB de 384 × 384 y licencia Apache-2.0, el modelo está orientado a triaje de encuestas de campo, asistencia educativa y investigación en clasificación visual de grano fino y aprendizaje de cola larga, siempre con verificación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H/14), backbone `google/vit-huge-patch14-224-in21k` con interpolación de embeddings posicionales a 384 × 384 |
| Parametros totales | 632.090.635 (0,632B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 384 × 384 RGB) |
| Tipos de cuantizacion | No disponible (el autor no publica cuantizaciones; checkpoint en PyTorch) |
| Idiomas soportados | No disponible (modelo de clasificación de imagen; las etiquetas incluyen nombre científico, nombre en chino y nombre común) |
| Licencia | Apache-2.0 (pesos y código de inferencia); las imágenes de entrenamiento conservan sus licencias originales de iNaturalist |
| Formato de pesos | `best.pt` (checkpoint PyTorch con claves `model`, `labels`, `args`, `genus_names`, `class_genus`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea un ViT-H/14 con 32 bloques transformer, inicializado desde `google/vit-huge-patch14-224-in21k` y adaptado a resolución 384 × 384 mediante interpolación de los embeddings posicionales. Sobre el backbone se añade una cabeza de clasificación de 900 clases de especie y una cabeza auxiliar lineal de 135 géneros. La función de pérdida combina entropía cruzada de especie más 0,3 × entropía cruzada de género, con un sampler balanceado por clase para mitigar el desbalance.

El entrenamiento se realizó durante 6 épocas con batch efectivo de 24 (8 × acumulación de gradiente 3), tasa de aprendizaje 5e-7 con schedule coseno y warmup, multiplicador de 20 para la cabeza, embeddings y los primeros 16 de los 32 bloques congelados, precisión bf16 con gradient checkpointing y una NVIDIA RTX 4090 Laptop GPU de 16 GB. Los datos proceden de observaciones de grado investigación de iNaturalist filtradas con CLIP, con 96.142 imágenes y 64.502 observaciones divididas por observación en 76.977 de entrenamiento, 9.684 de validación y 9.481 de test; se añadieron 1.245 imágenes suplementarias para 255 clases con menos de 100 imágenes. La inicialización partió de un checkpoint previo de 384 píxeles conservando las cabezas antiguas de especie y género.

## Capacidades

- Clasificación de imagen de grano fino en 900 especies de hormigas y 135 géneros.
- Predicción jerárquica: cabeza de especie (900 clases) y cabeza auxiliar de género (135 clases).
- Política de visualización con umbral de confianza integrada: devuelve especie, género o incierto.
- Inferencia top-5 con preprocesamiento reproducible y promediado de test-time augmentation con flip horizontal.
- Capacidad de ranking de candidatos para asistencia educativa y triaje de campo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de clasificación de imagen.
- Capacidades multilingües: no disponibles; las etiquetas incluyen nombre científico, nombre en chino y nombre común.

## Casos de uso

- Triaje de encuestas de campo: el modelo clasifica fotografías de hormigas tomadas en campo y devuelve las cinco especies candidatas con su género, permitiendo priorizar qué especímenes requieren revisión experta o microscopía.
- Asistencia educativa y divulgación: con la política de confianza integrada, el modelo muestra especie cuando la confianza es alta, género cuando es intermedia e incierto en caso contrario, evitando afirmaciones taxonómicas erróneas en materiales didácticos.
- Investigación en clasificación visual de grano fino: el checkpoint y las métricas publicadas (Top-1, Top-5, macro F1, cobertura) sirven como línea base reproducible para experimentos de long-tail learning.
- Filtrado y curación de datasets de biodiversidad: el modelo puede usarse para preetiquetar observaciones de iNaturalist o AntWeb y detectar posibles errores de identificación comunitaria antes de la revisión humana.
- Monitorización de biodiversidad en proyectos de ciencia ciudadana: integrado en un pipeline de subida de imágenes, el modelo sugiere identificaciones preliminares que los usuarios confirman o corrigen.
- Evaluación de robustez ante cambio de dominio: el modelo permite comparar rendimiento entre fotografías de campo (iNaturalist) y especímenes montados en alfiler (AntWeb), útil para estudiar domain shift en visión por computador aplicada a taxonomía.

## Benchmarks y rendimiento

Conjunto de test de iNaturalist (900 clases, 9.481 imágenes):

| Metrica | Valor |
|---|---:|
| Top-1 accuracy | 50,97% |
| Top-5 accuracy | 76,48% |
| Macro F1 | 48,32% |
| Genus Top-1 (desde posterior de especie) | 68,28% |
| Genus Top-5 | 86,57% |
| Especie accuracy a 25% de cobertura | 90,72% |
| Género accuracy a 25% de cobertura | 96,96% |
| Especie accuracy a 50% de cobertura | 75,53% |

Conjunto de test fuera de distribución de AntWeb (subconjunto de 45 clases, 675 imágenes):

| Metrica | Valor |
|---|---:|
| Top-1 accuracy | 41,33% |
| Top-5 accuracy | 77,33% |
| Macro F1 | 39,03% |
| Specimen-majority Top-1 | 48,32% |
| Precisión en vista de cabeza | 26,70% |

La evaluación de AntWeb está restringida a las 45 especies con cobertura de especímenes y no constituye una métrica open-set de 900 clases.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,5 GB en el repositorio; con 0,632B parámetros en fp16 se requieren aproximadamente 1,3 GB de pesos más activaciones, por lo que la inferencia cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el entrenamiento se realizó en una RTX 4090 Laptop GPU de 16 GB, por lo que una RTX 4090, A100 o H100 son sobradas para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 y similares; incluso en GPUs integradas o CPU con latencia mayor.
- Opciones de despliegue: el autor proporciona `inference.py` con dependencias mínimas y carga mediante `transformers` (ViTForImageClassification) y `huggingface_hub`. No se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador ViT sin formato GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH-AntVision-1.0 | 0,632B | Imagen 384 × 384 | Clasificación de 900 especies de hormigas | Apache-2.0 | Hugging Face |
| google/vit-huge-patch14-224-in21k | Aprox. 0,632B | Imagen 224 × 224 | Backbone ViT preentrenado (ImageNet-21k), sin cabeza de especies | Apache-2.0 | Hugging Face |
| Modelos de clasificación de iNaturalist (p. ej. fine-tunings de ViT o ConvNeXt) | Variable | Imagen variable | Clasificación de especies generalistas | Variable | Hugging Face |

No se han identificado en la información proporcionada otros clasificadores específicos de especies de hormigas con métricas comparables; la comparativa con alternativas de la misma categoría queda, por tanto, limitada al backbone base y a fine-tunings genéricos de iNaturalist.

## Limitaciones y advertencias

- No es una determinación taxonómica final: la identificación a nivel de especie de hormigas cercanas requiere localidad, morfología y, a menudo, microscopía o revisión experta.
- Distribución de cola larga: el desbalance de clases persiste y las especies raras son la principal fuente de errores en macro F1.
- Cambio de dominio: el modelo se entrenó con fotografías de campo de iNaturalist; los especímenes montados en alfiler de AntWeb son más difíciles, y la vista de cabeza es la más débil (26,70%).
- Sesgo geográfico: los datos de entrenamiento están dominados por Norteamérica y Europa; las especies asiáticas y tropicales están subrepresentadas.
- No es open-set: el modelo siempre devuelve una de las 900 especies; la confianza baja no es una garantía calibrada de rechazo y la política de umbral es una heurística de visualización.
- Las métricas de AntWeb están restringidas a 45 clases y no representan una precisión open-set de 900 clases.
- Ruido en etiquetas: las identificaciones comunitarias de iNaturalist y el filtrado con CLIP pueden afectar tanto al entrenamiento como a la evaluación.
- Restricciones de licencia: los pesos y el código de inferencia son Apache-2.0, pero las imágenes de entrenamiento conservan sus licencias originales de iNaturalist (CC0, CC-BY, CC-BY-SA, CC-BY-NC, CC-BY-NC-SA), lo que debe tenerse en cuenta para redistribución o uso comercial de datos derivados.
- No se publican cuantizaciones ni formatos GGUF/safetensors, lo que limita el despliegue en entornos que no usen PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-AntVision-1.0
- Modelo base: https://huggingface.co/google/vit-huge-patch14-224-in21k
- iNaturalist: https://www.inaturalist.org
- AntWeb: https://www.antweb.org
- GBIF (DOI: 10.15468/wqmjjt): https://doi.org/10.15468/wqmjjt
