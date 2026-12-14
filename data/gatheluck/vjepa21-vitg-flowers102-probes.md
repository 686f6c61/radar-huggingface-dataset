# gatheluck/vjepa21-vitg-flowers102-probes

## Resumen

V-JEPA 2.1 ViT-g/16 probes for Oxford Flowers 102 es un conjunto de dos cabezas de clasificación (probes) entrenadas sobre el codificador congelado V-JEPA 2.1 ViT-g/16 de Meta, publicado por el equipo Vision Model Baselines (cuenta gatheluck). No se trata de un modelo generativo ni de un modelo completo: son únicamente los parámetros de dos clasificadores ligeros que se acoplan a un encoder de visión congelado para resolver una tarea de clasificación de imágenes de flores en 102 clases.

El repositorio acompaña a la Figura 5 del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era* y proporciona dos variantes: una sonda lineal (LP, linear probe) con un 90,01 % de top-1 y una sonda atencional (AP, attentive probe) con un lector aprendido de 32 queries y anchura 512, que alcanza un 97,90 % de top-1. Ambas usan semilla 0 y 100 épocas de entrenamiento.

Su relevancia es metodológica: sirve como referencia reproducible para evaluar la calidad de las representaciones del encoder V-JEPA 2.1 en una tarea de clasificación fina, y permite comparar el rendimiento de una sonda lineal frente a una atencional sobre las mismas características congeladas. El repositorio no incluye el encoder, el predictor, los datos ni los splits; solo los pesos de las sondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación sobre encoder congelado V-JEPA 2.1 ViT-g/16 (transformer de visión); LP lineal y AP atencional con lector de 32 queries y anchura 512 |
| Parametros totales | No disponible (solo se publican los pesos de las sondas; el encoder ViT-g/16 se obtiene por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no especificada en la información disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | MIT, únicamente para los parámetros de las sondas; el encoder base y el dataset Oxford Flowers 102 tienen sus propios términos |
| Formato de pesos | safetensors (weights/lp-seed-0.safetensors y weights/ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El componente publicado son dos cabezas de clasificación sobre las características de un encoder V-JEPA 2.1 ViT-g/16 congelado. La sonda lineal (LP) es un clasificador lineal estándar. La sonda atencional (AP) incorpora un lector aprendido con 32 queries y anchura 512, que agrega las representaciones del encoder antes de la clasificación. Ambas se entrenaron con semilla 0 durante 100 épocas.

El entrenamiento se realizó sobre el dataset Oxford Flowers 102, con archivos de etiquetas y splits que coinciden con los checksums oficiales de Oxford. Los resultados reportados (90,01 % para LP y 97,90 % para AP) provienen de los ensayos adoptados en las Tablas Suplementarias 27 y 28 del trabajo asociado. Cada sonda exportada se validó comparando sus salidas con las del modelo original en tres imágenes reales de evaluación, aunque esta comprobación no recalcula las puntuaciones completas. El wrapper de evaluación de la sonda atencional no almacenó un pin de datos (evaluation_pin_matched=False), si bien el hash de pertenencia al conjunto de evaluación normalizado coincidió con el de la sonda lineal y los digests SHA-256 de etiquetas y splits coincidieron con los de Oxford.

## Capacidades

- Clasificación de imágenes de flores en 102 clases sobre características congeladas de V-JEPA 2.1 ViT-g/16.
- Dos variantes de sonda: lineal (LP) y atencional con lector de 32 queries (AP).
- Reproducción de la Figura 5 del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*.
- Carga de tensores por nombre exacto de parámetro, con configuración de tarea en task_config.json (identificador del modelo congelado, nombres, formas, tipos de datos y checksums SHA-256).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión generativa ni modo thinking; es exclusivamente un clasificador.

## Casos de uso

- Evaluación de representaciones de V-JEPA 2.1: usar las sondas como referencia para medir la calidad de las características del encoder ViT-g/16 en clasificación fina de 102 clases, comparando LP frente a AP.
- Reproducción de resultados académicos: cargar los pesos y la configuración de tarea para replicar las cifras de la Figura 5 y las Tablas Suplementarias 27 y 28 del trabajo asociado.
- Baseline en investigación de probing: emplear la sonda lineal como línea base mínima y la atencional como referencia superior al diseñar nuevas cabezas de clasificación sobre encoders congelados.
- Comparación de estrategias de agregación: cuantificar la ganancia de un lector atencional de 32 queries frente a una capa lineal sobre las mismas características (97,90 % frente a 90,01 % de top-1).
- Validación de pipelines de extracción de características: integrar las sondas en un flujo que obtenga primero las características del encoder congelado y verificar la coherencia de las salidas con los checksums de task_config.json.
- Docencia y experimentación con modelos de visión: demostrar el paradigma de evaluación linear probing y attentive probing sobre un encoder de vanguardia sin necesidad de reentrenar el backbone.

## Benchmarks y rendimiento

| Sonda | Top-1 accuracy (%) | Semilla | Épocas |
|---|---:|---:|---:|
| LP (linear probe) | 90,01 | 0 | 100 |
| AP (attentive probe) | 97,90 | 0 | 100 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (top-5, precisión por clase, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del encoder V-JEPA 2.1 ViT-g/16, que debe obtenerse por separado y no se incluye en el repositorio.
- GPU recomendadas: no disponible; el coste dominante es la inferencia del encoder ViT-g/16 congelado, no las sondas, que son ligeras.
- Compatibilidad con GPU de consumo: no determinada en la información disponible; las sondas en sí son pequeñas, pero el encoder ViT-g/16 condiciona los requisitos.
- Opciones de despliegue: no se especifican en la model card; el uso previsto es mediante el repositorio Vision Model Baselines y la carga de tensores por nombre de parámetro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 probes (este) | Sondas LP/AP sobre encoder congelado | No disponible (solo sondas) | No aplica | 90,01 % (LP) / 97,90 % (AP) top-1 en Flowers 102 | MIT (solo sondas) | Hugging Face |
| Otras sondas del mismo equipo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El repositorio no incluye el encoder, el lector preentrenado, el predictor, el código upstream, el estado del optimizador, imágenes, etiquetas ni archivos de splits; es necesario obtenerlos por separado.
- La licencia MIT se aplica únicamente a los parámetros de las sondas entrenadas de forma independiente; no cubre el modelo base ni el dataset.
- Es obligatorio seguir los términos específicos de los checkpoints de Meta al obtener o usar el encoder congelado V-JEPA 2.1.
- El dataset Oxford Flowers 102 debe obtenerse por separado bajo sus propios términos y citarse el trabajo original de Nilsback y Zisserman (ICVGIP, 2008).
- El archivo de imágenes no se verificó de forma independiente en su totalidad; solo se comprobaron los checksums de etiquetas y splits.
- El wrapper de evaluación de la sonda atencional no almacenó un pin de datos (evaluation_pin_matched=False); la coincidencia con un pin de evaluación original de AP no queda establecida.
- La validación de las sondas exportadas se limitó a tres imágenes reales de evaluación; no se recalcularon las puntuaciones completas.
- No se verificaron de forma independiente los términos adicionales de adquisición de los datos de entrenamiento originales.
- No apto para generación de texto, agentes, tool calling ni tareas multilingües; su alcance es exclusivamente la clasificación de imágenes en 102 clases de flores.
- Riesgo de sobreajuste al dominio específico del dataset y de degradación fuera de la distribución de Oxford Flowers 102.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-flowers102-probes
- Pesos LP: https://huggingface.co/gatheluck/vjepa21-vitg-flowers102-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/vjepa21-vitg-flowers102-probes/blob/main/weights/ap-seed-0.safetensors
- Configuración de tarea: https://huggingface.co/gatheluck/vjepa21-vitg-flowers102-probes/blob/main/task_config.json
- Licencia: https://huggingface.co/gatheluck/vjepa21-vitg-flowers102-probes/blob/main/LICENSE
- Paper V-JEPA 2.1: https://arxiv.org/abs/2603.14482
- Repositorio Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Figura 5 del trabajo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Checkpoints V-JEPA 2.1 de Meta: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Dataset Oxford Flowers 102: https://www.robots.ox.ac.uk/~vgg/data/flowers/102/
