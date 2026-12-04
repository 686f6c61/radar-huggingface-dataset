# estrema/sn92-r2-g

## Resumen

estrema/sn92-r2-g es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario estrema en Hugging Face. Con 31.273.088.876 parametros totales y pesos en formato safetensors, se trata de un modelo de gran tamano orientado a tareas de decision y razonamiento, presumiblemente vinculado al ecosistema de subredes de Bittensor (la etiqueta sn92 hace referencia a la subred 92 de dicha red). La nomenclatura "reax" sugiere un entrenamiento con refuerzo o un pipeline de alineacion propio del autor.

El modelo hereda la base de karpo-decision-31B, un modelo de 31B parametros especializado en toma de decisiones, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificacion. El repositorio tiene un tamano de 62,6 GB, coherente con pesos en precision completa o semi-precision (bf16/fp16) para un modelo de 31B parametros.

La relevancia de esta ficha es limitada por la escasez de informacion publica: no hay model card detallada, no se especifican idiomas, contexto ni datos de entrenamiento, y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. Aun asi, se documentan a continuacion los datos verificables y las estimaciones tecnicas derivadas del tamano y la arquitectura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MachinePulseAI/karpo-decision-31B; no se detalla en la model card) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors, admite conversion a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo mas alla de su filiacion: es un fine-tune de MachinePulseAI/karpo-decision-31B, un modelo de 31B parametros. Por el tamano y el formato de pesos (safetensors, 62,6 GB), se trata de un transformer decoder-only en precision bf16/fp16, sin indicios de arquitectura MoE (los parametros totales coinciden con los de un modelo denso de 31B). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o entrenamiento con refuerzo (la etiqueta "reax" podria sugerir esto ultimo, pero no se confirma).

Tampoco se detallan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La ausencia de model card detallada y de informacion sobre el proceso de ajuste impide evaluar la calidad del fine-tune. Se recomienda consultar la model card del modelo base (MachinePulseAI/karpo-decision-31B) para obtener datos sobre arquitectura, contexto y entrenamiento original.

## Capacidades

- Generacion de texto y razonamiento: al ser un fine-tune de un modelo de decision de 31B, se espera capacidad para tareas de razonamiento multi-paso y toma de decisiones, aunque no hay evaluaciones publicas que lo confirmen.
- Codigo y matematicas: no disponible (no se documenta).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: presumible por la orientacion del modelo base a "decision", pero no confirmado.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Sistemas de soporte a la decision: el modelo puede emplearse para generar recomendaciones razonadas en dominios acotados (por ejemplo, triaje de incidencias o priorizacion de tareas), aprovechando su base orientada a decision; requiere validacion humana por la falta de benchmarks.
- Generacion de texto asistida en entornos empresariales: con licencia Apache 2.0, puede integrarse en pipelines internos de redaccion de informes o resumenes, siempre que se valide la calidad con datos propios.
- Prototipado de agentes conversacionales: su tamano de 31B permite desplegarlo en una unica GPU de 80 GB (A100/H100) en bf16, lo que facilita pruebas de concepto de agentes multi-turno.
- Investigacion en ajuste fino y alineacion: al ser un fine-tune publico con licencia permisiva, sirve como punto de partida para experimentos de RLHF/DPO o para estudiar el efecto del ajuste sobre el modelo base.
- Evaluacion comparativa de modelos de decision: util para investigadores que quieran comparar el rendimiento de karpo-decision-31B frente a su version ajustada en tareas de clasificacion o ranking.
- Despliegue en infraestructura propia con cuantizacion: al estar en safetensors, puede convertirse a GGUF (Q4_K_M, Q5_K_M) para ejecutarse en GPUs consumer de 24 GB (RTX 4090) con perdida de precision controlada, adecuado para demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 70-80 GB de VRAM.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090 de 24 GB con tensor parallelism, o 2x A6000 de 48 GB).
- GPU consumer: no cabe en una unica RTX 4090 (24 GB) en precision completa; si cabe cuantizado a 4 bits (aproximadamente 16-18 GB de pesos), por ejemplo con GGUF Q4_K_M en llama.cpp u Ollama.
- Opciones de despliegue: vLLM y TGI para inferencia en servidor en bf16; llama.cpp y Ollama para cuantizaciones GGUF en local; tambien es posible usar AWQ/GPTQ con vLLM si se generan dichas cuantizaciones.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto, que no se ha documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| estrema/sn92-r2-g | 31,27B | no disponible | Apache 2.0 | Gated en Hugging Face |
| MachinePulseAI/karpo-decision-31B (base) | 31B (aprox.) | no disponible | no disponible | Hugging Face |
| Modelos densos de 30-34B de la familia Gemma (tag gemma4) | ~30B | no disponible | licencia Gemma | Hugging Face |
| Mistral Small 24B | 24B | 128k (segun version) | Apache 2.0 | Hugging Face |

La comparativa con modelos de la familia Gemma es tentativa, ya que la etiqueta "gemma4" del repositorio sugiere una relacion con dicha familia, pero no se confirma en la informacion disponible. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar su uso en produccion.
- Falta de documentacion: no hay model card con detalles de entrenamiento, contexto, idiomas ni evaluaciones, lo que impide garantizar su comportamiento en dominios concretos.
- Riesgo de alucinacion: como todo modelo generativo de gran tamano, puede producir informacion falsa con aparente seguridad; no se ha evaluado su calibracion.
- Sesgos desconocidos: al no documentarse la composicion del dataset de ajuste, no es posible identificar sesgos de genero, raza o idioma.
- Idiomas no especificados: se desconoce si el modelo esta optimizado para castellano o para otros idiomas; conviene validar su rendimiento en el idioma objetivo.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo base karpo-decision-31B podria tener condiciones adicionales que se hereden; conviene revisar la licencia del modelo base.
- Sin benchmarks: no hay evidencia publica de su calidad frente a alternativas, por lo que no se recomienda su uso en produccion sin una evaluacion propia.
- Fecha de creacion futura (2026-11-28): el repositorio muestra una fecha de creacion posterior a la actual, lo que sugiere que los metadatos pueden ser inconsistentes o que el modelo es experimental.

## Enlaces

- Hugging Face: https://huggingface.co/estrema/sn92-r2-g
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web.
