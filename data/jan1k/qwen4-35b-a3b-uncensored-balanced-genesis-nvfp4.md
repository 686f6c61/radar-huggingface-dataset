# jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4 es una recuantizacion en formato NVFP4 del modelo Qwen4-35B-A3B-Uncensored-Genesis-GGUF, publicado por el usuario jan1k. Se trata de una variante "uncensored" (sin los filtros de seguridad habituales) de un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el sufijo A3B. El modelo es multimodal, con capacidad de procesar imagen y texto (pipeline image-text-to-text), e incluye un proyector de vision F16 separado.

La relevancia de esta publicacion radica en que aplica una receta de cuantizacion mixta en NVFP4 (formato de 4 bits nativo de las GPU Blackwell) sobre las 119 matrices de expertos enrutados, manteniendo en precision original (Q8_0, F16, F32, BF16) el resto de tensores: atencion, SSM, indexer, hyper-connection, PLE, embeddings, normas y la capa MTP de borrador. El resultado es un GGUF de 44,5 GB (frente a los 230,2 GB del repositorio completo, que incluye runtimes adicionales) disenado para ejecutarse en GPU Blackwell mediante los runtimes Strata y Basalt, o en builds de llama.cpp que soporten el tipo NVFP4 de qwen4exp.

El modelo parte de una reparacion "Genesis" realizada por LuffyTheFox sobre la variante Balanced de HauhauCS. La licencia declarada es Apache 2.0. El repositorio acumula 6.053 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion, SSM, indexer, hyper-connection, PLE y capa MTP de borrador; tipo qwen4_moe / qwen4exp |
| Parametros totales | 56.376.721.024 (metadatos del Hub); el nombre del modelo indica 35B-A3B (35.000 millones totales, 3.000 millones activos) |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en las 119 matrices de expertos enrutados de las capas 0-39; F16 en blk.39.ffn_down_exps.weight; Q8_0/F16/F32/BF16 en el resto de tensores segun el GGUF de origen; proyector de vision en F16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal de 44,5 GB), proyector mmproj F16, y subcarpetas con runtimes convertidos para Strata y Basalt |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de tipo qwen4_moe con componentes adicionales que la model card enumera: atencion, SSM (state space model), indexer, hyper-connection, PLE (probablemente positional/parallel layer embedding) y una capa MTP (multi-token prediction) de borrador en blk.40. La presencia conjunta de atencion y SSM sugiere una arquitectura hibrida. El modelo cuenta con 40 capas de trunk (0-39) mas la capa MTP (blk.40), y 119 matrices de expertos enrutados en el trunk.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la reparacion Genesis es obra del autor upstream (LuffyTheFox) y que este repositorio no modifica los valores tensoriales mas alla de la propia cuantizacion.

