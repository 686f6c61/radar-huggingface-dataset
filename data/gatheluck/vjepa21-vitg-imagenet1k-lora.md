# gatheluck/vjepa21-vitg-imagenet1k-lora

## Resumen

V-JEPA 2.1 ViT-g/16 on ImageNet-1K with LoRA es un conjunto de tres adaptadores LoRA (uno por semilla) entrenados sobre el codificador de vídeo/imagen V-JEPA 2.1 de Meta, en su variante ViT-g/16 (ViT gigante con parches de 16x16). El modelo lo publica el equipo Vision Model Baselines (cuenta gatheluck) como parte de una colección de baselines de visión reevaluados en la era del aprendizaje profundo actual. El objetivo no es ofrecer un clasificador listo para producción, sino un punto de referencia reproducible: adapta un codificador auto-supervisado congelado a clasificación de imágenes ImageNet-1K mediante LoRA y publica los pesos con checksums verificables.

El repositorio contiene únicamente los pesos de los adaptadores y la cabeza de clasificación, no el codificador base. Para usarlo hay que descargar por separado el checkpoint oficial de V-JEPA 2.1 desde el repositorio de Facebook Research y emparejarlo con la configuración indicada en `task_config.json`. Cada fichero es un state dictionary personalizado con 80 pares LoRA sin fusionar (rango 16, alpha 16) sobre las proyecciones QKV y de salida de atención de los 40 bloques, más el peso y sesgo del clasificador.

La relevancia es metodológica: demuestra que un codificador de vídeo preentrenado de forma auto-supervisada puede alcanzar alrededor del 83,9 % de top-1 en ImageNet-1K con un ajuste LoRA ligero, y lo hace publicando tres semillas con resultados casi idénticos (83,854 / 83,896 / 83,902), lo que permite evaluar la varianza del entrenamiento. Es un artefacto de investigación, no un modelo de lenguaje: no genera texto ni soporta instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/16 (Vision Transformer gigante, parches 16x16) sobre codificador V-JEPA 2.1, con adaptadores LoRA en atención |
| Parametros totales | no disponible (el repo solo contiene los adaptadores y la cabeza; el codificador base se descarga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; las etiquetas son las 1.000 clases de ImageNet-1K en inglés) |
| Licencia | MIT para los parámetros y documentación del equipo; el modelo upstream, código y dataset quedan sujetos a sus propios términos |
| Formato de pesos | safetensors (state dictionary personalizado, 162 tensores, cabeza `head.fc.weight` de forma 1000x1408) |

## Arquitectura y entrenamiento

El codificador base es V-JEPA 2.1, un Vision Transformer de tipo ViT-g/16 preentrenado por Meta con objetivos de predicción auto-supervisada en el espacio latente (joint-embedding predictive architecture). Sobre ese codificador congelado se añaden adaptadores LoRA de rango 16 y alpha 16 en las proyecciones QKV y de salida de atención de los 40 bloques del transformer, más una cabeza lineal de clasificación de 1.000 clases. En total, 80 pares LoRA sin fusionar por fichero.

El entrenamiento se realizó durante 100 épocas sobre el conjunto completo de ImageNet-1K, con tres semillas independientes (0, 1 y 2). No se especifican en la información disponible el tamaño de batch, la tasa de aprendizaje, el optimizador ni si hubo aumento de datos más allá de lo habitual en el pipeline. La model card indica que los parámetros nativos y exportados dieron logits idénticos para las 1.000 clases en tres imágenes de validación por semilla, aunque aclara que esa comprobación no repitió la evaluación completa.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante la cabeza lineal incluida.
- Extracción de representaciones visuales con el codificador V-JEPA 2.1 subyacente (útil para transferencia a otras tareas).
- Adaptación eficiente vía LoRA: los adaptadores son ligeros y se pueden fusionar o mantener separados.
- Reproducibilidad: tres semillas con checksums SHA-256 publicados para verificar la integridad de los pesos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye capacidades de visión-lenguaje, audio ni detección/segmentación; es exclusivamente clasificación.

## Casos de uso

- Baseline de investigación en clasificación de imágenes: sirve como referencia reproducible para comparar métodos de adaptación (LoRA frente a fine-tuning completo) sobre codificadores auto-supervisados de vídeo, gracias a las tres semillas publicadas.
- Evaluación de la transferibilidad de V-JEPA 2.1: permite medir cuánto rinde un codificador preentrenado en vídeo cuando se adapta a una tarea estática de imagen, un experimento recurrente en la literatura de representaciones visuales.
- Estudio de la varianza de entrenamiento: las tres semillas con top-1 casi idéntico (diferencia máxima de 0,048 puntos) permiten analizar la estabilidad del ajuste LoRA en este régimen.
- Prototipado de clasificadores de imagen de dominio general: para tareas con clases alineadas con ImageNet o cercanas, el adaptador puede servir de punto de partida antes de un ajuste específico.
- Extracción de features para pipelines downstream: el codificador V-JEPA 2.1, una vez descargado, puede usarse para generar embeddings visuales en tareas de recuperación o clustering, con los adaptadores como capa opcional.
- Verificación de integridad de artefactos: los checksums SHA-256 y la comprobación de forma del state dictionary permiten integrar el modelo en pipelines de CI que validen pesos antes de desplegarlos.

## Benchmarks y rendimiento

| Semilla | Top-1 (%) en ImageNet-1K (50.000 imágenes de validación) |
|---|---:|
| 0 | 83,854 |
| 1 | 83,896 |
| 2 | 83,902 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador V-JEPA 2.1 ViT-g/16, que debe descargarse aparte y no se detalla en la model card.
- GPU recomendadas: no disponible; por el tamaño del codificador ViT-g (gigante), es previsible que requiera GPU de datacenter, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el codificador oficial de Facebook Research; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 + LoRA (este) | Clasificador de imagen con adaptadores LoRA | no disponible (codificador ViT-g + LoRA r=16) | no aplica | 83,9 % top-1 ImageNet-1K | MIT (adaptadores) | Hugging Face, requiere codificador aparte |
| Otros baselines de Vision Model Baselines | Clasificadores de imagen | no disponible | no aplica | no disponible | no disponible | Colección en Hugging Face |
| Codificador V-JEPA 2.1 original (Meta) | Modelo auto-supervisado de vídeo/imagen | no disponible | no aplica | no disponible | sujeta a términos de Meta | GitHub de Facebook Research |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no incluye el codificador base: sin descargar el checkpoint oficial de V-JEPA 2.1 y emparejarlo con `task_config.json`, los pesos no son utilizables.
- Es un artefacto de investigación orientado a baselines, no un modelo listo para producción; no hay garantías de robustez fuera de ImageNet-1K.
- Solo clasifica en las 1.000 clases de ImageNet-1K; no generaliza a categorías arbitrarias sin reentrenar la cabeza.
- Riesgo de sesgos heredados del dataset ImageNet-1K y del preentrenamiento de V-JEPA 2.1, no documentados en la model card.
- La verificación de logits idénticos se hizo sobre tres imágenes por semilla, no sobre la validación completa, por lo que la equivalencia nativo/exportado no está validada a gran escala.
- La licencia MIT cubre solo los parámetros y documentación del equipo; el modelo upstream, el código y el dataset mantienen sus propios términos, lo que puede restringir el uso comercial del conjunto.
- No se han publicado datos de cuantización, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos; conviene verificar la vigencia de los enlaces y checksums antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-lora
- Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Colección de papers: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
- Checkpoints oficiales de V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812#v-jepa-21-pretrained-checkpoints
