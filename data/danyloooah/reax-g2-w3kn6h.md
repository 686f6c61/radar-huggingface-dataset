# danyloooah/reax-g2-w3kn6h

## Resumen

Reax-g2-w3kn6h es un modelo de lenguaje publicado por el usuario danyloooah en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated). Por sus etiquetas, se presenta como un modelo derivado de la familia Gemma 4, reconstruido o adaptado bajo el nombre "reax". El repositorio contiene pesos en formato safetensors con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande.

La información pública disponible es mínima: no se declara pipeline, no se especifican idiomas soportados y no hay model card con detalles de arquitectura, entrenamiento o evaluación. El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión de 16 bits para un modelo de ~31B parámetros, aunque también podría incluir múltiples ficheros o checkpoints intermedios.

Su relevancia actual es limitada desde el punto de vista práctico, dado que no hay documentación técnica publicada, cero descargas y cero interacciones. Cualquier evaluación rigurosa requeriría acceso al repositorio y pruebas directas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" sugiere base de la familia Gemma 4) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. La etiqueta "gemma4" en el repositorio sugiere que deriva de la familia Gemma 4 de Google, pero no se confirma si se trata de un fine-tuning, una destilación, una reconstrucción de pesos o un modelo entrenado desde cero sobre esa arquitectura. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o similares.

No se dispone de información sobre innovaciones técnicas (atención lineal, decodificación especulativa, mezcla de expertos, etc.) ni sobre el proceso de entrenamiento. La ausencia de model card y de documentación asociada impide verificar cualquier afirmación sobre el pipeline de construcción del modelo.

## Capacidades

- Generación de texto: presumible por tratarse de un modelo de lenguaje de 31B parámetros, pero no verificable sin acceso.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

Dado que no hay documentación técnica ni evaluaciones publicadas, los casos de uso son hipotéticos y deberían validarse empíricamente antes de cualquier despliegue en producción:

- Experimentación en investigación: serviría como base para estudiar el comportamiento de un modelo de ~31B parámetros derivado de Gemma 4, siempre que se obtenga acceso al repositorio gated y se realicen evaluaciones propias.
- Fine-tuning específico de dominio: por su tamaño y licencia Apache 2.0, podría adaptarse a tareas concretas (clasificación, extracción, resumen) mediante ajuste supervisado, previa verificación de que los pesos son funcionales.
- Generación de texto generalista en prototipos: podría emplearse en pruebas de concepto de asistentes conversacionales, asumiendo que la calidad es desconocida y requiere evaluación.
- Benchmarking comparativo: útil para contrastar frente a otros modelos de ~30B (Gemma, Qwen, Llama) en pipelines de evaluación internos.
- Investigación sobre linaje de modelos: permite analizar diferencias entre pesos derivados y el modelo base Gemma 4, si se confirma esa relación.
- Docencia y formación: como ejemplo práctico de despliegue de modelos gated con licencia permisiva en entornos controlados.

En ningún caso se recomienda su uso en producción sin una evaluación previa exhaustiva, dado que no hay evidencia pública de su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 70-80 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~32 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: ~16-18 GB para pesos, más overhead.
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPUs de 24 GB (RTX 4090, L40S) con tensor parallelism.
- ¿Cabe en GPU de consumo? En FP16 no cabe en una sola GPU de consumo. En 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, con margen ajustado para el contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida en el repo), Ollama (previa conversión). No se confirma compatibilidad con transformers sin acceso al repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reax-g2-w3kn6h | ~31,3B | no disponible | Apache 2.0 | Gated, 0 descargas | Sin documentación |
| Gemma 2 27B | ~27B | 8K (ampliable) | Gemma license | Público | Modelo base consolidado |
| Qwen 2.5 32B | ~32B | 128K | Apache 2.0 | Público | Amplio soporte multilingüe |
| Llama 3.1 70B (referencia de escala superior) | ~70B | 128K | Llama license | Público | Mayor capacidad, mayor coste |

La comparativa es orientativa: no hay datos de rendimiento del modelo reax que permitan contrastarlo objetivamente con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan sesgos, datos de entrenamiento ni proceso de alineación.
- Riesgo elevado de alucinación no caracterizado, al no existir evaluaciones publicadas.
- Idiomas soportados desconocidos; no se garantiza un comportamiento correcto en castellano.
- Contexto máximo desconocido, lo que impide planificar aplicaciones con ventanas largas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación independiente.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la falta de documentación sobre el origen de los pesos y posibles obligaciones heredadas de la familia Gemma 4 debería verificarse antes de un uso comercial.
- No se incluyen ficheros GGUF ni cuantizaciones listas para usar; habría que generarlas.
- El nombre del repositorio ("w3kn6h") y la fecha de creación (2026) no aportan información verificable sobre el linaje o la versión del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/danyloooah/reax-g2-w3kn6h
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
