# atul-shukla2072/nucleoscope3d

## Resumen

NucleoScope3D es una implementación independiente en PyTorch y MONAI de un pipeline de segmentación de instancias nucleares en 3D para volúmenes de microscopía de fluorescencia. Está inspirada en NucVerse3D (publicado en *Scientific Reports*, 2026) y desarrollada por el usuario de Hugging Face atul-shukla2072. No se trata de un modelo de lenguaje, sino de una red neuronal convolucional 3D orientada a visión por computador científica: segmenta núcleos celulares individuales dentro de volúmenes de imagen (Z, Y, X) y genera representaciones cuantitativas para su análisis.

El problema que aborda es la separación de instancias en volúmenes de microscopía con espaciado Z anisotrópico, iluminación desigual y núcleos densamente adheridos. La segmentación semántica simple fusiona núcleos adyacentes, por lo que el modelo predice simultáneamente una máscara de primer plano, un mapa de bordes y un campo de gradientes hacia centroides, que después se combinan mediante postprocesado (watershed 3D o agrupación por flujo de gradiente).

La relevancia actual reside en su eficiencia: un U-Net residual 3D multi-tarea de solo 357.956 parámetros, entrenado con precisión mixta FP16, diseñado para ejecutarse en GPUs de portátil con 6 GB de VRAM (por ejemplo, NVIDIA RTX 4050) bajo Windows 11 nativo, y con una capa de visualización 3D interactiva desplegable en Vercel mediante Next.js y Three.js. El repositorio de Hugging Face está vacío (0.0 GB, 0 descargas), por lo que los pesos no están publicados allí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet3D multi-tarea (U-Net residual 3D con attention gates 3D) |
| Parametros totales | 357.956 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; parches de entrada 16x96x96 vóxeles) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP16 AMP; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints excluidos del repositorio vía .gitignore) |

## Arquitectura y entrenamiento

La red es un U-Net residual 3D con canales [8, 16, 32, 64] y puertas de atención 3D, implementada en PyTorch 2.6 y MONAI con precisión mixta FP16 (AMP). El pipeline de datos aplica normalización por percentiles, remuestreo anisotrópico y extracción de parches solapados de 16x96x96 vóxeles. La red tiene tres cabezas de salida: máscara de primer plano (1 canal), mapa de bordes (1 canal) y campo de gradiente hacia centroides (3 canales). La reconstrucción de instancias se realiza en postprocesado mediante tres métodos alternativos: watershed 3D con transformada de distancia, watershed 3D con conciencia de bordes y agrupación de vóxeles por flujo de gradiente 3D.

El entrenamiento de referencia se ejecuta en modo "small" (12 épocas, FP16 AMP) sobre un volumen 3D reservado para evaluación. Los conjuntos de datos citados son el archivo Zenodo de NucVerse3D (CC-BY, subconjuntos de *C. elegans*, hígado de ratón y *Drosophila*) y los benchmarks abiertos BBBC035 y NucMM (CC0 / CC-BY). No se documenta el número total de tokens ni de vóxeles de entrenamiento, ni si se emplearon técnicas de refinamiento tipo RLHF/DPO (no aplicables en este dominio). La innovación técnica destacable es la combinación de tres cabezas supervisadas con reconstrucción por watershed o flujo de gradiente, todo optimizado para un presupuesto de VRAM muy reducido (pico de 30,6 a 66,2 MB).

## Capacidades

- Segmentación de instancias nucleares en volúmenes 3D de microscopía de fluorescencia (confocal, two-photon, light-sheet).
- Predicción de máscara de primer plano, mapa de bordes y campo de gradiente hacia centroides en una sola pasada.
- Reconstrucción de instancias mediante watershed 3D con transformada de distancia, watershed 3D con conciencia de bordes y agrupación por flujo de gradiente 3D.
- Manejo de espaciado Z anisotrópico mediante remuestreo y de iluminación desigual mediante normalización por percentiles.
- Procesamiento por parches solapados de 16x96x96 vóxeles, lo que permite volúmenes de entrada mayores que el parche.
- Exportación de cortes 2D, nubes de puntos 3D de núcleos y métricas a `app/public/data/` para visualización web.
- Visualización 3D interactiva mediante Next.js y Three.js desplegable en Vercel.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión científica.

## Casos de uso

