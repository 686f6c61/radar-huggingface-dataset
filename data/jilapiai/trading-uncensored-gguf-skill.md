# JilapiAi/Trading-Uncensored-GGUF-Skill

## Resumen
Repositorio GGUF publicado por JilapiAi el 25 de diciembre de 2026 que combina un modelo de texto de ~30B (Muse-Glimmer-1.5-30B-Uncensored, edicion abliterated sobre el base de Meta) con una skill de analisis financiero llamada Safe Trading Analyst. No es un modelo entrenado desde cero: es un empaquetado de ficheros .gguf con enlaces verificados, una plantilla Modelfile para Ollama, la skill en Markdown y prompts de ejemplo para trading local. No registra descargas ni likes en Hugging Face en la fecha de su publicacion.

El modelo base (AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF) aparece en la model card como el GGUF sin censura mas destacado de Hugging Face el 25 de diciembre de 2026, con unos 3,3 M de descargas, 1.056 likes y trending score ~500, por delante del siguiente candidato, Qwen4-35B-A3B Uncensored (~293). El base original de Meta (meta-models/Muse-Glimmer-1.5-30B) habria sido el modelo #1 en tendencia global (~1.514).

Su interes practico es disponer de una variante local que rechace menos ante consultas financieras legitimas y que, segun la model card, supera a Qwen4-35B-A3B y Qwen3.8-27B en benchmarks de codigo y agentes (DeepSWE v1.1: 74,1 frente a 63,0; Terminal-Bench 4.1: 34,9 frente a 21,2). El repo ofrece cuantizaciones unicas desde 7,27 GB a 29,61 GB, ejecutables con llama.cpp u Ollama sin servidor dedicado, y un conector de vision opcional de 3,85 GB para leer capturas de graficos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse Glimmer 1.5 30B); no disponible el detalle exacto de capas |
| Parametros totales | ~30B (tamano dado por la model card; no disponible el numero exacto) |
| Parametros activos | No url disponible; no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ2_XXXXS (7,27 GB), GSQ-RCO IQ2_XXS_S (7,95 GB), RCO IQ3_S (10,65 GB), IQ3_S (12,52 GB), Q4_K_M (16,94 GB), Q5_K_M (19,81 GB), Q6_K (22,87 GB), Q8_0 (29,61 GB); proyector de vision BF16 (3,85 GB) |
| Idiomas soportados | No disponible (la ficha del repo no especifica idiomas) |
| Licencia | Apache 2.0 (declarada por el repo) |
| Formato de pesos | GGUF en ficheros unicos (single-file); proyector mmproj en GGUF BF16 |

## Arquitectura y entrenamiento
El repositorio no entrena nada: hereda los pesos de `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF`, que a su vez es una edicion "abliterated" (edicion direccional de rechazo) del modelo de Meta `Muse-Glimmer-1.5-30B`. La model card lo describe como un modelo **denso** de ~30B, no MoE, lo que implica que todos los parametros se activan en cada token y que el coste de inferencia depende directamente de la cuantizacion elegida. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de atencion o decodificacion.

Lo diferencial del repo es la capa de aplicacion: un `Modelfile` para Ollama con la plantilla de prompt de la skill integrada, la skill documentada en `skill/SKILL.md`, una coleccion de cinco prompts de trading (`prompts.md`) y enlaces directos a los ficheros cuantizados del repo de AtomicChat, verificados el 25 de diciembre de 2026 (redireccion HTTP 302 y lectura por rangos HTTP 206 con cabecera GGUF). Tambien documenta el uso en LM Studio, Jan, llama.cpp, Claude Code, Cursor y Codex.

