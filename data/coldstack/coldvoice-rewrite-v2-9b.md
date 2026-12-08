# Coldstack/coldvoice-rewrite-v2-9b

## Resumen

ColdVoice Rewrite v2 9B es un adaptador LoRA en formato GGUF desarrollado por ColdStack para el modelo base Qwen/Qwen3.5-9B. Su proposito es reescribir texto generado por IA convirtiendolo en prosa humana natural, preservando de forma estricta los datos factuales (numeros, fechas, cifras monetarias y entidades nombradas). El adaptador pesa 64,5 MB, contiene 304 tensores LoRA con rango 16 y se distribuye bajo licencia Apache-2.0.

El modelo no funciona de forma aislada: ColdStack lo disena como pieza central de un flujo determinista de dos pasadas (2-Pass Beat-Rewrite + Fact-Lock). En la primera pasada, el Qwen3.5-9B base con escala LoRA 0.0 extrae unicamente puntos factuales secos; en la segunda, el adaptador con escala 1.0 redacta prosa nueva a partir de esos puntos; finalmente, una herramienta CLI verifica que cada dato exacto sobreviva literalmente. Este diseno aborda el problema de que la reescritura en una sola pasada suele conservar el esqueleto roboticos de las frases originales.

Es relevante ahora porque el autor publica un benchmark comparativo frente a un sistema de pago (StealthGPT Super) sobre 33 textos del ciclo de diciembre de 2026 del AI Humanizer Benchmark, con resultados favorables en tasa de evasion de detectores y preservacion de datos. El adaptador se entrena exclusivamente con prosa humana de licencia abierta anterior a 2022, sin datos privados de usuarios y sin terminos de recompensa basados en detectores de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-9B |
| Parametros totales | 32.243.712 (adaptador); modelo base de 9B no incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF (adaptador); el modelo base admite cuantizaciones GGUF como Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en safetensors/GGUF |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16 y 304 tensores, empaquetado en un unico fichero GGUF de 64,5 MB que se carga dinamicamente sobre Qwen3.5-9B mediante llama.cpp con la opcion `--lora-init-without-apply`. Esta opcion permite alternar la escala del adaptador en tiempo de inferencia (0.0 para extraccion factual con el modelo base, 1.0 para redaccion con el adaptador), lo que habilita el flujo de dos pasadas sin recargar modelos.

El entrenamiento se realizo estrictamente sobre prosa humana de licencia abierta anterior a 2022: 705 pares SFT con hechos bloqueados (fact-locked) y 322 pares de preferencia DPO, distribuidos en 9 generos. No se utilizaron datos privados de usuarios ni terminos de recompensa derivados de detectores de IA, lo que el autor destaca como garantia de que el estilo aprendido no esta sobreajustado a ningun detector concreto. El flujo incorpora una verificacion determinista de hechos mediante la CLI `coldvoice-compile fact-check`, que comprueba que cada numero, fecha, URL, importe y entidad nombrada se conserva literalmente.

## Capacidades

- Reescritura de texto: transforma prosa generada por IA en texto con cadencia y estilo humano natural.
- Preservacion factual estricta: mantiene numeros, fechas, porcentajes, importes monetarios, URLs y entidades nombradas de forma verbatim.
- Extraccion de puntos factuales: en la primera pasada, el modelo base extrae bullets secos sin cadencia.
- Redaccion desde cero: en la segunda pasada, genera prosa nueva a partir unicamente de los hechos extraidos.
- Soporte de 9 generos de escritura (segun el conjunto de entrenamiento SFT/DPO).
- Integracion con llama.cpp mediante servidor (`llama-server`) y API compatible con `/v1/chat/completions`.
- Control dinamico de escala LoRA por peticion.
- Verificacion determinista de hechos mediante herramienta CLI externa.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Reescritura de articulos generados por IA para publicacion: el flujo de dos pasadas permite tomar un borrador robotico, extraer sus hechos y redactar prosa natural que conserve cifras y nombres propios, adecuado para blogs y medios que exigen verificacion factual.
- Humanizacion de informes tecnicos: en documentacion con muchos datos numericos (fechas, versiones, metricas), el Fact-Lock garantiza que ningun dato se altere durante la reescritura, algo critico en entornos de ingenieria.
- Preparacion de contenido para evasion de detectores de IA: el adaptador alcanza una tasa media de paso del 72,7% en un panel de 5 detectores, util para equipos que necesitan que sus textos no sean marcados como generados por IA en plataformas editoriales.
- Generacion de copy marketing con hechos verificables: permite reescribir descripciones de producto manteniendo precios, especificaciones y nombres de marca intactos, reduciendo el riesgo de errores en campanas.
- Localizacion de estilo en ingles: para equipos que producen contenido en ingles y necesitan un tono humano consistente en 9 generos distintos, el adaptador se carga sobre el modelo base sin reentrenamiento.
- Automatizacion de pipelines editoriales: la CLI `coldvoice-compile fact-check` se integra en CI/CD para validar que las reescrituras conservan los hechos antes de publicar, con verificacion por checksum SHA256 del adaptador.
- Prototipado en hardware propio: al ser un adaptador de 64,5 MB sobre un modelo de 9B cuantizado a Q4_K_M, puede desplegarse en estaciones de trabajo con GPU de consumo mediante llama.cpp.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 33 textos del ciclo de diciembre de 2026 del AI Humanizer Benchmark (CC-BY-4.0), evaluados con un panel de 5 detectores:

| Sistema (33 textos dic. 2026) | Tasa media de paso 5 detectores (<50%) | Numeros exactos conservados | Cero senales de AI-slop | Guiones largos / 1k palabras | Finales limpios | Ratio de longitud | Similitud semantica (BGE) |
|---|---|---|---|---|---|---|---|
| ColdVoice Rewrite v2 9B (2-Pass + Fact-Lock, Apache-2.0) | 72,7% (+15,7 pts) | 87,7% | 97,0% | 0,00 | 97,0% | 0,954 | 0,9319 |
| StealthGPT Super (salida del benchmark dic. 2026, de pago) | 57,0% | 82,7% | 87,9% | 0,00 | 81,8% | 1,131 | 0,9318 |

Tasa de paso por detector (<50% de senal de IA):

| Detector | ColdVoice Rewrite v2 9B | StealthGPT Super |
|---|---|---|
| ColdVoice Large | 84,8% | 57,6% |
| ColdVoice Browser | 48,5% | 27,3% |
| RAID-8K ModernBERT | 45,5% | 39,4% |
| VOI-380M | 93,9% | 90,9% |
| RASBT ModernBERT | 90,9% | 69,7% |

El autor declara que ninguna puntuacion de detector se uso como recompensa de entrenamiento ni como senal de preferencia, y que no existe afiliacion ni respaldo de StealthGPT ni de ningun proveedor de detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 64,5 MB; el modelo base Qwen3.5-9B cuantizado a Q4_K_M requiere aproximadamente 6-7 GB de VRAM, mas overhead de contexto.
- GPU recomendadas: para el modelo base en precision completa, A100 o H100; para cuantizacion Q4_K_M, RTX 4090, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M o inferior en GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-init-without-apply` y `--lora`), compatible con API `/v1/chat/completions`; el modelo base puede servirse tambien con vLLM u Ollama, aunque la carga dinamica de LoRA GGUF esta documentada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Rewrite v2 9B | Adaptador LoRA de 32,2 M sobre Qwen3.5-9B | no disponible | Reescritura con Fact-Lock | Apache-2.0 | Hugging Face (0 descargas) |
| StealthGPT Super | no disponible (servicio de pago) | no disponible | Reescritura/humanizacion | Propietaria | Servicio comercial |
| ColdVoice Check Large v1.1 | 395 M | no disponible | Detector de IA | no disponible en la ficha | Hugging Face (Coldstack) |
| ColdVoice Check Browser v1.1 | 32,50 MB (ONNX) | no disponible | Detector de IA en navegador | no disponible en la ficha | Hugging Face (Coldstack) |

La comparativa directa con StealthGPT Super procede del benchmark del propio autor; no se dispone de comparaciones independientes con otros adaptadores de reescritura de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Requiere el modelo base Qwen3.5-9B para funcionar; el adaptador por si solo no genera texto.
- El flujo de dos pasadas y la verificacion Fact-Lock dependen de herramientas externas (`coldvoice-compile`) y de la configuracion correcta de escalas LoRA (0.0 y 1.0).
- Los resultados del benchmark proceden del propio autor y del ciclo de diciembre de 2026 del AI Humanizer Benchmark; no se han verificado de forma independiente en la informacion disponible.
- Riesgo de alucinacion: aunque el Fact-Lock verifica numeros y entidades, la redaccion de prosa nueva a partir de bullets puede introducir inferencias no presentes en el texto original.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El modelo base Qwen3.5-9B y sus condiciones de uso deben respetarse ademas de la licencia Apache-2.0 del adaptador.
- Uso comercial permitido por Apache-2.0, pero debe revisarse el fichero NOTICE para terminos de atribucion y marcas.
- No se documentan sesgos especificos; el entrenamiento con prosa anterior a 2022 puede reflejar sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/coldvoice-rewrite-v2-9b
- ColdStack: https://coldstack.dev
- ColdVoice: https://coldstack.dev/voice
- Repositorio ColdStack: https://github.com/coldstack-dev/coldstack
- CLI coldvoice-compile: https://github.com/coldstack-dev/coldvoice-compile
- Detector ColdVoice Check Large v1.1: https://huggingface.co/Coldstack/coldvoice-check-large-v1.1
- Detector ColdVoice Check Browser v1.1: https://huggingface.co/Coldstack/coldvoice-check-browser-v1.1
- AI Humanizer Benchmark: https://github.com/ai-humanizer-benchmark/ai-humanizer-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