- Análisis de imágenes de microscopía confocal en laboratorio: el modelo segmenta núcleos individuales en volúmenes Z-Y-X y permite contar y medir núcleos por muestra, sustituyendo el conteo manual con una red de solo 357.956 parámetros que cabe en 6 GB de VRAM.
- Investigación en biología del desarrollo con *C. elegans* o *Drosophila*: el pipeline procesa volúmenes de estos organismos (subconjuntos del archivo Zenodo de NucVerse3D) y reconstruye instancias incluso con núcleos densamente empaquetados, gracias a las cabezas de borde y gradiente.
- Cuantificación morfológica nuclear: a partir de las instancias reconstruidas se pueden calcular volúmenes, formas y distribuciones espaciales de núcleos para estudios de proliferación o diferenciación celular.
- Despliegue en estaciones de trabajo con GPU de consumo: al requerir un pico de 30,6 a 66,2 MB de VRAM, el modelo puede ejecutarse en portátiles con RTX 4050 bajo Windows 11 nativo, lo que facilita su uso en laboratorios sin acceso a clústeres.
- Visualización y comunicación científica: la capa Next.js/Three.js exporta nubes de puntos 3D y cortes reales a una aplicación web desplegable en Vercel, útil para presentar resultados de segmentación a colaboradores o en publicaciones.
- Evaluación comparativa de métodos de postprocesado: el script `scripts/run_benchmark_and_export.py` entrena el modelo y evalúa watershed clásico, watershed por distancia, watershed con conciencia de bordes y agrupación por flujo de gradiente sobre un volumen reservado, lo que sirve para seleccionar el método adecuado por modalidad.
- Prototipado de pipelines de microscopía de alto rendimiento: la modularidad (datos, modelo, postprocesado, exportación) permite integrar el modelo en flujos de análisis por lotes de volúmenes TIFF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la evaluación de cuatro métodos de reconstrucción (watershed clásico, watershed por distancia, watershed con conciencia de bordes y agrupación por flujo de gradiente) sobre un volumen reservado, pero no proporciona cifras de métricas (por ejemplo, Dice, IoU o F1 de instancias) en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 30,6 a 66,2 MB según la model card, gracias al diseño compacto y a FP16 AMP.
- GPU recomendadas: NVIDIA RTX 4050 (6 GB) como objetivo mínimo declarado; cualquier GPU con CUDA y al menos 6 GB de VRAM es suficiente. No se documentan requisitos para A100 o H100, aunque el modelo cabría holgadamente en ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con CUDA y 6 GB o más de VRAM (RTX 4050, 4060, 3060, etc.).
- Opciones de despliegue: PyTorch 2.6 + MONAI en backend Python; la visualización se sirve con Next.js y Three.js (desplegable en Vercel). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NucleoScope3D | 357.956 | Parches 16x96x96 vóxeles | ResUNet3D multi-tarea + watershed/flujo de gradiente | no disponible | Repositorio HF vacío (0.0 GB) |
| NucVerse3D (Segovia-lab) | no disponible | Volúmenes 3D de microscopía | 3D Residual Attention U-Net + campo de gradiente | MIT (código) | GitHub público |
| Cellpose (referencia general de segmentación celular) | no disponible | Imágenes 2D/3D | Redes específicas para segmentación celular | no disponible en la información proporcionada | no disponible en la información proporcionada |

NucVerse3D es la referencia directa y el punto de comparación natural: NucleoScope3D reimplementa su enfoque con un modelo mucho más compacto y orientado a VRAM reducida. No se dispone de datos de rendimiento comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo compacto [8, 16, 32, 64] prioriza la eficiencia en 6 GB de VRAM sobre la capacidad máxima en conjuntos de datos multi-modalidad; puede rendir peor que modelos más grandes en volúmenes heterogéneos.
- La sensibilidad del watershed con conciencia de bordes depende de `boundary_threshold` y de la duración del entrenamiento cuando los núcleos están muy empaquetados.
- El repositorio de Hugging Face está vacío (0.0 GB): no hay pesos, checkpoints ni datos publicados allí, y los checkpoints se excluyen del control de versiones mediante `.gitignore`.
- La licencia del modelo no está disponible, lo que impide confirmar si se permite uso comercial.
- No se documentan sesgos específicos, pero al ser un modelo de visión científica entrenado con subconjuntos limitados (*C. elegans*, hígado de ratón, *Drosophila*, BBBC035, NucMM), su generalización a otras modalidades o especies no está garantizada.
- El riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de falsos positivos o fusiones incorrectas de núcleos adyacentes, especialmente con umbrales de borde mal calibrados.
- El entrenamiento de referencia es corto (12 épocas en modo "small"), por lo que los resultados pueden no reflejar el máximo potencial del modelo.
- Dependencia de Windows 11 y CUDA en la documentación de instalación; no se detallan instrucciones para Linux u otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/atul-shukla2072/nucleoscope3d
- Repositorio de referencia NucVerse3D: https://github.com/Segovia-lab/NucVerse3D
- Paper de referencia: https://doi.org/10.1038/s41598-026-51994-x
- Archivo de datos NucVerse3D en Zenodo: https://doi.org/10.5281/zenodo.18517324
- Documentación interna citada: `docs/RESEARCH_AUDIT.md` y `REFERENCES.md` (dentro del repositorio del autor; no se proporciona URL directa)
