# karin3288/BloodCellFM

## Resumen

BloodCellFM es un modelo fundacional de visión por computador especializado en morfología hematológica, desarrollado por el autor identificado como karin3288. Se trata de una adaptación del transformer de visión Meta DINOv3 ViT-B/16, reentrenado mediante aprendizaje autosupervisado sobre más de 1,5 millones de imágenes centradas en células procedentes de conjuntos de datos públicos de microscopía de sangre periférica y médula ósea. El modelo no es un clasificador de células ni un sistema de diagnóstico: es un extractor de características que produce representaciones vectoriales densas de imágenes celulares.

La relevancia del modelo radica en su enfoque "cell-centric": en lugar de procesar la imagen completa de un frotis, opera sobre recortes individuales de células, lo que permite obtener embeddings de 1536 dimensiones (concatenación L2-normalizada de un vector CLS de 768 dimensiones y la media de los tokens de parche, también de 768 dimensiones) útiles para tareas posteriores como recuperación por similitud, clustering, probing lineal o agregación a nivel de portaobjetos mediante modelos desarrollados de forma independiente.

El checkpoint liberado corresponde a la iteración 50.000 del backbone profesor (teacher) del esquema DINOv3, seleccionado para evaluación con características congeladas en el manuscrito de investigación asociado (arXiv:2508.10104). El repositorio ocupa 0,3 GB y contiene únicamente los pesos del backbone exportado, sin cabezas de clasificación, segmentación ni detección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (DINOv3), 12 bloques, dimensión oculta 768, 12 cabezas de atención |
| Parametros totales | no disponible (checkpoint de 342,8 MB con 188 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | dinov3-license (Meta DINOv3 License) |
| Formato de pesos | PyTorch nativo (`state_dict` en `.pth`), no compatible con `transformers.AutoModel` |

## Arquitectura y entrenamiento

BloodCellFM parte de la inicialización Meta DINOv3 ViT-B/16 y se entrena con objetivos autosupervisados DINO, iBOT y KoLeo, con el anclaje Gram (Gram anchoring) desactivado. La arquitectura emplea parches de 16 × 16 píxeles, 4 tokens de almacenamiento/registro y resolución de recorte global de 224 × 224 en RGB durante el entrenamiento. El esquema sigue el paradigma profesor-estudiante propio de DINOv3, y el checkpoint liberado corresponde al profesor tras 50.000 iteraciones (`training_49999`).

El preentrenamiento utiliza más de 1,5 millones de imágenes centradas en células extraídas de conjuntos públicos de microscopía de sangre periférica y médula ósea. El checkpoint original de entrenamiento pesaba 974,2 MB y contenía 202 tensores del profesor; la exportación liberada conserva 188 tensores del backbone (342,8 MB) y omite 14 entradas correspondientes a cabezas de entrenamiento no relacionadas con el backbone. Según la model card, el checkpoint exportado superó la carga nativa DINOv3 con `strict=True` y una prueba de inferencia en Python 3.10.20 y PyTorch 2.4.0+cu121, produciendo CLS de forma (1, 768), GAP de forma (1, 768) y características combinadas de forma (1, 1536). No se ha reportado todavía una comparación de equivalencia numérica ni de preprocesado píxel a píxel frente al pipeline original.

## Capacidades

- Extracción de características visuales de imágenes de células sanguíneas: genera embeddings de 1536 dimensiones a partir de recortes celulares de 224 × 224.
- Representaciones para recuperación por similitud y búsqueda de vecinos más cercanos en espacios de morfología celular.
- Evaluación mediante probing lineal y clustering sobre características congeladas.
- Entrada para modelos de agregación a nivel de portaobjetos (por ejemplo, ABMIL) o de predicción espacial desarrollados de forma separada.
- No incluye cabezas de clasificación, segmentación ni detección; no realiza diagnóstico ni predicción clínica por sí mismo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Recuperación de células similares en bases de datos de microscopía: los embeddings de 1536 dimensiones permiten indexar y buscar células morfológicamente parecidas mediante similitud coseno, útil para construir atlas celulares interactivos.
- Clustering no supervisado de poblaciones celulares: agrupar recortes de sangre periférica o médula ósea para descubrir subpoblaciones o morfologías atípicas sin etiquetas previas.
- Probing lineal para clasificación de tipos celulares: entrenar un clasificador ligero sobre las características congeladas para tareas de investigación en hematología, con bajo coste computacional.
- Preentrenamiento base para modelos de agregación a nivel de portaobjetos: usar los embeddings como entrada de modelos tipo attention-based MIL que operen sobre conjuntos de células de un mismo frotis.
- Análisis de similitud entre cohortes o instituciones: comparar distribuciones de embeddings para detectar cambios de dominio por tinción, escáner o preparación de muestra.
- Selección de muestras para anotación: priorizar recortes celulares con embeddings atípicos o en regiones densas del espacio latente para revisión por especialistas.
- Investigación en morfología comparada: estudiar relaciones entre morfologías de sangre periférica y médula ósea mediante análisis de vecindad en el espacio de características.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El backbone ViT-B/16 tiene un tamaño moderado; el checkpoint exportado ocupa 342,8 MB en precisión de entrenamiento (probablemente FP32), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- VRAM estimada para inferencia en FP32: en torno a 1-2 GB para lotes pequeños a 224 × 224; en FP16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para evaluación a gran escala sobre millones de recortes conviene A100/H100 por throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: el checkpoint requiere la implementación nativa de Meta DINOv3 (`facebookresearch/dinov3`) y carga estricta del `state_dict`; no es cargable con `transformers.AutoModel.from_pretrained()`. El script de ejemplo `load_bloodcellfm.py` construye `dinov3.models.vision_transformer.vit_base` directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BloodCellFM | ViT-B/16, 12 bloques, 768 dim | 224 × 224 RGB | Hematología (células) | dinov3-license | Hugging Face (repo `karin3288/BloodCellFM`) |
| Meta DINOv3 ViT-B/16 | ViT-B/16, 768 dim | 224 × 224 (y variantes) | Visión general | dinov3-license | Repo oficial `facebookresearch/dinov3` |
| Otros modelos fundacionales de patología | no disponible | no disponible | Patología general | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de BloodCellFM con alternativas de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de representación para investigación: no es un clasificador celular autónomo ni un sistema de diagnóstico a nivel de portaobjetos; no ha sido validado como herramienta clínica.
- No debe usarse por sí solo para diagnóstico de pacientes, pronóstico ni decisiones terapéuticas; requiere validación clínica y evaluación independiente.
- La morfología celular varía según tinción, escáner, preparación de muestra, tipo celular e institución; el preentrenamiento sobre conjuntos públicos seleccionados puede infrarrepresentar morfologías raras.
- El checkpoint es un backbone exportado, no el checkpoint completo de entrenamiento; se omitieron 14 tensores de cabezas de entrenamiento.
- No se ha reportado equivalencia numérica ni coincidencia de preprocesado píxel a píxel con el pipeline original; el resize, la interpolación y el recorte deben replicarse para una reproducción exacta.
- El preprocesado de ejemplo usa conversión a RGB, redimensionado a 224 × 224 y normalización con media y desviación estándar de ImageNet; desviarse de este protocolo puede alterar los embeddings.
- La licencia dinov3-license (Meta DINOv3 License) rige la redistribución de pesos derivados; conviene revisar sus términos antes de uso comercial.
- El repositorio figura como privado en la model card (acceso sujeto a aprobación del propietario), lo que condiciona su disponibilidad.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero los embeddings pueden no reflejar morfologías fuera de distribución y producir similitudes engañosas en dominios no representados.
- No soporta texto, audio ni tareas multimodales; su uso está restringido a imágenes de células.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karin3288/BloodCellFM
- Implementación nativa de Meta DINOv3: https://github.com/facebookresearch/dinov3
- Paper asociado (referencia en tags): https://arxiv.org/abs/2508.10104
- Licencia DINOv3: archivo `LICENSE.md` dentro del repositorio del modelo
