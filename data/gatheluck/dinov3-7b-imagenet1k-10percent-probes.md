# gatheluck/dinov3-7b-imagenet1k-10percent-probes

## Resumen

DINOv3-7B probes trained on the ImageNet-1K 10% subset es un repositorio de artefactos de evaluación publicado por gatheluck. No contiene un modelo de lenguaje ni un backbone completo, sino los dos cabezales de clasificación (probes) entrenados sobre el backbone congelado facebook/dinov3-vit7b16-pretrain-lvd1689m para la tarea de clasificación de ImageNet-1K empleando únicamente el 10 % de los datos de entrenamiento. Forma parte del estudio "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es reestablecer líneas base comparables para modelos de visión en la era del deep learning a gran escala.

El interés del artefacto es metodológico: permite reproducir exactamente las cifras de la Figura 5 del estudio y sirve como referencia para quien quiera evaluar la calidad de las representaciones de DINOv3-7B bajo un régimen de datos reducido (128.116 imágenes de entrenamiento, 50.000 de validación). Se incluyen dos variantes de sonda: una lineal (LP) sobre la característica CLS final normalizada en L2, con un top-1 del 84,71 %, y una atencional (AP) con un lector de cross-attention de 32 consultas sobre los tokens de parche, con un top-1 del 83,33 %.

