# GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA

## Resumen

ProteinJEPA-ESMC600M-scratch-MLM-JEPA es un modelo de lenguaje de proteínas de 575 millones de parámetros entrenado desde pesos aleatorios (sin inicialización previa) sobre UniRef50 durante 71.000 actualizaciones. Lo desarrolla el usuario GrimSqueaker como parte del proyecto ProteinJEPA, y combina modelado de lenguaje enmascarado (MLM) con una predicción en el espacio latente al estilo JEPA: la última capa predice el estado oculto de la capa 18 de un profesor de 36 capas que observa la secuencia sin enmascarar.

El modelo resuelve dos tareas habituales en bioinformática computacional: predecir aminoácidos en posiciones enmascaradas (pipeline `fill-mask`) y extraer representaciones densas de residuos y de proteínas completa. Su relevancia radica en que el entrenamiento conjunto MLM + JEPA superó al MLM solo en 18 de 19 tareas de evaluación con una semilla comparable, lo que sugiere que la predicción latente es un complemento útil al preentrenamiento clásico de modelos de lenguaje de proteínas.

La ficha corresponde a un checkpoint de investigación con licencia mixta heredada de sus componentes upstream (MIT más aviso no comercial de Cambrian), lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM-C (ESM++), 36 capas, con predicción latente tipo JEPA en la capa final |
| Parámetros totales | 575.036.992 |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (modelo de secuencias de aminoácidos, no de lenguaje natural) |
| Licencia | Mixta upstream: MIT más aviso no comercial de Cambrian |
| Formato de pesos | safetensors; requiere `trust_remote_code` con la implementación ESM++ |
| Dimensión de embedding | 1.152 por residuo |
| Tamaño del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de proteínas de 36 capas y 575 millones de parámetros que sigue la familia ESM-C, ejecutado mediante el código ESM++ de Synthyra fijado en una revisión concreta. Se entrenó desde inicialización aleatoria sobre UniRef50 durante 71.000 pasos con semilla 42. La pérdida combina MLM, que enmascara y predice aminoácidos en el 20 % de las posiciones, con una pérdida JEPA: la última capa del modelo predice el estado oculto de la capa 18 de un profesor de 36 capas. El profesor ve la secuencia sin enmascarar y sus pesos se actualizan como media móvil de los del modelo estudiante.

La comparación controlada con un checkpoint MLM puro, al que se concedieron un 17 % más de actualizaciones para equiparar el coste computacional, arrojó que MLM + JEPA gana en 18 de 19 tareas con la semilla 42 y en 14 de 19 con una segunda semilla. No se documenta en la información disponible el número total de tokens procesados, la composición detallada del dataset más allá de UniRef50 ni el uso de RLHF/DPO.

## Capacidades

- Predicción de aminoácidos enmascarados mediante pipeline `fill-mask`.
- Extracción de embeddings por residuo de 1.152 dimensiones y representación de proteína por promediado.
- Modelado de lenguaje específico de secuencias de proteínas entrenado sobre UniRef50.
- Inferencia con `output_hidden_states=True` para acceder a estados internos.
- Compatible con Transformers 5.5.0 (probado por el autor) usando `attn_implementation="eager"`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en lenguaje natural.

## Casos de uso

- Anotación funcional de proteínas: generar embeddings de 1.152 dimensiones por residuo y promediarlos para entrenar clasificadores ligeros de familia o función en pipelines bioinformáticos.
- Predicción de variantes y mutaciones: usar `fill-mask` para puntuar aminoácidos plausibles en posiciones concretas y priorizar candidatos en estudios de mutagenesis.
- Búsqueda de homología y agrupamiento: indexar embeddings de proteínas sobre bases como UniRef para recuperación semántica o clustering de secuencias relacionadas.
- Filtrado de secuencias predichas por generadores: emplear la puntuación de verosimilitud del MLM para descartar proteínas generadas con baja plausibilidad.
- Representaciones para predicción estructural a downstream: servir como extractor de características congeladas para modelos de predicción de contactos o estructura secundaria.
- Análisis de secuencias en investigación académica: el modelo está pensado como checkpoint de estudio comparativo de métodos de preentrenamiento (MLM frente a MLM + JEPA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card solo indica el resultado comparativo agregado: MLM + JEPA superó a MLM solo en 18 de 19 tareas con la semilla 42 (con un 17 % más de actualizaciones para el baseline) y en 14 de 19 con una segunda semilla. No se detallan los nombres de las tareas ni las métricas concretas.

## Requesitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos (575 M en safetensors, 2,3 GB en el repo), la inferencia en fp32 rondaría los 2,3 GB de pesos más activaciones y depende de la longitud de la secuencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB podría ejecutar inferencia en precisión estándar, aunque el autor no publica recomendaciones.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 8 GB o más, siempre que se respete el requisito de `trust_remote_code` y `attn_implementation="eager"`.
- Opciones de despliegue: Transformers 5.5.0 con ESM++ (revisión fijada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESMC600M-scratch-MLM-JEPA | 575 M | no disponible | Gana a MLM solo en 18/19 tareas (semilla 42) | Mixta upstream (MIT + no comercial Cambrian) | Hugging Face |
| ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched | no disponible | no disponible | Baseline MLM con un 17 % más de actualizaciones | Mixta upstream | Hugging Face (enlace en la model card) |
| ESMplusplus_large (upstream, Synthyra) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos suficientes para comparar métricas numéricas con modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia mixta: el repositorio incluye un aviso no comercial de Cambrian en `NOTICE.txt`, por lo que el uso comercial no está garantizado y debe revisarse antes de producción.
- Requiere `trust_remote_code=True` y una revisión fijada del código ESM++, lo que implica ejecutar código remoto.
- El modelo es un checkpoint de investigación entrenado desde cero; no se documentan evaluaciones de sesgo, robustez ni calibración.
- Riesgo de alucinación en anotaciones: como modelo generativo de secuencias, puede producir aminoácidos plausibles pero biológicamente incorrectos; validar siempre con evidencia experimental o estructural.
- Uso restringido a secuencias de proteínas; no es un modelo de lenguaje natural ni multilingüe.
- Longitud de contexto máxima no documentada; secuencias muy largas pueden requerir truncado o segmentación.
- No se ofrece soporte de cuantización ni versiones optimizadas (GGUF, vLLM), lo que limita el despliegue en entornos de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA
- Aviso de licencia: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA/blob/main/NOTICE.txt
- Licencia MIT upstream: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA/blob/main/LICENSE
- Artículo ICLR 2027: https://openreview.net/forum?id=Y5mutDGK8R
- Preprint arXiv: https://arxiv.org/abs/2605.07554
- Colección de modelos ProteinJEPA: https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d
- Checkpoint MLM solo (baseline): https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched
- Código ESM++ upstream: https://huggingface.co/Synthyra/ESMplusplus_large
