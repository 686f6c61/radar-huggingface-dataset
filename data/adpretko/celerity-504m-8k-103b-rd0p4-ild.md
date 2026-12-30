# adpretko/celerity-504m-8k-103b-rd0p4-ild

## Resumen
Celerity 504M 8K es un experimento de investigación publicado por el usuario adpretko (perteneciente a la familia de modelos Celerity), con un tamaño aproximado de 504 millones de parámetros y una longitud de contexto de 8K tokens, según se deduce del identificador del repositorio y de su propio nombre interno. El checkpoint corresponde a un experimento de entrenamiento etiquetado como `cp_504_msl8k_103b/rd_0.4_ild_cbcore2.6.0`, con un dataset nominal de 103B tokens y configuraciones de regularización por dropout (RD 0.4 e ILD), datos todos ellos extraídos del identificador y de la model card.

El modelo se publica fundamentalmente como artefacto reproducible de investigación: la model card documenta el checkpoint final (`checkpoint_18608.mdl`), la revisión del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`), la conversión a `bfloat16` y la carga obligatoria mediante `trust_remote_code=True`, además de remitir a `training_provenance.json` para más detalles.

Su relevancia ahora es limitada en términos de producción, ya que cuenta con 0 descargas y 0 likes en Hugging Face, sin licencia, idiomas ni pipeline declarados. Es relevante para quienes quieran inspeccionar o replicar la configuración de entrenamiento de la familia Celerity, no como modelo listo para uso general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo `celerity` con código personalizado (`custom_code`), no se detalla el tipo interno (transformer/MoE/SSM) |
| Parametros totales | Aproximadamente 504M (según el nombre del modelo: `504m`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Aproximadamente 8K tokens (según el nombre: `8k`) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye convertido a `bfloat16` |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Pesos PyTorch convertidos a `bfloat16` (tamaño del repo: 1.0 GB) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna más allá de la etiqueta `celerity` y de la necesidad de cargar el modelo con código personalizado (`trust_remote_code=True`), lo que implica que la implementación reside en scripts dentro del repositorio o en una librería asociada. El identificador del experimento (`cp_504_msl8k_103b/rd_0.4_ild_cbcore2.6.0`) sugiere un entrenamiento con 504M de parámetros, longitud máxima de secuencia de 8K (`msl8k`), sobre 103B tokens (`103b`), con configuraciones de dropout (`rd_0.4`, `ild`) y una revisión interna de código base `cbcore2.6.0`.

La model card no informa sobre la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como atención lineal o decodificación especulativa. Indica que el checkpoint final corresponde a `checkpoint_18608.mdl`, que la conversión se hizo con la revisión del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`, que el modelo se distribuye en `bfloat16` para inferencia y que debe usarse con `model.eval()`. Para más trazabilidad se remite a `training_provenance.json`.

## Capacidades
- Generación de texto con ventana de contexto aproximada de 8K tokens, siempre que la implementación personalizada del modelo lo permita.
- No se documentan capacidades específicas de razonamiento, matemáticas o generación de código.
- Soporte de tool calling o function calling: no disponible en la información.
- Soporte de agentes o razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Investigación de configuraciones de entrenamiento: el modelo sirve como referencia reproducible para estudiar el efecto de las configuraciones de dropout (RD 0.4, ILD) sobre un presupuesto de 103B tokens, combinando el checkpoint con el `training_provenance.json` adjunto.
- Reproducción y validación de checkpoints: útil para equipos que quieran verificar la conversión a `bfloat16` y la carga con `trust_remote_code=True` en un entorno controlado, usando `model.eval()`.
- Experimentos de fine-tuning a pequeña escala: con aproximadamente 504M de parámetros y 1,0 GB de pesos en `bfloat16`, el modelo es manejable para probar protocolos de ajuste fino en un repositorio de investigación.
- Evaluación de robustez frente a dropout: al haberse entrenado con configuraciones de dropout elevadas (RD 0.4 e ILD), puede emplearse como caso de estudio sobre calibración y estabilidad, siempre que se aporten benchmarks propios.
- Benchmarking interno de la familia Celerity: con contexto de aproximadamente 8K tokens, se puede integrar en una batería comparativa frente a otros checkpoints de la misma familia identificados por `cbcore2.6.0`.
- Docencia y formación: como ejemplo didáctico de publicación de un modelo con código personalizado, checkpoint concreto y trazabilidad de conversión mediante revisión de conversor.

Ninguno de estos casos debe plantearse como aplicación de producción: no hay licencia ni benchmarks publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en `bfloat16` (tamaño del repo: 1,0 GB); la memoria adicional para estados de atención y caché KV con 8K de contexto no está documentada, pero conviene presupuestar varios GB según el batch.
- GPU recomendadas: no disponibles. Un modelo de aproximadamente 504M de parámetros cabe en cualquier GPU de consumo moderna con al menos 4 GB de VRAM sin cuantización adicional.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que la implementación personalizada (`trust_remote_code=True`) sea compatible con el entorno CUDA instalado.
- Opciones de despliegue: no disponibles. La model card solo indica carga con `trust_remote_code=True` y `model.eval()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber archivos GGUF documentados no se puede asumir compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La model card no aporta información sobre modelos comparables, benchmarks ni contexto competitivo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 504M 8K (`adpretko/celerity-504m-8k-103b-rd0p4-ild`) | ~504M | ~8K tokens | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativa comparable en tamaño (~500M, transformer) | ~500M | no disponible | no disponible | no disponible | no disponible |
| Alternativa comparable de la familia Celerity | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el dataset y su composición no se detallan.
- Riesgo de alucinación: no evaluado; al no existir benchmarks ni evaluación cualitativa, no se puede estimar su calidad de generación.
- Limitaciones de contexto o idioma: el contexto aproximado es de 8K tokens según el nombre del modelo y no hay idiomas declarados.
- Restricciones de licencia: la licencia figura como no disponible, por lo que no se puede asumir uso comercial permitido.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar los scripts antes de cargarlo en entornos compartidos o sensibles.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-30), sin pipeline declarado; no hay evidencia de mantenimiento ni soporte.
- Modo de inferencia: la model card exige usar `model.eval()`; no hacerlo puede producir resultados inconsistentes por el dropout.
- Trazabilidad incompleta: los detalles de entrenamiento y evaluación se delegan a `training_provenance.json` y a una revisión de conversor concreta, lo que dificulta reproducir el entorno sin esos archivos.
- No apto para producción sin evaluación adicional: no hay benchmarks, licencia ni documentación de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p4-ild
- No se han encontrado en la información proporcionada otros enlaces relevantes (papel, blog, repositorio o demo).
