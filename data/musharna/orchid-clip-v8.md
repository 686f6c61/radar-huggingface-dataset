# musharna/orchid-clip-v8

## Resumen

orchid-clip-v8 es un modelo de visión por computador basado en CLIP, desarrollado por el usuario musharna y ajustado a partir de BioCLIP 2 (ViT-L/14) de Imageomics. Su propósito es actuar como extractor de características congelado para orquídeas, un dominio de clasificación de grano muy fino y con distribución de cola larga donde los modelos generalistas rinden mal. El ajuste se realizó sobre 1,12 millones de imágenes de orquídeas que cubren 5.124 especies (mínimo tres imágenes por especie, tras deduplicación de sinónimos según WCVP y filtrado de calidad por coseno).

El modelo produce características L2-normalizadas de 768 dimensiones y se distribuye con la librería `open_clip`, orientado a tareas de clasificación zero-shot, recuperación por vecino más cercano y etiquetado activo. Es relevante ahora porque demuestra que un ajuste específico de dominio sobre un foundation model de biodiversidad puede mejorar de forma sustancial la precisión en taxones con pocos ejemplos, con una licencia MIT permisiva y un tamaño (1,6 GB de pesos) que permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-L/14), torre de imagen y torre de texto, formato open_clip |
| Parametros totales | no disponible (pesos de 1,6 GB en `open_clip_pytorch_model.bin`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no procesa texto largo) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (`en`) para las etiquetas de texto |
| Licencia | MIT |
| Formato de pesos | PyTorch (`open_clip_pytorch_model.bin`), diccionario envuelto bajo `state["state_dict"]` |
| Dimension de embedding | 768, L2-normalizado |
| Modelo base | imageomics/bioclip-2 |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP con backbone ViT-L/14 de BioCLIP 2, manteniendo tanto la torre de imagen como la torre de texto. Se utiliza como extractor de características congelado: la imagen se codifica en un vector de 768 dimensiones L2-normalizado, que se compara por similitud coseno contra los embeddings de texto de las etiquetas candidatas. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo CLIP, el entrenamiento es de tipo contrastivo imagen-texto.

El ajuste se hizo sobre 1,12 millones de imágenes de orquídeas de 5.124 especies, con al menos tres imágenes por especie, tras deduplicación de sinónimos según WCVP y un filtro de calidad basado en coseno. El conjunto está diseñado para dominios de cola larga y clasificación de grano fino, con énfasis en géneros como *Ophrys* (más de 2.700 imágenes en la evaluación) y otros taxones con pocas muestras. El modelo se distribuye con scripts de ejemplo (`embed_example.py`) y utilidades de validación (`sanity_check.py`, `sanity_check_laptop.py`).

## Capacidades

- Clasificación zero-shot de imágenes de orquídeas mediante similitud coseno entre embeddings de imagen y de texto.
- Extracción de características de 768 dimensiones L2-normalizadas para tareas downstream.
- Recuperación por vecino más cercano (NN retrieval) sobre colecciones cultivadas.
- Clasificación de grano fino a nivel de especie y de género.
- Etiquetado activo para especies con pocas imágenes.
- Soporte de múltiples prompts de texto; el modelo puntúa de forma estable con distintas formulaciones (7 prompts de orquídeas en la evaluación).
- Capacidades multilingües: limitadas al inglés en las etiquetas de texto.
- No dispone de tool calling, razonamiento multi-paso, modo thinking ni capacidades de audio.

## Casos de uso

- Identificación de género y especie en jardines botánicos: el modelo puede clasificar fotografías de orquídeas contra un catálogo de etiquetas de texto, con abstención a nivel de especie cuando la confianza es baja, como en la demo `orchid-genus-id`.
- Recuperación de imágenes en colecciones cultivadas: usando los embeddings de 768 dimensiones, se puede construir un índice vectorial para búsqueda por vecino más cercano y encontrar plantas visualmente similares en una colección.
- Etiquetado activo de especies con pocas imágenes: el modelo prioriza qué imágenes sin etiquetar conviene anotar primero, reduciendo el coste de anotación en taxones raros.
- Clasificación de estadio de floración: como extractor de características congelado, se puede entrenar una cabeza ligera sobre los embeddings para detectar si una orquídea está en brote, floración o senescencia.
- Detección de enfermedades en orquídeas: los embeddings sirven de entrada a un clasificador supervisado que distingue hojas o flores sanas de afectadas.
- Identificación de estilo de montaje o cultivo: clasificación de imágenes según el soporte o técnica de cultivo, útil en inventarios de viveros.
- Filtrado y curación de datasets de biodiversidad: el modelo puede separar imágenes de orquídeas de otras plantas o descartar fotos de baja calidad en pipelines de datos.

## Benchmarks y rendimiento

Evaluación sobre holdout de abril de 2026 (n=4000, 547 especies), con 7 prompts de orquídeas. El split es aleatorio por hash de `source_id` (2% de fracción), no estratificado ni balanceado por clase; *Ophrys* representa 2.754 de las 4.000 fotos.

