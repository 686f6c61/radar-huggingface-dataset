# gatheluck/vjepa21-vitg-hmdb51-probes

## Resumen

V-JEPA 2.1 task readouts para HMDB51 split 1 es un conjunto de parámetros de tarea (readouts) entrenados por el equipo Vision Model Baselines sobre el codificador V-JEPA 2.1 ViT-g/16 de Meta. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de cabezas de clasificación lineal (LP, linear probe) y atencional (AP, attentive probe) que se acoplan a las características congeladas del codificador para la tarea de reconocimiento de acciones en vídeo. El repositorio publica únicamente los pesos de esas cabezas, no el codificador base.

El modelo se enmarca en el artículo *Revisiting Vision Model Baselines in the Deep Learning Era* y corresponde a la evaluación con características congeladas de la Figura 5. Sobre el split oficial 1 de HMDB51 (3.570 clips de entrenamiento y 1.530 de test), el readout LP alcanza un 42,68 % de top-1 y el AP un 78,82 %, ambos tras 50 épocas de entrenamiento con semilla 0. La entrada son clips de 16 fotogramas procesados por el codificador ViT-g/16 de 1B parámetros a 384 píxeles.

Su relevancia es metodológica: proporciona un punto de referencia reproducible y ligero (los pesos de las cabezas ocupan una fracción mínima del total) para comparar la calidad de las representaciones de V-JEPA 2.1 frente a otros modelos de visión en una tarea de vídeo estándar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los archivos de pesos son de pequeño tamaño o que aún no se han indexado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 (ViT-g/16, 1B) con cabezas LP (linear probe) y AP (attentive probe) sobre características congeladas |
| Parametros totales | No disponible para las cabezas; el codificador base V-JEPA 2.1 ViT-g/16 tiene 1B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 16 fotogramas por clip |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (solo para los readouts y la documentación del equipo; el modelo base y el dataset tienen términos separados) |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El codificador base es V-JEPA 2.1 ViT-g/16 a 384 píxeles, un modelo de visión por vídeo basado en predicción en el espacio latente (joint-embedding predictive architecture). El repositorio no incluye ese codificador: hay que obtenerlo por separado desde el repositorio oficial de Meta (`vjepa2_1_vitg_384.pt`, estado `target_encoder`). Sobre las características congeladas se entrenan dos readouts: un linear probe (LP) que aplica una capa lineal sobre los tokens de parche espaciotemporales ordenados, y un attentive probe (AP) que consume esos mismos tokens mediante atención.

El entrenamiento se realizó con semilla 0 durante 50 épocas sobre el split oficial 1 de HMDB51 (3.570 clips de entrenamiento, 1.530 de test), con clips de 16 fotogramas. Los archivos publicados contienen exclusivamente los parámetros de tarea inicializados y entrenados de forma independiente para LP y AP; se excluyen el codificador de Meta, el predictor y los probes downstream preentrenados. El autor indica que la reconstrucción de las salidas de tarea sobre tres ejemplos reales de evaluación por cabeza coincidió byte a byte con el modelo de entrenamiento original, aunque esa comprobación de exportación no reejecuta la puntuación completa. El archivo `task_config.json` documenta el checksum del codificador, la interfaz de características, nombres, formas y dtypes de los parámetros, y los checksums de los archivos.

## Capacidades

- Reconocimiento de acciones en vídeo sobre HMDB51: clasificación de clips de 16 fotogramas en las clases del dataset.
- Extracción de características congeladas: el codificador V-JEPA 2.1 ViT-g/16 proporciona representaciones espaciotemporales que los readouts consumen sin reentrenamiento.
- Evaluación lineal (LP): sonda lineal que mide la separabilidad de las características con una top-1 del 42,68 %.
- Evaluación atencional (AP): sonda con atención que alcanza una top-1 del 78,82 %, mostrando la ganancia de un readout más expresivo.
- Reproducibilidad de baselines: pesos con semilla fija y configuración documentada para comparaciones controladas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión para clasificación.

## Casos de uso

