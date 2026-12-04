# 4012sksk/sn92-gen-r2-mxf7

## Resumen

`sn92-gen-r2-mxf7` es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) publicado por el usuario `4012sksk` en Hugging Face. Se trata de un fine-tune (ajuste fino) del modelo `MachinePulseAI/karpo-decision-31B`, que a su vez aparece etiquetado en el repositorio con la familia `gemma4`, lo que sugiere que la arquitectura subyacente deriva de la familia Gemma de Google. El modelo se distribuye en formato safetensors con un tamaño de repositorio de 62,6 GB, coherente con pesos en precisión de 16 bits para su número de parámetros.

La relevancia de esta ficha es limitada y debe enmarcarse con cautela: el modelo cuenta con 2 descargas y 0 likes en el momento de la consulta, fue creado y actualizado el 1 de diciembre de 2026, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. No se ha publicado información sobre el pipeline, los idiomas soportados, los datos de entrenamiento ni los benchmarks. La model card accesible a través de la información proporcionada es prácticamente inexistente más allá de los metadatos.

Por tanto, esta ficha describe lo que puede verificarse objetivamente (arquitectura inferida, tamaño, licencia, formato y linaje del modelo base) y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada, evitando cualquier especulación sobre capacidades o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de la familia `gemma4`; no confirmada en la model card) |
| Parametros totales | 31.273.088.876 (≈31,3 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Los metadatos indican el tag `gemma4`, lo que apunta a que el modelo base `MachinePulseAI/karpo-decision-31B` pertenece a la familia Gemma 4 de Google, y por tanto `sn92-gen-r2-mxf7` sería un fine-tune sobre dicha arquitectura transformer. El número de parámetros (31,3 mil millones) es consistente con un modelo denso de esa escala, aunque no puede confirmarse si emplea mezcla de expertos (MoE) ni, en su caso, cuántos parámetros activos tendría.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o ajuste por instrucciones, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, modos de razonamiento, etc.). El nombre del repositorio (`sn92-gen-r2-mxf7`) sugiere una nomenclatura interna de experimento o checkpoint, sin que pueda deducirse de ella información técnica fiable.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31,3 mil millones de parámetros, aunque no está documentada en la model card.
- Razonamiento, código y matemáticas: no disponible (sin datos publicados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no constan en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

No se ha publicado ninguna descripción funcional de las capacidades del modelo más allá de su naturaleza como modelo de lenguaje derivado de `MachinePulseAI/karpo-decision-31B`.

## Casos de uso

Dado que no se han documentado capacidades específicas, los siguientes casos son aplicaciones genéricas plausibles para un modelo de lenguaje de ~31B parámetros, y deben validarse empíricamente antes de cualquier uso en producción:

- Generación y resumen de texto: uso como modelo base para tareas de redacción, resumen y reescritura, aprovechando su escala de 31,3 mil millones de parámetros, siempre que se confirme su calidad mediante evaluación propia.
- Asistencia en código: integración en entornos de desarrollo para autocompletado o explicación de fragmentos, previa verificación de su rendimiento en tareas de programación, que no está documentado.
- Clasificación y extracción de información: uso en pipelines de procesamiento de documentos (extracción de entidades, clasificación de textos) mediante prompting, sujeto a validación de precisión.
- Experimentación e investigación: al ser un fine-tune de un modelo base con licencia Apache 2.0, puede servir como punto de partida para experimentos de ajuste fino adicionales en entornos de investigación.
- Despliegue en infraestructura propia: al distribuirse en safetensors y con licencia permisiva, puede servirse en infraestructura controlada con frameworks como vLLM o TGI, una vez verificada la compatibilidad de la arquitectura.
- Evaluación comparativa de fine-tunes: útil para estudiar el efecto de ajustes finos sobre el modelo base `MachinePulseAI/karpo-decision-31B` en tareas concretas.

En todos los casos, la ausencia de benchmarks y de documentación obliga a realizar una evaluación propia antes de considerar su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP16 (≈62,6 GB de repositorio), se requieren aproximadamente 63 GB de VRAM solo para los pesos; con cuantización a 8 bits, en torno a 32 GB; a 4 bits, en torno a 16-18 GB (estimaciones teóricas, no confirmadas para este modelo).
- GPU recomendadas: para FP16, GPUs de 80 GB como A100 o H100, o múltiples GPUs de 24-48 GB; para cuantización 4 bits, una RTX 4090 (24 GB) podría alojar los pesos, aunque el rendimiento real no está documentado.
- ¿Cabe en consumer GPU? Posiblemente en cuantización de 4 bits en GPUs de 24 GB como la RTX 4090, pero no hay confirmación ni datos de latencia.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, sujeto a que la arquitectura sea compatible; no se ha publicado soporte oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo, por lo que la comparativa se limita a parámetros y licencia frente a alternativas de escala similar. Los datos de los modelos comparados se ofrecen a título orientativo y deben verificarse en sus respectivas fichas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sn92-gen-r2-mxf7` | ≈31,3 B | no disponible | apache-2.0 | Gated en Hugging Face |
| `MachinePulseAI/karpo-decision-31B` (base) | ≈31 B (según nombre) | no disponible | no disponible | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Hugging Face |
| Qwen2.5 32B (referencia de escala) | 32,5 B | 128K | Apache 2.0 | Hugging Face |

La comparación de rendimiento no es posible por falta de benchmarks publicados para `sn92-gen-r2-mxf7`.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card con detalles de entrenamiento, datos, idiomas ni evaluación, lo que impide conocer sesgos, alucinaciones o límites reales.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; sin evaluación publicada, no puede acotarse.
- Sesgos conocidos: no disponible; al desconocerse los datos de ajuste fino, no pueden identificarse sesgos específicos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no constan en los metadatos.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base `MachinePulseAI/karpo-decision-31B` y la familia Gemma subyacente no impongan restricciones adicionales que prevalezcan.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Madurez: 2 descargas y 0 likes; no hay evidencia de uso comunitario ni de validación independiente.
- Nomenclatura opaca: el nombre del repositorio no aporta información sobre el propósito del ajuste ni sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-mxf7
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
