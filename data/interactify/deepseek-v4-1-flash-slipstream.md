# Interactify/DeepSeek-V4.1-Flash-Slipstream

## Resumen

DeepSeek-V4.1-Flash-Slipstream es un empaquetado de pesos del modelo base deepseek-ai/DeepSeek-V4.1-Flash, preparado por Interactify para su motor de inferencia Slipstream sobre dos unidades NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada por nodo). Se trata de un modelo de tipo mezcla de expertos (MoE) con capacidades de vision, distribuido en dos checkpoints alternativos (`1017` y `1214`) y con un formato propietario de ficheros (`weights.vbin` + `index.json`) que no es safetensors: se carga directamente en el motor sin reempaquetado en tiempo de ejecucion.

El paquete incluye expertos enrutados cuantizados con EXL3 por experto (configuraciones K2/K3/K4, entre 3,00 y 3,04 bits por peso), pesos densos en MXFP8 sin perdida, un borrador de bloques DSpark de 5 tokens, tablas Engram, la torre de vision, adaptadores opcionales de profundidad recurrente (`R5-A`, `v41`) y vectores de direccionamiento (steering) aplicables en tiempo de ejecucion.

Su relevancia actual es practica: demuestra que un modelo MoE de gran tamano puede servirse en hardware de escritorio de NVIDIA (2x DGX Spark) con cuantizacion agresiva de expertos y decodificacion especulativa, manteniendo una calidad cercana al original (KL 0,0154 y 94,8% top-1 frente a los expertos MXFP4 del modelo base en el checkpoint 1214). La licencia MIT, heredada del modelo base, facilita su uso comercial una vez verificadas las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision, tablas Engram y adaptadores opcionales de profundidad recurrente |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | EXL3 por experto (K2/K3/K4, 3,00-3,04 bpw) en expertos enrutados; MXFP8 en pesos densos; cabezal de salida 4-bit y copias densas 4-bit para el perfil `fast` |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Slipstream pre-packed (`weights.vbin` + `index.json` por directorio, no safetensors) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash |
| Motor de inferencia | Interactify/Slipstream (CUDA/C++, requiere NVIDIA DGX Spark GB10 sm_121a) |
| Colocacion soportada | TP2 (2x DGX Spark) |
| Tamano del repositorio | 870,8 GB |
| Checkpoints incluidos | `1017` y `1214` |
| Decodificacion especulativa | Borrador de bloques DSpark de 5 tokens |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base DeepSeek-V4.1-Flash: un transformer de mezcla de expertos con torre de vision integrada para entradas multimodales. Slipstream anade sobre esa base un conjunto de artefactos de optimizacion: expertos enrutados calibrados por experto con EXL3 (K2/K3/K4, entre 3,00 y 3,04 bits por peso), pesos densos en MXFP8 sin perdida, un borrador de bloques DSpark de 5 tokens para decodificacion especulativa, tablas Engram, un cabezal de salida de 4 bits y copias densas de 4 bits para el perfil `fast`. Ademas, incluye adaptadores opcionales de profundidad recurrente (`R5-A` y `v41`, solo en el checkpoint 1017) y vectores de steering aplicables en 0 ms en tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los metodos de alineacion (RLHF, DPO) del modelo base. El proceso de cuantizacion por experto si esta documentado en terminos de calidad: en el checkpoint 1214, frente a los expertos MXFP4 originales, se reporta una divergencia KL de 0,0154, un 94,8% de coincidencia top-1 y una perplejidad un 0,3% inferior. En el checkpoint 1017, frente a la referencia en CPU, la KL se situa entre 0,007 y 0,041, la coincidencia top-1 entre el 90% y el 98% y la perplejidad queda dentro de un 0,5%. Con DSpark activado, la salida greedy es identica bit a bit a la decodificacion serial.

## Capacidades

