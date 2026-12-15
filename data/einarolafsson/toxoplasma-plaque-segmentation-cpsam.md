# einarolafsson/toxoplasma-plaque-segmentation-cpsam

## Resumen

Toxoplasma Plaque v1 es un modelo de segmentación de imágenes especializado en la detección de placas de *Toxoplasma gondii* en pocillos de ensayo de placa teñidos con cristal violeta. Lo desarrolla einarolafsson y se distribuye a través de Hugging Face como parte del ecosistema spaCR, una librería de análisis de imágenes biológicas. El modelo está afinado a partir de cpsam (Cellpose-SAM), un modelo de segmentación celular de propósito general.

Se trata de un modelo de segmentación de imágenes, no de un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual. Su relevancia radica en que automatiza una tarea de cuantificación experimental (contar y medir placas de lisis en ensayos de placa) que tradicionalmente se realiza de forma manual o con umbrales simples, y lo hace con pesos ligeros y una licencia permisiva (MIT) que facilita su integración en pipelines de laboratorio.

La versión publicada corresponde a la ronda de entrenamiento 3 (`cpsam_plaque_r3`) y se mantiene como versión anterior para reproducibilidad; el modelo por defecto del zoo de spaCR es `toxoplasma_plaque_v4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam), red de segmentación de imágenes afinada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | no disponible (tamaño del repo: 1.2 GB) |

## Arquitectura y entrenamiento

El modelo parte de cpsam, la variante Cellpose-SAM de Cellpose, una arquitectura de segmentación de instancias basada en un backbone tipo transformer de visión con cabezas de flujo para separar instancias. Sobre esa base se realizó un ajuste fino específico para placas de *Toxoplasma gondii* en imágenes de ensayo de placa con tinción de cristal violeta.

El entrenamiento utilizó 136 pocillos procedentes de dos conjuntos de placas de microscopio de laboratorio y recortes de figuras publicadas, con una única partición reconstruida; otros 48 pocillos se reservaron como conjunto de validación. La fecha de entrenamiento registrada es el 3 de agosto de 2026. No se dispone de información sobre número de épocas, función de pérdida, aumentos de datos ni estrategia de optimización.

## Capacidades

- Segmentación de instancias de placas de *Toxoplasma gondii* en pocillos de ensayo de placa teñidos con cristal violeta.
- Producción de máscaras de segmentación compatibles con el pipeline `image-segmentation` de Hugging Face.
- Integración nativa con la librería spaCR mediante la clave `toxoplasma_plaque_v1`, con descarga y verificación automática de pesos.
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de audio o vídeo.

## Casos de uso

- Cuantificación automatizada de ensayos de placa: el modelo segmenta cada placa de lisis en el pocillo, permitiendo contar placas y medir su área de forma objetiva y reproducible en lugar de la inspección visual manual.
- Cribado de fármacos antiparasitarios: en experimentos de dosis-respuesta con *T. gondii*, el modelo procesa lotes de pocillos teñidos y genera métricas de reducción de placas por concentración de compuesto.
- Integración en pipelines de laboratorio con spaCR: al cargarse mediante la clave `toxoplasma_plaque_v1`, se puede encadenar con el resto de utilidades de spaCR para el análisis por lotes de placas.
- Reproducción de experimentos publicados: al conservarse esta versión anterior (ronda 3), permite reproducir resultados de ejecuciones registradas con ese modelo concreto.
- Análisis de imágenes de microscopio de placas multi-pocillo: el ajuste fino sobre dos conjuntos de placas de laboratorio lo hace adecuado para imágenes adquiridas en condiciones similares de tinción y aumento.
- Control de calidad en producción experimental: la segmentación automática permite detectar pocillos mal teñidos o con artefactos comparando las máscaras generadas con las esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye imágenes de tarjetas (`cards/page1.png`, `cards/page2.png`, `cards/page3.png`) que, según su título, contienen puntuaciones frente al modelo base y datos de entrenamiento, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.2 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponibles; por el tamaño del repositorio, es plausible su ejecución en GPUs de consumo como RTX 3060 o superiores, aunque no hay confirmación en la documentación.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los pesos, sin datos oficiales.
- Opciones de despliegue: librería spaCR (integración nativa); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Toxoplasma Plaque v1 | Cellpose-SAM afinado | Segmentación de placas de *T. gondii* | MIT | Hugging Face, vía spaCR |
| cpsam (Cellpose-SAM) | Cellpose-SAM base | Segmentación celular general | no disponible en la información | Hugging Face (mouseland/cellpose-sam) |
| toxoplasma_plaque_v4 | Cellpose-SAM afinado | Segmentación de placas de *T. gondii* | no disponible en la información | Modelo por defecto en spaCR |

La comparativa con otros modelos de segmentación de placas de *Toxoplasma* fuera del zoo de spaCR no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una versión anterior (ronda 3): la documentación indica que el modelo por defecto en spaCR es `toxoplasma_plaque_v4`, por lo que esta versión solo debería usarse para reproducir ejecuciones registradas.
- El ajuste fino se realizó sobre 136 pocillos de dos conjuntos de placas y recortes de figuras publicadas; la generalización a otras condiciones de tinción, aumentos o equipos de microscopio no está documentada.
- No hay información sobre sesgos, tasa de alucinación (no aplica en sentido estricto a un modelo de segmentación) ni métricas de error publicadas en el texto disponible.
- La licencia MIT permite uso comercial y modificación, pero no se especifican restricciones adicionales ni condiciones de atribución más allá de las de la propia licencia.
- No se documentan requisitos de preprocesado de imagen (normalización, resolución de entrada) más allá de lo que gestione la librería spaCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam
- Modelo base cpsam (Cellpose-SAM): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