## Capacidades
- Generacion de texto y razonamiento en ingles (el idioma no esta declarado en la ficha; la documentacion del repo esta en ingles).
- Escritura de codigo, en particular Python para backtesting y Pine Script de TradingView, con buen desempeno declarado en benchmarks de agente y de ingenieria de software.
- Capacidad de vision si se carga el proyector `mmproj-...-BF16.gguf` junto al modelo, lo que permite introducir capturas de graficos de precios.
- Comportamiento "uncensored": menos rechazos genericos ante consultas de investigacion, segun el autor.
- Uso como skill de agente en herramientas externas (Claude Code, Cursor, Codex) mediante el fichero Markdown de la skill.
- No se documenta soporte explicito de tool calling nativo, function calling estructurado ni modos de razonamiento extendido.
- No se documentan capacidades de audio ni multilingues.

## Casos de uso
- Investigacion de mercado asistida por IA: cargar el modelo con Q4_K_M en Ollama y usar los cinco prompts del repositorio para obtener resumenes de tesis de inversiones, comparativas de activos y desgloses de catalizadores; el modelo esta disenado para no bloquear consultas financieras ordinarias.
- Generacion y revision de estrategias en Pine Script: pedir al modelo scaffolds de indicadores o alertas de TradingView y revisarlos manualmente antes de pegarlos en la plataforma.
- Backtesting en Python: el modelo redacta scripts de vectorizado, metricas de drawdown y Sharpe, y utilities de carga de datos; el benchmark DeepSWE v1.1 (74,1) respalda esta tarea.
- Analisis de graficos: con el proyector de vision cargado (3,85 GB adicionales), pasar capturas de velas japonesas o graficos de indicadores y pedir descripciones tecnicas estructuradas.
- Dimensionamiento de riesgo y sizing de posiciones: usar la skill Safe Trading Analyst para convertir reglas del tipo "riesgo del 1 % por operacion" en tamanos de contrato y niveles de stop, siempre en papel.
- Formacion y estudio: entorno local sin coste por token para que estudiantes de finanzas practiquen analisis tecnico o fundamental sobre datos historicos.
- Despliegue en portatil sin servidor: variantes de 7,27-10,65 GB permiten probar flujos completos de investigacion en portatiles de 12-16 GB de RAM aunque con perdida de calidad visible en los 2-bit.

## Benchmarks y rendimiento
Los unicos datos citados en la informacion disponible proceden de la model card de Meta para el modelo base y comparan Muse Glimmer 1.5 contra Qwen4-35B-A3B y Qwen3.8-27B:

| Benchmark | Muse Glimmer 1.5 | Mejor alternativa citada |
|---|---|---|
| DeepSWE v1.1 | 74,1 | 63,0 (Qwen4-35B-A3B) |
| Terminal-Bench 4.1 | 34,9 | 21,2 (Qwen4-35B-A3B) |

No hay tablas de MMLU, HumanEval, GSM8K ni de benchmarks financieros especificos de esta variante abliterated. No se han publicado resultados de benchmarks en la informacion disponible para el propio repo `JilapiAi/Trading-Uncensored-GGUF-Skill`.