- Benchmark de representaciones de vídeo: usar los readouts LP y AP como referencia fija para comparar V-JEPA 2.1 con otros codificadores de visión en HMDB51, manteniendo constantes los datos y el protocolo de evaluación.
- Validación de pipelines de evaluación congelada: integrar `task_config.json` y los pesos en un harness que verifique checksums, formas y dtypes antes de puntuar, para garantizar que las comparaciones son reproducibles.
- Estudio de sondas de clasificación: comparar el rendimiento de una sonda lineal frente a una atencional sobre las mismas características para cuantificar cuánta información accionable contienen las representaciones del codificador.
- Investigación en reconocimiento de acciones: emplear el par codificador más readout como línea base en experimentos de acción en vídeo antes de probar fine-tuning completo o arquitecturas alternativas.
- Docencia y divulgación: ilustrar el paradigma de evaluación con características congeladas y la diferencia entre LP y AP con números concretos y pesos publicados.
- Auditoría de exportación de pesos: reutilizar el procedimiento de comprobación byte a byte descrito por el autor para validar exportaciones de parámetros de tarea en otros conjuntos de datos o cabezas.
- Reproducción de la Figura 5 del artículo: reconstruir los resultados de la evaluación congelada citada en *Revisiting Vision Model Baselines in the Deep Learning Era*.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre HMDB51 split 1 (top-1, 50 épocas, semilla 0):

| Readout | Top-1 accuracy (%) | Época | Pesos |
|---|---:|---:|---|
| LP (linear probe) | 42,68 | 50 | lp-seed-0.safetensors |
| AP (attentive probe) | 78,82 | 50 | ap-seed-0.safetensors |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (top-5, precisión por clase, mAP).

## Requisitos de hardware

- Los readouts publicados son cabezas de pequeño tamaño; su VRAM es despreciable frente al codificador.
- El coste real de inferencia lo determina el codificador V-JEPA 2.1 ViT-g/16 (1B parámetros) a 384 píxeles, que debe obtenerse por separado.
- VRAM estimada para el codificador: no disponible en la información proporcionada; dependerá de la precisión (fp32, fp16, bf16) y del tamaño de lote de clips.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del codificador (1B) es previsible que requiera GPU de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente memoria, pero no se confirma en la documentación.
- Opciones de despliegue: no disponibles; el flujo descrito implica cargar el codificador de Meta y acoplar los parámetros de tarea según `task_config.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros readouts, codificadores o baselines de la misma categoría sobre HMDB51.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el codificador V-JEPA 2.1 ViT-g/16 de Meta no se puede ejecutar; el repositorio solo contiene las cabezas de tarea.
- La licencia MIT cubre únicamente los readouts y la documentación del equipo; el modelo base y el dataset HMDB51 tienen términos de uso separados que deben respetarse.
- Los resultados corresponden a un único split (split 1) y a una única semilla (seed 0); no hay evidencia de robustez entre semillas o splits.
- La comprobación de exportación se limitó a tres ejemplos por cabeza y no reejecuta la puntuación completa, por lo que no garantiza una reproducción integral de las métricas.
- El rendimiento LP (42,68 %) es bajo en términos absolutos; el AP (78,82 %) es notablemente superior, lo que indica una fuerte dependencia del tipo de sonda.
- Modelo de visión sin capacidades de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de dominio; al ser un clasificador cerrado sobre clases de HMDB51, su uso en producción fuera de ese dominio no está validado.
- El repositorio registra 0 descargas y 0 likes, y un tamaño de 0,0 GB en el momento de la consulta; conviene verificar la disponibilidad real de los archivos de pesos antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-hmdb51-probes
- Proyecto y código del equipo: https://gatheluck.github.io/VisionModelBaselines/
- Codificador V-JEPA 2.1 de Meta (checkpoints preentrenados): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Configuración de tarea: task_config.json (en el repositorio)
- Pesos LP: weights/lp-seed-0.safetensors (en el repositorio)
- Pesos AP: weights/ap-seed-0.safetensors (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Atribuciones y fuentes: NOTICE (en el repositorio)