El repositorio tiene un tamaño de 0,0 GB (solo pesos de los cabezales) y no incluye el backbone, las imágenes ni el estado del optimizador, que deben obtenerse por separado. La licencia es la DINOv3 License, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT-7B (DINOv3, facebook/dinov3-vit7b16-pretrain-lvd1689m) congelado + cabezal lineal o lector de cross-attention de 32 consultas |
| Parametros totales | No disponible (solo se distribuyen los pesos de los probes; el backbone se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | No disponible (los probes se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de 7B parámetros (ViT-7B/16, parches de 16×16) preentrenado por Meta con el método DINOv3 sobre el dataset LVD-1689M. En este repositorio el backbone permanece congelado y solo se entrenan los readouts. La sonda lineal aplica una cabeza de 1.000 clases sobre la representación CLS final normalizada en L2. La sonda atencional proyecta los tokens de parche (excluyendo CLS y los cuatro tokens de registro) a anchura 512, aplica un lector de cross-attention con 32 consultas y promedia las 32 salidas antes de la clasificación.

Ambos probes se entrenaron con semilla 0 durante 100 épocas (50.000 pasos de optimizador para LP y 50.100 para AP) sobre un split de entrenamiento de 128.116 imágenes de ImageNet-1K (el 10 % del conjunto). La evaluación original usó 50.000 imágenes de validación con un proceso por ejecución. No se especifican en la información disponible detalles sobre el optimizador, la tasa de aprendizaje ni aumentos de datos. La verificación de exportación comparó cada modelo completo original con el probe exportado sobre el backbone congelado en tres imágenes de validación, con coincidencia exacta de los 3.000 logits por probe.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante sonda lineal sobre la característica CLS.
- Clasificación de imágenes mediante sonda atencional con lector de cross-attention de 32 consultas sobre tokens de parche.
- Extracción de representaciones visuales del backbone DINOv3-7B (uso como feature extractor congelado).
- Evaluación reproducible de la calidad de representaciones bajo régimen de pocos datos (10 % de ImageNet-1K).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la codificación de imagen.

## Casos de uso

- Reproducción de resultados del estudio: cargar los probes con `safetensors.torch.load_file` sobre el backbone congelado para replicar el top-1 del 84,71 % (LP) y 83,33 % (AP) reportado en la Figura 5.
- Línea base para evaluación de representaciones: usar estos probes como referencia fija al comparar otros backbones o métodos de adaptación con el mismo split de 128.116 imágenes.
- Selección de backbone en pipelines de visión: medir con una sonda lineal barata si DINOv3-7B supera a alternativas en una tarea de clasificación antes de comprometerse con un fine-tuning completo.
- Estudio de readouts: comparar empíricamente sonda lineal frente a sonda atencional sobre las mismas características congeladas, con diferencias de 1,38 puntos de top-1.
- Investigación en aprendizaje con pocos datos: analizar cuánta calidad de representación se conserva cuando solo se dispone del 10 % de los datos de una tarea estándar.
- Validación de pipelines de exportación: usar los checksums SHA-256 y el `task_config.json` para verificar la integridad de pesos en entornos de producción o CI.
- Docencia y divulgación: ilustrar la diferencia entre evaluación linear probe y attentive probe con artefactos pequeños y reproducibles.

## Benchmarks y rendimiento

| Probe | Readout | Validación top-1 (%) |
|---|---|---:|
| Linear (LP) | Cabeza lineal de 1.000 clases sobre CLS final normalizado en L2 | 84,71 |
| Attentive (AP) | Cross-attention de 32 consultas sobre tokens de parche + cabeza de 1.000 clases | 83,33 |

Datos correspondientes al split de validación original de 50.000 imágenes de ImageNet-1K, con entrenamiento sobre el 10 % de los datos (128.116 imágenes). No se han publicado en la información disponible resultados comparativos con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone DINOv3-7B, que debe cargarse aparte y no se distribuye aquí.
- GPU recomendadas: no disponible. El backbone de 7B parámetros en fp16 requiere del orden de decenas de GB de VRAM, lo que en la práctica exige A100/H100 o GPUs de 80 GB; esta estimación es orientativa y no procede de la model card.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; un ViT de 7B difícilmente cabe en GPUs de consumo sin cuantización, y no se documentan recetas de cuantización para este repositorio.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` y `load_state_dict(..., strict=True)` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B + probes (este repo) | Backbone 7B + probes | No aplica | 84,71 (LP) / 83,33 (AP) con 10 % de datos | DINOv3 License | Hugging Face (probes); backbone aparte |
| DINOv3-7B backbone original (facebook/dinov3-vit7b16-pretrain-lvd1689m) | 7B | No aplica | No disponible en esta información | DINOv3 License | Hugging Face |
| Otras sondas lineales sobre ViT de gran escala | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de modelos comparables bajo el mismo protocolo de evaluación (10 % de ImageNet-1K), por lo que la comparativa cuantitativa queda limitada a las dos variantes de sonda de este repositorio.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el backbone facebook/dinov3-vit7b16-pretrain-lvd1689m los pesos no son utilizables.
- Solo cubre clasificación de ImageNet-1K; no generaliza a otras tareas sin reentrenar los readouts.
- Entrenado con el 10 % de ImageNet-1K (128.116 imágenes), por lo que las cifras no son comparables con las de modelos entrenados con el conjunto completo.
- Los resultados de validación provienen de las evaluaciones originales; no se conservó el hash del checkpoint en el momento de la evaluación, según la model card.
- Licencia DINOv3: es necesario revisar los términos antes de cualquier uso comercial; el uso de Meta DINOv3 se reconoce en el fichero NOTICE.
- No se documentan sesgos específicos, pero al derivar de ImageNet-1K hereda las limitaciones de cobertura y anotación de ese dataset.
- Riesgo de alucinación no aplica (no genera texto); el riesgo relevante es la sobreconfianza en clases fuera de las 1.000 categorías de ImageNet.
- Sin soporte multilingüe ni de texto: no debe emplearse en pipelines de NLP.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-10percent-probes
- Backbone base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revisión concreta del backbone citada en la model card: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Estudio "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Pesos de la sonda lineal: ./weights/lp-seed-0.safetensors (dentro del repositorio)
- Pesos de la sonda atencional: ./weights/ap-seed-0.safetensors (dentro del repositorio)
- Configuración de tarea y checksums: ./task_config.json (dentro del repositorio)
- Licencia: ./LICENSE (dentro del repositorio)
- Aviso de atribución: ./NOTICE (dentro del repositorio)
