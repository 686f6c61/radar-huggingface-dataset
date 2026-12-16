# HAV0X1014/RADIOv3-Kemono-Friends-Sorter

## Resumen

RADIOv3-Kemono-Friends-Sorter es un clasificador de imágenes desarrollado por el usuario HAV0X1014 que distingue entre tres categorías: KF (contenido de Kemono Friends), NonKF (otras imágenes de anime o fanart) y Rejected (imágenes descartadas). El modelo se construye sobre el backbone timm/naflexvit_base_patch16_radio_v3.c_radio, un Vision Transformer con atención NaFlex que acepta imágenes de relación de aspecto y resolución variables sin redimensionado forzado.

La arquitectura es un ViT base con patch size de 16 píxeles y aproximadamente 99,4 millones de parámetros totales, al que se le ha añadido una cabeza clasificadora lineal de 3 clases. El backbone permanece congelado: el autor extrajo embeddings del dataset completo, entrenó la cabeza sobre esos embeddings y posteriormente ensambló ambos componentes. El entrenamiento se realizó sobre 99.788 imágenes etiquetadas manualmente (50.819 KF, 22.406 NonKF y 26.563 Rejected).

Su relevancia es acotada: se trata de un modelo de nicho para filtrado y curación de datasets de fanart de Kemono Friends, con licencia WTFPL y publicado en diciembre de 2026. Su interés técnico reside en el uso de NaFlexViT con RADIOv3, que permite procesar imágenes de tamaño variable con un coste computacional controlable mediante el parámetro max_patches, lo que facilita su despliegue en hardware modesto como una Raspberry Pi 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (NaFlexViT base, patch 16) con cabeza clasificadora lineal de 3 clases |
| Parametros totales | 99.438.851 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución controlada por max_patches) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,4 GB) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | WTFPL |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de timm/naflexvit_base_patch16_radio_v3.c_radio, un ViT base con patch embedding de 16x16 y atención NaFlex, una variante que procesa secuencias de parches de longitud variable en lugar de forzar un tamaño fijo de imagen. Esta característica permite alimentar imágenes de distintas relaciones de aspecto y resoluciones sin recortes ni padding agresivo, y ajustar el coste de inferencia mediante el límite de parches (max_patches). El backbone no se modificó; se le añadió una cabeza de 3 salidas para las clases KF, NonKF y Rejected.

El procedimiento de entrenamiento fue en dos fases: primero se pasó el dataset completo por el backbone congelado para extraer embeddings, después se entrenó la cabeza clasificadora sobre esos embeddings y finalmente se combinaron backbone y cabeza en un único módulo (KemonoRadioClassifier). El dataset consta de 99.788 imágenes ordenadas a mano: 50.819 KF, 22.406 NonKF y 26.563 Rejected. No se especifican hiperparámetros, función de pérdida, número de épocas ni si hubo aumento de datos. El autor indica que la precisión mejora sustancialmente respecto a una versión anterior basada en Google ViT, y que el rendimiento en velocidad también es superior gracias a NaFlex cuando max_patches se ajusta correctamente: 256 parches es la configuración más rápida en Raspberry Pi 4 y 512 en un 9800x3d.

## Capacidades

- Clasificación de imágenes en tres clases: KF, NonKF y Rejected.
- Devuelve etiqueta predicha, confianza y vector de puntuaciones por clase (según el ejemplo de inferencia de la model card).
- Procesamiento de imágenes de relación de aspecto y resolución variables gracias a la atención NaFlex.
- Control del coste computacional mediante el parámetro max_patches (256 o 512 recomendados según hardware).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión generativa: es un clasificador puro.
- No dispone de modo thinking ni de otras capacidades especiales.

## Casos de uso

