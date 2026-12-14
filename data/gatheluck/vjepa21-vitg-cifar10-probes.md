# gatheluck/vjepa21-vitg-cifar10-probes

## Resumen

V-JEPA 2.1 ViT-g/16 probes for CIFAR-10 es un repositorio de cabezas de clasificación (probes) entrenadas sobre un codificador congelado V-JEPA 2.1 ViT-g/16, publicado por el equipo Vision Model Baselines (cuenta gatheluck). No se trata de un modelo de lenguaje ni de un modelo generativo, sino de dos clasificadores ligeros para CIFAR-10: un linear probe (LP) y un attentive probe (AP) con un lector aprendido de 32 queries y anchura 512. Ambos se entrenaron con semilla 0 y 100 épocas.

El propósito del repositorio es reproducir dos puntos concretos de la Figura 5 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, que evalúa la calidad de las representaciones de V-JEPA 2.1 mediante probing lineal y atencional sobre un benchmark clásico. Es relevante para investigadores que quieran replicar o reutilizar esas cabezas sin reentrenarlas, siempre que dispongan por separado del codificador congelado original.

El repositorio es extremadamente pequeño (0.0 GB según Hugging Face) porque solo contiene los parámetros de los probes en safetensors, más un fichero de configuración con nombres, formas, tipos y sumas SHA-256 de los tensores. No incluye el codificador, el lector preentrenado, el predictor, código, datos ni particiones del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probes de clasificación (linear probe y attentive probe con lector de 32 queries, anchura 512) sobre codificador congelado V-JEPA 2.1 ViT-g/16 |
| Parametros totales | no disponible (solo se publican los pesos de los probes; el codificador ViT-g/16 se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT, aplicable únicamente a los parámetros de los probes entrenados de forma independiente |
| Formato de pesos | safetensors (lp-seed-0.safetensors y ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El sistema completo consta de un codificador V-JEPA 2.1 ViT-g/16 congelado, obtenido por separado de los checkpoints oficiales de Meta (repositorio facebookresearch/vjepa2), y una cabeza de clasificación entrenada sobre sus representaciones. Se publican dos variantes: un linear probe (LP), que aplica una capa lineal sobre las características extraídas, y un attentive probe (AP), que incorpora un lector con 32 queries aprendidas y anchura 512 para agregar la información de los tokens antes de clasificar.

Ambos probes se entrenaron con semilla 0 durante 100 épocas, siguiendo la configuración de clasificación extendida del repositorio Vision Model Baselines. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de CIFAR-10, ni si hubo técnicas de alineación como RLHF o DPO (no aplicables en este contexto de visión). La carga de los tensores debe hacerse por nombre exacto de parámetro, usando el fichero task_config.json que lista identificador del modelo congelado, nombres, formas, tipos y checksums SHA-256.

## Capacidades

- Clasificación de imágenes de CIFAR-10 en 10 clases mediante representaciones congeladas de V-JEPA 2.1 ViT-g/16.
- Dos modos de probing: lineal (LP) y atencional con lector aprendido (AP).
- Reproducción de resultados de la Figura 5 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*.
- Verificación de equivalencia: cada probe exportado coincidió con las salidas del modelo original en tres imágenes de evaluación reales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Replicación de experimentos de probing: cargar el codificador V-JEPA 2.1 ViT-g/16 congelado y los probes publicados para reproducir los resultados de la Figura 5 sin reentrenar las cabezas.
- Evaluación comparativa de representaciones: usar LP y AP como referencia para medir la calidad de otras representaciones visuales sobre CIFAR-10 con la misma configuración (semilla 0, 100 épocas).
- Baseline en investigación de visión autosupervisada: emplear los probes como línea base en estudios que comparen codificadores congelados frente a fine-tuning completo.
- Docencia y divulgación: ilustrar la diferencia entre probing lineal y atencional con un ejemplo reproducible y de bajo coste computacional.
- Validación de pipelines de carga de pesos: usar task_config.json y los checksums SHA-256 para verificar la integridad y el mapeo exacto de parámetros en implementaciones propias.
- Pruebas de infraestructura de inferencia: al ser cabezas pequeñas sobre un codificador congelado, sirven para validar flujos de extracción de características y clasificación en entornos de investigación.

## Benchmarks y rendimiento

| Probe | Top-1 accuracy (%) en CIFAR-10 |
|---|---:|
| LP (linear probe, semilla 0, 100 épocas) | 97.25 |
| AP (attentive probe, semilla 0, 100 épocas) | 98.49 |

Los resultados proceden de los ensayos adoptados en las Tablas Suplementarias 27 y 28 del artículo. La verificación de equivalencia se realizó sobre tres imágenes de evaluación reales y no recalculó las puntuaciones completas. No se han publicado en la información disponible resultados comparativos con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el sistema completo; depende del codificador V-JEPA 2.1 ViT-g/16, que debe obtenerse por separado. Los probes en sí son ligeros (una capa lineal y un lector de 32 queries de anchura 512).
- GPU recomendadas: no disponible en la información proporcionada; el cuello de botella es la inferencia del codificador ViT-g/16, no los probes.
- ¿Cabe en GPU de consumo? No disponible; depende del codificador y de la cuantización aplicada, dato no documentado aquí.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo de lenguaje. La carga se realiza por nombre exacto de parámetro según task_config.json.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 probes (este repo) | Probes de clasificación sobre codificador congelado | no disponible (solo probes) | no aplica | LP 97.25 %, AP 98.49 % en CIFAR-10 | MIT (solo probes) | Hugging Face |
| Codificador V-JEPA 2.1 ViT-g/16 (Meta) | Modelo de visión autosupervisado | no disponible en esta información | no aplica | no disponible | Términos específicos de Meta por checkpoint | GitHub facebookresearch/vjepa2 |
| Otros probes de Vision Model Baselines | Cabezas de clasificación sobre distintos codificadores | no disponible | no aplica | no disponible en esta información | MIT (según el repositorio) | GitHub gatheluck/VisionModelBaselines |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá de las referencias internas del propio proyecto.

## Limitaciones y advertencias

- El repositorio no incluye el codificador, el lector preentrenado, el predictor, código, estado del optimizador, imágenes, etiquetas ni ficheros de particiones; es imprescindible obtener el codificador V-JEPA 2.1 ViT-g/16 por separado.
- La licencia MIT se aplica únicamente a los parámetros de los probes entrenados de forma independiente; no cubre el modelo base ni el dataset. Deben seguirse los términos específicos de Meta para el codificador congelado y los términos aplicables a CIFAR-10.
- La verificación de equivalencia se limitó a tres imágenes de evaluación reales y no recalculó las puntuaciones completas; la equivalencia exacta de los ficheros de entrenamiento con la distribución original no se ha establecido de forma independiente.
- Los términos de adquisición adicionales de los datos de entrenamiento originales no fueron verificados de forma independiente.
- El modelo está especializado en CIFAR-10 (10 clases, imágenes de 32x32); no es generalizable a otras tareas sin reentrenar las cabezas.
- No dispone de capacidades de lenguaje, tool calling ni agentes; no debe evaluarse como modelo de propósito general.
- Riesgo de sesgos y alucinación: no aplica en el sentido habitual de modelos generativos, pero las predicciones heredan los sesgos del codificador y del dataset CIFAR-10.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-cifar10-probes
- Pesos LP: https://huggingface.co/gatheluck/vjepa21-vitg-cifar10-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos AP: https://huggingface.co/gatheluck/vjepa21-vitg-cifar10-probes/blob/main/weights/ap-seed-0.safetensors
- Configuración de tarea: https://huggingface.co/gatheluck/vjepa21-vitg-cifar10-probes/blob/main/task_config.json
- Licencia: https://huggingface.co/gatheluck/vjepa21-vitg-cifar10-probes/blob/main/LICENSE
- Artículo: https://arxiv.org/abs/2603.14482
- Figura 5 del artículo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Checkpoints V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
