# johnlockejrr/Flint-v1.1-abliterated-GGUF

## Resumen

Flint-v1.1-abliterated-GGUF es una cuantización GGUF derivada de RecursiveSI/flint-v1.1, un modelo de lenguaje con arquitectura MoE (Mixture of Experts) de aproximadamente 39.800 millones de parámetros totales. La versión aquí documentada es una variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante técnicas de abliteración, y ha sido adaptada específicamente para su uso con Loom, un runtime de inferencia propio del autor de la cuantización (johnlockejrr).

El autor de esta ficha (johnlockejrr) parte de la cuantización Mix-22G de orcarouter y modifica dos planos de expertos (`blk.{2,3}.ffn_up_exps.weight`) que estaban en IQ3_XXS y carecían de decodificador Loom, recuantizándolos a Q8_0. El resto de tensores se mantiene idéntico a Mix-22G. El resultado es un único archivo GGUF de aproximadamente 22,3 GB que puede servirse con Loom.

El modelo es relevante para desarrolladores que necesitan desplegar un MoE de casi 40B parámetros en hardware limitado, sacrificando parte de la precisión de cuantización en dos capas concretas para ganar compatibilidad con un runtime específico. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "abliterated" del modelo implica consideraciones éticas y de seguridad que deben evaluarse antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; etiqueta "moe" en el repo |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Mix-22G con 2 tensores recuantizados de IQ3_XXS a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint-v1.1 es un transformer con arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio. No se dispone de información detallada sobre el número de expertos, la estrategia de enrutamiento, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o similares. La model card del repositorio cuantizado no incluye estos datos y la información proporcionada no los detalla.

La innovación técnica destacable de esta ficha concreta no está en el entrenamiento, sino en el proceso de cuantización: se parte de la mezcla Mix-22G de orcarouter y se identifican dos planos de expertos (`blk.{2,3}.ffn_up_exps.weight`) que estaban en IQ3_XXS y no tenían decodificador disponible en Loom. Estos dos tensores se desquantizan y se vuelven a almacenar en Q8_0, lo que incrementa el tamaño del archivo pero garantiza compatibilidad total con el runtime Loom. El resto de tensores permanece idéntico a Mix-22G. Adicionalmente, la variante "abliterated" implica que se han eliminado las direcciones de rechazo del modelo base, un proceso que modifica los pesos para reducir la probabilidad de respuestas negativas ante ciertas peticiones.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades heredadas del modelo base Flint-v1.1, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales: variante abliterated (sin direcciones de rechazo); compatible con el runtime Loom; etiqueta "imatrix" en los tags, lo que sugiere que la cuantización se ha guiado por una matriz de importancia.

## Casos de uso

- Despliegue en entornos con Loom: el modelo está específicamente empaquetado para servirse con el runtime Loom, por lo que es adecuado para infraestructuras que ya utilicen este stack y necesiten un MoE de ~40B parámetros en un único archivo GGUF de ~22 GB.
- Investigación sobre abliteración: útil para estudiar el efecto de la eliminación de direcciones de rechazo en modelos MoE, comparando el comportamiento con el modelo base RecursiveSI/flint-v1.1 y con la versión no abliterated.
- Generación de texto conversacional en local: con 22,3 GB de pesos, puede ejecutarse en GPUs de consumo alto (24 GB de VRAM o más) o en configuraciones multi-GPU, permitiendo prototipado de asistentes conversacionales sin depender de APIs externas.
- Experimentación con cuantizaciones híbridas: sirve como caso de estudio de mezclas de cuantización (IQ3_XXS + Q8_0) y su impacto en calidad frente a cuantizaciones uniformes.
- Evaluación de seguridad y alineamiento: al ser una variante abliterated, es apropiado para auditorías de robustez y para medir la eficacia de los filtros de seguridad en pipelines de moderación.
- Fine-tuning ligero o adaptación con LoRA: al estar en formato GGUF y con licencia Apache 2.0, puede servir de base para experimentos de adaptación, aunque el formato GGUF limita el entrenamiento directo y requeriría reconversión a safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 22,3 GB; se necesita al menos esa cantidad de VRAM para cargar todos los pesos en GPU, más overhead para el contexto y el estado de la KV cache. Con contexto largo, se recomienda prever 24-28 GB.
- GPU recomendadas: A100 40GB, H100, L40S, RTX 4090 (24 GB, justo al límite), RTX 3090 (24 GB). Para mayor margen, A6000 (48 GB) o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con contexto moderado; en GPUs de 16 GB requeriría offloading parcial a CPU/RAM.
- Opciones de despliegue: Loom (runtime para el que está empaquetado), llama.cpp, y potencialmente otros runtimes compatibles con GGUF, aunque la recuantización específica a Q8_0 en dos tensores está pensada para Loom.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-GGUF (este) | ~39,8B (MoE) | no disponible | Apache 2.0 | GGUF Mix-22G | Abliterated, optimizado para Loom |
| RecursiveSI/flint-v1.1 | ~39,8B (MoE) | no disponible | no disponible | safetensors | Modelo base original, sin abliterar |
| orcarouter/Flint-v1.1-abliterated-GGUF | ~39,8B (MoE) | no disponible | no disponible | GGUF Mix-22G | Abliterated, sin adaptación a Loom |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina las direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es recomendable para aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual para este modelo.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar un rendimiento óptimo en contextos largos o en idiomas distintos del inglés.
- La recuantización de solo dos tensores a Q8_0 puede introducir inconsistencias de precisión entre capas, con impacto desconocido en la calidad final.
- Licencia Apache 2.0 permite uso comercial, pero el carácter abliterated puede entrar en conflicto con políticas de plataformas o requisitos regulatorios; se recomienda revisión legal y ética.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni reportes de calidad.
- La fecha de creación indicada (2026-12-03) es futura respecto a la fecha habitual de consulta; verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Flint-v1.1-abliterated-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Cuantización upstream: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-GGUF
- Paquete Loom companion: https://huggingface.co/johnlockejrr/Flint-v1.1-abliterated-loom
