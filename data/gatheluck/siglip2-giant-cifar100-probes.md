# gatheluck/siglip2-giant-cifar100-probes

## Resumen

`gatheluck/siglip2-giant-cifar100-probes` no es un modelo completo, sino un par de cabezas de clasificación (probes) entrenadas sobre el encoder congelado de SigLIP 2 Giant (`google/siglip2-giant-opt-patch16-384`) para la tarea de clasificación de imágenes de CIFAR-100. Lo publica el equipo Vision Model Baselines como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para su Figura 5 y las Tablas Suplementarias 27 y 28.

El repositorio contiene únicamente los pesos de dos probes: una sonda lineal (LP) con un 84,28 % de top-1 y una sonda atencional (AP) con un 89,79 % de top-1, ambas entrenadas con semilla 0 y 100 épocas. No incluye el encoder, el reader preentrenado, el predictor, código, estados del optimizador, imágenes ni particiones de datos; todo ello debe obtenerse por separado.

Su relevancia es metodológica: sirve como línea base reproducible para comparar cómo se comportan distintos esquemas de adaptación (lineal frente a atencional) sobre un backbone ViT de gran tamaño congelado, en un benchmark clásico de 100 clases. El tamaño del repositorio es de 0,0 GB, lo que refleja que solo se distribuyen los parámetros de las cabezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de clasificación (sonda lineal y sonda atencional con reader de 32 queries y ancho 512) sobre encoder SigLIP 2 Giant congelado (ViT, patch 16, resolución 384) |
| Parametros totales | No disponible (solo se publican los pesos de los probes; el encoder no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 384 px, patch 16) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el encoder base es multimodal imagen-texto) |
| Licencia | MIT, aplicable únicamente a los parámetros de los probes entrenados por el equipo; el modelo base es Apache-2.0 y CIFAR-100 tiene sus propios términos |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El encoder subyacente es SigLIP 2 Giant en su variante `opt-patch16-384`: un transformer de visión con parches de 16x16 y resolución de entrada de 384 píxeles, preentrenado por Google con objetivos de alineación imagen-texto tipo SigLIP. En este repositorio el encoder se mantiene congelado y solo se entrenan las cabezas de clasificación, de modo que el coste de adaptación es mínimo y el resultado mide la calidad de las representaciones del backbone.

Se publican dos variantes de probe. La LP (linear probe) es una capa lineal sobre las características del encoder. La AP (attentive probe) añade un reader aprendido con 32 queries y ancho 512, que agrega la información de los tokens de forma atencional antes de la clasificación. Ambas se entrenaron con semilla 0 y 100 épocas, y las puntuaciones reportadas provienen de los ensayos adoptados en las Tablas Suplementarias 27 y 28 del artículo. El autor indica que cada probe exportado reprodujo las salidas del modelo original sobre tres imágenes de evaluación reales, pero que esta comprobación no recalculó las puntuaciones completas. No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica en este contexto).

## Capacidades

- Clasificación de imágenes en las 100 clases de CIFAR-100 mediante las cabezas LP o AP.
- Extracción de características visuales a través del encoder SigLIP 2 Giant congelado (obtenido por separado).
- Adaptación ligera: solo se cargan los tensores de la cabeza, sin reentrenar el backbone.
- Reproducibilidad de línea base: configuración de tarea con identificador del modelo congelado, nombres de parámetros, formas, tipos de datos y checksums SHA-256 en `task_config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües propias (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de líneas base en investigación: cargar el encoder SigLIP 2 Giant congelado y los probes LP/AP para replicar las cifras de la Figura 5 del artículo y comparar futuros esquemas de adaptación contra una referencia fija.
- Evaluación de esquemas de probing: usar la diferencia LP (84,28 %) frente a AP (89,79 %) como cota inferior y superior para medir cuánto aporta un reader atencional sobre un backbone ViT grande.
- Estudio de transferencia con backbone congelado: analizar qué representaciones de SigLIP 2 Giant son linealmente separables en un dataset de 100 clases de baja resolución (32x32 en origen, reescalado a la entrada del encoder).
- Docencia y tutoriales: ejemplo mínimo y de tamaño reducido para explicar la diferencia entre linear probe y attentive probe sin necesidad de entrenar un ViT gigante.
- Validación de pipelines de exportación: comprobar que la carga por nombre exacto de parámetro y los checksums SHA-256 de `task_config.json` funcionan en un entorno de despliegue concreto.
- Auditoría de reproducibilidad: verificar que los pesos exportados coinciden con las salidas del modelo original en un conjunto pequeño de imágenes de control, tal como hizo el autor con tres imágenes.

## Benchmarks y rendimiento

| Probe | Top-1 accuracy (%) en CIFAR-100 |
|---|---:|
| LP (linear probe, seed 0, 100 épocas) | 84,28 |
| AP (attentive probe, seed 0, 100 épocas) | 89,79 |

Los datos provienen de las Tablas Suplementarias 27 y 28 del artículo. No se han publicado en la información disponible resultados comparativos con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del encoder SigLIP 2 Giant que se cargue por separado (no se incluye en el repo).
- GPU recomendadas: no disponible; el encoder base es un ViT de gran tamaño, por lo que se requiere una GPU con memoria suficiente para inferencia a 384 px, pero no se especifican cifras.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: carga de safetensors por nombre exacto de parámetro con el setup extendido de Vision Model Baselines; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento CIFAR-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `gatheluck/siglip2-giant-cifar100-probes` | Probes LP/AP sobre SigLIP 2 Giant | No disponible (solo cabezas) | No aplica | 84,28 % (LP) / 89,79 % (AP) top-1 | MIT (solo probes) | Hugging Face |
| `google/siglip2-giant-opt-patch16-384` | Encoder ViT imagen-texto | No disponible en la información | No aplica | No disponible | Apache-2.0 | Hugging Face |
| Otras líneas base de Vision Model Baselines | Probes sobre distintos backbones | No disponible | No aplica | No disponible en la información | Según repositorio | GitHub / Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del propio encoder base.

## Limitaciones y advertencias

- El repositorio no contiene el encoder ni el reader preentrenado; sin `google/siglip2-giant-opt-patch16-384` los probes no son utilizables.
- La licencia MIT cubre únicamente los parámetros de los probes; el modelo base (Apache-2.0) y CIFAR-100 tienen términos independientes que deben respetarse por separado.
- Las puntuaciones reportadas no se recalcularon al exportar: solo se verificó la equivalencia de salidas en tres imágenes de evaluación reales.
- No se ha establecido de forma independiente la equivalencia exacta de los ficheros de entrenamiento con la distribución original, ni se han verificado los términos de adquisición de los datos originales.
- El modelo está limitado a clasificación de 100 clases de CIFAR-100; no generaliza a otras tareas sin reentrenar la cabeza.
- Riesgo de sesgos y alucinación: no aplica en el sentido de modelos generativos, pero los sesgos del dataset CIFAR-100 y del encoder subyacente se heredan.
- No hay información sobre cuantización, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-cifar100-probes
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Revisión concreta del encoder: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Artículo y figura 5: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio de código: https://github.com/gatheluck/VisionModelBaselines
- Configuración de tarea: https://huggingface.co/gatheluck/siglip2-giant-cifar100-probes/blob/main/task_config.json
- Pesos LP: https://huggingface.co/gatheluck/siglip2-giant-cifar100-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/siglip2-giant-cifar100-probes/blob/main/weights/ap-seed-0.safetensors
- Dataset CIFAR-100: https://www.cs.toronto.edu/~kriz/cifar.html
