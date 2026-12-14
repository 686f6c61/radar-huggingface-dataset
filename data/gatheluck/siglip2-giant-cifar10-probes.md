# gatheluck/siglip2-giant-cifar10-probes

## Resumen

Este repositorio contiene dos cabezas de clasificación (probes) entrenadas sobre el encoder congelado SigLIP 2 Giant de Google, para la tarea de clasificación de imágenes del conjunto CIFAR-10. No es un modelo completo ni un checkpoint autónomo: son únicamente los parámetros de dos clasificadores ligeros (un linear probe y un attentive probe) que se cargan sobre el encoder original, que debe obtenerse por separado. Lo publica el equipo Vision Model Baselines (cuenta `gatheluck`) como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para su Figura 5 y las tablas suplementarias 27 y 28.

El interés es fundamentalmente metodológico: sirve como referencia de rendimiento de un encoder de visión de gran tamaño (variante Giant de SigLIP 2, con parches de 16x16 y resolución de 384) cuando se le aplican sondas de clasificación estándar sobre un dataset pequeño y clásico como CIFAR-10. Los resultados reportados son 97,80 % de top-1 con la sonda lineal y 98,65 % con la sonda atencional, ambos con semilla 0 y 100 épocas.

El repositorio es de tamaño prácticamente nulo (0,0 GB) y no incluye el encoder, el lector preentrenado, el predictor, el código upstream, el estado del optimizador, las imágenes, las etiquetas ni los ficheros de partición. La licencia MIT cubre solo los parámetros de las sondas entrenadas de forma independiente por el equipo; el modelo base SigLIP 2 Giant se distribuye bajo Apache-2.0 y CIFAR-10 tiene sus propios términos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación (linear probe y attentive probe) sobre encoder SigLIP 2 Giant congelado |
| Parametros totales | No disponible (el repositorio solo contiene los pesos de las sondas; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; el encoder base usa parches de 16x16 a 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje en este repositorio) |
| Licencia | MIT (solo para los parámetros de las sondas; el modelo base es Apache-2.0 y CIFAR-10 tiene sus propios términos) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

Las sondas se entrenan sobre el encoder SigLIP 2 Giant congelado, identificado en la model card como `google/siglip2-giant-opt-patch16-384` (variante Giant, parches de 16x16, resolución de entrada de 384 px). La sonda lineal (LP) es un clasificador lineal estándar sobre las características del encoder. La sonda atencional (AP) añade un lector aprendido con 32 queries de anchura 512, que agrega las representaciones de los tokens antes de la clasificación. Ambas se entrenaron con semilla 0 durante 100 épocas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de CIFAR-10, ni si hubo RLHF/DPO (no aplica en un clasificador de visión). La model card indica que las puntuaciones provienen de los ensayos adoptados en las tablas suplementarias 27 y 28, y que cada sonda exportada se verificó contra las salidas del modelo original en tres imágenes de evaluación reales, sin recalcular las puntuaciones completas. El fichero `task_config.json` documenta el identificador del modelo congelado, los nombres de parámetros, las formas, los tipos de datos y los checksums SHA-256.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10) mediante sonda lineal o sonda atencional sobre características de SigLIP 2 Giant.
- Extracción de representaciones visuales a través del encoder base congelado (requiere obtenerlo por separado).
- Sonda atencional con lector de 32 queries y anchura 512 para agregación de tokens.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la codificación visual del encoder base.
- Reproducibilidad verificada parcialmente: coincidencia de salidas en tres imágenes de evaluación, sin recálculo completo de las métricas.

## Casos de uso

