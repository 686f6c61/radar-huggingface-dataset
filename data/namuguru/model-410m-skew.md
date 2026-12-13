# namuguru/model-410m-skew

## Resumen

`namuguru/model-410m-skew` es un checkpoint de investigación publicado por el usuario namuguru en Hugging Face, orientado al estudio de la dinámica de entrenamiento (training dynamics) en modelos de lenguaje de escala pequeña. Se trata de un modelo de arquitectura Llama con aproximadamente 402 millones de parámetros, desarrollado en el marco de un experimento de preentrenamiento sobre el dataset `namuguru/canopy`. La nomenclatura "skew" sugiere que el checkpoint forma parte de una serie de variantes diseñadas para analizar cómo determinadas perturbaciones o asimetrías en el proceso de entrenamiento afectan al comportamiento final del modelo.

El modelo no está pensado como un producto listo para producción, sino como un artefacto de investigación: el repositorio incluye etiquetas de TensorBoard, safetensors y checkpoints, lo que indica que se publica para reproducibilidad y análisis de curvas de entrenamiento. El tamaño del repositorio (1,6 TB) es desproporcionado respecto al número de parámetros, lo que confirma que contiene múltiples checkpoints intermedios y registros de entrenamiento, no solo los pesos finales.

La relevancia actual del modelo es limitada fuera del ámbito de la investigación en dinámica de entrenamiento: con 402M de parámetros y sin pipeline declarado, no compite con modelos de propósito general. Su interés radica en ser un caso de estudio abierto sobre cómo se comporta un transformer pequeño bajo condiciones de entrenamiento controladas y sobre la composición del dataset Canopy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama, con 402 millones de parámetros. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni la longitud de contexto nativa, ya que la model card no proporciona esos datos. El modelo está etiquetado como "pretraining", lo que indica que se trata de un modelo base sin ajuste fino supervisado ni alineación posterior (no hay evidencia de RLHF o DPO).

El entrenamiento se realizó sobre el dataset `namuguru/canopy`, cuya composición no está documentada en la información disponible. La presencia de etiquetas como "training-dynamics" y "checkpoints" sugiere que el experimento se centró en registrar la evolución del modelo a lo largo del entrenamiento, probablemente con el objetivo de estudiar fenómenos de asimetría ("skew") en la distribución de pesos, gradientes o activaciones. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés a escala de modelo base (402M), sin ajuste instructivo conocido.
- Razonamiento básico y coherencia local limitada por el tamaño del modelo.
- Capacidades multilingües: únicamente inglés declarado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Uso principal como objeto de estudio para análisis de dinámica de entrenamiento y reproducibilidad.

## Casos de uso

- Investigación en dinámica de entrenamiento: el modelo sirve para analizar cómo evolucionan los pesos y las métricas a lo largo de los checkpoints publicados, comparando la variante "skew" con otras variantes de la misma serie.
- Reproducibilidad de experimentos de preentrenamiento: al incluir logs de TensorBoard y checkpoints intermedios, permite replicar curvas de pérdida y validar hipótesis sobre el dataset Canopy.
- Estudio de datasets: facilita el análisis de la composición y el efecto del dataset `namuguru/canopy` sobre el comportamiento del modelo, al ser un modelo entrenado exclusivamente con él.
- Baseline para modelos pequeños: puede emplearse como referencia en experimentos que comparen arquitecturas Llama de ~400M parámetros en tareas de modelado de lenguaje.
- Análisis de sesgos y asimetrías: la propia naturaleza "skew" del checkpoint lo hace adecuado para estudiar cómo perturbaciones controladas afectan a la generación de texto.
- Docencia y formación: útil en cursos de aprendizaje automático para ilustrar el ciclo completo de preentrenamiento, desde los datos hasta los checkpoints y las métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB para los pesos (402M × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,4 GB; en 4 bits: aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para inferencia lenta.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, transformers con PyTorch, vLLM (si se convierte a formato compatible).
- Latencia y throughput estimados: no disponibles; al ser un modelo pequeño, el throughput en GPU consumer sería alto, pero no hay datos publicados.
- Nota: el repositorio completo ocupa 1,6 TB, por lo que el almacenamiento necesario para descargar todos los checkpoints es considerable, aunque los pesos finales sean pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namuguru/model-410m-skew | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face, abierto |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face, abierto |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face, abierto |

La comparación con Pythia-410M es la más directa por tamaño, aunque Pythia está orientado a investigación de interpretabilidad y dispone de documentación extensa. TinyLlama ofrece mayor capacidad con licencia permisiva. GPT-2 small es un baseline histórico de menor tamaño. No se dispone de datos de rendimiento comparativo para el modelo de namuguru.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste instructivo: no está diseñado para tareas de producción ni para interacción conversacional.
- Idiomas: solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: alto, como en cualquier modelo base de 402M parámetros sin alineación.
- Sesgos: al no documentarse la composición del dataset Canopy, no es posible evaluar sesgos conocidos; se recomienda precaución.
- Licencia "other" con acceso restringido: es necesario aceptar condiciones en Hugging Face y verificar los términos antes de cualquier uso comercial.
- Contexto: no documentado, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Tamaño del repositorio: 1,6 TB, lo que puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.
- Sin pipeline declarado: no hay garantía de que los pesos se carguen correctamente con las herramientas estándar sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/model-410m-skew
- Dataset Canopy: https://huggingface.co/datasets/namuguru/canopy
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
