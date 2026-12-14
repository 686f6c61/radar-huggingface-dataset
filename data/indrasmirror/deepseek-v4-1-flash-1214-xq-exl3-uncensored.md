# IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored es una cuantizacion mixta de precision del checkpoint de diciembre de 2026 (1214) de DeepSeek-V4.1-Flash, publicada por el usuario IndrasMirror. El modelo base es un transformer de mezcla de expertos (MoE) de 40 capas por 384 expertos, con arquitectura Engram y una longitud de contexto de 1M tokens, distribuido bajo licencia MIT. Esta ficha describe la variante cuantizada, orientada a ejecucion en hardware de consumo mediante el motor Xolotl, que emplea tensores EXL3 en formato trellis para la mayoria de los expertos enrutados y para las proyecciones densas.

El objetivo de esta cuantizacion es reducir el peso del modelo hasta aproximadamente 125 GiB para que pueda ejecutarse en una configuracion de dos GPU de consumo (RTX 4090 + RTX 3060) con una tasa de decodificacion del orden de 30 tokens por segundo. La receta se aplica desde el modelo padre nativo sin modificar (denso en FP8, expertos en FP4) y se recalibra por completo para el checkpoint 1214, ya que los expertos enrutados y el router cambiaron respecto a la version 1017. El "uncensoring" se aplica en tiempo de ejecucion mediante un adaptador separado, de modo que los pesos permanecen los del padre y el adaptador puede desactivarse o mejorarse sin recuantizar.