- Referencia de baseline en investigación de visión: usar las sondas publicadas como punto de comparación reproducible para evaluar encoders de visión de gran tamaño sobre CIFAR-10, siguiendo la configuración del artículo.
- Validación de pipelines de evaluación: comprobar que una implementación propia de linear probe o attentive probe reproduce las precisiones reportadas (97,80 % y 98,65 %) antes de escalar a otros datasets.
- Estudio de sondas de clasificación: comparar el rendimiento de una sonda lineal frente a una atencional con lector de 32 queries sobre las mismas características congeladas.
- Docencia y experimentación: ilustrar el concepto de probing sobre encoders congelados con un caso concreto y métricas publicadas.
- Auditoría de reproducibilidad: contrastar los checksums SHA-256 y las formas de `task_config.json` con los tensores cargados para verificar la integridad de la exportación.
- Punto de partida para fine-tuning ligero: reutilizar la estructura de sonda como inicialización en experimentos de clasificación sobre datasets pequeños, siempre que se respeten los términos del encoder base y del dataset.

## Benchmarks y rendimiento

| Sonda | Top-1 accuracy (%) | Fichero |
|---|---:|---|
| LP (linear probe) | 97,80 | `weights/lp-seed-0.safetensors` |
| AP (attentive probe) | 98,65 | `weights/ap-seed-0.safetensors` |

Resultados sobre CIFAR-10 con semilla 0 y 100 épocas, según las tablas suplementarias 27 y 28 del artículo. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un clasificador de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del encoder SigLIP 2 Giant, que se obtiene por separado; las sondas en sí son ligeras (lineal y atencional con 32 queries de anchura 512).
- GPU recomendadas: no disponible. El requisito dominante es el del encoder base, no el de las sondas.
- ¿Cabe en GPU de consumo? No disponible; depende del encoder base y de su cuantización, no documentada aquí.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI). La model card indica cargar los tensores por nombre exacto de parámetro usando la configuración extendida de Vision Model Baselines.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/siglip2-giant-cifar10-probes | Sondas sobre SigLIP 2 Giant | No disponible (solo sondas) | No aplica | 97,80 % / 98,65 % top-1 en CIFAR-10 | MIT (sondas) | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | Encoder de visión | No disponible en la información | No aplica | No disponible | Apache-2.0 | Hugging Face |
| Otras sondas de Vision Model Baselines | Sondas sobre distintos encoders | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría más allá del propio encoder base.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el encoder SigLIP 2 Giant congelado y el código de Vision Model Baselines, los pesos de las sondas no son utilizables.
- Solo cubre CIFAR-10 (10 clases); no generaliza a otras tareas sin reentrenamiento.
- La verificación de equivalencia se hizo en tres imágenes de evaluación, no recalculando las puntuaciones completas; la reproducibilidad exacta de las métricas no está garantizada.
- La model card advierte que no se ha establecido de forma independiente la equivalencia exacta de los ficheros de entrenamiento con la distribución original, ni se han verificado los términos de adquisición de los datos originales.
- La licencia MIT aplica únicamente a los parámetros de las sondas; el modelo base (Apache-2.0) y CIFAR-10 tienen términos separados que deben respetarse.
- No se incluyen imágenes, etiquetas ni particiones; hay que obtener CIFAR-10 por separado y citar el trabajo original de Krizhevsky (2009).
- Riesgo de sesgos y alucinación: no aplica en el sentido habitual de modelos generativos, pero el rendimiento puede degradarse en clases o distribuciones distintas de CIFAR-10.
- Sin datos de cuantización, latencia ni requisitos de hardware, la planificación de producción requiere evaluar el encoder base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-cifar10-probes
- Modelo base SigLIP 2 Giant: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Revisión concreta del encoder base citada en la model card: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Artículo *Revisiting Vision Model Baselines in the Deep Learning Era* (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio de código Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Configuración de la tarea (`task_config.json`): https://huggingface.co/gatheluck/siglip2-giant-cifar10-probes/blob/main/task_config.json
- Pesos LP: https://huggingface.co/gatheluck/siglip2-giant-cifar10-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/siglip2-giant-cifar10-probes/blob/main/weights/ap-seed-0.safetensors
- Licencia MIT del repositorio: https://huggingface.co/gatheluck/siglip2-giant-cifar10-probes/blob/main/LICENSE
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
