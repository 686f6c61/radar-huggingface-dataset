# gatheluck/vjepa21-vitg-cifar100-probes

## Resumen

V-JEPA 2.1 ViT-g/16 probes for CIFAR-100 es un repositorio de pesos que contiene dos cabezas de clasificación (probes) entrenadas sobre el encoder congelado V-JEPA 2.1 ViT-g/16 de Meta, aplicadas a la tarea de clasificación de imágenes CIFAR-100. Lo desarrolla el equipo Vision Model Baselines (cuenta `gatheluck`) como material reproducible para la figura 5 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*. No se trata de un modelo generativo ni de un encoder completo: únicamente se distribuyen los parámetros de las dos cabezas de clasificación.

La relevancia del artefacto es metodológica: sirve como referencia de baseline para comparar técnicas de evaluación de encoders visuales congelados. Se publican dos variantes: un linear probe (LP) con 82,00 % de top-1 en CIFAR-100 y un attentive probe (AP) con un reader aprendido de 32 queries y anchura 512, que alcanza 89,40 % de top-1. Ambos se entrenaron con semilla 0 y 100 épocas.

El repositorio no incluye el encoder, el reader preentrenado, el predictor, el código de entrenamiento ni los datos. El tamaño del repo es de 0,0 GB según Hugging Face, lo que es coherente con un conjunto de pesos de dos cabezas de clasificación ligeras. La licencia MIT se aplica exclusivamente a los parámetros de los probes entrenados de forma independiente por el equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder V-JEPA 2.1 ViT-g/16 congelado + cabeza de clasificación (linear probe o attentive probe con reader de 32 queries y anchura 512) |
| Parametros totales | no disponible (solo se distribuyen los pesos de los probes; el encoder no se incluye) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, no lingüística) |
| Licencia | MIT, aplicable solo a los parámetros de los probes; el encoder base y CIFAR-100 tienen sus propios términos |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El componente central es el encoder V-JEPA 2.1 ViT-g/16 de Meta, un transformer de visión de tipo ViT con parche de 16x16 y variante gigante, utilizado en modo congelado. Sobre sus representaciones se entrenan dos cabezas: un linear probe (LP), que aplica una capa lineal sobre las características del encoder, y un attentive probe (AP), que incorpora un reader aprendido con 32 queries y anchura 512 para agregar la información de los tokens antes de la clasificación.

El entrenamiento se realizó con semilla 0 y 100 épocas. Las puntuaciones reportadas (82,00 % para LP y 89,40 % para AP) provienen de los ensayos adoptados en las tablas suplementarias 27 y 28 del artículo. El autor indica que cada probe exportado reprodujo las salidas del modelo original sobre tres imágenes de evaluación reales, pero que esta comprobación no recalculó las puntuaciones completas. El archivo `task_config.json` documenta el identificador del modelo congelado, los nombres de parámetros, formas, tipos de datos y sumas de verificación SHA-256. No se especifica el volumen de datos de entrenamiento más allá del conjunto CIFAR-100 ni si hubo etapas de RLHF o DPO (no aplicables en este contexto).

## Capacidades

- Clasificación de imágenes en 100 clases sobre CIFAR-100 mediante probes lineales o atencionales.
- Extracción de características visuales a través del encoder V-JEPA 2.1 ViT-g/16 congelado (requerido externamente).
- Evaluación de baselines de representación visual: permite comparar LP frente a AP sobre el mismo encoder.
- Reproducibilidad verificable: configuración de tarea con nombres de parámetros, formas, dtypes y checksums SHA-256.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye capacidades de visión generativa, audio ni modo thinking.

## Casos de uso

- Evaluación de encoders visuales congelados: cargar el encoder V-JEPA 2.1 ViT-g/16 y aplicar el probe LP o AP para obtener una referencia de top-1 en CIFAR-100 y comparar con otras representaciones.
- Reproducción de resultados académicos: replicar la figura 5 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era* usando los pesos exportados y la configuración de tarea incluida.
- Estudio comparativo de cabezas de clasificación: medir la ganancia de un attentive probe (32 queries, anchura 512) frente a un linear probe sobre las mismas características, con una diferencia observada de 7,4 puntos de top-1.
- Docencia e investigación en representaciones auto-supervisadas: usar los probes como ejemplo mínimo de adaptación de un encoder congelado a una tarea downstream de 100 clases.
- Verificación de pipelines de carga de pesos: emplear `task_config.json` y los checksums SHA-256 para validar la integridad y el mapeo exacto de parámetros en entornos de investigación.
- Baseline en experimentos de transferencia: comparar nuevas técnicas de probing contra los valores de referencia publicados (82,00 % LP, 89,40 % AP) bajo el mismo protocolo de semilla y épocas.

## Benchmarks y rendimiento

| Probe | Top-1 accuracy (%) en CIFAR-100 | Configuración |
|---|---:|---|
| LP (linear probe) | 82,00 | semilla 0, 100 épocas |
| AP (attentive probe) | 89,40 | semilla 0, 100 épocas, reader de 32 queries y anchura 512 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del encoder V-JEPA 2.1 ViT-g/16, que no se incluye en el repositorio y debe obtenerse por separado.
- GPU recomendadas: no disponible en la información proporcionada. El tamaño del encoder ViT-g condiciona los requisitos; los probes en sí son ligeros.
- Compatibilidad con GPU de consumo: no disponible; depende del encoder base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este artefacto). El uso previsto es mediante el repositorio Vision Model Baselines y carga directa de tensores safetensors por nombre de parámetro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 probes (este repo) | solo probes; encoder no incluido | no aplica | 82,00 % LP / 89,40 % AP top-1 en CIFAR-100 | MIT (solo probes) | Hugging Face |
| Encoder V-JEPA 2.1 ViT-g/16 (Meta) | no disponible | no aplica | no disponible | términos específicos de Meta | checkpoint separado |
| Otros baselines de visión | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos numéricos de modelos alternativos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene el encoder, el reader preentrenado, el predictor, el código upstream, el estado del optimizador, imágenes, etiquetas ni archivos de partición; es imprescindible obtener el encoder V-JEPA 2.1 ViT-g/16 por separado.
- La licencia MIT cubre únicamente los parámetros de los probes entrenados de forma independiente; no se aplica al modelo base ni al dataset CIFAR-100, que tienen sus propios términos.
- Las puntuaciones reportadas provienen de los ensayos adoptados en las tablas suplementarias del artículo; la verificación de equivalencia se limitó a tres imágenes de evaluación y no recalculó las métricas completas.
- No se ha establecido de forma independiente la equivalencia exacta de los archivos de entrenamiento con la distribución original, ni se han verificado los términos de adquisición de los datos originales.
- El artefacto es específico de CIFAR-100 (100 clases) y no es generalizable a otras tareas sin reentrenar las cabezas.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo lingüístico ni generativo.
- Uso comercial: permitido para los probes bajo MIT, pero sujeto a los términos del encoder de Meta y de CIFAR-100.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-cifar100-probes
- Pesos LP: https://huggingface.co/gatheluck/vjepa21-vitg-cifar100-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/vjepa21-vitg-cifar100-probes/blob/main/weights/ap-seed-0.safetensors
- Configuración de tarea: https://huggingface.co/gatheluck/vjepa21-vitg-cifar100-probes/blob/main/task_config.json
- Licencia: https://huggingface.co/gatheluck/vjepa21-vitg-cifar100-probes/blob/main/LICENSE
- Artículo: https://arxiv.org/abs/2603.14482
- Figura 5 del artículo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Checkpoints V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Dataset CIFAR-100: https://www.cs.toronto.edu/~kriz/cifar.html
