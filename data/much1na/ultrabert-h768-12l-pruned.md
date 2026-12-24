# much1na/ultrabert-h768-12L-pruned

## Resumen

ultrabert-h768-12L-pruned es una version podada del modelo encoder dmis-lab/UltraBERT-150M, publicada por el usuario much1na en Hugging Face. El modelo original tenia 24 capas y este derivado conserva 12 (las capas impares), lo que reduce el encoder a unos 94 millones de parametros y el total de pesos a 133.319.424 parametros segun los metadatos del Hub.

La tarea declarada es fill-mask (modelado de lenguaje enmascarado) en ingles, con arquitectura transformer tipo encoder y licencia Apache 2.0. No se ha realizado reentrenamiento posterior al podado, por lo que el modelo conserva los pesos del original en las capas seleccionadas y hereda su comportamiento en la medida en que la eliminacion de capas lo permite.

Es relevante como ejemplo de compresion estructural de encoders para reducir coste de inferencia y huella de memoria en tareas de representacion de texto, aunque su utilidad practica queda condicionada por la ausencia de evaluacion publicada tras el podado. El repositorio ocupa 0.5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (variante UltraBERT), 12 capas, dimension oculta 768 |
| Parametros totales | 133.319.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de dmis-lab/UltraBERT-150M. La modificacion aplicada es un podado de profundidad: se pasa de 24 a 12 capas conservando las capas impares del modelo original. Segun la model card, el encoder resultante tiene 94 millones de parametros y no fue reentrenado tras el podado, de modo que no hay fase de recuperacion de rendimiento ni ajuste fino posterior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas adicionales. El modelo requiere codigo personalizado (`custom_code` en los tags del Hub) y se distribuye mediante la libreria transformers.

## Capacidades

- Relleno de mascaras (fill-mask) en ingles, tarea principal declarada en el pipeline.
- Generacion de representaciones contextuales de texto a partir de un encoder de 12 capas.
- Procesamiento de texto en ingles exclusivamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Relleno de mascaras en textos en ingles: el modelo puede predecir tokens enmascarados en frases para tareas de asistencia de escritura o correccion, aprovechando su naturaleza de encoder bidireccional.
- Extraccion de caracteristicas para clasificacion de texto: al ser un encoder de 768 dimensiones, sus representaciones pueden alimentar clasificadores ligeros en tareas como analisis de sentimiento o deteccion de spam, con menor coste que el modelo de 24 capas.
- Busqueda semantica y recuperacion de documentos: las representaciones del encoder permiten indexar y comparar embeddings de pasajes en ingles para sistemas de recuperacion.
- Prototipado en entornos con recursos limitados: la reduccion a 12 capas disminuye la memoria y el tiempo de inferencia frente al UltraBERT-150M original, lo que facilita pruebas en GPU de consumo.
- Filtrado previo en pipelines de datos: puede usarse para puntuar o enmascarar fragmentos de texto en procesos de limpieza y aumentacion de datos en ingles.
- Investigacion sobre podado de encoders: sirve como referencia para estudiar el impacto de eliminar capas sin reentrenamiento en tareas de representacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5-1 GB en precision completa (fp32) para los 133 millones de parametros, y menos de 0.5 GB en fp16; el tamano del repositorio es de 0.5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40) e incluso en CPU.
- Opciones de despliegue: transformers con codigo personalizado; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ultrabert-h768-12L-pruned | 133.319.424 | no disponible | no disponible | Apache 2.0 | Hugging Face (much1na) |
| dmis-lab/UltraBERT-150M | no disponible en la informacion (modelo base, 24 capas) | no disponible | no disponible | no disponible | Hugging Face (dmis-lab) |
| Alternativas de encoder en ingles de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no fue reentrenado tras el podado de 24 a 12 capas, por lo que es esperable una perdida de calidad respecto al modelo base; no hay evaluacion publicada que cuantifique dicha perdida.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al derivar del modelo base, hereda los sesgos de este, que no se detallan.
- Requiere codigo personalizado (`custom_code`), lo que puede complicar la integracion en entornos de produccion y la compatibilidad con herramientas de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base dmis-lab/UltraBERT-150M, cuya licencia no se detalla en la informacion disponible.
- El repositorio no registra descargas ni likes, y no hay documentacion sobre contexto maximo, cuantizacion ni rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/ultrabert-h768-12L-pruned
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
