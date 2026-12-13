# gatheluck/asis-colorization-imagenet1k

## Resumen

El modelo `gatheluck/asis-colorization-imagenet1k` es un codificador convolucional (CNN) entrenado con la tarea auto-supervisada de colorización sobre ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines de Gatheluck como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", un estudio que reevalúa arquitecturas y métodos de preentrenamiento clásicos bajo protocolos modernos. El checkpoint no es un modelo generativo ni un clasificador: es un extractor de características que produce vectores de 512 dimensiones a partir de una imagen de entrada.

Su relevancia es metodológica más que de producto. Sirve como referencia (baseline) reproducible para comparar métodos de aprendizaje auto-supervisado en visión, y su publicación incluye verificación de identidad de pesos mediante hashes SHA-256, lo que facilita la trazabilidad en experimentos. El modelo se distribuye sin cabeza de clasificación ni estado de optimizador, únicamente con el codificador.

El contexto de uso es la extracción de características para tareas descendentes (clasificación lineal, recuperación de imágenes, clustering). No está pensado como modelo de propósito general y su rendimiento fuera del protocolo de evaluación original no ha sido caracterizado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional para colorización (codificador de 512 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32/FP16) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional diseñada para la tarea de colorización, un objetivo auto-supervisado clásico en el que el modelo aprende representaciones prediciendo los canales de color a partir de la luminancia. La entrada se procesa convirtiendo sRGB a CIE L* (iluminante D65), dividiendo por 100 y alimentando un único canal de 224 × 224 píxeles. La salida del codificador es un vector de 512 dimensiones.

El entrenamiento se realizó sobre ImageNet-1K. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento posteriores como RLHF o DPO (no aplicables en este contexto de visión). La innovación destacable es la reproducibilidad: el autor publica hashes SHA-256 tanto del código fuente como de los pesos, y verifica que la diferencia máxima absoluta de características entre el checkpoint original y el exportado es cero en tres imágenes de validación con preprocesado compartido.

## Capacidades

- Extracción de características visuales: genera embeddings de 512 dimensiones a partir de imágenes de 224 × 224 píxeles.
- Aprendizaje auto-supervisado por colorización: las representaciones capturan información de luminancia y estructura útiles para tareas descendentes.
- No incluye cabeza de clasificación: requiere entrenar una cabeza lineal o un clasificador específico para cada tarea.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual y estático.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión generativa, audio ni modo de razonamiento.
- Interfaz de uso mediante PyTorch y torchvision, cargando pesos con `safetensors`.

## Casos de uso

- Clasificación lineal sobre características congeladas: extraer embeddings de 512 dimensiones de un dataset propio y entrenar una regresión logística o SVM encima, aprovechando que el codificador ya captura estructura visual. Es el uso canónico de un baseline de este tipo.
- Recuperación de imágenes por similitud: indexar los embeddings en una base vectorial (FAISS, por ejemplo) para búsqueda visual aproximada. La dimensión 512 es manejable para índices a gran escala.
- Clustering no supervisado de imágenes: agrupar imágenes por similitud en el espacio de características para tareas de exploración o curaduría de datasets.
- Detección de duplicados y near-duplicates: comparar embeddings para identificar imágenes repetidas o casi idénticas en un corpus, útil en limpieza de datos.
- Baseline en investigación de SSL: servir como referencia reproducible en experimentos que comparen métodos de aprendizaje auto-supervisado, gracias a los hashes publicados y a la verificación de identidad de pesos.
- Destilación o inicialización: usar el codificador como punto de partida para fine-tuning en tareas visuales específicas con datasets pequeños, dado que las representaciones de colorización transfieren razonablemente a tareas de bajo nivel.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 accuracy | 11.914 % | Reportado en la Figura 2 (v45) del paper; corresponde al experimento original, no remedido durante la exportación |

No se han publicado otros resultados de benchmarks en la información disponible. La cifra de 11.914 % es baja en términos absolutos y refleja que se trata de un baseline de colorización sin cabeza de clasificación, no de un modelo optimizado para clasificación.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no publicarse el número de parámetros. El tamaño del repo es de 0.1 GB, lo que sugiere un modelo pequeño que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes, una RTX 4090 o A100 acelera el throughput.
- Cabe en GPU consumer: sí, con margen amplio dado el tamaño del checkpoint.
- Opciones de despliegue: PyTorch con torchvision y safetensors, siguiendo la implementación fijada en el repositorio `gatheluck/VisionModelBaselines` (commit `77fb5e0`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles. Al ser una CNN pequeña, la inferencia por imagen debería ser del orden de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-colorization-imagenet1k | CNN colorización | no disponible | 224 × 224 | 11.914 % top-1 ImageNet-1K | MIT | Hugging Face |
| SimCLR (ResNet-50) | CNN contrastivo | ~23 M | 224 × 224 | ~69 % top-1 lineal en ImageNet-1K | MIT (implementación) | Repos públicos |
| MoCo v2 (ResNet-50) | CNN contrastivo | ~23 M | 224 × 224 | ~71 % top-1 lineal en ImageNet-1K | MIT (implementación) | Repos públicos |
| DINO (ViT-S/16) | Transformer auto-supervisado | ~21 M | 224 × 224 | ~77 % top-1 lineal en ImageNet-1K | Apache 2.0 | Hugging Face |

La comparación es orientativa: los métodos contrastivos modernos superan ampliamente al baseline de colorización en accuracy de clasificación lineal. El valor de este checkpoint no es competitivo sino de referencia metodológica y reproducibilidad.

## Limitaciones y advertencias

- Rendimiento bajo en clasificación: 11.914 % de top-1 en ImageNet-1K es muy inferior a los baselines contrastivos modernos; no debe usarse como extractor de características de producción sin validación previa.
- Sesgos: al entrenarse solo con ImageNet-1K, hereda los sesgos de composición y etiquetado de ese dataset (predominio de ciertas categorías y contextos visuales).
- Alucinación: no aplica en el sentido generativo, pero las características pueden no generalizar a dominios alejados de ImageNet (imágenes médicas, satelitales, etc.).
- Limitaciones de idioma: no aplica; es un modelo puramente visual.
- Restricciones de licencia: MIT permite uso comercial, pero el autor lo describe explícitamente como "artefacto de investigación" y advierte de que su rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado.
- Caveat de producción: el checkpoint no incluye cabeza de clasificación ni optimizador; requiere integración manual con la implementación fijada en el repositorio y verificación de hashes para garantizar la identidad de los pesos.
- Preprocesado obligatorio: la entrada debe ser un único canal CIE L* (D65) normalizado; usar otro preprocesado invalida la comparación con los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-colorization-imagenet1k
- Paper / proyecto: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de código (commit fijado): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/colorization
- Configuración del codificador: `encoder_config.json` (en el repo de Hugging Face)
- Licencia: `LICENSE` (en el repo de Hugging Face)
- Aviso legal: `NOTICE` (en el repo de Hugging Face)
