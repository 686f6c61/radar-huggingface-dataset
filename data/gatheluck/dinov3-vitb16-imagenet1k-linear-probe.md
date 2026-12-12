# gatheluck/dinov3-vitb16-imagenet1k-linear-probe

## Resumen

DINOv3 ViT-B/16 frozen-feature probes for ImageNet-1K es un conjunto de tres cabezas de clasificación lineal (linear probes) entrenadas sobre el encoder congelado de DINOv3 ViT-B/16 de Meta. Lo publica el usuario gatheluck como parte del proyecto *Revisiting Vision Model Baselines in the Deep Learning Era*, cuyo objetivo es ofrecer líneas base reproducibles y comparables para modelos de visión en la era del deep learning. No se trata de un modelo generativo ni de un encoder nuevo: es un artefacto de evaluación que permite medir la calidad de las representaciones congeladas de DINOv3 ViT-B/16 sobre ImageNet-1K sin reentrenar el backbone.

El repositorio contiene únicamente los pesos de la cabeza lineal (un clasificador que lee la representación CLS final normalizada del encoder) para tres semillas distintas, con una precisión top-1 reportada de 82,28 ± 0,02 % sobre el conjunto de validación de ILSVRC 2012. El encoder de base, facebook/dinov3-vitb16-pretrain-lvd1689m, debe obtenerse por separado desde Hugging Face.

Su relevancia es metodológica: proporciona un punto de referencia reproducible (tres semillas, mismo protocolo) para comparar DINOv3 ViT-B/16 con otros backbones en tareas de clasificación de imágenes, y facilita la verificación de resultados en papers y evaluaciones de representaciones visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (encoder DINOv3 congelado) + cabeza lineal de clasificación sobre CLS normalizado |
| Parametros totales | no disponible (el repo solo incluye los pesos de la cabeza lineal; no se indica su recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (license_name: dinov3; license: other) |
| Formato de pesos | safetensors (tres ficheros: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El componente entrenable es una cabeza de clasificación lineal que opera sobre la representación CLS final normalizada del encoder DINOv3 ViT-B/16. El backbone permanece completamente congelado: no se ajustan sus pesos, de modo que la sonda mide exclusivamente la calidad de las características preentrenadas. Se entrenaron tres instancias independientes (semillas 0, 1 y 2) para estimar la variabilidad del procedimiento, y los tres ficheros exportados reprodujeron las mismas salidas que sus checkpoints de origen sobre tres imágenes reales de evaluación.

El backbone DINOv3 ViT-B/16 se preentrenó sobre el dataset LVD-1689M (según el identificador del modelo base). No se detallan en la información disponible el número de tokens de entrenamiento de la sonda, la composición exacta del dataset de ajuste, ni si se emplearon técnicas de aumento de datos o regularización. La evaluación se realiza sobre imágenes de validación de ILSVRC 2012 obtenidas correctamente.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1000 clases) mediante extracción de características congeladas y una cabeza lineal.
- Evaluación de representaciones: sirve como sonda de referencia para medir la calidad de los embeddings de DINOv3 ViT-B/16.
- Reproducibilidad multi-semilla: tres checkpoints con precisión top-1 documentada por semilla.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- No genera texto ni código; su única salida es una distribución de probabilidad sobre las 1000 clases de ImageNet-1K.

## Casos de uso

- Benchmarking de backbones: usar la sonda como referencia fija para comparar DINOv3 ViT-B/16 con otros encoders visuales bajo el mismo protocolo de evaluación congelada.
- Reproducción de resultados de paper: cargar los pesos de cada semilla y verificar la precisión top-1 reportada (82,28 ± 0,02 %) sobre ILSVRC 2012.
- Validación de pipelines de evaluación: comprobar que un entorno de inferencia (preprocesado, normalización, extracción de CLS) produce las salidas esperadas antes de lanzar experimentos mayores.
- Estudio de variabilidad estadística: analizar la dispersión entre semillas (82,26–82,30 %) para dimensionar el error experimental en comparaciones de modelos.
- Docencia e investigación en representaciones visuales: ilustrar el paradigma de linear probing sobre features congeladas con un ejemplo reproducible y de bajo coste computacional.
- Selección de backbone para producción: estimar el techo de rendimiento de DINOv3 ViT-B/16 en clasificación de imágenes antes de invertir en fine-tuning completo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy en ImageNet-1K (ILSVRC 2012 val), media de 3 semillas | 82,28 ± 0,02 % |
| Top-1 accuracy, semilla 0 | 82,30 % |
| Top-1 accuracy, semilla 1 | 82,29 % |
| Top-1 accuracy, semilla 2 | 82,26 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un ViT-B/16 (aproximadamente 86 M de parámetros en el backbone, dato no confirmado en la información) más una cabeza lineal de 1000 clases, la inferencia es ligera y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del backbone, una RTX 3090 o RTX 4090 es más que suficiente; para lotes grandes en evaluación conviene una A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, aunque el dato exacto no está documentado.
- Opciones de despliegue: carga directa con PyTorch y safetensors; el encoder se obtiene de forma separada desde Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de clasificación de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-vitb16-imagenet1k-linear-probe | Cabeza lineal sobre ViT-B/16 (recuento no disponible) | Imagen (resolución no especificada) | 82,28 ± 0,02 % top-1 en ImageNet-1K | DINOv3 License | Hugging Face |
| facebook/dinov3-vitb16-pretrain-lvd1689m | ViT-B/16 (recuento no disponible) | Imagen | no disponible en esta ficha | DINOv3 License | Hugging Face |
| Otras sondas lineales de la misma familia (otras filas de la Tabla Suplementaria 30) | no disponible | Imagen | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos numéricos de modelos comparables alternativos (por ejemplo, CLIP ViT-B/16 o SigLIP) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo se incluyen los parámetros de la tarea y la documentación; el encoder congelado debe descargarse por separado y no forma parte del repositorio.
- Los pesos están vinculados a la revisión concreta del encoder indicada en la model card; usar otra revisión puede invalidar la correspondencia de claves y formas.
- La carga requiere construir el modelo de evaluación y mapear cada fichero safetensors a sus parámetros entrenables correspondientes, verificando claves y formas contra task_config.json.
- La evaluación debe realizarse con imágenes de validación de ILSVRC 2012 adquiridas correctamente; el uso de otras imágenes o de un preprocesado distinto invalida las cifras reportadas.
- El modelo solo clasifica en las 1000 clases de ImageNet-1K; no es adecuado para clasificación abierta ni para tareas fuera de ese vocabulario.
- Riesgo de sesgo heredado del dataset ImageNet y del preentrenamiento LVD-1689M; no se documentan análisis de sesgo específicos.
- No se documentan riesgos de alucinación en el sentido generativo, pero sí posibles errores de clasificación en clases visualmente ambiguas o poco representadas.
- La licencia DINOv3 impone condiciones específicas de uso y atribución (véanse LICENSE y NOTICE); es responsabilidad del usuario verificar si el uso comercial está permitido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vitb16-imagenet1k-linear-probe
- Modelo base (encoder): https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Revisión concreta del encoder indicada en la model card: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m/tree/5931719e67bbdb9737e363e781fb0c67687896bc
- Recursos del proyecto y del paper: https://gatheluck.github.io/VisionModelBaselines/
- ImageNet: https://www.image-net.org/
- Licencia DINOv3: LICENSE (incluida en el repositorio)
- Atribución: NOTICE (incluida en el repositorio)
