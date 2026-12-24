# much1na/ettin-h1024-12L-pruned

## Resumen

`much1na/ettin-h1024-12L-pruned` es un modelo encoder de tipo ModernBERT derivado de `jhu-clsp/ettin-encoder-400m`, publicado por el usuario much1na en Hugging Face. Se trata de un proceso de poda (pruning) que reduce el modelo original de 400 millones de parametros a aproximadamente 200 millones, segun los metadatos del Hub (199.765.184 parametros de pesos completos), eliminando capas del encoder. El modelo resultante mantiene la cabeza de enmascaramiento de tokens (`fill-mask`) y los pesos en formato safetensors, con un tamano de repositorio de 0,8 GB.

El modelo esta orientado a tareas de encoder: representaciones de texto y relleno de mascaras (masked language modeling). Su relevancia es limitada y experimental: se trata de una poda publicada sin model card detallada, sin metricas de evaluacion y con cero descargas y cero likes en el momento de la consulta. No debe confundirse con un modelo listo para produccion, sino con un artefacto derivado que requiere validacion propia.

La ficha que sigue documenta exclusivamente la informacion disponible en los metadatos del Hub y en la model card del autor, indicando de forma explicita los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 199.765.184 (metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a ModernBERT, segun las etiquetas del Hub (`modernbert`) y el pipeline `fill-mask`. El nombre del repositorio (`ettin-h1024-12L-pruned`) y la model card indican un proceso de poda sobre `jhu-clsp/ettin-encoder-400m`: la model card menciona "ettin 400m pruned to 14 layers", mientras que el identificador del repositorio referencia 12 capas (`12L`). Esa discrepancia entre el nombre del repositorio y la descripcion de la model card no se resuelve en la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre si se realizo un fine-tuning de recuperacion tras la poda. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia poda estructural del encoder. La model card es minima y no incluye hiperparametros de poda ni criterios de seleccion de capas.

## Capacidades

- Relleno de mascaras (masked language modeling) mediante el pipeline `fill-mask` de transformers.
- Generacion de representaciones de texto para tareas de encoder (clasificacion, extraccion de caracteristicas), condicionada a que la poda no haya degradado la calidad; no hay evaluacion publicada que lo confirme.
- Procesamiento en ingles unicamente, segun el campo `language: en`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No hay informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento.

## Casos de uso

- Relleno de mascaras en herramientas de autocompletado: el modelo puede usarse con el pipeline `fill-mask` para sugerir tokens en textos en ingles, aunque la falta de evaluacion impide garantizar la calidad frente al modelo base.
- Experimentacion con poda de encoders: sirve como punto de partida para estudiar el impacto de reducir capas en un ModernBERT de 400 millones de parametros.
- Extraccion de embeddings para clasificacion de textos en ingles: al ser un encoder, puede alimentar clasificadores lineales o cabezas de clasificacion, siempre que se valide el rendimiento tras la poda.
- Prototipos de bajo coste en CPU o GPU consumer: con unos 200 millones de parametros y 0,8 GB de pesos en safetensors, es viable para pruebas locales de NLP en ingles.
- Comparativas academicas de eficiencia: permite medir latencia y memoria frente a `jhu-clsp/ettin-encoder-400m` en el mismo entorno.
- Base para fine-tuning ligero en tareas especificas de ingles (clasificacion, NER) cuando el presupuesto de computo es reducido, asumiendo que la poda puede reducir la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en safetensors (pesos completos de 199.765.184 parametros); en FP32 se situaria en torno a 0,8 GB y en FP16 alrededor de 0,4 GB, calculado a partir del numero de parametros, sin datos oficiales del autor.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3090, RTX 4090) es sobradamente suficiente, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: si, por tamano de pesos; no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: transformers (libreria declarada), compatibilidad con endpoints del Hub; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| much1na/ettin-h1024-12L-pruned | 199.765.184 | No disponible | MIT | Hugging Face, 0 descargas |
| jhu-clsp/ettin-encoder-400m | 400 millones (modelo base) | No disponible | No disponible en la informacion | Hugging Face |
| ModernBERT (familia base) | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |

La comparativa se limita al modelo base declarado; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes; no hay evidencia publica de calidad tras la poda.
- Discrepancia no resuelta entre el nombre del repositorio (12 capas) y la model card (14 capas).
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion y de degradacion de calidad no evaluado: no existen benchmarks publicados.
- Licencia MIT, permisiva para uso comercial, pero sin garantias del autor sobre el rendimiento.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo.
- No hay informacion sobre sesgos, datos de entrenamiento ni procedencia del dataset.
- Al ser un modelo de tipo `fill-mask`, no esta disenado para generacion de texto libre ni para tareas de chat.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/ettin-h1024-12L-pruned
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