Es relevante ahora porque el checkpoint 1214 introduce mejoras sustanciales en tareas de agentes y razonamiento respecto a 1017 (Terminal-Bench 4.1: 61,1 frente a 39,2; SWE-sweep: 13,1 frente a 4,9; OSWorld V2.1: 83,3 frente a 74,9; THU-ResearchMath: 65,7 frente a 42,7), y esta cuantizacion pretende trasladar ese rendimiento a equipos de consumo. En el momento de redactar esta ficha la cuantizacion esta en progreso y no hay archivos descargables; la publicacion esta prevista para el fin de semana del 19-20 de diciembre de 2026 (AEDT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas x 384 expertos, arquitectura Engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | XQ + EXL3 trellis de precision mixta; expertos EXL3 (excepto los nativos MXFP4); proyecciones densas EXL3 (mezcla K5/K6); padre nativo en FP8 (denso) y FP4 (expertos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Tensores EXL3 trellis en archivos sidecar, cargados por el motor Xolotl (no es GGUF; no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos por capa, con arquitectura Engram y contexto de 1M tokens. El checkpoint 1214 es una actualizacion real sobre 1017: al comparar los expertos enrutados, aproximadamente una cuarta parte de los codigos FP4 cambiaron y el router se movio alrededor de un 6,5 %, por lo que la calibracion, el analisis de sensibilidad y la asignacion de precision se rehacen integramente para 1214. El padre nativo se distribuye con proyecciones densas en FP8 y expertos en FP4.

La cuantizacion XQ-EXL3 asigna precision por experto segun el dano medido (bandas Kintsugi ponderadas por el padre 1214), permitiendo EXL3 en todo experto que no sea MXFP4 nativo. Como novedad respecto a la version 1017, las proyecciones densas (atencion y experto compartido, aproximadamente el 90 % de los bytes densos) tambien se codifican en EXL3 con una mezcla K5/K6, que en 1017 midio menos error que el q6_K servido con un 8-24 % menos de bytes; el build 1214 se valida frente a q6_K antes de publicarse. El cambio de 1214 en la numerica de atencion (redondeo de la salida a FP8 antes de `wo_a`) esta implementado en el motor y se activa desde el GGUF. El "uncensoring" se aplica en tiempo de ejecucion como adaptador junto al modelo, sin alterar los pesos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Razonamiento matematico y de investigacion (THU-ResearchMath 65,7 en el checkpoint 1214).
- Ingenieria de software y tareas de terminal (Terminal-Bench 4.1: 61,1; SWE-sweep: 13,1).
- Uso de agentes en entornos de escritorio (OSWorld V2.1: 83,3).
- Llamadas a herramientas en paralelo, con reduccion del tiempo total de tarea.
- Contexto largo de hasta 1M tokens.
- Modo "uncensored" opcional mediante adaptador en tiempo de ejecucion, desactivable sin recuantizar.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de ingenieria de software: el modelo puede resolver tareas de terminal y barridos de repositorio (Terminal-Bench 4.1 de 61,1 y SWE-sweep de 13,1) en flujos de trabajo autonomos con llamadas a herramientas en paralelo, lo que reduce el tiempo de extremo a extremo de cada tarea.
- Automatizacion de escritorio y RPA: con OSWorld V2.1 de 83,3, es adecuado para agentes que operan interfaces graficas y aplicaciones de escritorio en tareas multi-paso.
- Asistencia a la investigacion matematica: THU-ResearchMath de 65,7 lo hace util para resolucion de problemas matematicos complejos y verificacion de derivaciones en entornos de investigacion.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin troceado agresivo.
- Despliegue local en estaciones de trabajo con dos GPU de consumo: la cuantizacion de ~125 GiB con decodificacion del orden de 30 tok/s en RTX 4090 + RTX 3060 permite ejecutar el modelo en local para prototipado, pruebas de privacidad de datos y desarrollo sin dependencia de la nube.
- Evaluacion de modelos sin filtros: el adaptador "uncensored" en tiempo de ejecucion permite comparar el comportamiento del modelo con y sin restricciones de contenido sin recuantizar, util para investigacion sobre seguridad y alineamiento.
- Generacion de codigo en pipelines de CI/CD: el soporte de llamadas a herramientas en paralelo y el contexto largo facilitan la integracion en revisiones de codigo y tareas de refactorizacion automatizada.

## Benchmarks y rendimiento

Datos del checkpoint base 1214 publicados en la model card (comparados con 1017):

| Benchmark | 1214 | 1017 |
|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 |
| SWE-sweep | 13,1 | 4,9 |
| OSWorld V2.1 | 83,3 | 74,9 |
| THU-ResearchMath | 65,7 | 42,7 |

No se han publicado resultados de benchmarks especificos para la variante cuantizada XQ-EXL3 en la informacion disponible. La model card indica una tasa de decodificacion del orden de 30 tok/s en RTX 4090 + RTX 3060 y una reduccion del 17 % en bytes respecto al build XQ v4 anterior, con calidad de nivel v4.

## Requisitos de hardware

- VRAM estimada: aproximadamente 125 GiB para los pesos cuantizados (XQ + EXL3), mas overhead de contexto y KV cache; el contexto de 1M tokens incrementa sustancialmente el consumo de memoria.
- Configuracion de referencia: RTX 4090 + RTX 3060, con decodificacion del orden de 30 tok/s segun la model card.
- GPU recomendadas: no se especifican alternativas de datacenter (A100, H100) en la informacion disponible; el diseno apunta a GPU de consumo.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU como la indicada (4090 + 3060); no cabe en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Xolotl (https://github.com/Indras-Mirror/Xolotl), con soporte para el checkpoint 1214 desde el commit d20d99c58. No es compatible con llama.cpp, Ollama, LM Studio ni GGUF.
- Latencia y throughput: del orden de 30 tok/s en decodificacion sobre RTX 4090 + RTX 3060; no se proporcionan datos de latencia de prefill ni de throughput en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (padre nativo) | MoE, 40 capas x 384 expertos (totales no disponibles) | 1M | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Disponible en Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored (build anterior) | MoE, misma arquitectura | 1M | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | MIT | Disponible en Hugging Face (IndrasMirror) |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored (esta ficha) | MoE, misma arquitectura | 1M | Benchmarks del padre 1214; sin datos propios | MIT | En progreso, publicacion prevista 19-20 dic 2026 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion esta en progreso en el momento de redactar esta ficha; no hay archivos descargables y la fecha de publicacion (19-20 de diciembre de 2026) es una estimacion del autor.
- No es compatible con llama.cpp, Ollama ni LM Studio: requiere el motor Xolotl y tensores EXL3 en archivos sidecar.
- El contexto de 1M tokens implica un consumo de memoria elevado en KV cache, lo que puede limitar la longitud efectiva de contexto en configuraciones de dos GPU de consumo.
- El adaptador "uncensored" elimina filtros de contenido en tiempo de ejecucion; su uso en produccion requiere politicas de moderacion externas y evaluacion de riesgos legales y de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad para esta variante cuantizada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento uniforme fuera de los idiomas evaluados por DeepSeek.
- La licencia MIT del modelo base permite uso comercial, pero el adaptador "uncensored" y el motor Xolotl deben verificarse por separado (Xolotl y exllamav3 se distribuyen bajo MIT segun la model card).
- El rendimiento de la variante cuantizada puede diferir del padre nativo; la model card indica que el build 1214 se valida frente a q6_K (KL respecto al padre, PPL y Gauntlet) antes de publicarse, pero no se han publicado aun los resultados de esas validaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build anterior 1017 XQ-EXL3: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Commit de soporte para 1214: https://github.com/Indras-Mirror/Xolotl/commit/d20d99c58
- exllamav3: https://github.com/turboderp-org/exllamav3