- Curación de datasets de fanart: filtrar automáticamente un corpus de imágenes para separar las que pertenecen a Kemono Friends (KF) de las que no (NonKF) y de las descartables (Rejected), reduciendo el trabajo manual de etiquetado en pipelines de recolección de datos.
- Filtrado previo a entrenamiento de modelos generativos: antes de entrenar un LoRA o un modelo de difusión especializado en Kemono Friends, usar el clasificador para depurar el dataset y eliminar imágenes irrelevantes o de baja calidad.
- Moderación de repositorios de imágenes: clasificar automáticamente subidas en un archivo comunitario y enrutar cada imagen a la colección KF, a la colección general de anime o a la papelera.
- Despliegue en hardware de bajo consumo: el autor reporta que con max_patches=256 el modelo corre más rápido en una Raspberry Pi 4, lo que permite integrarlo en un servicio local de clasificación sin GPU.
- Clasificación por lotes en servidor: con max_patches=512 en una CPU moderna (9800x3d) se obtiene mayor precisión, adecuado para procesar miles de imágenes en un pipeline offline.
- Búsqueda y organización de bibliotecas personales: etiquetar automáticamente una colección de imágenes para habilitar búsquedas por categoría o generar índices de contenido.
- Detección de imágenes fuera de dominio: la clase Rejected actúa como mecanismo de rechazo para descartar imágenes que no encajan en el dominio de entrenamiento (fotos reales, cosplay, etc.), aunque con los sesgos que se detallan más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que la precisión es "una gran mejora" respecto a la versión anterior basada en Google ViT, sin cifras concretas de exactitud, F1 ni matrices de confusión.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,4 GB en safetensors; con 99,4 M de parámetros en fp32 serían unos 0,4 GB de pesos, y en fp16/bf16 alrededor de 0,2 GB. La memoria adicional depende de max_patches y del tamaño de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas; también corre en CPU.
- Opciones de despliegue: el ejemplo oficial usa PyTorch con huggingface_hub y un módulo model.py incluido en el repo (clase KemonoRadioClassifier). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de visión de este tipo.
- Latencia y throughput estimados: el autor reporta que max_patches=256 es la configuración más rápida en Raspberry Pi 4 y max_patches=512 en un 9800x3d, sin cifras absolutas de latencia. El ejemplo de inferencia mide el tiempo con time.perf_counter, pero no se publican valores concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADIOv3-Kemono-Friends-Sorter | 99,4 M | Resolucion variable via max_patches | Clasificacion 3 clases (KF/NonKF/Rejected) | WTFPL | Hugging Face (39 descargas) |
| Version anterior con Google ViT (mencionada por el autor) | no disponible | no disponible | Clasificacion KF/NonKF/Rejected | no disponible | no disponible |
| timm/naflexvit_base_patch16_radio_v3.c_radio (backbone base) | ~99 M (backbone) | Resolucion variable via NaFlex | Vision general (embeddings) | no disponible | Hugging Face / timm |

El autor menciona una versión previa basada en Google ViT con menor precisión y mayor lentitud, pero no aporta datos de parámetros, licencia ni resultados comparativos. No se conocen otros clasificadores públicos específicos de Kemono Friends con los que comparar directamente.

## Limitaciones y advertencias

- Sesgo contra cosplay: el autor advierte explícitamente que el modelo tiende a clasificar imágenes de cosplay como Rejected porque el dataset de entrenamiento también lo hacía.
- Dominio restringido: no está entrenado con imágenes del mundo real, cosplay ni fanart que no sea de Kemono Friends; fuera de ese dominio la fiabilidad cae.
- Riesgo de alucinación de clase: al ser un clasificador de 3 clases, siempre asignará una de ellas con una probabilidad, aunque la imagen no pertenezca a ninguna; la clase Rejected mitiga parcialmente este problema pero no lo elimina.
- Sin métricas publicadas: no hay exactitud, F1, matriz de confusión ni evaluación en conjuntos de validación independientes, lo que impide estimar su rendimiento real en producción.
- Licencia WTFPL: permite uso comercial sin restricciones, pero al ser una licencia poco habitual conviene revisar su compatibilidad con las políticas legales de la organización.
- Dependencia de código externo: la inferencia requiere descargar model.py del repo y ejecutarlo, lo que implica confiar en código de terceros no auditado.
- Efecto de max_patches: reducir max_patches acelera la inferencia pero degrada la precisión; el autor recomienda 512 para mayor exactitud y 256 solo cuando la velocidad es prioritaria.
- Modelo de nicho con muy poca adopción (39 descargas, 0 likes en el momento de la consulta), sin mantenimiento garantizado ni comunidad que reporte fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HAV0X1014/RADIOv3-Kemono-Friends-Sorter
- Modelo base: https://huggingface.co/timm/naflexvit_base_patch16_radio_v3.c_radio
