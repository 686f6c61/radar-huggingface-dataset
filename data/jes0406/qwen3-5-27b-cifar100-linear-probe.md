# JES0406/qwen3.5-27b-cifar100-linear-probe

## Resumen

`JES0406/qwen3.5-27b-cifar100-linear-probe` es un repositorio de cabezas lineales (linear probes) entrenadas sobre las representaciones congeladas de Qwen3.5-27B para clasificar imágenes del dataset CIFAR-100 en 100 clases. No se trata de un modelo generativo nuevo ni de un fine-tuning del LLM: el modelo base permanece completamente congelado y solo se entrena una capa lineal de 100 salidas sobre sus características, con el objetivo de evaluar hasta qué punto un modelo de lenguaje multimodal puede actuar como clasificador visual.

El repositorio incluye dos variantes de sonda: `encoder/`, que utiliza únicamente el codificador de visión (media de los tokens de salida del merger, dimensión 5120), y `full/`, que usa el estado oculto del último token de la última capa del LLM con el prompt "What object is in this image?" (también dimensión 5120). La sonda sobre el codificador de visión obtiene un 89,03 % de top-1 y un 98,53 % de top-5 en el split de test de CIFAR-100, superando ligeramente a la sonda sobre el modelo completo (88,24 % top-1 y 98,01 % top-5).

Su relevancia es metodológica: sirve como profesor para un proyecto de destilación de conocimiento (KD clásica y TopKD, ICML 2024) hacia ResNets pequeños de CIFAR, y demuestra empíricamente que, para clasificación de imágenes, las capas de lenguaje del LLM no aportan capacidad discriminativa adicional respecto a su propio codificador visual. El repositorio tiene un tamaño de 0,0 GB porque solo contiene los pesos de las cabezas lineales, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probe) sobre representaciones congeladas de Qwen3.5-27B (LLM multimodal con codificador de visión y merger) |
| Parametros totales | No disponible (el repositorio solo contiene las cabezas lineales; el modelo base Qwen3.5-27B no se incluye) |
| Parametros activos | No disponible (el modelo base no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

El componente entrenado es una capa lineal de 100 salidas aplicada directamente sobre características sin normalizar: `logits = features @ weight.T + bias`. Existen dos cabezas: `encoder/`, que promedia los tokens de salida del merger del codificador de visión (d = 5120), y `full/`, que toma el estado oculto del último token de la última capa del LLM tras el prompt "What object is in this image?" (d = 5120). Las imágenes de CIFAR-100 (32×32) se reescalan a 224×224 con interpolación bicúbica.

El entrenamiento de las sondas parte de una única pasada congelada sobre CIFAR-100 train/test, con las imágenes originales y sus versiones volteadas horizontalmente (120 000 imágenes en total). La sonda se optimiza con AdamW, scheduler one-cycle cosine y entropía cruzada sobre características estandarizadas (la estandarización se pliega en los pesos guardados). La tasa de aprendizaje y el weight decay se seleccionan sobre 5 000 imágenes de entrenamiento reservadas y después se reentrena sobre las 50 000 restantes. Todo el proceso se ejecutó en una MIG slice de una H200 (71 GB): la extracción de características tardó aproximadamente 6 minutos para el codificador y 32 minutos para el modelo completo, y el entrenamiento de la sonda cerca de un minuto. Los resultados se reportan como media ± desviación estándar sobre 3 semillas de sonda.

## Capacidades

- Clasificación de imágenes en 100 clases de CIFAR-100 mediante sonda lineal sobre características congeladas.
- Extracción de características visuales con el codificador de visión de Qwen3.5-27B (dimensión 5120).
- Extracción de características multimodales con el modelo completo usando un prompt de texto sobre la imagen.
- Generación de logits de clase directamente a partir de características sin normalizar.
- Uso como modelo profesor en pipelines de destilación de conocimiento (KD clásica y TopKD) hacia redes pequeñas.
- Inferencia end-to-end mediante el script `src.predict` del repositorio de código asociado.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe en este repositorio (son propiedades del modelo base, no de las cabezas lineales).

## Casos de uso

- Destilación de conocimiento hacia ResNets pequeños: las cabezas actúan como profesor para transferir el conocimiento de un VLM de 27B a redes de CIFAR, usando KD clásica o TopKD (ICML 2024) para mejorar la eficiencia de modelos pequeños en entornos con recursos limitados.
- Investigación en representaciones de VLMs: permite medir de forma controlada cuánta información visual discriminativa hay en el codificador de visión frente a las capas de lenguaje, sin necesidad de fine-tuning del modelo base.
- Evaluación comparativa de codificadores visuales: la sonda `encoder/` sirve como referencia reproducible (top-1 89,03 %, top-5 98,53 %) para comparar codificadores de visión de distintos VLMs bajo el mismo protocolo de sonda lineal.
- Clasificación de imágenes de bajo coste computacional tras una extracción de características única: una vez precalculadas las características de 5120 dimensiones, la inferencia de la sonda es una multiplicación matricial trivial, adecuada para entornos con CPU o GPUs modestas.
- Reproducción de experimentos de sonda lineal: el `config.json` de cada carpeta documenta la revisión del modelo base, la capa exacta, el pooling, el prompt, los nombres de clase y los hiperparámetros, lo que facilita la réplica en otros datasets o modelos.
- Validación de pipelines multimodales: el script `src.predict` permite comprobar de extremo a extremo que la extracción de características y la sonda producen las top-5 clases esperadas sobre una imagen dada, útil como test de integración en un flujo de investigación.
- Estudio de la contribución de las capas de lenguaje: la comparación entre `encoder/` y `full/` cuantifica que el LLM no mejora la clasificación (88,24 % frente a 89,03 %), un resultado relevante para decidir arquitecturas de clasificación basadas en VLMs.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset CIFAR-100, split test; métrica accuracy; no verificados):