La innovacion tecnica destacable de esta ficha es la receta de cuantizacion: una requantizacion mixta en un solo paso desde el GGUF Q8_K_P upstream, sin imatrix, con asignacion de tipos tensoriales guiada por datos (no ajustada a mano). Las 119 matrices de expertos enrutados pasan a NVFP4 con escalas inline; la matriz blk.39.ffn_down_exps.weight se mantiene en F16 como proteccion contra el colapso de tensores singulares; y el resto de tensores conserva el tipo exacto del GGUF de origen. Se anaden companeros `.scale` por experto (todos exactamente 1.0) en postprocesado, con validacion tensor a tensor contra el archivo previo al postprocesado y resultado `errors=0`. Ademas, se incluyen runtimes convertidos para Strata y Basalt (Blackwell, sm_120/121) con borradores MTP y DFlash2 personalizados.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Procesamiento de imagenes mediante el proyector de vision F16 incluido (mmproj).
- Razonamiento y generacion de codigo: capacidades inferidas por la familia Qwen4, aunque no detalladas en la informacion disponible.
- Soporte multilingue: ingles, chino y otros idiomas.
- Variante "uncensored": sin los filtros de seguridad habituales del modelo base.
- Capa MTP (multi-token prediction) para decodificacion especulativa con borradores personalizados en los runtimes Strata y Basalt.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia multimodal en GPU Blackwell: el modelo esta disenado para ejecutarse en GPU sm_120/121 mediante los runtimes Strata o Basalt incluidos en el repositorio, aprovechando el formato NVFP4 nativo y los borradores MTP para acelerar la generacion.
- Despliegue en llama.cpp con soporte NVFP4: para entornos que ya usan builds de llama.cpp con el tipo qwen4exp (tipo 40), el GGUF de 44,5 GB permite servir el modelo sin necesidad de los runtimes adicionales.
- Aplicaciones que requieren respuestas sin filtros de contenido: la variante uncensored es adecuada para investigacion sobre seguridad de modelos, evaluacion de sesgos o generacion creativa sin restricciones, siempre que se cumpla la licencia Apache 2.0.
- Procesamiento de documentos con imagenes: el proyector de vision F16 permite tareas de image-text-to-text como descripcion de imagenes, extraccion de informacion de capturas o analisis de diagramas.
- Experimentacion con arquitecturas hibridas atencion+SSM: el modelo sirve como banco de pruebas para investigar el comportamiento de arquitecturas qwen4_moe con componentes SSM, indexer y hyper-connection en tareas de razonamiento y generacion.
- Evaluacion de recetas de cuantizacion NVFP4: la receta documentada (expertos en NVFP4, resto en precision original, proteccion de tensores singulares) es replicable y sirve de referencia para cuantizar otros modelos MoE de gran tamano.
- Uso conversacional multilingue (ingles y chino): para asistentes o chatbots en esos idiomas, aprovechando la ventana de contexto del modelo (longitud no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF NVFP4 ocupa 44,5 GB, por lo que se necesita al menos esa cantidad de VRAM mas el overhead del runtime y del proyector de vision F16. No se dispone de cifras exactas de consumo en ejecucion.
- GPU recomendadas: GPU Blackwell con sm_120/121 para los runtimes Strata y Basalt (el formato NVFP4 es nativo de Blackwell). No se especifican modelos concretos (B100, B200, RTX 50xx) en la informacion disponible.
- Cabe en consumer GPU: no disponible; el tamano de 44,5 GB excede la VRAM de la mayoria de GPU consumer actuales, pero no se confirma en la informacion.
- Opciones de despliegue: llama.cpp con soporte qwen4exp NVFP4 (tipo 40); runtimes Strata (pack, MTP runtime, dense trunk + PLE splits, expert profile) y Basalt (pack para Blackwell sm_120/121 con borradores MTP y DFlash2 personalizados y ejemplos de configuracion), ambos incluidos en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base para realizar una comparativa cuantitativa fiable. Se comparan a continuacion las variantes de la misma familia conocidas por la informacion proporcionada:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4 | 35B-A3B (56.376.721.024 en metadatos) | No disponible | GGUF NVFP4 + runtimes Strata/Basalt | Apache 2.0 | Hugging Face, 6.053 descargas |
| LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF | 35B-A3B | No disponible | GGUF (Q8_K_P y otras) | No disponible | Hugging Face (modelo base) |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B-A3B | No disponible | GGUF | No disponible | Upstream de la cadena de derivacion |

No se dispone de informacion sobre modelos comparables de otros autores con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La variante "uncensored" elimina los filtros de seguridad del modelo base, por lo que puede generar contenido inapropiado, danino o ilegal; no es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- La cuantizacion NVFP4 de los expertos enrutados introduce perdida de precision respecto al Q8_K_P de origen; aunque la receta protege tensores singulares y valida la integridad estructural (`errors=0`), no se documenta el impacto en calidad.
- La ejecucion requiere builds de llama.cpp con soporte del tipo qwen4exp NVFP4 (tipo 40) o los runtimes Strata/Basalt; fuera de esas rutas probadas la compatibilidad no esta garantizada.
- Los runtimes Strata y Basalt estan orientados a GPU Blackwell (sm_120/121); en otras arquitecturas de GPU no se garantiza su funcionamiento.
- La longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones con ventanas largas.
- El modelo base y la cadena de derivacion (HauhauCS Balanced, Genesis de LuffyTheFox) no documentan en la informacion disponible los datos de entrenamiento ni posibles sesgos heredados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- El repositorio ocupa 230,2 GB en total por incluir runtimes y artefactos adicionales; la descarga completa no es necesaria para usar solo el GGUF NVFP4 de 44,5 GB.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-NVFP4
- Modelo base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
- Runtime Basalt: https://github.com/jesdga95/basalt
