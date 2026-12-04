# gatheluck/siglip2-giant-imagenet1k-attentive-probe

## Resumen

Los *attentive probes* de SigLIP 2 Giant ImageNet-1K son tres cabezas de clasificación (lector atencional más clasificador lineal de 1.000 clases) entrenadas sobre el codificador visual congelado de `google/siglip2-giant-opt-patch16-384`. No se trata de un modelo generativo ni de un clasificador completo autónomo: son módulos de sondeo (*probing*) que se acoplan a los tokens visuales que emite el ViT de SigLIP 2 para evaluar la calidad de sus representaciones en la tarea de clasificación de ImageNet-1K. Los desarrolla el equipo Vision Model Baselines (autor `gatheluck`) como material reproducible del experimento de la Figura 3 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*.

El interés práctico es acotado pero claro: sirven como referencia reproducible de hasta qué punto un backbone visual congelado de última generación resuelve ImageNet-1K sin reentrenar el codificador, y permiten a otros grupos replicar exactamente la línea base (tres semillas, top-1 entre 87,332 % y 87,396 %). El repositorio pesa unos 0,1 GB y solo contiene los pesos de los *probes*, no el modelo base.

Es relevante ahora porque el proyecto publica pesos, protocolo y comprobaciones de integridad (recargas independientes idénticas, coincidencia bit a bit de logits), algo poco habitual en artefactos de *probing*. La licencia es MIT para los *probes*; el SigLIP 2 base se distribuye aparte bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector atencional (attentive probe) + cabeza lineal de 1.000 clases sobre tokens visuales de un ViT congelado (SigLIP 2 Giant, patch16, 384) |
| Parametros totales | No disponible (repo de 0,1 GB; el backbone no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (vision; entrada 224 px tras recorte central, borde corto redimensionado a 256 con bicubica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (clasificacion de imagenes en ImageNet-1K, etiquetas en ingles) |
| Licencia | MIT para los probes; el base SigLIP 2 es Apache-2.0 |
| Formato de pesos | safetensors (`weights/seed-0.safetensors`, `seed-1`, `seed-2`) |

## Arquitectura y entrenamiento

El componente entrenado es un *attentive reader* que opera sobre la secuencia de tokens visuales del ViT de SigLIP 2 Giant, seguido de una cabeza de clasificación de 1.000 clases. El backbone permanece congelado; solo se entrenan lector y cabeza. El preprocesado fijado es: redimensionar el borde corto a 256 píxeles con interpolación bicúbica y recorte central a 224 píxeles, lo que implica que se usa una resolución de entrada distinta de los 384 píxeles nativos del checkpoint base.

El entrenamiento se ejecutó con DistributedDataParallel durante 100 épocas, guardando el checkpoint final en el rango 0 y evaluando las 50.000 imágenes de validación de ImageNet-1K también en el rango 0. Se publican tres semillas (0, 1, 2). El protocolo de inicialización del lector y la cabeza está descrito en `BASIC5_ATTENTIVE_v1.md` del repositorio del proyecto. Como garantía de reproducibilidad, el autor verifica que las recargas independientes reproducen exactamente los tensores y que, para cada semilla, dos instancias nativas (una desde el checkpoint de entrenamiento y otra con el probe publicado) generan los mismos 1.000 logits en tres imágenes de validación de clases distintas, cubriendo nueve pares imagen-semilla.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K (ILSVRC 2012).
- Extracción de una representación agregada por atención sobre los tokens visuales del backbone congelado.
- Reproducción exacta de la línea base: tres semillas con pesos, checksums y procedencia registrados en `task_config.json`.
- Verificación de integridad de pesos mediante recarga estricta (`strict=True`) de los módulos `reader` y `head`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni modalidades adicionales (audio, vídeo, texto).
- No incluye capacidades multilingües: las etiquetas de salida son las clases inglesas de ImageNet-1K.

## Casos de uso

- Evaluación de backbones visuales: medir con un protocolo fijo cuánto rinde SigLIP 2 Giant congelado en ImageNet-1K (top-1 ~87,3-87,4 %) para compararlo con otros encoders bajo las mismas condiciones.
- Reproducción de líneas base en investigación: replicar la Figura 3 del artículo con las tres semillas publicadas y comprobar la variabilidad entre semillas (0,064 puntos porcentuales de rango).
- Docencia y formación: ejemplo mínimo de *probing* con backbone congelado, con código de carga estricta y checksums para enseñar buenas prácticas de reproducibilidad.
- Auditoría de artefactos: usar `task_config.json` y las comprobaciones de logits como referencia de cómo certificar que unos pesos publicados corresponden al entrenamiento declarado.
- Punto de partida para *fine-tuning* ligero: sustituir o reentrenar el lector y la cabeza sobre otros conjuntos de clases manteniendo el backbone congelado, útil cuando el presupuesto de cómputo es limitado.
- Filtrado y etiquetado automático a escala moderada: clasificar imágenes en categorías genéricas de ImageNet como paso previo de curación de datasets, asumiendo que requiere cargar aparte el SigLIP 2 base.

## Benchmarks y rendimiento

| Semilla | Top-1 en validación ImageNet-1K (%) |
|---|---:|
| 0 | 87,332 |
| 1 | 87,396 |
| 2 | 87,360 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (top-5, throughput, latencia).

## Requisitos de hardware

- El repo de *probes* ocupa 0,1 GB, pero la inferencia exige cargar el SigLIP 2 Giant base (`google/siglip2-giant-opt-patch16-384`, revisión fijada `1c8015dd...`), cuyo peso no se detalla en la información disponible.
- VRAM estimada: no disponible con precisión; al ser un ViT de escala *giant* con entrada de 224 px, se recomienda GPU de datacenter (A100 40/80 GB, H100) para FP32/FP16 sin cuantización; en consumer GPU solo cabría con cuantización o *offloading*, no documentados.
- Opciones de despliegue: no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama (no aplican a un clasificador de este tipo); el uso previsto es código PyTorch con `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Top-1 ImageNet-1K | Licencia |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-imagenet1k-attentive-probe | Probe sobre ViT congelado | No disponible | 224 px (recorte) | 87,33-87,40 % | MIT (probes) |
| google/siglip2-giant-opt-patch16-384 | Backbone vision-lenguaje | No disponible en la informacion | 384 px nativo | No disponible en la informacion | Apache-2.0 |
| Otras alternativas (p. ej. probes sobre DINOv2, CLIP) | Probe sobre ViT congelado | No disponible | Variable | No disponible en la informacion | Variable |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el SigLIP 2 Giant base en la revisión fijada no funciona, y ese base se distribuye por separado bajo otra licencia (Apache-2.0).
- El preprocesado es obligatorio y específico (borde corto a 256 bicúbico, recorte central a 224); desviarse de él invalida las cifras reportadas y probablemente degrada la precisión.
- Solo cubre las 1.000 clases de ImageNet-1K; no generaliza a vocabularios abiertos ni a tareas de detección o segmentación.
- Riesgo de sesgo heredado del backbone y del dataset ImageNet: desequilibrios de clase, sesgos geográficos y culturales en las imágenes de entrenamiento.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de clasificaciones erróneas con alta confianza en clases visualmente próximas.
- Sin datos publicados de robustez ante distribuciones desplazadas, imágenes adversariales o dominios distintos de ImageNet.
- Uso comercial permitido por MIT en los probes, con la obligación de respetar la licencia del base y las atribuciones de ImageNet (Deng et al., CVPR 2009; Russakovsky et al., IJCV 2015) indicadas en `NOTICE`.
- Cero descargas y cero *likes* en el momento de la consulta: artefacto de investigación sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-imagenet1k-attentive-probe
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto de investigación: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo del experimento: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_ATTENTIVE_v1.md
- Descarga de ILSVRC 2012: https://www.image-net.org/challenges/LSVRC/2012/2012-downloads.php