- Generacion de texto en modo secuencial y con decodificacion especulativa (borrador DSpark de 5 tokens).
- Comprension de imagenes mediante la torre de vision incluida (`vision1017` / `vision1214`).
- Razonamiento extendido mediante adaptadores opcionales de profundidad recurrente (`R5-A`, `v41`), disponibles en el checkpoint 1017.
- Control de estilo y comportamiento mediante vectores de steering aplicables en tiempo de ejecucion (0 ms) sobre los checkpoints 1017 y 1214.
- Modo de pensamiento y generacion estructurada: los benchmarks reportados de salida estructurada (126 tok/s) y JSON (105 tok/s) indican soporte de formatos restringidos en el motor.
- Multiples perfiles de ejecucion (`balanced`, `fast`, `exact` segun prefill).
- Servicio compatible con las APIs de OpenAI y Anthropic mediante el router incluido (`server/router-ctl.sh`) en el puerto 8080, con carga de modelos bajo demanda.
- Soporte multilingue: no disponible (no se especifican idiomas en la informacion proporcionada).

## Casos de uso

- Servicio de chat multi-turno con contexto muy largo: la ventana de hasta 524.288 tokens permite mantener conversaciones, documentos o historiales completos sin truncar. El rendimiento medido en TP2 (62 tok/s en prosa, 97 tok/s en codigo) es suficiente para asistentes interactivos sobre hardware local.
- Generacion asistida de codigo y edicion en repositorios: el modelo puede recibir una base de codigo extensa (gracias a los 512K de contexto) y producir modificaciones. El perfil de salida de codigo alcanza 97 tok/s en decodificacion especulativa, y el router OpenAI/Anthropic lo integra en herramientas tipo IDE.
- Analisis de imagenes en entornos privados: la torre de vision integrada permite procesar capturas de pantalla, documentos escaneados o diagramas sin salida de datos a la nube, al ejecutarse integramente en 2x DGX Spark.
- Sintesis de salida estructurada en pipelines de datos: los 105 tok/s medidos en salida JSON lo hacen util para extraccion de entidades, conversion de documentos a formatos estructurados y generacion de registros validados.
- Atencion al cliente y analisis de documentacion legal o tecnica: la combinacion de contexto largo y vision permite resumir contratos, manuales y expedientes completos, con vectores de steering para ajustar el tono y la politica del asistente.
- Evaluacion y ajuste controlado de comportamiento: los vectores de steering en tiempo de ejecucion (0 ms) permiten experimentar con estilos, politicas y modos de razonamiento sin reentrenar ni recargar pesos, lo que facilita A/B testing en investigacion.
- Entrenamiento o ajuste fino posterior: el checkpoint 1017 con adaptadores de profundidad recurrente y tablas Engram sirve como base para estudiar tecnicas de razonamiento recursivo, siempre que se respete la licencia MIT y las condiciones del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de calidad de la cuantizacion frente a las referencias:

| Metrica (checkpoint 1214 frente a MXFP4 original) | Valor |
|---|---|
| Divergencia KL | 0,0154 |
| Coincidencia top-1 | 94,8% |
| Variacion de perplejidad | -0,3% |

| Metrica (checkpoint 1017 frente a referencia en CPU) | Valor |
|---|---|
| Divergencia KL | 0,007-0,041 |
| Coincidencia top-1 | 90-98% |
| Variacion de perplejidad | dentro de 0,5% |

| Rendimiento medido (2x DGX Spark, TP2, perfil `fast`, DSpark + CUDA graphs) | 1 stream | 4 streams (agregado) |
|---|---|---|
| Salida estructurada | 126 tok/s | 136 tok/s |
| Prosa | 62 tok/s | 101 tok/s |
| Codigo | 97 tok/s | 131 tok/s |
| JSON | 105 tok/s | 157 tok/s |
| Prefill (8K-32K) | ~2.300 tok/s (exacto) | - |

## Requisitos de hardware

