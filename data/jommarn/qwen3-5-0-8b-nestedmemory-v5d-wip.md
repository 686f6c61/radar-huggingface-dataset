# Jommarn/Qwen3.5-0.8B-NestedMemory-v5d-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v5d-wip es un checkpoint experimental derivado del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Jommarn dentro del proyecto NestedMemory. El modelo no es un lanzamiento oficial, sino una ejecución intermedia de investigación conservada para su análisis. Su objetivo es explorar la escritura y lectura de memoria personal a largo plazo dentro de la propia capa de memoria del modelo, con un tamano fijo y sin recurrir a RAG (retrieval-augmented generation).

El modelo se distribuye principalmente como un fichero de pesos de la capa de memoria (`_mem.pt`, de unos 50 MB) que debe combinarse con el state dict de un checkpoint base del mismo proyecto (`unified_nested_L18_v5b_blank.pt`). El repositorio completo ocupa 1,6 GB, lo que incluye los artefactos de evaluación en la carpeta `results/`. La licencia declarada es Apache 2.0.

Su relevancia es fundamentalmente investigadora: propone una arquitectura de memoria anidada (nested memory) en la que el estado persistente se integra en el modelo en lugar de gestionarse externamente. Al tratarse de un work in progress con cero descargas y sin model card detallada sobre datos de entrenamiento o evaluación, debe considerarse material de laboratorio y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) con capa de memoria anidada de tamano fijo |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); fichero de memoria `_mem.pt` (~50 MB) sobre state dict base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros, y anade una capa de memoria anidada de tamano fijo. Segun la model card, la memoria personal se escribe y se lee dentro de la propia capa de memoria del modelo, sin usar RAG ni un almacen externo de recuperacion. El checkpoint distribuido contiene unicamente los pesos de esa capa de memoria; el modelo completo se reconstruye cargando el state dict del checkpoint base del proyecto (`unified_nested_L18_v5b_blank.pt`) y actualizandolo con el fichero `_mem.pt` mediante `sd.update(...)`.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el mecanismo exacto de escritura/lectura de la memoria anidada ni su integracion con la atencion del transformer. La nomenclatura "L18" del checkpoint base sugiere una capa de memoria asociada a la capa 18, pero este dato no se confirma en la model card.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-0.8B.
- Memoria personal a largo plazo integrada en la capa de memoria del modelo, con tamano fijo y sin RAG.
- Escritura y lectura de estado de memoria dentro del propio modelo (nested learning).
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre memoria en modelos de lenguaje: sirve como banco de pruebas para estudiar como se comporta una capa de memoria anidada de tamano fijo frente a enfoques basados en RAG, comparando calidad de recuperacion y coste computacional.
- Reproduccion de experimentos del proyecto NestedMemory: permite cargar el checkpoint base y aplicar el fichero `_mem.pt` para replicar las evaluaciones recogidas en `results/` y verificar resultados.
- Analisis de olvido y retencion de informacion: al tener memoria de tamano fijo, es util para medir que informacion persiste y cual se descarta cuando el estado se satura.
- Desarrollo de asistentes con memoria de usuario en entornos de laboratorio: permite prototipar conversaciones multi-turno donde el modelo conserva preferencias del usuario sin infraestructura de recuperacion externa.
- Estudio de eficiencia en despliegue: al ser un modelo de 0,8B, permite experimentar con memoria integrada en hardware modesto y comparar el coste frente a soluciones con base de datos vectorial.
- Base para futuros fine-tunes del proyecto: el checkpoint puede servir como punto de partida para iteraciones posteriores (v5e, v6) dentro de la misma linea de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones se encuentran en la carpeta `results/` del repositorio, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,8B, en precision completa (fp16) requeriria aproximadamente 1,6 GB solo para pesos; en cuantizacion de 8 bits, en torno a 0,8 GB, y en 4 bits, alrededor de 0,4-0,5 GB, mas overhead de activaciones y contexto. Estas cifras son estimaciones a partir del tamano del modelo base, no datos confirmados para este checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) deberia poder alojar el modelo base; para entrenamiento o evaluacion de la capa de memoria se recomienda al menos una GPU con 16-24 GB (RTX 4090, A100).
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con 8 GB o mas, dado el tamano del modelo base.
- Opciones de despliegue: no se documentan en la model card. Al distribuirse como ficheros `.pt` de PyTorch y requerir una reconstruccion manual del state dict, no hay integracion directa conocida con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria integrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v5d-wip | 0,8B | no disponible | Si (capa anidada de tamano fijo) | Apache 2.0 | Checkpoint experimental, 0 descargas |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | No | Apache 2.0 (segun modelo base) | Publico en Hugging Face |
| Enfoques con RAG sobre modelos pequenos | Variable | Depende del retriever | No (externa) | Variable | Ampliamente disponibles |

La comparacion con alternativas de memoria integrada en modelos de 0,8B no esta disponible en la informacion proporcionada, ya que se trata de una linea de investigacion poco comun y sin resultados publicados en la model card.

## Limitaciones y advertencias

- Es un checkpoint work in progress, no un lanzamiento: el propio autor lo etiqueta como "Not a release" e intermedio de investigacion.
- No se puede usar directamente: requiere combinar el fichero `_mem.pt` con el state dict base `unified_nested_L18_v5b_blank.pt` del mismo proyecto, lo que anade complejidad y riesgo de error en la reconstruccion.
- Ausencia total de datos de evaluacion publicados en la informacion disponible: sin benchmarks, sin metricas de calidad y sin comparaciones verificables.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Capacidad de memoria de tamano fijo: puede saturarse y perder informacion antigua sin un mecanismo de gestion documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion.
- Sesgos del modelo base Qwen3.5-0.8B no documentados en esta ficha.
- Aunque la licencia es Apache 2.0, la falta de documentacion sobre el entrenamiento y los datos dificulta evaluar su idoneidad para uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5d-wip
- Checkpoint base del proyecto: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
