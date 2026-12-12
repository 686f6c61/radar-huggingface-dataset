# gatheluck/vjepa21-vitg-nyuv2-lora

## Resumen

V-JEPA 2.1 ViT-g/16 on NYUv2 with LoRA es un conjunto de adaptadores LoRA para estimación de profundidad monocular construidos sobre el codificador V-JEPA 2.1 (ViT-g/16) de Meta. Lo publica el equipo Vision Model Baselines (cuenta gatheluck) como parte de una colección de baselines reproducibles para modelos de visión. El modelo resuelve una tarea concreta: predecir mapas de profundidad a partir de una imagen RGB de 224 × 224 píxeles, evaluados sobre el conjunto de test de NYUv2 (654 imágenes).

Se trata de un artefacto de investigación, no de un modelo autónomo: el repositorio no incluye el codificador base, sino únicamente los pesos del cabezal de profundidad y 80 pares LoRA de rango 16 (alpha 16) que adaptan las proyecciones QKV y de salida de atención en los 40 bloques del transformer. Es relevante porque demuestra que un codificador preentrenado con objetivos de predicción latente (V-JEPA) puede adaptarse a una tarea densa de regresión como la profundidad con un coste de ajuste muy bajo.

El repositorio tiene un tamaño declarado de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y una licencia MIT que cubre solo los parámetros inicializados de forma independiente por el equipo, no el modelo upstream ni el dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-g/16 (V-JEPA 2.1) con adaptadores LoRA y cabezal de profundidad convolucional (1×1) |
| Parametros totales | no disponible (el repo solo contiene adaptadores LoRA y cabezal; el codificador base se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224 × 224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (solo parámetros y documentación propios; upstream y dataset con sus propios términos) |
| Formato de pesos | safetensors (state dict personalizado, 162 tensores por archivo) |

## Arquitectura y entrenamiento

El modelo parte del codificador V-JEPA 2.1 ViT-g/16 de Meta, un transformer de visión preentrenado con el objetivo de predicción conjunta en el espacio latente (JEPA), que aprende representaciones prediciendo embeddings de parches enmascarados en lugar de reconstruir píxeles. Sobre ese codificador congelado, el equipo entrena 80 pares LoRA de rango 16 con alpha 16 aplicados a las proyecciones QKV y de salida de atención de los 40 bloques, más un cabezal de profundidad con convolución 1×1 de forma (1, 1408, 1, 1). El state dict resultante tiene 162 tensores.

El ajuste se realizó durante 30 épocas sobre NYUv2 y se publican tres semillas independientes (0, 1 y 2), lo que permite medir la variabilidad del entrenamiento. La evaluación reporta RMSE de profundidad en metros sobre 654 imágenes de test, en dos variantes: predicción directa (unaligned) y predicción reescalada por la mediana por imagen (median-aligned). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de regresión densa).

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB de 224 × 224 píxeles.
- Regresión densa por píxel mediante cabezal convolucional 1×1 sobre features del ViT.
- Adaptación paramétrica eficiente: solo se entrenan los pares LoRA y el cabezal, manteniendo el codificador base congelado.
- Reproducibilidad por semilla: tres checkpoints independientes con checksums SHA-256 publicados.
- Exportación verificada: los parámetros nativos y exportados producen mapas de profundidad idénticos en tres imágenes de test por semilla (la comparación no repitió la evaluación completa).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking; es exclusivamente un modelo de visión para profundidad.

## Casos de uso

- Reconstrucción 3D en investigación: usar los mapas de profundidad como entrada para generar nubes de puntos o mallas en pipelines de visión por computador, aprovechando que el codificador V-JEPA aporta representaciones semánticas densas.
- Baseline reproducible en papers: comparar nuevos métodos de estimación de profundidad contra estos tres checkpoints con RMSE conocido (0.45683–0.46351 sin alinear; 0.43643–0.45021 alineado por mediana) sobre las mismas 654 imágenes de NYUv2.
- Estudio de adaptación eficiente: analizar cuánto rendimiento se obtiene con 80 pares LoRA de rango 16 sobre un ViT-g congelado, como referencia para experimentos de PEFT en tareas densas.
- Navegación de robots en interiores: estimar profundidad en escenas tipo NYUv2 para planificación de trayectorias a corta distancia, siempre que se respete la resolución de 224 × 224 y se valide el dominio.
- Realidad aumentada y efectos de desenfoque: generar mapas de profundidad para segmentación por planos o bokeh sintético en imágenes de interior, con la advertencia de que el modelo está ajustado a la distribución de NYUv2.
- Docencia y divulgación: ilustrar el flujo completo de tomar un codificador JEPA, adaptarlo con LoRA y evaluar una tarea densa con métricas estándar (RMSE y RMSE alineado por mediana).

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, medidos como RMSE de profundidad en metros sobre 654 imágenes de test de NYUv2 (menor es mejor).

| Semilla | RMSE sin alinear | RMSE alineado por mediana | SHA-256 (prefijo) |
|---|---|---|---|
| 0 | 0.46351 | 0.45021 | 678c1bbc... |
| 1 | 0.45683 | 0.43643 | be0a2593... |
| 2 | 0.46188 | 0.43965 | 36d71fcc... |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos de profundidad alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo solo contiene adaptadores LoRA y cabezal; el consumo vendrá determinado por el codificador V-JEPA 2.1 ViT-g/16, que debe obtenerse por separado.
- GPU recomendadas: no disponible. Al tratarse de un ViT-g (aproximadamente 1.000 millones de parámetros en la familia ViT-g), se requiere una GPU con memoria suficiente para cargar el codificador completo; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; depende del codificador base y de la precisión usada.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. Como referencia cualitativa, este artefacto se sitúa en la categoría de adaptadores LoRA para estimación de profundidad sobre codificadores de visión preentrenados, pero no se han publicado comparaciones con alternativas como Depth Anything, MiDaS o DPT en la model card.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 + LoRA (este) | no disponible (adaptadores + cabezal) | no aplica | RMSE 0.437–0.464 en NYUv2 | MIT (propios) | Hugging Face |
| Alternativas de profundidad | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye el codificador V-JEPA 2.1; sin él los pesos son inutilizables. Hay que descargarlo aparte y verificar que el checksum y la arquitectura coincidan con task_config.json.
- Entrada fija de 224 × 224 píxeles; no se documenta soporte para otras resoluciones ni para imágenes de alta resolución sin reescalado.
- Entrenado y evaluado exclusivamente en NYUv2 (escenas de interior); el rendimiento fuera de esa distribución (exteriores, escenas nocturnas, dominios sintéticos) no está caracterizado.
- Riesgo de sesgo ligado al dataset: NYUv2 tiene una composición demográfica y de escenas concreta que puede trasladarse a las predicciones.
- La licencia MIT cubre solo los parámetros y la documentación del equipo; el modelo upstream, el código y el dataset quedan sujetos a sus propios términos, por lo que el uso comercial requiere revisar esas licencias por separado.
- No se han publicado análisis de robustez, calibración de incertidumbre ni evaluación con métricas distintas del RMSE.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.
- La comparación entre parámetros nativos y exportados se limitó a tres imágenes por semilla y no repitió la evaluación completa, por lo que la equivalencia numérica a gran escala no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-nyuv2-lora
- Codificador oficial V-JEPA 2.1 (commit referenciado): https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812#v-jepa-21-pretrained-checkpoints
- Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Colección de papers: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
