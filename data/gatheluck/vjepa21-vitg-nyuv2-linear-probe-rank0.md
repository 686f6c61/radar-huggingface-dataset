# gatheluck/vjepa21-vitg-nyuv2-linear-probe-rank0

## Resumen

V-JEPA 2.1 ViT-g/16 linear probe para NYU Depth V2 es un conjunto de pesos de sonda lineal (linear probe) entrenados sobre las características congeladas del codificador de visión V-JEPA 2.1 ViT-g/16, en su variante de 384 píxeles. Lo publica el equipo Vision Model Baselines del usuario gatheluck como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", una reevaluación sistemática de líneas base de modelos de visión bajo protocolos homogéneos. El modelo resuelve una tarea concreta: estimación de profundidad monocular sobre el conjunto de datos NYU Depth V2, evaluada mediante RMSE en metros.

No se trata de un modelo generativo ni de un modelo de lenguaje: es un artefacto de evaluación compuesto por únicamente dos tensores de parámetros de tarea, guardados a partir del rango 0 de una ejecución distribuida de ocho rangos. Su relevancia es metodológica: permite reproducir y auditar una línea base de profundidad sobre un codificador de vanguardia auto-supervisado, con métricas documentadas por semilla y verificación de exportación sobre imágenes reales.

El repositorio es de tamaño prácticamente nulo (0.0 GB) y no incluye el codificador, que debe obtenerse por separado desde el repositorio oficial de Meta. La licencia MIT cubre únicamente los readouts entrenados por el equipo y la documentación; el codificador y el conjunto de datos conservan sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre codificador ViT-g/16 de V-JEPA 2.1 (384 px); el artefacto contiene solo los parámetros de tarea |
| Parametros totales | No disponible (el repositorio contiene únicamente los parámetros de la sonda lineal, dos tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 224 × 224 píxeles en la evaluación de profundidad) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors de precisión nativa |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (solo readouts y documentación; el codificador y NYU Depth V2 mantienen sus propios términos) |
| Formato de pesos | safetensors (un archivo por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El codificador subyacente es V-JEPA 2.1 en configuración ViT-g/16 con entrada de 384 píxeles, un transformer de visión entrenado de forma auto-supervisada mediante predicción en el espacio latente (joint-embedding predictive architecture). Sobre sus características congeladas se entrena una sonda lineal para regresión de profundidad, es decir, una capa de salida que mapea las representaciones del codificador a valores de profundidad. No hay ajuste fino del codificador ni del backbone.

El entrenamiento de la sonda se realizó en una ejecución distribuida de ocho rangos, con tres semillas (0, 1 y 2). El archivo publicado corresponde a los parámetros de tarea guardados en el rango 0. La model card indica que la verificación de los archivos exportados se hizo comparando contra el modelo guardado del rango 0 en tres imágenes reales por semilla, con coincidencia exacta de todos los valores de profundidad a 224 × 224; no se ha realizado una evaluación completa de cada archivo exportado de forma aislada. El conjunto de datos de evaluación es NYU Depth V2 y el protocolo, tamaño de entrada, nombres de parámetros, formas de tensor y sumas de verificación se detallan en el archivo task_config.json del repositorio.

## Capacidades

- Estimación de profundidad monocular sobre imágenes RGB de interior, en el dominio de NYU Depth V2.
- Extracción de características visuales mediante el codificador V-JEPA 2.1 ViT-g/16 congelado (requiere descarga separada del checkpoint de Meta).
- Evaluación reproducible de líneas base: tres semillas con métricas originales documentadas.
- Verificación de integridad de los pesos exportados mediante sumas de verificación recogidas en task_config.json.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento explícito, visión generativa, audio ni ninguna otra modalidad.

## Casos de uso

- Reproducción de líneas base de profundidad: cargar el codificador V-JEPA 2.1 ViT-g/16 y superponer la sonda de una semilla concreta para replicar el RMSE documentado en NYU Depth V2 y contrastarlo con la métrica original de la ejecución distribuida.
- Auditoría metodológica de papers: comparar el protocolo de evaluación de esta línea base con otras recogidas en la colección "Revisiting Vision Model Baselines in the Deep Learning Era" para detectar diferencias de preprocesado, resolución o métricas.
- Punto de partida para ajuste de tareas densas: usar la sonda lineal como referencia mínima antes de entrenar cabezales más complejos (por ejemplo, decodificadores convolucionales) sobre las mismas características congeladas.
- Validación de codificadores auto-supervisados: medir cuánta información de profundidad es linealmente accesible desde las representaciones de V-JEPA 2.1, un indicador habitual de la calidad de las features.
- Integración en pipelines de investigación de robótica o navegación: estimación de profundidad aproximada en escenas de interior como componente de bajo coste, siempre que se acepte el error de ~0.77 m de RMSE y el dominio restringido de NYU Depth V2.
- Docencia y experimentos controlados: al ser un artefacto pequeño (dos tensores) con licencia MIT y verificación documentada, resulta adecuado para prácticas sobre evaluación de modelos de visión y sobre el efecto de la semilla en el rendimiento.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de la ejecución original distribuida para la tarea de profundidad en NYU Depth V2 (RMSE en metros, menor es mejor):

| Semilla | RMSE de profundidad (m) |
|---:|---:|
| 0 | 0.76496 |
| 1 | 0.75513 |
| 2 | 0.80883 |
| Media ± desviación típica muestral | 0.77631 ± 0.02859 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto en sí, que ocupa prácticamente nada; el coste real lo determina el codificador V-JEPA 2.1 ViT-g/16 a 384 px, que debe cargarse aparte.
- GPU recomendadas: no disponibles en la información proporcionada; el checkpoint ViT-g/16 de V-JEPA 2.1 es un modelo de gran tamaño y, en la práctica, requiere GPU de centro de datos para inferencia cómoda.
- Viabilidad en GPU de consumo: no confirmada en la información disponible; depende del codificador, no de la sonda.
- Opciones de despliegue: carga directa de safetensors con la librería safetensors y el código de referencia de V-JEPA 2.1 (repositorio facebookresearch/vjepa2). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (V-JEPA 2.1 ViT-g/16 linear probe, NYU Depth V2) | Sonda lineal sobre codificador congelado | Solo parámetros de tarea (2 tensores) | 224 × 224 px en evaluación | RMSE 0.77631 ± 0.02859 m (3 semillas) | MIT (readouts) | Hugging Face, requiere codificador aparte |
| Otras líneas base de la colección "Revisiting Vision Model Baselines in the Deep Learning Era" | Sondas lineales sobre distintos codificadores | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Colección de Hugging Face de gatheluck |
| Codificadores alternativos de profundidad monocular | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos numéricos de modelos comparables en la información proporcionada; la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: sin el checkpoint V-JEPA 2.1 ViT-g/16 (seleccionando el estado target_encoder) no produce ninguna predicción.
- Solo se ha verificado la exportación contra el modelo del rango 0 en tres imágenes por semilla; no se ha evaluado cada archivo exportado de forma completa y aislada, por lo que las métricas de la tabla corresponden a la ejecución distribuida original, no necesariamente al archivo individual.
- Dominio restringido: NYU Depth V2 son escenas de interior; el comportamiento fuera de ese dominio no está caracterizado.
- Error absoluto considerable: un RMSE medio de ~0.78 m limita su uso a aplicaciones tolerantes a imprecisión; no es adecuado para medición métrica de precisión.
- Variabilidad entre semillas apreciable (desviación típica muestral de ~0.029 m), relevante al comparar configuraciones.
- La licencia MIT cubre solo los readouts y la documentación; el codificador y el conjunto de datos tienen términos propios y deben obtenerse por separado, con posible restricción para uso comercial según esos términos.
- No hay información sobre sesgos, alucinación (no aplica a un regresor de profundidad) ni soporte multilingüe.
- El repositorio no incluye pipeline declarado ni demo; la integración requiere código propio sobre el repositorio de referencia de V-JEPA 2.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-nyuv2-linear-probe-rank0
- Proyecto "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Colección de checkpoints relacionados: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
- Repositorio oficial de V-JEPA 2.1 (checkpoints preentrenados): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Configuración de tarea del repositorio: task_config.json (incluido en el repositorio de Hugging Face)
- Pesos por semilla: weights/seed-0.safetensors, weights/seed-1.safetensors, weights/seed-2.safetensors (incluidos en el repositorio de Hugging Face)
- Licencia: LICENSE (incluida en el repositorio de Hugging Face)
- Atribución: NOTICE (incluido en el repositorio de Hugging Face)
