# IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored

## Resumen

Qwen4-35B-A3B-XQ-Uncensored es un repositorio de Hugging Face publicado por IndrasMirror que anuncia una cuantizacion mixta en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, con una edicion previa de eliminacion de la direccion de rechazo (abliteration) sobre los pesos en precision completa. El modelo base es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, construido sobre la arquitectura Qwen4Exp, que combina Gated DeltaNet con atencion dispersa indexada, hyper-conexiones de cuatro flujos, 256 expertos enrutados (8 activos) y una tabla de embeddings n-gram PLE.

El interes del repositorio reside en su enfoque de cuantizacion: el autor propone un esquema XQ de precision mixta orientado a GPUs de consumo de 24 GB o menos, con la tabla PLE cuantizada por separado en IQ4_NL y transmitida desde disco en lugar de residir en VRAM, ademas de una capa MTP para decodificacion especulativa y un proyector de vision en fichero aparte. La edicion abliterated busca eliminar el comportamiento de rechazo del modelo base antes de cuantizar, y el autor se compromete a publicar mediciones de divergencia KL, acuerdo de top-token y un benchmark de rechazo para cada tamano.

Es importante senalar que, en el momento de redactar esta ficha, el repositorio no contiene pesos: se trata de una pagina de estado que sera sustituida por la model card completa cuando se suban los ficheros. El modelo base Qwen4-35B-A3B se publico el 3 de diciembre de 2026 bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4Exp (Gated DeltaNet + atencion dispersa indexada, hyper-conexiones de 4 flujos, MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), 8 de 256 expertos enrutados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ (GGUF de precision mixta); tabla PLE en IQ4_NL; referencia abliterated de alta precision |
| Idiomas soportados | en, zh, code |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los pesos aun no estan publicados) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen4Exp, que el autor describe como una combinacion de Gated DeltaNet con atencion dispersa indexada, cuatro flujos de hyper-conexiones, 256 expertos enrutados con 8 activos por token, una tabla de embeddings n-gram PLE y una capa MTP (multi-token prediction) destinada a decodificacion especulativa. La forma declarada del modelo es de 2048 dimensiones de ancho, 40 capas y una configuracion de cabezas de 16 / 2. El motor de inferencia previsto es `strata`, de Xolotl, que ya soporta esta arquitectura para Qwen3.8-Flash-Next y se esta adaptando a la forma concreta de este modelo.

El proceso de edicion descrito consiste en eliminar la direccion de rechazo sobre los pesos en precision completa antes de cuantizar, es decir, una ablacion de la direccion de rechazo en el espacio de activaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la metodologia exacta de la ablacion ni el conjunto de prompts utilizado para calcular la direccion eliminada.

## Capacidades

- Generacion de texto en ingles y chino, con soporte declarado para codigo.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Capacidades de vision mediante un proyector separado que el autor planea publicar como fichero independiente.
- Decodificacion especulativa mediante la capa MTP incluida como extra.
- Comportamiento sin rechazo (uncensored) tras la edicion abliterated, orientado a evitar negativas del modelo base.
- No se dispone de informacion sobre soporte de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: el esquema XQ esta disenado para caber en 24 GB de VRAM o menos, con la tabla PLE transmitida desde disco, lo que permite ejecutar un MoE de 35B en equipos de gama alta de consumo.
- Investigacion sobre alineacion y rechazo: la version abliterated permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, con mediciones de divergencia KL y acuerdo de top-token frente a una referencia de alta precision.
- Generacion de codigo asistida: el soporte declarado de codigo y la arquitectura MoE con 3B activos permiten integrar el modelo en editores y pipelines de generacion de codigo con latencia moderada.
- Procesamiento bilingue ingles-chino: util para traduccion, resumen y generacion de contenido en ambos idiomas en entornos donde no se requiere un modelo mayor.
- Experimentacion con decodificacion especulativa: la capa MTP publicada como extra permite medir aceleraciones de inferencia sobre el propio modelo.
- Prototipado de aplicaciones multimodales: el proyector de vision separado facilita anadir entrada de imagenes sin cargar el modelo completo en configuraciones con VRAM limitada.
- Evaluacion de cuantizacion mixta: los ficheros XQ con mediciones asociadas sirven como referencia para comparar tecnicas de cuantizacion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor anuncia que cada tamano de cuantizacion se acompanara de mediciones de divergencia KL, acuerdo de top-token frente a la referencia de alta precision y un benchmark de rechazo antes y despues de la edicion, pero estos datos aun no estan disponibles.

## Requisitos de hardware

- VRAM estimada: el esquema XQ esta disenado para GPUs de 24 GB o menos; la tabla PLE se transmite desde disco en lugar de residir en VRAM, lo que reduce el consumo respecto a una carga completa.
- GPUs recomendadas: no disponible de forma explicita; el objetivo declarado son GPUs de consumo de 24 GB o menos (categoria en la que encajan RTX 3090, RTX 4090 y similares).
- Cabe en GPU de consumo: si, segun el diseno del autor, en tarjetas de 24 GB o menos.
- Opciones de despliegue: el motor previsto es `strata` de Xolotl; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-Uncensored (este) | 35B / 3B | no disponible | Apache-2.0 | Sin pesos publicados |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache-2.0 | Publicado el 3 de diciembre de 2026 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Soportado por el motor `strata` |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos en el momento de la consulta: es una pagina de estado y no puede utilizarse para inferencia.
- La edicion abliterated elimina el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado sin filtros; no es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- No hay informacion sobre sesgos conocidos del modelo base ni sobre el impacto de la ablacion en la calidad general.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta version.
- Idiomas limitados a ingles, chino y codigo; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de pesos y de evaluaciones impide validar el modelo en produccion.
- El esquema de cuantizacion XQ y el motor `strata` son propuestas del autor sin validacion externa publicada en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Xolotl (`strata`): https://github.com/Indras-Mirror/Xolotl