| Sonda | Características | Top-1 | Top-5 |
|---|---|---|---|
| `encoder/` | Codificador de visión (media de tokens del merger, d = 5120) | 89,03 ± 0,01 | 98,53 ± 0,02 |
| `full/` | Modelo completo (último token oculto de la última capa del LLM, prompt "What object is in this image?", d = 5120) | 88,24 ± 0,09 | 98,01 ± 0,08 |

Media ± desviación estándar sobre 3 semillas de sonda. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para la sonda lineal: despreciable; la capa lineal de 100 salidas sobre características de 5120 dimensiones ocupa unos pocos megabytes.
- VRAM para la extracción de características: requiere cargar el modelo base Qwen3.5-27B completo (no incluido en el repositorio); el autor usó una MIG slice de H200 con 71 GB de memoria.
- GPU recomendadas: H200 (usada en el entrenamiento original); para el modelo base de 27B se necesitan GPUs de datacenter con suficiente memoria (A100, H100, H200) o cuantización del modelo base.
- Cabe en GPU de consumo: la sonda sí; el modelo base Qwen3.5-27B probablemente no en configuración sin cuantizar, aunque no se dispone de datos de cuantización en la información proporcionada.
- Opciones de despliegue: PyTorch (librería declarada); el repositorio de código `vlm-teacher` usa `uv` para gestionar el entorno y expone el comando `uv run python -m src.predict --head encoder path/to/image.png`.
- Latencia y throughput: extracción de características de 120 000 imágenes en aproximadamente 6 minutos (codificador) y 32 minutos (modelo completo) en una MIG slice de H200; el entrenamiento de la sonda tarda alrededor de un minuto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, la comparativa entre las dos sondas del propio repositorio es la siguiente:

| Sonda | Top-1 | Top-5 | Coste de extracción |
|---|---|---|---|
| `encoder/` | 89,03 ± 0,01 | 98,53 ± 0,02 | ~6 min para 120k imágenes |
| `full/` | 88,24 ± 0,09 | 98,01 ± 0,08 | ~32 min para 120k imágenes |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base Qwen3.5-27B; para usar las sondas es necesario descargar el modelo base oficial y el código de extracción de características del repositorio `vlm-teacher`.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`); proceden del autor y no han sido auditadas de forma independiente.
- Las sondas están entrenadas específicamente para las 100 clases de CIFAR-100 y no generalizan a otras tareas de clasificación sin reentrenamiento.
- El protocolo de preprocesado (imágenes de 32×32 reescaladas a 224×224 con interpolación bicúbica) es parte del pipeline; usar otras resoluciones o normalizaciones puede degradar el rendimiento.
- Los resultados muestran que el modelo completo no supera a su codificador de visión en clasificación, por lo que usar la sonda `full/` aporta coste computacional adicional sin ganancia de precisión.
- No hay información sobre sesgos, riesgos de alucinación ni comportamiento multilingüe, ya que las cabezas lineales no generan texto.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones de uso del modelo Qwen3.5-27B antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JES0406/qwen3.5-27b-cifar100-linear-probe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Código de extracción de características y predicción: https://github.com/JES0406/vlm-teacher
- Dataset CIFAR-100: https://huggingface.co/datasets/uoft-cs/cifar100