## Requisitos de hardware
- Regla indicada por el autor: reservar tamano del fichero + 2 a 4 GB libres en RAM o VRAM, y mas si se usa contexto largo.
- 12 GB de RAM/VRAM: AD-IQ2_XXXXS (7,27 GB), apto para pruebas y prompts cortos; calidad apreciablemente degradada.
- 16 GB: IQ3_S (12,52 GB) o RCO IQ3_S (10,65 GB).
- 24 GB: Q4_K_M (16,94 GB), opcion recomendada y usada en el Modelfile. Segun la model card, Ollama encaja esta cuantizacion 4-bit en una GPU de 24 GB (RTX 4090, A5000) o en un Mac de 32 GB de memoria unificada.
- 32 GB: Q6_K (22,87 GB). 40 GB o mas: Q8_0 (29,61 GB).
- Vision: +3,85 GB para el proyector BF16, mas el coste de los tensores de imagen.
- Opciones de despliegue documentadas: Ollama (con Modelfile), LM Studio, Jan, llama.cpp y clientes de agente (Claude Code, Cursor, Codex). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo denso de ~30B, la velocidad vendra determinada por el ancho de banda de memoria y la cuantizacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Rol en la comparativa |
|---|---|---|---|---|
| JilapiAi/Trading-Uncensored-GGUF-Skill (este repo) | ~30B densos, GGUF | No disponible | Apache 2.0 | Paquete + skill financiera sobre un GGUF abliterated |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~30B densos, GGUF | No disponible | No disponible | Modelo base exacto del que se derivan los ficheros; trending ~500 y 3,3 M descargas |
| meta-models/Muse-Glimmer-1.5-30B | ~30B densos | No disponible | No disponible | Versión original alineada, #1 trending global (~1.514) |
| Qwen4-35B-A3B Uncensored | ~35B MoE (3B activos, por nomenclatura) | No disponible | No disponible | Alternativa sin censura citada en la model card; pierde frente a Muse Glimmer 1.5 en DeepSWE v1.1 (63,0 vs 74,1) y Terminal-Bench 4.1 (21,2 vs 34,9) y tiene menos trending (~293) |
| Qwen3.8-27B | ~27B | No disponible | No disponible | Alternativa mencionada como referencia infererior en los mismos benchmarks |

El empaquetado de JilapiAi no mejora los pesos: su ventaja es la combinacion de enlaces verificados, plantilla de Ollama y skill. Frente al repo de AtomicChat, este anade capa de aplicacion pero carece de popularidad propia (0 descargas y 0 likes en la fecha registrada).

## Limitaciones y advertencias
- La edicion "uncensored" reduce el numero de rechazos genericos pero no mejora la exactitud; el propio autor advierte explicitamente que hay que verificar todos los numeros.
- Riesgo alto de alucinacion en datos financieros, precios, series historicas y formulas: no es finance advice ni debe usarse para operar en real.
- La model card prohibe compartir con cualquier modelo o herramienta claves de API de exchange, claves privadas o frases semilla; los datos de trading en produccion no deberian pasar por el modelo.
- No hay informe de sesgos publicado ni evaluaciones multilingues; no se declaran idiomas soportados, aunque la documentacion del repo esta en ingles.
- Licencia Apache 2.0 declarada por el repo, pero la cadena de licencias del modelo base de Meta y del finetune de AtomicChat no esta detallada en la informacion disponible; conviene revisar la licencia del base antes de uso comercial.
- Las cuantizaciones de 2 bits (IQ2_XXXXS, GSQ-RCO IQ2_XXS_S) pierden calidad de forma perceptible; el autor recomienda Q4_K_M o superior.
- Ms de 16,94 GB para Q4_K_M mas 2-4 GB de margen: en GPUs de 16 GB habra que bajar a IQ3_S y aceptar perdida de calidad o recurrir a CPU con intercambio a RAM.
- Es un modelo denso de ~30B, por lo que la latencia en equipos domesticos sera alta comparada con un MoE de parametros activos reducidos.
- No se especifica longitud de contexto, por lo que no puede planificarse un uso intensivo de contexto largo sin medirlo antes.
- Los benchmarks citados son de la model card de Meta para el modelo base original, no de esta variante abliterated cuantizada; la cuantizacion puede degradar los resultados.

## Enlaces
- Repositorio principal: https://huggingface.co/JilapiAi/Trading-Uncensored-GGUF-Skill
- Modelo base (GGUF sin censura de AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Descarga Q4_K_M (opcion recomendada, 16,94 GB): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf?download=true
- Proyector de vision BF16 (3,85 GB): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf?download=true
- Skill Safe Trading Analyst: https://huggingface.co/JilapiAi/Trading-Uncensored-GGUF-Skill/blob/main/skill/SKILL.md
- Prompts de ejemplo: https://huggingface.co/JilapiAi/Trading-Uncensored-GGUF-Skill/blob/main/prompts.md
- Modelfile para Ollama: https://huggingface.co/JilapiAi/Trading-Uncensored-GGUF-Skill/blob/main/Modelfile