- Memoria: disenado para 2x NVIDIA DGX Spark (GB10, sm_121a), con 128 GB de memoria unificada por nodo; se requiere colocacion TP2. No se indica la VRAM estimada en GPU discretas porque el empaquetado EXL3/MXFP8 es especifico de esta plataforma.
- GPU recomendadas: exclusivamente NVIDIA DGX Spark (GB10, sm_121a). El repositorio pesa 870,8 GB, por lo que la descarga y el almacenamiento deben dimensionarse en consecuencia (repartido entre los dos nodos segun el manual de descarga).
- GPU de consumo: no aplica. El motor Slipstream (CUDA/C++) y el formato `weights.vbin` no estan pensados para RTX 4090 u otras GPU de consumo; no se menciona soporte en esas plataformas.
- Despliegue: Slipstream CLI (`server/slipstream.py pull` y `serve`), con perfiles `balanced` y `fast`; router multi-modelo con endpoints OpenAI y Anthropic en el puerto 8080. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni exportacion a GGUF o safetensors.
- Latencia y rendimiento: prefill de ~2.300 tok/s entre 8K y 32K de contexto y decodificacion entre 62 y 126 tok/s (un stream) segun el tipo de salida, con 101-157 tok/s agregados en cuatro streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Slipstream (este) | no disponible | 524.288 tokens | EXL3 + MXFP8, `weights.vbin` | MIT | 2x DGX Spark, Slipstream |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | MIT | no disponible |
| Otros modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base deepseek-ai/DeepSeek-V4.1-Flash, del que este paquete es un derivado reempaquetado: la model card compara la cuantizacion EXL3 frente a los expertos MXFP4 del base y reporta las cifras de KL y top-1 ya citadas. No se dispone de datos sobre modelos equivalentes de otros autores para construir una comparativa mas amplia.

## Limitaciones y advertencias

- Hardware muy especifico: exige 2x NVIDIA DGX Spark (GB10, sm_121a) y el motor Slipstream. No es un paquete portable a otras GPU ni a otros motores sin conversion previa, y no se ofrece tal conversion.
- Formato no estandar: los pesos no son safetensors ni GGUF, sino `weights.vbin` con `index.json`. Las herramientas habituales (Transformers, llama.cpp, vLLM) no podran cargarlos directamente.
- Tamano de descarga: 870,8 GB de repositorio, con descarga por rangos (`--include`) separada para cada nodo; errores en el reparto entre rank 0 y rank 1 pueden dejar incompleta la colocacion.
- Ausencia de benchmarks publicados: no hay datos de MMLU, HumanEval o GSM8K en la informacion disponible; las unicas metricas son de calidad de cuantizacion y rendimiento de inferencia.
- Riesgo de alucinacion y sesgos: no documentados en la model card; como en cualquier modelo de lenguaje de gran tamano, debe validarse la salida en entornos de produccion y no se garantiza la ausencia de sesgos.
- Idiomas soportados: no especificados. No hay confirmacion de rendimiento en castellano ni en otros idiomas distintos del ingles.
- Calidad del checkpoint 1017: la coincidencia top-1 llega a bajar hasta el 90% y la KL sube hasta 0,041 en el peor caso, frente al 94,8% top-1 y KL 0,0154 del 1214. Para produccion conviene preferir el 1214 salvo que se necesiten los adaptadores de profundidad recurrente, que solo existen en el 1017.
- Adaptadores opcionales: los adaptadores de profundidad recurrente (`R5-A`, `v41`) y los vectores de steering son extras que modifican el comportamiento; deben validarse antes de usarlos en produccion.
- Licencia: MIT segun la model card, heredada del modelo base. Debe verificarse la `LICENSE` y `NOTICE` del propio modelo DeepSeek-V4.1-Flash por si existen condiciones adicionales del autor original.
- La model card no documenta politicas de seguridad, filtros de contenido ni evaluaciones de riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Interactify/DeepSeek-V4.1-Flash-Slipstream
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio del motor Slipstream: https://github.com/Interactify/slipstream
- Ficha del autor: https://huggingface.co/Interactify
