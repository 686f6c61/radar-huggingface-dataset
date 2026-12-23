# IteraCompute/IteraCoder-4B-v3-GGUF

## Resumen

IteraCoder-4B-v3-GGUF es la publicacion oficial de cuantizaciones GGUF del modelo IteraCoder-4B-v3 de IteraCompute, un modelo de 4.326 millones de parametros derivado de Qwen/Qwen3.5-4B y especializado en generacion de codigo y uso de herramientas (tool use). El repositorio ofrece tres variantes cuantizadas (Q4_K_M, Q6_K y Q8_0) pensadas para su ejecucion local con llama.cpp, Ollama y LM Studio.

El modelo resuelve el problema de desplegar un asistente de programacion especializado en hardware modesto: la cuantizacion Q4_K_M ocupa 2685,4 MiB y cabe en GPU de 4 GB, manteniendo segun el autor un 75,00% de Pass@1 (+16,67 puntos porcentuales frente al modelo base) y un 91,7% en tool use, con una velocidad 1,28 veces superior.

Es relevante porque combina una licencia permisiva (Apache 2.0), pesos en formato GGUF directamente consumibles por el ecosistema local y un ajuste orientado a tareas de codigo y agentes, lo que permite integrarlo en flujos de desarrollo sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Qwen/Qwen3.5-4B; arquitectura exacta no detallada en la informacion) |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2685,4 MiB), Q6_K (3398,0 MiB), Q8_0 (4397,0 MiB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: se indica que el modelo base es Qwen/Qwen3.5-4B y que IteraCoder-4B-v3-GGUF es su cuantizacion GGUF publicada por IteraCompute. El pipeline de entrenamiento del que deriva el autor se describe en su documentacion del ecosistema como una secuencia de tres etapas: rsLoRA+ (SFT), ORPO y Online GRPO-RLVR. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF convencionales mas alla de las citadas.

Como innovaciones destacadas, la model card cita un ajuste dirigido a codigo y tool use con mejoras medidas frente al modelo base (75,00% de Pass@1 y 91,7% en uso de herramientas) y una velocidad 1,28 veces superior. El repositorio incluye unicamente cuantizaciones GGUF, sin informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones tecnicas.

## Capacidades

- Generacion de texto y codigo (el autor lo orienta a tareas de programacion, etiqueta "coding").
- Uso de herramientas / function calling (etiqueta "tool-use"; 91,7% medido por el autor).
- Generacion conversacional (etiqueta "conversational").
- Ejecucion local mediante llama.cpp, Ollama y LM Studio (compatibilidad de endpoints declarada).
- Idiomas: solo ingles.
- Razonamiento extendido: la model card menciona etiquetas think en la descripcion de la familia (reduccion de su uso en variantes previas), aunque no se detalla el modo de razonamiento de esta version.
- No consta soporte de vision, audio ni agentes multi-paso explicitamente documentado.

## Casos de uso

- Autocompletado y generacion de codigo local en el editor: con 2685,4 MiB en Q4_K_M, el modelo puede ejecutarse en una GPU de 4 GB o en un portatil, ofreciendo sugerencias de codigo sin enviar datos a servicios externos.
- Asistente de programacion en terminal o CLI: integrado via llama.cpp (`llama-cli`) o Ollama, sirve para escribir funciones cortas (por ejemplo, una cache LRU con TTL en Python, caso que el propio autor propone).
- Automatizacion de tareas repetitivas de refactorizacion: al especializarse en codigo y tool use, puede aplicarse a transformaciones de archivos con llamadas a herramientas locales.
- Prototipado de agentes heredados de tool calling: el 91,7% en uso de herramientas permite construir asistentes que invocan APIs o scripts en entornos de desarrollo.
- Educacion y practica de programacion: al ejecutarse en hardware de consumo, es util para entornos de formacion o laboratorios con recursos limitados.
- Evaluacion comparativa y experimentacion con cuantizaciones: las tres variantes permiten medir el compromiso calidad/tamano (Q4_K_M frente a Q6_K y Q8_0) en un mismo modelo base.
- Despliegue en entornos aislados o sin red: al ser pesos GGUF con licencia Apache 2.0, encaja en infraestructuras on-premise sin acceso a internet.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la informacion disponible son agregados de la familia y del modelo:

| Metrica | Valor (segun el autor) |
|---|---|
| Pass@1 | 75,00% |
| Mejora frente al base | +16,67 puntos porcentuales |
| Tool-Use | 91,7% |
| Velocidad | 1,28x frente al base |

No se han publicado resultados desglosados por benchmark estandar (MMLU, HumanEval, GSM8K, SWE-bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GiB en Q4_K_M (2685,4 MiB), 3,3 GiB en Q6_K (3398,0 MiB) y 4,3 GiB en Q8_0 (4397,0 MiB), mas el margen de contexto y overhead.
- GPU recomendadas: por las cifras de la familia, encaja en GPU de 8 GB o inferiores (por ejemplo RTX 3060/4060 de 8 GB) es seguro; en Q4_K_M puede caber en GPU de 4 GB; tambien es viable en Mac de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-4B-v3-GGUF:Q4_K_M`), Ollama, LM Studio y, por compatibilidad declarada, endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles; el autor solo indica una mejora de 1,28x respecto al base.
- Tamano total del repositorio: 11,0 GB (incluye las tres cuantizaciones y los ecursos de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-4B-v3-GGUF | 4,33 mil millones | no disponible | Pass@1 75,00%, Tool-Use 91,7%, 1,28x | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) |
| IteraCoder-4B-v2 | 4 mil millones (familia) | no disponible | Pass@1 69,4%, 2,58x, GGUF 2,62 GiB | Apache 2.0 (segun repositorio) | GGUF |
| IteraCoder-9B-v2 | 9 mil millones (familia) | no disponible | Pass@1 91,7%, SWE 91,7%, Math 83,3% | Apache 2.0 (segun repositorio) | GGUF (5,43 GiB Q4_K_M) |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | referencia base del ajuste | no disponible | no disponible |

La comparativa se limita a la familia IteraCoder y al modelo base citado; no hay datos de modelos comparables externos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la informacion no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la documentacion proporcionada; como modelo de generacion de codigo debe supervisarse la correccion del codigo sugerido.
- Idioma: unicamente ingles; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud maxima de contexto, por lo que tareas con ventanas largas requieren verificacion previa.
- Licencia: Apache 2.0, permite uso comercial, pero la model card remite a ella y no incluye clausulas adicionales conocidas.
- Cuantizacion: las cifras de rendimiento declaradas por el autor no diferencian entre Q4_K_M, Q6_K y Q8_0; el efecto de la cuantizacion sobre calidad no esta detallado.
- Enlaces de la model card: gran parte del contenido es promocional (tienda, sistemas propietarios y otros modelos de la organizacion); conviene tratar los benchmarks como declaraciones del autor sin verificacion independiente en la informacion disponible.
- Produccion: posterior entrenamiento (SFT/ORPO/RLVR) sobre un modelo base de terceros cuya ficha y licencia original no se detallan aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v3-GGUF
- Modelo base (IteraCoder-4B-v3): https://huggingface.co/IteraCompute/IteraCoder-4B-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio del autor: https://iteracompute.com/
- Pagina de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Repositorio del pipeline de entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de skills para agentes: https://github.com/IteraCompute/agent-skills-mcp
