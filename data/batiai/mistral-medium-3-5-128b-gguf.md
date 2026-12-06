# batiai/Mistral-Medium-3.5-128B-GGUF

## Resumen

Mistral Medium 3.5 128B es un modelo de lenguaje denso de tipo decoder-only desarrollado por Mistral AI, publicado el 29 de abril de 2026. Se trata del primer modelo insignia "fusionado" de la compania: un unico conjunto de pesos que integra capacidades de instruccion, razonamiento y generacion de codigo, en lugar de mantener variantes separadas. Con 125.025.988.608 parametros reales (etiquetado comercialmente como 128B), ventana de contexto de 256K tokens y capacidades multimodales de vision, se posiciona como un modelo de clase frontier orientado especialmente a tareas de ingenieria de software y uso agentico.

La ficha que nos ocupa no corresponde al modelo original, sino a la cuantizacion GGUF publicada por BatiAI bajo el identificador `batiai/Mistral-Medium-3.5-128B-GGUF`. BatiAI genera estos pesos cuantizados a partir de los pesos oficiales de Mistral, aplicando calibracion mediante imatrix sobre wikitext-2 (200 fragmentos) y verificacion propia, con el objetivo de hacer viable la inferencia local del modelo en equipos Apple Silicon de alta capacidad de memoria unificada (96GB a 512GB).

Su relevancia actual radica en dos factores: por un lado, el rendimiento declarado en SWE-Bench Verified (77.6%) y Tau3-Telecom (91.4%), que lo situa en la estela de modelos frontier propietarios; por otro, la licencia Modified MIT, que facilita el uso comercial. La existencia de cuantizaciones IQ3_XXS, IQ4_XS y Q5_K_M permite ejecutar un modelo de este tamano en un MacBook Pro de 128GB, algo impensable hace pocos anos para pesos densos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only |
| Parametros totales | 125.025.988.608 (etiquetado 128B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun model card) |
| Tipos de cuantizacion | IQ3_XXS (~50GB), IQ4_XS (~70GB), Q5_K_M (~90GB) |
| Idiomas soportados | en, ko, ja, zh, fr, de |
| Licencia | Modified MIT (open weights, uso comercial permitido) |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Modelo base | mistralai/Mistral-Medium-3.5-128B |
| Tamano del repositorio | 347.9 GB |
| Vision | Soportada por el modelo base; las cuantizaciones GGUF son solo texto |
| Fecha de publicacion | 29 de abril de 2026 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa de tipo decoder-only, sin mezcla de expertos, con aproximadamente 125.000 millones de parametros. Mistral lo presenta como su primer modelo insignia unificado, en el que los pesos combinan el entrenamiento de instrucciones, el razonamiento y la generacion de codigo en un unico conjunto, en lugar de ofrecer variantes separadas para cada proposito. El modelo incorpora un modo de razonamiento con esfuerzo configurable por peticion y capacidades multimodales de vision.

Un detalle tecnico relevante para el despliegue es la correccion del bug de configuracion de YaRN. El valor original `mscale_all_dim` (1, corregido a 0) se propago a los metadatos GGUF como `mistral3.rope.scaling.yarn_log_multiplier = 1.0` cuando el valor correcto es `0.0`. Como el escalado YaRN se lee de los metadatos en tiempo de carga y no esta incrustado en los pesos, BatiAI parcheo el valor in situ sin necesidad de recuantizar, y todos los quants (IQ3_XXS, IQ4_XS, Q5_K_M) quedaron verificados con el valor `0.0`. Para cargas de trabajo de contexto largo, la model card recomienda vLLM como runtime.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 256K tokens.
- Razonamiento con esfuerzo configurable por peticion (modo de razonamiento ajustable).
- Generacion de codigo de nivel frontier, con rendimiento destacado en SWE-Bench Verified (77.6%).
- Uso agentico de herramientas, con Tau3-Telecom en 91.4%.
- Capacidades multimodales de vision en el modelo base (no disponibles en las cuantizaciones GGUF, que son solo texto).
- Soporte multilingue limitado a seis idiomas: ingles, coreano, japones, chino, frances y aleman.
- Compatibilidad con endpoints y despliegue via llama.cpp y Ollama.
- Capacidad de ejecucion en dispositivo (on-device) en equipos Apple Silicon con memoria unificada suficiente.

## Casos de uso

- Agentes de codigo en local: el modelo puede gestionar tareas de reparacion y generacion de codigo en un flujo agentico, con SWE-Bench Verified de 77.6%, ejecutandose integramente en un MacBook Pro de 128GB con la cuantizacion IQ4_XS. Es adecuado para desarrolladores que necesitan confidencialidad total sin enviar codigo a la nube.
- Automatizacion de escritorio en macOS: BatiFlow integra este modelo para orquestar mas de 60 herramientas (KakaoTalk, iMessage, Slack, Calendar, navegador, sistema de ficheros) de forma local, aprovechando el rendimiento agentico en Tau3-Telecom.
- Asistente de programacion en IDE sin conexion: la ventana de 256K tokens permite cargar repositorios completos o grandes fragmentos de codigo como contexto y generar parches coherentes, con la ventaja de que el modelo es denso y predecible en latencia.
- Analisis y refactorizacion de bases de codigo extensas: la combinacion de contexto largo y capacidad de razonamiento permite tareas de revision arquitectonica o migracion de codigo en un unico pase, sin trocear el contexto.
- Atencion al cliente multilingue en ingles, coreano, japones, chino, frances y aleman: el modelo puede gestionar conversaciones multi-turno con contexto largo, aunque no cubre el castellano, lo que limita su uso directo en mercados hispanohablantes.
- Prototipado de agentes de investigacion: el modo de razonamiento configurable permite ajustar el esfuerzo computacional por peticion, util para pipelines donde algunas consultas requieren razonamiento profundo y otras respuestas rapidas.
- Evaluacion de modelos frontier sin dependencia de API: investigadores pueden reproducir experimentos con pesos abiertos y licencia Modified MIT, comparando comportamiento con modelos propietarios en igualdad de condiciones de hardware.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo base:

| Benchmark | Mistral Medium 3.5 |
|---|---|
| SWE-Bench Verified | 77.6% |
| Tau3-Telecom (agentico) | 91.4% |
| Ventana de contexto | 256K tokens |

Referencia comparativa mencionada en la model card: Gemini 3.1 Pro Preview obtiene 78.8% en SWE-Bench Verified.

Rendimiento de inferencia medido por BatiAI en hardware Apple Silicon:

| Maquina | Quant | Arranque en frio | Evaluacion de prompt | Generacion de tokens | Fecha |
|---|---|---|---|---|---|
| MacBook Pro M4 Max 128GB | IQ3_XXS | 35.316 s | 36.7 t/s | 6.82 t/s | 2026-05-04 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: IQ3_XXS ~50GB (objetivo ~64GB), IQ4_XS ~70GB (objetivo ~84GB), Q5_K_M ~90GB (objetivo ~108GB).
- Requisitos de memoria unificada en Mac: 64GB solo viable con IQ3 y swap intenso; 96GB con IQ3 rapido e IQ4 ajustado; 128GB con IQ4 recomendado y Q5 ajustado; 192GB o mas con Q5 como mejor opcion; 512GB con holgura para cualquier quant.
- GPU recomendadas: no se especifican en la informacion disponible; el enfoque principal de esta publicacion es Apple Silicon. Para contexto largo se recomienda vLLM como runtime, lo que sugiere despliegue en GPU de datacenter (A100, H100) para ese caso.
- ¿Cabe en GPU consumer? No en tarjetas con 24GB o menos. Las cuantizaciones minimas (~50GB) exceden la VRAM de cualquier GPU consumer actual; el caso de uso realista es memoria unificada de Apple Silicon o GPU profesionales.
- Opciones de despliegue: llama.cpp (libreria base), Ollama (`ollama pull batiai/mistral-medium-3.5:iq4`), vLLM para contexto largo, y endpoints compatibles.
- Latencia y throughput medidos: 6.82 t/s de generacion y 36.7 t/s de evaluacion de prompt en M4 Max 128GB con IQ3_XXS; arranque en frio de 35.3 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-Bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Medium 3.5 128B (este) | 125B denso | 256K | 77.6% | Modified MIT | Pesos abiertos + GGUF |
| Gemini 3.1 Pro Preview | no disponible | no disponible | 78.8% | Propietaria | Solo API |
| MiniMax M2.7 (via BatiAI) | 229B denso | no disponible | no disponible | no disponible | GGUF (IQ3 a 36.7 t/s) |
| Kimi K2.6 (via BatiAI) | 1T MoE | no disponible | SWE-Bench Pro 58.6 | no disponible | GGUF |

La comparativa se limita a los modelos citados en la model card. Mistral Medium 3.5 destaca por ofrecer pesos abiertos con licencia permisiva y rendimiento cercano a Gemini 3.1 Pro en SWE-Bench, a costa de requerir hardware de gama muy alta para inferencia local.

## Limitaciones y advertencias

- Cobertura idiomatica limitada: solo seis idiomas (en, ko, ja, zh, fr, de); no incluye castellano, lo que restringe su uso en produccion para mercados hispanohablantes sin capas adicionales de traduccion o ajuste.
- Las cuantizaciones GGUF son exclusivamente de texto: pierden las capacidades de vision del modelo base.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se documentan tasas especificas en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; se recomienda evaluacion propia antes de despliegue en produccion.
- Licencia Modified MIT: aunque permite uso comercial, es una variante de MIT con modificaciones; conviene revisar el texto completo en el enlace oficial antes de integrarla en productos.
- La correccion del bug de YaRN obliga a redescargar los quants para obtener los metadatos corregidos (`yarn_log_multiplier = 0.0`); los nombres de fichero no cambiaron, por lo que una descarga antigua puede conservar el valor incorrecto.
- El rendimiento medido (6.82 t/s) es bajo para aplicaciones interactivas en tiempo real; puede ser insuficiente para agentes que requieran muchas llamadas secuenciales.
- El arranque en frio de 35 segundos en M4 Max con IQ3_XXS penaliza escenarios de uso esporadico.
- Para contexto largo se recomienda vLLM, lo que implica abandonar el escenario on-device en Apple Silicon y desplegar en GPU de datacenter.
- El repositorio ocupa 347.9 GB, lo que exige planificacion de almacenamiento importante incluso si solo se descarga una cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/batiai/Mistral-Medium-3.5-128B-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Licencia del modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/blob/main/LICENSE
- Correccion del bug de YaRN: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/commit/c4be198050fb5789774a55b92ed697becfbf20ae
- Ollama: https://ollama.com/batiai/mistral-medium-3.5
- BatiAI: https://bati.ai
- BatiFlow: https://flow.bati.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
