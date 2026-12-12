# ducvh5/wan21-a5b5x4c5-tf-fm-tm-ln2-u5-qt-fw-hd-item-empty

## Resumen

Este repositorio contiene un ajuste fino (fine-tune) experimental del modelo de generación de vídeo Wan2.1-T2V-1.3B de Alibaba, publicado por el usuario ducvh5. Se trata de un checkpoint derivado que modifica la arquitectura original introduciendo un esquema de bloques recurrentes ("A5 → B5×4 → C5", con 15 bloques únicos ejecutados 30 veces), lo que sugiere una reutilización de pesos a lo largo de la profundidad de la red. El modelo mantiene el pipeline text-to-video y se distribuye en formato diffusers con pesos safetensors.

El interés de esta ficha es limitado desde el punto de vista de producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card convencional ni documentación de uso. La información disponible se reduce a metadatos técnicos del entrenamiento (función de pérdida, programación de ruido, composición de datos) y a la estructura de checkpoints del snapshot.

No debe confundirse con el modelo oficial Wan2.1: es un derivado no validado, sin licencia declarada y sin benchmarks publicados. Se documenta aquí por rigor, indicando explícitamente qué datos faltan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente por bloques (derivado de Wan2.1 T2V); esquema A5 → B5×4 → C5, 15 bloques únicos / 30 ejecutados |
| Parametros totales | 1.3B (heredados del modelo base Wan2.1-T2V-1.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no verificadas) |
| Idiomas soportados | no disponible (el prompt de texto se procesa vía el text encoder del modelo base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers); incluye `step0008000/state.pt` como último estado |

## Arquitectura y entrenamiento

El modelo parte de Wan2.1-T2V-1.3B-Diffusers, un transformer de difusión para texto-a-vídeo. La modificación declarada consiste en una reorganización en bloques recurrentes: cinco bloques de tipo A, seguidos de cinco bloques B repetidos cuatro veces y cinco bloques C, sumando 15 bloques únicos que se ejecutan 30 veces en total. Esta reutilización de pesos reduce el número de parámetros únicos respecto a una pila equivalente no recurrente, aunque el coste computacional por paso de inferencia se mantiene ligado a los 30 bloques ejecutados.

El entrenamiento combina tres objetivos de pérdida (TF, FM y TM) sobre una programación de ruido σ mixta: para TF y FM se usa una distribución lognormal con q=0.5 y una uniforme con q=0.5, mientras que para TM se emplea una uniforme con q=0.5. Los datos declarados incluyen "OV" y captions QT con mezcla 50/50 entre VB y full, y una proporción 50/50 entre OV y FW-HD por ítem, con dropout de caption vacío. No se especifica el número de tokens, pasos de entrenamiento completos ni si hubo RLHF/DPO (en un modelo de difusión estos mecanismos no aplican del mismo modo). El snapshot contiene 21 pesos EMA/non-EMA y el último estado guardado corresponde al paso 8000.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video), heredada del modelo base Wan2.1.
- Ejecución con la librería diffusers y pesos en safetensors.
- Reutilización de bloques recurrentes, que puede interesar para experimentos de eficiencia de parámetros.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso (no aplicables a un modelo de difusión de vídeo).
- Capacidades multilingües: no disponibles; dependen del text encoder del modelo base, no verificadas en este derivado.
- No se declaran modos especiales (thinking, visión, audio) más allá de la generación de vídeo.

## Casos de uso

- Investigación sobre arquitecturas recurrentes en difusión: el esquema A5 → B5×4 → C5 permite estudiar el impacto de compartir pesos entre bloques en la calidad del vídeo generado, comparándolo con el Wan2.1 original.
- Reproducción de experimentos de pérdida: la combinación TF+FM+TM con programaciones de ruido específicas sirve para validar hipótesis sobre objetivos de entrenamiento en modelos de vídeo.
- Generación de clips cortos de prueba: al derivar de un modelo de 1.3B, puede emplearse para prototipos de texto-a-vídeo en entornos con recursos moderados, siempre que se valide la calidad de salida.
- Estudio de mezclas de datos: la proporción 50/50 OV/FW-HD y la mezcla de captions QT (VB/full) documentadas permiten analizar el efecto de la composición del dataset en el ajuste fino.
- Base para nuevos fine-tunes: al estar en formato diffusers, puede servir como punto de partida para experimentos posteriores de la comunidad.
- Análisis de checkpoints EMA vs non-EMA: el snapshot con 21 pesos permite comparar el comportamiento de ambas variantes en la generación.
- Docencia y divulgación: ejemplo práctico de cómo se documenta (y qué falta por documentar) un derivado experimental de un modelo de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base Wan2.1-T2V-1.3B requiere típicamente varios GB de VRAM, pero este derivado recurrente no documenta cifras.
- GPU recomendadas: no disponible; por tamaño (1.3B) podría ejecutarse en GPUs de consumo con suficiente VRAM, pero no hay confirmación del autor.
- Compatibilidad con GPU de consumo: no verificada.
- Opciones de despliegue: diffusers (librería declarada); otras opciones (vLLM, llama.cpp, Ollama, TGI) no son aplicables o no están documentadas para este modelo.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 144.5 GB, lo que condiciona el almacenamiento necesario para descargar el snapshot completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ducvh5/wan21-a5b5x4c5-... (este) | 1.3B | no disponible | no disponible | Hugging Face, 0 descargas | Derivado experimental recurrente |
| Wan-AI/Wan2.1-T2V-1.3B | 1.3B | no disponible en esta ficha | según modelo base | Hugging Face, oficial | Modelo original del que deriva |
| Otros T2V de ~1-2B | no disponible | no disponible | no disponible | no disponible | Sin datos verificados en la información proporcionada |

La comparación con alternativas de la misma categoría no puede completarse con datos verificados a partir de la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; consultar los términos del modelo base Wan2.1 antes de cualquier uso.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Ausencia de model card convencional: no se documentan sesgos, límites de contexto, idiomas ni calidad de salida.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos de difusión de vídeo, agravado por la falta de evaluación publicada.
- El esquema recurrente puede degradar la calidad respecto al modelo base; no hay benchmarks que lo confirmen o desmientan.
- Tamaño del repositorio (144.5 GB) elevado para un modelo de 1.3B, lo que sugiere múltiples checkpoints y estados de optimizador; conviene revisar antes de descargar.
- No apto para producción sin una evaluación independiente previa.
- La fecha de creación (2026-11-02) y actualización (2026-11-05) deben interpretarse según los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ducvh5/wan21-a5b5x4c5-tf-fm-tm-ln2-u5-qt-fw-hd-item-empty
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
