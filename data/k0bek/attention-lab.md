# k0bek/attention-lab

## Resumen

attention-lab es un conjunto de cinco checkpoints de investigación creados por el usuario k0bek que comparan cinco mecanismos de atención distintos (MHA, GQA, MQA, SWA y MLA) entrenados desde cero en PyTorch sobre exactamente los mismos datos y con el mismo presupuesto de cómputo. El objetivo del proyecto no es ofrecer un modelo utilizable en producción, sino aislar el efecto del mecanismo de atención en el rendimiento final, manteniendo constantes el resto de variables (datos, número de pasos, arquitectura).

Los cinco checkpoints tienen aproximadamente 6,9 millones de parámetros (con variaciones entre 6,23 y 6,92 millones según la variante) y se entrenaron sobre el dataset roneneldan/TinyStories, por lo que solo generan historias infantiles sencillas en inglés. El repositorio ocupa 0,1 GB y contiene pesos en formato PyTorch crudo (`state_dict`), no en formato Hugging Face Transformers, por lo que requieren el código del proyecto original para cargarse.

La relevancia actual del proyecto es metodológica: proporciona una comparación controlada, reproducible y pública de mecanismos de atención que normalmente se comparan a escalas mucho mayores y con diferencias entre configuraciones que ocultan el efecto real de cada mecanismo. Los resultados publicados muestran una diferencia total de 0,081 nats de pérdida de validación entre todas las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con cinco variantes de atención (MHA, GQA, MQA, SWA, MLA) |
| Parámetros totales | 6.229.248 (MQA) a 6.917.376 (MHA y SWA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la ventana de SWA es de 64 tokens |
| Tipos de cuantización | No disponible (pesos en PyTorch crudo, sin GGUF ni safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch crudo (`.pt`) con diccionario `{"model": state_dict, "config": {...}}` |

## Arquitectura y entrenamiento

Los modelos están implementados desde cero en PyTorch sin usar `nn.MultiheadAttention`, `nn.Transformer` ni clases de Hugging Face Transformers. Cada variante de atención está escrita de forma explícita en el código para que las diferencias sean visibles. Las cinco variantes implementadas son MHA (atención multi-cabeza clásica, usada como línea base), GQA (grouped-query attention con 2 cabezas KV), MQA (multi-query attention con 1 cabeza KV), SWA (sliding-window attention con ventana de 64 tokens) y MLA (multi-head latent attention con dimensión latente 64).

Todos los checkpoints se entrenaron con el mismo dataset (roneneldan/TinyStories), el mismo presupuesto y el mismo procedimiento, de modo que la única variable distinta entre ellos es el mecanismo de atención. El repositorio no indica el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; dado que se trata de un experimento de investigación con 6,9 millones de parámetros y datos sintéticos, no hay evidencia de ello.

## Capacidades

- Generación de texto en inglés limitada a historias infantiles sencillas del estilo de TinyStories.
- Comparación controlada de mecanismos de atención (MHA, GQA, MQA, SWA, MLA) con métricas de pérdida de validación y perplejidad.
- Medición de velocidad de decodificación en tokens por segundo para cada variante.
- Análisis del tamaño de la caché KV, que es el objetivo real de las variantes GQA, MQA y MLA.
- Reproducción de resultados mediante el código del proyecto original.
- No incluye tool calling, soporte de agentes, multilingüe, visión ni modo de razonamiento.

## Casos de uso

- Investigación sobre mecanismos de atención: comparar de forma controlada el impacto de GQA, MQA, SWA y MLA frente a MHA en un entorno reproducible y de bajo coste computacional.
- Docencia y aprendizaje: usar los checkpoints como referencia para entender implementaciones desde cero de cada mecanismo de atención sin abstracciones de frameworks.
- Estudio de compresión de caché KV: analizar cómo GQA (2 cabezas KV), MQA (1 cabeza KV) y MLA (latente 64) reducen el tamaño de la caché respecto a MHA, con las tablas de tamaño de caché y velocidad incluidas en `RESULTS.md`.
- Experimentos de ablación rápidos: el coste de entrenar 6,9 millones de parámetros sobre TinyStories permite iterar sobre hipótesis de arquitectura en pocas horas y con una sola GPU de consumo.
- Validación de pipelines de investigación: servir de banco de pruebas para verificar que un framework o rutina de evaluación reproduce correctamente el entrenamiento y la inferencia de transformers pequeños.
- Análisis de la relación localidad-contexto: el resultado de SWA (ventana 64) como mejor variante en TinyStories sirve como caso de estudio sobre cuándo la atención local supera a la global en datos de contexto corto.

## Benchmarks y rendimiento

| Variante | Parámetros | Parámetros de atención | Pérdida val. final | Diferencia vs. línea base | Perplejidad | tok/s |
|---|---|---|---|---|---|---|
| MHA (línea base) | 6.917.376 | 1.572.864 | 2,5726 | +0,0000 | 13,1 | 7.741 |
| GQA (2 cabezas KV) | 6.327.552 | 983.040 | 2,5893 | +0,0167 | 13,3 | 7.645 |
| MQA (1 cabeza KV) | 6.229.248 | 884.736 | 2,5862 | +0,0136 | 13,3 | 7.865 |
| SWA (ventana 64) | 6.917.376 | 1.572.864 | 2,5303 | −0,0423 | 12,6 | 7.759 |
| MLA (latente 64) | 6.647.424 | 1.302.912 | 2,6110 | +0,0384 | 13,6 | 7.780 |

El propio autor advierte que la horquilla completa entre variantes es de 0,081 nats y que las diferencias entre posiciones contiguas (por ejemplo, MQA frente a GQA, con 0,0031 nats) no son resolubles con una sola semilla. Solo las conclusiones de los extremos (SWA gana, MLA pierde) están respaldadas por el experimento; el orden intermedio no.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 6,9 millones de parámetros en fp32, los pesos ocupan aproximadamente 28 MB, más la caché KV. Cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3050 o superior) o CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual y en portátiles integrados.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los checkpoints son PyTorch crudos con arquitecturas personalizadas sin `AutoModel`. Se cargan con `torch.load` y el código del proyecto `attention-lab`.
- Latencia y throughput estimados: el autor publica 7.741 tok/s (MHA), 7.645 tok/s (GQA), 7.865 tok/s (MQA), 7.759 tok/s (SWA) y 7.780 tok/s (MLA), sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| attention-lab (k0bek) | 6,2–6,9 M | Ventana SWA de 64 tokens; contexto global no disponible | MIT | PyTorch crudo (`.pt`) | Hugging Face |
| Modelos TinyStories comunes (por ejemplo, TinyStories-1M y TinyStories-33M) | 1M–33M | Dependiente del modelo | Varía (MIT en algunos) | safetensors/GGUF en Transformers | Hugging Face |
| GPT-2 pequeño | 124 M | 1.024 tokens | MIT | safetensors/GGUF | Hugging Face |

Los modelos TinyStories estándar están orientados a generación de historias infantiles y se cargan directamente con Transformers, mientras que attention-lab está diseñado explícitamente como banco de pruebas de mecanismos de atención y no como modelo generativo utilizable.

## Limitaciones y advertencias

- El autor indica explícitamente que son checkpoints de investigación para una comparación controlada, no modelos para generar contenido.
- Con 6,9 millones de parámetros solo escriben historias infantiles sencillas; no son aptos para tareas generales.
- Solo soportan inglés y el dominio TinyStories.
- Los pesos están en formato PyTorch crudo; no hay integración con Transformers ni cuantizaciones (GGUF, GPTQ, AWQ).
- Una sola semilla por variante: las diferencias intermedias en la tabla (MQA, GQA, MLA) no son estadísticamente resolubles.
- Riesgo de alucinación y sesgos de TinyStories (vocabulario infantil, estructuras narrativas simples) presentes en cualquier uso fuera del dominio.
- Licencia MIT, por lo que el uso comercial está permitido, pero la utilidad práctica fuera de investigación es muy limitada.
- No se documenta el hardware usado en las mediciones de tok/s, por lo que las cifras de rendimiento no son directamente extrapolables.

## Enlaces

- [Hugging Face: k0bek/attention-lab](https://huggingface.co/k0bek/attention-lab)
- [Dataset roneneldan/TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories)
- `RESULTS.md` del repositorio del proyecto (tablas de tamaño de caché y velocidad de decodificación): referencia mencionada en la model card, sin URL pública disponible.