| Modelo | top-1 | top-5 | genus-top-1 |
|---|---|---|---|
| BioCLIP 2 | 0.710 | 0.877 | 0.964 |
| orchid-clip-v8 | 0.911 | 0.986 | 0.991 |

Nota del autor: los valores de BioCLIP 2 en esta tabla corresponden por error a un fine-tune anterior (orchid-clip-v7); los de v8 no han cambiado.

En el subconjunto de 1.488 fotos sin observación compartida con el conjunto de entrenamiento y con nombres aceptados:

| Prompt | BioCLIP 2 | v8 | Diferencia (IC 95%) | Por género, BioCLIP 2 → v8 |
|---|---|---|---|---|
| "a photo of {name}." | 0.843 | 0.886 | +4,3 pp (+1,3 a +7,9) | 0,603 → 0,720 |
| 80 prompts CLIP de OpenAI | 0.803 | 0.890 | +8,7 pp (+5,1 a +13,8) | 0,525 → 0,725 |

Precisión top-1 por género (orchid-clip-v8 vs BioCLIP 2, con prompts de orquídeas):

| Género | n | v8 | BioCLIP 2 | Δ |
|---|---|---|---|---|
| Ophrys | 2754 | 0,933 | 0,813 | +12,0 pp |
| Habenaria | 232 | 0,922 | 0,530 | +39,2 pp |
| Dendrobium | 161 | 0,919 | 0,646 | +27,3 pp |
| Prosthechea | 145 | 0,890 | 0,538 | +35,2 pp |
| Encyclia | 101 | 0,832 | 0,485 | +34,7 pp |
| Pleurothallis | 100 | 0,800 | 0,270 | +53,0 pp |
| Cymbidium | 99 | 0,879 | 0,657 | +22,2 pp |
| Maxillaria | 94 | 0,787 | 0,436 | +35,1 pp |
| Masdevallia | 64 | 0,859 | 0,328 | +53,1 pp |
| Oncidium | 57 | 0,860 | 0,386 | +47,4 pp |
| Bulbophyllum | 41 | 0,732 | 0,341 | +39,0 pp |
| Lepanthes | 40 | 0,800 | 0,175 | +62,5 pp |
| Stelis | 25 | 0,640 | 0,200 | +44,0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,6 GB en precisión completa; en FP16 rondaría 0,8 GB, por lo que cabe holgadamente en GPUs de consumo con 4 GB o más. El autor indica que CUDA es opcional y que CPU funciona, aunque lenta.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090); en servidor, A100, H100 o L4 son sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de las RTX modernas con 4 GB o más.
- Opciones de despliegue: `open_clip_torch` (librería oficial), con `torch>=2.0` y `open_clip_torch>=2.24`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Rendimiento (top-1 holdout) |
|---|---|---|---|---|---|
| orchid-clip-v8 | CLIP ViT-L/14 | no disponible (1,6 GB) | no disponible | MIT | 0,911 |
| BioCLIP 2 | CLIP ViT-L/14 | no disponible | no disponible | no disponible | 0,710 |
| orchid-clip-v9cw05 | CLIP ViT-H/14 (BioCLIP 2.5) | no disponible | no disponible | no disponible | no disponible (mejora la demo en 0,71 → 0,74 al promediar con v8) |

## Limitaciones y advertencias

- La evaluación tiene sesgos conocidos: el split no es estratificado ni balanceado por clase, y *Ophrys* domina el holdout (2.754 de 4.000 fotos), lo que condiciona la lectura de las métricas.
- Alrededor de 2.500 de las 4.000 fotos del holdout comparten observación de iNaturalist con el conjunto de entrenamiento, por lo que la mejora real en fotos totalmente nuevas es menor (véase la tabla de 1.488 fotos sin observación compartida).
- La comparación con BioCLIP 2 favorece a orchid-clip-v8 en el uso de prompts: BioCLIP 2 rinde mejor con su caption de entrenamiento ("a photo of {name}."), mientras que v8 es estable con distintas formulaciones.
- 422 fotos del holdout llevan nombres que WCVP trata como sinónimos; con nombres aceptados las cifras cambian (BioCLIP 2 pasa a 0,782 y v8 a 0,915 en el split completo).
- El modelo está especializado en orquídeas; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de CLIP o BioCLIP 2 genéricos.
- Las etiquetas de texto solo funcionan en inglés.
- Riesgo de alucinación: como todo modelo CLIP, puede asignar una especie incorrecta con alta confianza en imágenes ambiguas o de baja calidad; se recomienda umbral de abstención.
- El estado de pesos está envuelto bajo `state["state_dict"]`, lo que requiere el código de carga adecuado.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base BioCLIP 2.

## Enlaces

- Hugging Face: https://huggingface.co/musharna/orchid-clip-v8
- Demo en vivo: https://huggingface.co/spaces/musharna/orchid-genus-id
- Write-up del proyecto: https://musharna.github.io/projects/OrchidCLIP/
- Código: https://github.com/musharna/orchid-clip
- Modelo relacionado: https://huggingface.co/musharna/orchid-clip-v9cw05
- Modelo base: https://huggingface.co/imageomics/bioclip-2
