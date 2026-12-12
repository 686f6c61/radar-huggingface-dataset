# 23f2004897/mosquito-yolo11m-convnext-nppe3

## Resumen

`mosquito-yolo11m-convnext-nppe3` es un pipeline de visión por computador en dos etapas para la detección y clasificación de mosquitos en seis categorías taxonómicas (aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus). Lo publica el usuario de Hugging Face `23f2004897` y combina un detector YOLO11m afinado a 640 px con un clasificador ConvNeXt-Small (`convnext_small.in12k_ft_in1k_384`) afinado sobre recortes de 384 px alrededor de cada caja delimitadora.

El modelo resuelve un problema concreto de vigilancia entomológica: identificar automáticamente especies de mosquito a partir de imágenes, lo que resulta relevante para programas de salud pública y control de vectores, dado que distintas especies (por ejemplo, *Aedes aegypti* frente a *Culex*) tienen capacidades vectoriales muy diferentes. La fusión de las dos etapas se hace mediante una mezcla ponderada `0.9 * clasificador + 0.1 * detector`, y la confianza final se calcula como el producto `det * cls`.

Se trata de un artefacto de nicho con escasa documentación: el repositorio ocupa 0,2 GB, no declara licencia ni idiomas, y no cuenta con descargas ni likes en el momento de la consulta. La información disponible se limita a la model card y a los metadatos del repositorio, por lo que muchos parámetros técnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector YOLO11m + clasificador ConvNeXt-Small (timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, tarea visual) |
| Licencia | no disponible |
| Formato de pesos | `detector.pt` (PyTorch/Ultralytics) y `classifier.safetensors` (timm) |

## Arquitectura y entrenamiento

El sistema es un pipeline en cascada de dos redes convolucionales. La primera etapa es un YOLO11m (variante media de la familia YOLO11 de Ultralytics) afinado a resolución de 640 px para localizar mosquitos en la imagen. La segunda etapa recibe recortes cuadrados de 384 px centrados en cada caja detectada y los clasifica con un ConvNeXt-Small preentrenado en ImageNet-12k y afinado en ImageNet-1k a 384 px (`convnext_small.in12k_ft_in1k_384`), reajustado a las seis clases de mosquito.

El preprocesado redimensiona primero la imagen de entrada para que su lado largo mida 1024 px antes de pasarla al detector. La decisión final de clase combina las probabilidades del clasificador (peso 0,9) con las del detector (peso 0,1), y la confianza reportada es el producto de ambas. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset, si hubo aumentación de datos ni si se aplicaron técnicas de regularización o ajuste fino con congelación de capas. Tampoco se especifica la procedencia de las imágenes de mosquitos ni el proceso de anotación.

## Capacidades

- Detección de objetos: localización de mosquitos en imágenes mediante YOLO11m con cajas delimitadoras.
- Clasificación de especies: distingue seis clases (aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus) mediante ConvNeXt-Small.
- Fusión de predicciones: combina clasificador y detector con pesos fijos (0,9/0,1) y calcula confianza como producto.
- Preprocesado integrado: reescalado a lado largo de 1024 px y recorte de 384 px alrededor de cada caja.
- Configuración externalizada: todos los parámetros del pipeline se leen de `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Vigilancia entomológica en salud pública: procesar trampas de mosquitos fotografidas periódicamente para estimar la composición de especies presentes en una zona y detectar la introducción de vectores como *Aedes aegypti*.
- Monitorización de campañas de control vectorial: comparar la distribución de especies antes y después de intervenciones (fumigación, eliminación de criaderos) para evaluar su eficacia.
- Aplicaciones móviles de citizen science: permitir a ciudadanos fotografiar mosquitos y obtener una clasificación preliminar que alimente bases de datos de distribución geográfica.
- Sistemas de alerta temprana: integrar el detector en plataformas de vigilancia que disparen avisos cuando se detecten especies con capacidad vectorial de arbovirus (dengue, zika, chikungunya).
- Investigación en ecología de vectores: automatizar el conteo y la clasificación de muestras recolectadas en estudios de campo, reduciendo el trabajo manual de identificación taxonómica.
- Control de calidad en laboratorios de entomología: verificar de forma automatizada la identidad de especímenes criados en insectario antes de experimentos.
- Análisis retrospectivo de archivos fotográficos: reprocesar colecciones de imágenes históricas para extraer datos de presencia de especies que antes requerían identificación manual.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de validación con una caja por imagen:

| Metrica | Valor |
|---|---|
| mAP@0.5:0.95 | 0,5333 |
| mAP@0.5 | 0,7224 |

No se han publicado resultados comparativos con otros modelos de detección o clasificación de mosquitos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño de los componentes (YOLO11m y ConvNeXt-Small), el pipeline completo es ligero y probablemente cabe en GPUs de consumo con 4-8 GB de VRAM en precisión FP16, aunque esta cifra es una estimación y no está confirmada por el autor.
- GPU recomendadas: no especificadas. Por el tamaño del modelo, una RTX 3060/4060 o superior debería ser suficiente; para despliegues de alto throughput se podría usar A100 o H100, aunque no hay datos de rendimiento.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del repositorio (0,2 GB) y la naturaleza de los dos modelos.
- Opciones de despliegue: Ultralytics (para el detector), timm (para el clasificador) y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el pipeline comparte componentes con otros detectores basados en YOLO11 y clasificadores ConvNeXt de timm, pero no se han publicado comparaciones directas con alternativas específicas para detección de mosquitos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-yolo11m-convnext-nppe3 | no disponible | no aplica | mAP@0.5 = 0,7224 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo entrenado sobre un dataset no especificado, puede tener sesgos hacia las especies o condiciones de imagen presentes en los datos de entrenamiento.
- Riesgo de alucinación: en detección de objetos, el equivalente es la detección de falsos positivos; no hay datos sobre la tasa de falsos positivos ni sobre el rendimiento en imágenes sin mosquitos.
- Limitaciones de contexto o idioma: no aplica idioma, pero el modelo está diseñado para imágenes con una caja por imagen (según la validación reportada); su comportamiento con múltiples mosquitos por imagen no está documentado.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si se permite uso comercial. Es un riesgo importante para producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. La fusión de predicciones con pesos fijos (0,9/0,1) no está justificada en la model card. El preprocesado a 1024 px de lado largo y recorte a 384 px puede degradar el rendimiento en imágenes de baja resolución o con mosquitos muy pequeños. No se especifica el dataset de entrenamiento ni el proceso de anotación, lo que dificulta evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/23f2004897/mosquito-yolo11m-convnext-nppe3
- Repositorio de Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Repositorio de timm: https://github.com/huggingface/pytorch-image-models
- Modelo base ConvNeXt-Small en timm: `convnext_small.in12k_ft_in1k_384` (disponible en el Hub de timm)
