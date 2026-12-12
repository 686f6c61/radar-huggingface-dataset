# gatheluck/dinov3-vith16plus-imagenet1k-linear-probe

## Resumen

DINOv3 ViT-H+/16 frozen-feature probes for ImageNet-1K es un conjunto de tres cabezales de clasificación lineal (uno por semilla) entrenados sobre las representaciones congeladas del encoder DINOv3 ViT-H+/16 de Meta. Lo publica el usuario gatheluck como parte del proyecto *Revisiting Vision Model Baselines in the Deep Learning Era*, cuyo objetivo es ofrecer líneas base reproducibles y comparables para modelos de visión en la era del deep learning. No se trata de un modelo generativo ni de un encoder nuevo, sino de un artefacto de evaluación: un clasificador que lee la representación CLS normalizada final del encoder congelado y predice una de las 1000 clases de ImageNet-1K.

El interés es metodológico: proporciona un punto de referencia con precisión top-1 de 86,31 ± 0,00 % en tres semillas, lo que permite comparar de forma justa el rendimiento de variantes de DINOv3 y de otros encoders visuales bajo un protocolo idéntico de sonda lineal congelada. El repositorio es extremadamente ligero (0,0 GB) porque solo contiene los pesos de la cabeza lineal y la documentación, no el encoder.

Es relevante ahora porque los DINOv3 de Meta se han convertido en referencia para visión auto-supervisada, y la comunidad necesita sondas estandarizadas para evaluar fine-tuning, destilación o adaptaciones sin reentrenar el backbone. La licencia es la DINOv3 License (etiquetada como "other"), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre encoder ViT-H+/16 congelado (DINOv3); clasificador sobre representación CLS normalizada final |
| Parametros totales | No disponible (el repo contiene solo los pesos de la cabeza lineal; el encoder se obtiene por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen, resolución no especificada en la información disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | No disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (tres ficheros: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El modelo es una sonda lineal (linear probe) entrenada sobre las características congeladas del encoder DINOv3 ViT-H+/16, un Vision Transformer con parches de 16x16 y tamaño "H+" (variante grande de la familia DINOv3). El clasificador toma la representación CLS normalizada final del encoder y aplica una capa lineal hacia las 1000 clases de ImageNet-1K. No se entrena ni se ajusta el backbone: el encoder se mantiene completamente congelado, de modo que la sonda mide exclusivamente la calidad de las representaciones aprendidas de forma auto-supervisada.

Se publican tres semillas (0, 1 y 2) con precisiones top-1 de 86,31 %, 86,30 % y 86,30 % respectivamente, lo que da una media de 86,31 ± 0,00 %. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset más allá de las imágenes de validación ILSVRC 2012 de ImageNet, ni si hubo aumentos de datos o regularización; tampoco se documentan innovaciones técnicas adicionales más allá del propio protocolo de sonda congelada. El autor indica que los tres ficheros exportados produjeron las mismas salidas que sus checkpoints originales sobre tres imágenes reales de evaluación, y que las puntuaciones completas provienen de las ejecuciones originales.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K a partir de la representación CLS del encoder DINOv3 ViT-H+/16.
- Evaluación de representaciones visuales congeladas mediante sonda lineal, sin fine-tuning del backbone.
- Reproducibilidad multi-semilla: tres cabezales independientes con precisión prácticamente idéntica.
- Extracción de características visuales de propósito general (heredada del encoder DINOv3, que se obtiene por separado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Benchmarking de encoders visuales: usar la sonda como línea base fija para comparar variantes de DINOv3 u otros backbones bajo el mismo protocolo de sonda lineal congelada, garantizando comparaciones justas.
- Validación de pipelines de extracción de características: comprobar que las representaciones CLS extraídas de un encoder DINOv3 coinciden con las esperadas cargando los pesos de la sonda y verificando claves y formas contra task_config.json.
- Reproducción de resultados de investigación: replicar la fila de DINOv3 ViT-H+/16 de la Tabla Suplementaria 30 del paper *Revisiting Vision Model Baselines in the Deep Learning Era* con las tres semillas publicadas.
- Docencia y formación: ilustrar el concepto de sonda lineal congelada y la variabilidad entre semillas en un caso real con precisión top-1 de 86,31 %.
- Auditoría de modelos preentrenados: evaluar si un encoder DINOv3 modificado o destilado conserva la calidad de representación del original comparando su precisión con esta sonda de referencia.
- Selección de backbone para visión: estimar el techo de rendimiento de un clasificador lineal sobre DINOv3 ViT-H+/16 antes de invertir en fine-tuning completo o en cabezales más complejos.

## Benchmarks y rendimiento

| Semilla | Top-1 accuracy (%) en ImageNet-1K |
|---|---:|
| 0 | 86,31 |
| 1 | 86,30 |
| 2 | 86,30 |
| Media | 86,31 ± 0,00 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la sonda aislada; el coste dominante es el encoder DINOv3 ViT-H+/16, que debe cargarse por separado y cuyo tamaño en parámetros no se especifica en la información proporcionada.
- GPU recomendadas: no disponible; dependerá del encoder ViT-H+/16, típicamente GPUs de datacenter (A100, H100) para lotes grandes y GPUs consumer de gama alta para inferencia por imágenes.
- ¿Cabe en GPU consumer? La sonda lineal en sí es trivial; el encoder ViT-H+/16 probablemente requiere una GPU con VRAM suficiente, pero no se dispone de cifras concretas.
- Opciones de despliegue: carga directa de safetensors con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-H+/16 frozen-feature probes (este) | No disponible (solo cabeza lineal) | No aplica | 86,31 % top-1 en ImageNet-1K | DINOv3 License | Hugging Face (gatheluck) |
| Encoder base facebook/dinov3-vith16plus-pretrain-lvd1689m | No disponible en la información | No aplica | No disponible sin sonda | DINOv3 License | Hugging Face (Meta) |
| Otras sondas lineales de la familia DINOv3 | No disponible | No aplica | No disponible en la información | DINOv3 License | No disponible |

No se dispone de datos numéricos de modelos comparables alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica 1000 clases de ImageNet-1K; no es un modelo de propósito general ni generativo.
- Requiere obtener el encoder DINOv3 ViT-H+/16 por separado y cargar los pesos en los parámetros entrenables correspondientes, verificando claves y formas contra task_config.json.
- Solo se incluyen los parámetros de la tarea y la documentación; el repositorio no contiene el backbone.
- La licencia DINOv3 License (license: other) impone restricciones que deben revisarse antes de cualquier uso comercial; se incluye aviso de atribución (NOTICE).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de ImageNet.
- No se documentan sesgos concretos del clasificador ni del encoder subyacente en la información disponible.
- Las imágenes de validación deben ser ILSVRC 2012 adquiridas correctamente; el uso de otras imágenes invalida la comparación con las cifras publicadas.
- La variabilidad entre semillas es prácticamente nula (86,30-86,31 %), por lo que no debe interpretarse como una estimación robusta de incertidumbre en dominios distintos de ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vith16plus-imagenet1k-linear-probe
- Encoder base DINOv3 ViT-H+/16: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Recursos del proyecto y paper: https://gatheluck.github.io/VisionModelBaselines/
- ImageNet: https://www.image-net.org/
- Licencia DINOv3: https://huggingface.co/gatheluck/dinov3-vith16plus-imagenet1k-linear-probe/blob/main/LICENSE
- Atribución: https://huggingface.co/gatheluck/dinov3-vith16plus-imagenet1k-linear-probe/blob/main/NOTICE
