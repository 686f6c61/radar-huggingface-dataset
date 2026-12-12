# gatheluck/vjepa21-vitg-imagenet1k-linear-probe-rank0

## Resumen

V-JEPA 2.1 ViT-g/16 linear probe for ImageNet-1K es un conjunto de tres sondas lineales (linear probes) entrenadas sobre características congeladas del codificador de visión V-JEPA 2.1 ViT-g/16 a 384 píxeles, desarrollado por Meta. El modelo lo publica el equipo Vision Model Baselines del usuario gatheluck como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", un estudio de referencia sobre evaluación de modelos de visión en la era del aprendizaje profundo. No se trata de un modelo generativo ni de un codificador entrenado desde cero, sino de un readout de clasificación de 1.000 clases que se acopla a un backbone congelado.

El problema que resuelve es acotado pero relevante para la comunidad de evaluación: proporciona un punto de referencia reproducible de la calidad de las representaciones de V-JEPA 2.1 en clasificación de imágenes ImageNet-1K, con tres semillas independientes para medir la varianza del entrenamiento. La precisión Top-1 media reportada es de 57,61333 % ± 0,03208 sobre el conjunto de entrenamiento completo de ImageNet-1K, un valor que sirve para comparar arquitecturas de visión bajo un protocolo común.

Su relevancia actual es metodológica: facilita la comparación entre familias de modelos (ViT clásicos, modelos auto-supervisados, arquitecturas híbridas) bajo un mismo protocolo de sonda lineal. El repositorio es muy ligero (0,0 GB según Hugging Face) porque solo contiene los parámetros de la sonda, no el encoder, que debe descargarse por separado desde el repositorio oficial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre encoder V-JEPA 2.1 ViT-g/16 (384 px) congelado |
| Parametros totales | No disponible (la sonda contiene 2 tensores según el código de carga; el encoder ViT-g/16 se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (cubre las sondas y la documentación; el encoder y el dataset conservan sus propios términos) |
| Formato de pesos | safetensors (ficheros seed-0, seed-1, seed-2 en weights/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es V-JEPA 2.1, un modelo de visión auto-supervisado basado en predicción en el espacio latente (Joint-Embedding Predictive Architecture), con backbone ViT-g/16 a resolución de 384 píxeles. Sobre las características congeladas del `target_encoder` se entrena una sonda lineal de clasificación para las 1.000 clases de ImageNet-1K. El entrenamiento se realizó con el conjunto de entrenamiento completo de ImageNet-1K y se ejecutó en ocho rangos distribuidos; cada fichero publicado contiene los parámetros aprendidos guardados en el rango 0.

Se entrenaron tres semillas (0, 1 y 2) con precisión Top-1 de 57,64400 %, 57,61600 % y 57,58000 % respectivamente, con una media de 57,61333 % y desviación estándar muestral de 0,03208. La verificación de los ficheros exportados se hizo comparando los 1.000 logits de clase sobre tres imágenes reales por semilla contra el modelo guardado del rango 0, con coincidencia exacta en todas las imágenes. No se ha realizado una evaluación completa de cada fichero exportado de forma aislada, según advierte la propia model card. La configuración de la tarea (checksum del checkpoint, protocolo, tamaño de entrada, nombres y formas de tensores, checksums de ficheros) está en `task_config.json`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K mediante sonda lineal sobre características congeladas de V-JEPA 2.1 ViT-g/16.
- Extracción de representaciones visuales a través del encoder subyacente (obtenido por separado), útil como backbone para tareas descendentes.
- Reproducibilidad de referencia: tres semillas independientes permiten estimar la variabilidad del entrenamiento de la sonda.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la codificación visual.

## Casos de uso

- Evaluación comparativa de backbones de visión: usar la sonda como referencia fija para medir la calidad de las representaciones de V-JEPA 2.1 frente a otros encoders bajo el mismo protocolo de sonda lineal en ImageNet-1K.
- Reproducción de resultados del artículo "Revisiting Vision Model Baselines in the Deep Learning Era": cargar los ficheros de las tres semillas y verificar las métricas Top-1 reportadas en el contexto del estudio.
- Estudio de la varianza de entrenamiento: las tres semillas permiten analizar la estabilidad del readout lineal y su desviación estándar (0,03208 puntos porcentuales).
- Punto de partida para tareas descendentes: sustituir la cabeza de clasificación por una tarea específica (detección, segmentación, clasificación fine-grained) reutilizando el encoder congelado como extractor de características.
- Validación de pipelines de exportación distribuida: el flujo de verificación (comparación de logits sobre imágenes reales entre el rango 0 y el fichero exportado) sirve como plantilla para auditar checkpoints exportados de entrenamientos multi-rango.
- Docencia e investigación en representación visual: ejemplo mínimo y ligero (solo dos tensores por sonda) para ilustrar el paradigma de evaluación linear probe sobre modelos auto-supervisados.

## Benchmarks y rendimiento

| Semilla | Top-1 accuracy (%) en ImageNet-1K |
|---|---:|
| 0 | 57,64400 |
| 1 | 57,61600 |
| 2 | 57,58000 |
| Media ± desviación estándar muestral | 57,61333 ± 0,03208 |

Estos valores corresponden a las ejecuciones distribuidas originales, no a una evaluación completa de cada fichero exportado de forma aislada. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM estimada para la sonda: mínima (dos tensores de parámetros de clasificación; el repositorio ocupa 0,0 GB), pero requiere cargar el encoder V-JEPA 2.1 ViT-g/16 de forma separada, cuyo consumo depende del tamaño del backbone y de la resolución de entrada (384 px).
- GPU recomendadas: no disponibles de forma específica en la información proporcionada; el encoder ViT-g/16 a 384 px requiere previsiblemente GPU de gama alta (A100, H100 o similares) para inferencia por lotes, aunque no se aportan cifras concretas.
- Compatibilidad con GPU de consumo: no disponible; depende del encoder subyacente, no de la sonda.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` en PyTorch; el encoder se obtiene desde el repositorio oficial de Meta (facebookresearch/vjepa2). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 linear probe (este) | Sonda de 2 tensores sobre encoder ViT-g/16 | No aplica (visión, 384 px) | Top-1 57,61 % en ImageNet-1K | MIT (sonda); encoder con sus propios términos | Hugging Face (gatheluck) |
| Otras sondas lineales del mismo estudio | No disponible | No aplica | No disponible en la información proporcionada | MIT (según la colección) | Colección de Hugging Face del mismo autor |
| Encoders auto-supervisados comparables (p. ej. DINOv2, MAE) | No disponible | No aplica | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- La sonda no es un modelo autónomo: requiere descargar por separado el checkpoint V-JEPA 2.1 ViT-g/16 384 px de Meta y seleccionar el estado `target_encoder`.
- Solo se ha verificado la coincidencia de logits sobre tres imágenes reales por semilla; no se ha evaluado cada fichero exportado de forma completa e independiente.
- El rendimiento reportado (57,61 % Top-1) procede de ejecuciones distribuidas de ocho rangos, no de la inferencia aislada de los ficheros publicados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de malinterpretar las métricas si se confunden las cifras de la ejecución original con las de una evaluación independiente.
- Sesgos: los hereda del dataset ImageNet-1K y del encoder subyacente; no se documentan análisis de sesgo específicos.
- Limitaciones de idioma: no aplica (modelo puramente visual).
- Restricciones de licencia: la licencia MIT cubre únicamente las sondas y la documentación; el encoder y el dataset conservan sus propios términos, que deben revisarse por separado antes de un uso comercial.
- Para producción: no es un modelo desplegable de extremo a extremo sin el encoder; el uso comercial está condicionado por la licencia del backbone y del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-linear-probe-rank0
- Artículo del estudio: https://gatheluck.github.io/VisionModelBaselines/
- Checkpoints preentrenados de V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Colección de checkpoints relacionados: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
