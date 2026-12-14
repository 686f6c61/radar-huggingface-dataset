# gatheluck/siglip2-giant-flowers102-probes

## Resumen

Este repositorio contiene dos cabezas de clasificación (probes) entrenadas sobre el encoder congelado SigLIP 2 Giant de Google, concretamente el checkpoint `google/siglip2-giant-opt-patch16-384`. Lo desarrolla el equipo Vision Model Baselines (usuario `gatheluck`) como material reproducible para la figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un encoder completo: son únicamente los parámetros de dos clasificadores lineales/atencionales que se montan sobre las representaciones de SigLIP 2.

El problema que resuelve es acotado: ofrecer baselines de clasificación de imagen sobre el dataset Oxford Flowers 102 con dos variantes de probe (LP, linear probe, y AP, attentive probe con un reader aprendido de 32 queries y anchura 512), ambas con semilla 0 y 100 épocas. Su relevancia es metodológica: permite reproducir exactamente los números publicados (97,35 % top-1 para LP y 99,19 % para AP) sin reentrenar, cargando tensores por nombre exacto.

El repo pesa 0,0 GB (solo tensores de las cabezas, no incluye encoder, optimizer state, imágenes ni splits). La licencia MIT cubre exclusivamente los parámetros de los probes; el modelo base SigLIP 2 Giant es de Google bajo Apache-2.0 y el dataset Flowers 102 tiene sus propios términos. Es, por tanto, una pieza de infraestructura de evaluación, no un modelo listo para desplegar de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos cabezas de clasificación (linear probe y attentive probe con reader de 32 queries, anchura 512) sobre encoder SigLIP 2 Giant congelado |
| Parametros totales | No disponible (solo se distribuyen los pesos de los probes; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a resolución 384 px según el checkpoint base) |
| Tipos de cuantizacion | No disponible (tensores exportados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes; sin capacidades lingüísticas) |
| Licencia | MIT para los probes; el modelo base SigLIP 2 Giant es Apache-2.0 y el dataset Flowers 102 tiene términos propios |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El encoder subyacente es SigLIP 2 Giant en la variante `opt-patch16-384`, un transformer de visión con parches de 16 px y resolución de entrada de 384 px, según el identificador del checkpoint base. Sobre sus embeddings congelados se entrenan dos cabezas: una linear probe (LP) y una attentive probe (AP) que incorpora un reader aprendido de 32 queries con anchura 512. Ambas se entrenaron con semilla 0 durante 100 épocas; la model card no detalla la función de pérdida, el optimizador ni la tasa de aprendizaje.

No hay entrenamiento del encoder ni RLHF/DPO: es un ajuste supervisado de clasificación sobre Oxford Flowers 102 (102 clases de flores). La model card indica que los scores provienen de los trials adoptados en las tablas suplementarias 27 y 28 del artículo, y que cada probe exportado se verificó contra las salidas del modelo original en tres imágenes de evaluación reales; esa comprobación no recalculó los scores completos. El archivo `task_config.json` documenta el identificador del modelo congelado, nombres de parámetros, formas, tipos de datos y checksums SHA-256, lo que permite una carga determinista.

## Capacidades

- Clasificación de imágenes de flores en 102 clases sobre representaciones de SigLIP 2 Giant.
- Dos variantes de probe: linear (LP) y atencional con reader de 32 queries (AP).
- Carga determinista por nombre exacto de parámetro, con checksums SHA-256 en `task_config.json`.
- Reproducción de los resultados publicados en la figura 5 del artículo de baselines.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No incorpora modo thinking, audio ni funcionalidades multimodales más allá de la clasificación visual.

## Casos de uso

- Reproducción de baselines académicos: cargar los safetensors junto al encoder congelado de SigLIP 2 Giant y verificar los top-1 de 97,35 % (LP) y 99,19 % (AP) en Oxford Flowers 102 para comparar con métodos propios.
- Evaluación de encoders de visión: usar estos probes como referencia fija y sustituir el encoder para medir cuánto aporta cada backbone en la misma tarea de 102 clases.
- Estudio de métodos de probing: comparar linear probe frente a attentive probe con reader de 32 queries y anchura 512 en igualdad de condiciones (semilla 0, 100 épocas).
- Docencia y tutoriales: ejemplo mínimo y verificable de cómo se monta una cabeza de clasificación sobre un encoder congelado con carga por nombre de parámetro.
- Validación de pipelines de exportación: los checksums SHA-256 de `task_config.json` permiten comprobar que la carga de tensores es correcta en entornos de CI.
- Investigación en clasificación fine-grained: punto de partida para experimentos sobre Flowers 102 y otros datasets fine-grained con protocolo reproducible.

## Benchmarks y rendimiento

| Probe | Top-1 accuracy (%) en Oxford Flowers 102 |
|---|---:|
| LP (linear probe) | 97,35 |
| AP (attentive probe) | 99,19 |

Datos tomados de los trials adoptados en las tablas suplementarias 27 y 28 del artículo. No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (top-5, F1, latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los probes aislados; depende enteramente del encoder SigLIP 2 Giant, que no se incluye en este repo y debe obtenerse por separado.
- GPU recomendadas: no disponible en la información proporcionada; el checkpoint base es Giant, por lo que se espera un requisito de memoria elevado, pero no se documenta cifra concreta.
- Cabe en consumer GPU: no disponible; no se especifica el tamaño del encoder ni el de los tensores exportados.
- Opciones de despliegue: carga manual de safetensors por nombre de parámetro según `task_config.json` y el código de Vision Model Baselines; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son cabezas de clasificación, no modelos generativos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/siglip2-giant-flowers102-probes | Probes de clasificación sobre SigLIP 2 Giant | No disponible (solo cabezas) | No aplica | 97,35 % (LP) / 99,19 % (AP) top-1 en Flowers 102 | MIT (probes); Apache-2.0 (base) | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | Encoder visión-lenguaje | No disponible en la información | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros baselines de Vision Model Baselines | Probes sobre distintos encoders | No disponible | No aplica | No disponible | No disponible | Repo del proyecto |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (probes sobre Flowers 102) más allá de las citadas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar el encoder SigLIP 2 Giant por separado y montar el clasificador con el código de Vision Model Baselines.
- Solo cubre clasificación de 102 clases de flores; no sirve para otras tareas sin reentrenar las cabezas.
- La verificación de exportación se hizo sobre tres imágenes de evaluación, no sobre el conjunto completo; los scores publicados no se recalcularon.
- El archivo de imágenes no se verificó de forma independiente en su totalidad, y los términos adicionales de adquisición de los datos originales tampoco.
- La licencia MIT aplica únicamente a los parámetros de los probes; el uso del encoder y del dataset queda sujeto a sus respectivas licencias (Apache-2.0 y términos de Oxford Flowers 102).
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque el artefacto no genera texto.
- No hay información sobre cuantizaciones, latencia ni requisitos de hardware específicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-flowers102-probes
- Encoder base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines: https://github.com/gatheluck/VisionModelBaselines
- Figura 5 del artículo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Dataset Oxford Flowers 102: https://www.robots.ox.ac.uk/~vgg/data/flowers/102/
- Referencia del dataset: Nilsback, M.-E. y Zisserman, A. *Automated Flower Classification over a Large Number of Classes*. ICVGIP, 2008.
