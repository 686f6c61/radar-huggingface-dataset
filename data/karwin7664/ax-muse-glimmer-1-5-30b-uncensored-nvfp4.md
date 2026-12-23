# karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantizacion en formato GGUF con precision NVFP4 (4,50 bits por peso) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664. El objetivo de esta publicacion es ofrecer una variante cuantizada de baja precision disenada especificamente para GPUs con arquitectura Ada Lovelace (sm_89, como RTX 4090 o L40S) y compatible con Blackwell (sm_120), reduciendo el peso del modelo a aproximadamente 14,61 GiB en disco y unos 13,89 GiB de VRAM activa.

El modelo base cuenta con 27.854.794.658 parametros (aproximadamente 27,9 mil millones) y pertenece a la familia Muse-Glimmer en su version 1.5, en una variante "Uncensored" que elimina las restricciones de contenido del modelo original. Esta ficha se centra en la cuantizacion NVFP4, que es el artefacto realmente publicado en este repositorio, e incluye las referencias disponibles sobre el modelo base.

La relevancia de esta publicacion reside en su enfoque en un tier de memoria especifico (GPUs de 16-24 GB con arquitectura Ada) y en la reutilizacion de componentes auxiliares como un drafter DFlash-2 para decodificacion especulativa y un proyector de vision, lo que sugiere un pipeline multimodal con aceleracion de inferencia. No obstante, la informacion disponible es muy limitada: no hay datos de entrenamiento, benchmarks ni documentacion tecnica del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como "dense" en los tags) |
| Parametros totales | 27.854.794.658 (~27,9 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4,50 bpw), formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (NVFP4) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-Uncensored: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Los tags del repositorio incluyen "adaxceed-dense", lo que sugiere que el modelo base se considera denso, pero no se aportan detalles tecnicos.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion relevante sobre el proceso de cuantizacion es que se trata de una cuantizacion NVFP4 pura con 4,50 bits por peso, orientada a GPUs Ada Lovelace (sm_89) y compatible con Blackwell (sm_120). Se menciona la reutilizacion de un drafter DFlash-2 (muse_glimmer_1_5_30b_dflash2_nvfp4.gguf) para decodificacion especulativa y un proyector de vision (muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf), lo que indica que el modelo base soporta vision y que existe un pipeline de inferencia acelerada, aunque no se detallan las caracteristicas tecnicas de estos componentes.

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo de lenguaje de ~28 B de parametros, aunque no hay documentacion que la detalle.
- Vision: la existencia de un proyector de vision (muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf) sugiere soporte multimodal de imagen, aunque no se especifican las tareas concretas.
- Decodificacion especulativa: compatible con un drafter DFlash-2, lo que permite acelerar la generacion mediante tecnicas de speculative decoding.
- Contenido sin censura: la variante "Uncensored" del modelo base elimina las restricciones de contenido, lo que permite generar respuestas sin filtros de seguridad predefinidos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Inferencia local en GPUs de consumo de gama alta: el modelo cuantizado a NVFP4 ocupa unos 13,89 GiB de VRAM activa, lo que permite ejecutarlo en una RTX 4090 de 24 GB o en una RTX 4080 de 16 GB en Linux, facilitando el despliegue local de un modelo de ~28 B sin necesidad de hardware de centro de datos.
- Despliegue en servidores con GPUs Ada Lovelace: en tarjetas como L40S o RTX 6000 Ada, la cuantizacion NVFP4 reduce el consumo de memoria y permite servir el modelo con mayor concurrencia o con espacio para el proyector de vision y el drafter.
- Generacion de contenido sin restricciones: para aplicaciones de investigacion o creativas que requieran respuestas sin filtros de seguridad, la variante Uncensored ofrece un comportamiento menos restrictivo que el modelo original.
- Pipeline multimodal con vision: combinando el modelo con el proyector de vision referenciado, se podrian abordar tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque no se documentan resultados concretos.
- Aceleracion de inferencia mediante decodificacion especulativa: el uso del drafter DFlash-2 permite reducir la latencia en generacion autoregresiva, adecuado para aplicaciones interactivas como chatbots o asistentes en tiempo real.
- Experimentacion con cuantizacion NVFP4: este repositorio sirve como referencia para investigadores interesados en evaluar el impacto de la cuantizacion a 4,50 bpw en modelos de ~28 B sobre arquitecturas Ada y Blackwell.
- Integracion en entornos compatibles con endpoints: el tag "endpoints_compatible" sugiere que el modelo puede servirse a traves de infraestructuras de inferencia estandar, aunque no se especifican cuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,89 GiB de VRAM activa segun la model card; el archivo GGUF ocupa unos 14,61 GiB en disco.
- GPU recomendadas: arquitectura Ada Lovelace (sm_89) como RTX 4090 (24 GB), RTX 4080 (16 GB en Linux), L40S y RTX 6000 Ada; compatible con Blackwell (sm_120).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 4080 (16 GB en Linux), siempre que se disponga de margen para el contexto y los componentes auxiliares (proyector de vision y drafter).
- Opciones de despliegue: el formato es GGUF, por lo que es compatible con llama.cpp y derivados como Ollama; la model card menciona compatibilidad con AdaXceed-Dense, BlackwellXceed-Dense y CUDAXceed, pero no se detallan los motores de inferencia concretos.
- Latencia y throughput estimados: no disponible. La presencia de un drafter DFlash-2 sugiere que se puede acelerar la generacion mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia, rendimiento) de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | ~27,9 B | no disponible | no disponible | other | Hugging Face (0 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,9 B (base) | no disponible | no disponible | other | Hugging Face |
| karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | no disponible | no disponible | no disponible | other | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos del modelo base ni sobre el efecto de la variante Uncensored, que previsiblemente elimina filtros de seguridad y puede producir contenido inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones; como cualquier modelo de lenguaje de ~28 B, existe riesgo de generar informacion falsa o inventada.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia es "other", sin detalle de los terminos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; la cuantizacion NVFP4 es una tecnica reciente y puede presentar problemas de compatibilidad o degradacion de calidad no documentados; el modelo depende de componentes auxiliares alojados en otro repositorio (drafter y proyector de vision), lo que anade complejidad al despliegue.
- La model card esta redactada en ingles y coreano, sin documentacion tecnica detallada del modelo base ni del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio complementario (drafter DFlash-2 y proyector de vision): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
