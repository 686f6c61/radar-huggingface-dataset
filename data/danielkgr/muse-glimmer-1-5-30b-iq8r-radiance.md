# Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance

## Resumen
Muse-Glimmer-1.5-30B-IQ8R-Radiance es una distribucion cuantizada en formato RAD2 de Muse-Glimmer-1.5-30B, el modelo multimodal de 30.000 millones de parametros desarrollado por Meta Superintelligence Labs. La release la firma Danielkgr como conversion comunitaria para Radiance, un runtime de inferencia orientado a decodificacion especulativa. El archivo integra en un unico fichero el target BF16 original, el tower de vision, el tokenizer y el asistente DFlash2 que actua como modelo borrador.

El modelo resuelve el problema de servir un LLM multimodal de 30B con ventana de 262.144 tokens en hardware de gama profesional de 32 GiB por tarjeta, sin renunciar a la precision del original. La cuantizacion IQ8R aplica proyecciones de 8 bits con rotacion y una cabeza de salida int8 sin rotar, mientras que el asistente DFlash2 conserva proyecciones IQ8R y una cabeza de borrador de 2 bits. Segun las mediciones del autor, la fidelidad frente a BF16 alcanza un 97,67% de coincidencia en la primera opcion de next-token y una perplejidad de 6,457 frente a 6,446 del modelo de referencia.

Su relevancia actual es doble: por un lado, demuestra que la decodificacion especulativa con un asistente dedicado puede reducir el tiempo total de una sesion de codigo de casi 100.000 tokens a 104,28 s en dos Radeon AI PRO R9700; por otro, sirve como referencia practica de cuantizacion de alta precision para modelos de 30B con vision y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (target) con asistente DFlash2 para decodificacion especulativa; tower de vision BF16 integrado |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de servidor); probado con exito en una peticion de 254.305 tokens |
| Tipos de cuantizacion | IQ8R en proyecciones del transformer, cabeza de salida int8 sin rotar, proyecciones IQ8R en el asistente DFlash2 y cabeza de borrador de 2 bits; existe release IQ4R |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo original incluido) |
| Formato de pesos | RAD2 (`.rad`, 34,04 GiB), con tokenizer, tower de vision BF16 y modelo borrador embebidos |
| Libreria | Radiance (probado con Radiance 2.10.0) |
| Pipeline | image-text-to-text |
| Tamano del repo | 36,5 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B y meta-models/Muse-Glimmer-1.5-30B-assistant |

## Arquitectura y entrenamiento
Se trata de una conversion cuantizada, no de un entrenamiento nuevo. El target es un transformer multimodal de 30B con tower de vision BF16, al que se le anaden proyecciones cuantizadas IQ8R y una cabeza de salida int8 sin rotar. El asistente DFlash2, especializado en proponer tokens para decodificacion especulativa, se integra en el mismo fichero RAD2 con proyecciones IQ8R y una cabeza de borrador de 2 bits. El template Jinja se adapto para la implementacion de Radiance y para desactivar el modo de razonamiento en peticiones de chat simples; el servidor admite un mapeo `reasoning-effort-map: {max: xhigh}`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La innovacion tecnica destacable es la decodificacion especulativa integrada: en la sesion de codigo medida, el asistente propuso tokens con una tasa de aceptacion del 28,63% y un limite de 15 tokens especulativos por paso. La fidelidad de la cuantizacion se evaluo sobre 21.646 posiciones held-out de 11 documentos (codigo, documentacion y dialogo sintetico con herramientas), con KL medio de 0,01616 nats usando los 512 tokens mas probables de la referencia.

## Capacidades
- Generacion de texto y razonamiento en modo conversacional, con modo de razonamiento configurable (desactivado por defecto en chat simple).
- Codigo y tareas de ingenieria: la sesion medida resolvio una tarea de codigo de 94.901 tokens usando herramientas.
- Matematicas: el autor verifico respuestas a una pregunta de multiplicacion.
- Vision: pipeline image-text-to-text; identifico colores izquierdo y derecho en una imagen fija.
- Video: identifico el orden temporal de colores en un video corto; esta version carece del nuevo camino de pooling espacial de video de Muse 1.5.
- Tool calling y function calling: ejecucion de herramientas verificada, incluida una llamada en streaming completa; la sesion resolvio la tarea pese a cuatro errores de ejecucion de herramientas.
- Agentes y razonamiento multi-paso: soportado mediante el bucle de herramientas del servidor Radiance.
- Contexto largo: recuperacion conjunta de tres hechos clave en una peticion de 254.305 tokens, con los hechos situados al 10%, 50% y 90% de profundidad.
- Capacidades multilingues: no disponible.

## Casos de uso
- Sesiones de codigo agente con contexto largo: el modelo mantiene 262.144 tokens de ventana y ejecuta herramientas; en la medicion del autor resolvio una sesion de 94.901 tokens en 104,28 s con dos tarjetas de 32 GiB.
- Asistente de revision de repositorios completos: con 254.305 tokens probados, puede ingerir un repositorio o una base de documentacion y recuperar hechos dispersos a lo largo de todo el contexto, como demostro la prueba de recuperacion al 10/50/90%.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede recibir capturas o fotos de producto y responder en conversaciones multi-turno; el prompt de retorno mediano fue de 1,27 s en nueve turnos.
- Analisis de video corto: identifica secuencias temporales de objetos o colores en clips breves, util para clasificacion de eventos o control de calidad visual.
- Generacion de codigo en produccion con tool calling: el servidor Radiance expone function calling y streaming; el modelo completo una llamada a herramienta en streaming y sirve para pipelines que consultan APIs o ejecutan tests.
- Despliegue de bajo coste con IQ4R: la variante IQ4R cabe en una sola tarjeta de 32 GiB, adecuada para entornos de desarrollo o prototipado donde el IQ8R no entra.
- Evaluacion de cuantizaciones: el repo publica SHA256SUMS, results.json y mediciones de fidelidad, lo que lo convierte en banco de pruebas para comparar IQ8R frente a BF16 y frente al GGUF INT4 QAT.

## Benchmarks y rendimiento
Mediciones del autor en dos Radeon AI PRO R9700 (PCIe 4.0 x16 y x4, comunicacion por host), Radiance 2.10.0, TP2 exact, KV i8, contexto de 262.144, ocho slots, batches de 2.048 tokens y limite de 15 tokens especulativos DFlash2:

| Medicion | IQ8R |
|---|---:|
| Sesion de codigo | Resuelta en 104,28 s |
| Primer prompt | 65,63 s |
| Prompt de retorno mediano (nueve turnos) | 1,27 s |
| Generacion agrupada (1.326 tokens en diez peticiones) | 48,74 tokens/s |
| Generacion mediana por peticion | 52,98 tokens/s |
| Tasa de aceptacion de propuestas del borrador | 28,63% |
| VRAM pico en las dos tarjetas | 26,33 y 26,28 GiB |

Comparativa del autor frente a una configuracion de una sola tarjeta con el GGUF INT4 QAT de Meta en llama.cpp (Vulkan, R9700 unica, un slot, KV q8_0, mismo contexto y sampling):

| Configuracion | Primer prompt | Retorno mediano | Generacion agrupada | Tiempo de resolucion sin carga |
|---|---:|---:|---:|---:|
| Radiance IQ8R, dos tarjetas | 65,63 s | 1,271 s | 48,74 tokens/s | 104,28 s |
| llama.cpp INT4 QAT, una tarjeta | 97,18 s | 0,423 s | 68,25 tokens/s | 119,47 s |

Fidelidad frente a BF16 sobre 21.646 posiciones held-out: coincidencia en primera opcion del 97,67%, perplejidad 6,457 frente a 6,446, KL medio de 0,01616 nats con top-512 de la referencia. No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 26,33 GiB de pico por tarjeta en la configuracion medida con dos GPU; el fichero RAD2 ocupa 34,04 GiB en disco. El servidor reservo 256 MiB de headroom por GPU.
- GPU recomendadas: dos Radeon AI PRO R9700 de 32 GiB (configuracion probada); el autor indica que los ajustes apuntan a dos tarjetas de 32 GiB y pueden requerir ajuste en otros sistemas.
- Una sola tarjeta: el IQ8R no cabe en 32 GiB con el contexto completo; para una tarjeta de 32 GiB existe la release IQ4R del mismo autor.
- Opciones de despliegue: servidor Radiance 2.10.0 con configuracion YAML (tp: 2, tp-wire: exact, kv-cache-dtype: i8, max-model-len: 262144, num-speculative-tokens: 15, prefix-cache-mib: 4096); el GGUF INT4 QAT equivalente se ejecuta en llama.cpp con Vulkan.
- Latencia y throughput: primer prompt de 65,63 s para 94.901 tokens; retorno mediano de 1,27 s; 48,74 tokens/s agrupados y 52,98 tokens/s medianos por peticion en el IQ8R con dos tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ8R-Radiance | 30B | 262.144 | 48,74 tokens/s agrupados, resolucion en 104,28 s (2 tarjetas) | Apache 2.0 | RAD2, 34,04 GiB |
| Muse-Glimmer-1.5-30B-IQ4R-Radiance | 30B | no disponible | no disponible | Apache 2.0 | RAD2; cabe en una tarjeta de 32 GiB |
| Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance | 30B | no disponible | no disponible | Apache 2.0 | RAD2; variante sin censura |
| Muse-Glimmer-1.5-30B-GGUF INT4 QAT (Meta) | 30B | 262.144 en la prueba | 68,25 tokens/s agrupados, resolucion en 119,47 s (1 tarjeta) | Apache 2.0 | GGUF en llama.cpp |

Las tres primeras son variantes de cuantizacion del mismo modelo base; la comparativa real es entre precision IQ8R con dos tarjetas y el GGUF INT4 QAT con una. El IQ8R gana en tiempo total de tarea y en recuperacion con contexto extremo (254.305 tokens con respuesta completa), mientras que el INT4 QAT genera mas rapido pero agoto el presupuesto de 256 tokens sin respuesta final en la prueba de recuperacion de 254.302 tokens.

## Limitaciones y advertencias
- Es una conversion comunitaria independiente, no una release oficial de Meta; el autor incluye la licencia y la politica de uso originales.
- La evaluacion de seguridad es muy limitada: dos escenarios repetidos con 10/10 y 5/5 aciertos, cobertura estrecha segun el propio autor.
- La tasa de aceptacion del borrador especulativo es del 28,63%, por lo que el beneficio de la decodificacion especulativa es moderado.
- Esta version carece del nuevo camino de pooling espacial de video de Muse 1.5, lo que limita el analisis de video a clips cortos y orden temporal simple.
- Las mediciones son ejecuciones unicas y cambian simultaneamente precision, numero de GPU, slots, cache y runtime, por lo que la comparativa con llama.cpp no aisla variables.
- La divergencia KL se calculo con top-512 y una cola agrupada, que puede subestimar la divergencia sobre el vocabulario completo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse el USAGE_POLICY.md incluido en el repo.
- Verificar el fichero con SHA256SUMS antes de cargarlo; el servidor se probo con montaje de solo lectura y 256 MiB de headroom por GPU.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance
- Fichero de pesos: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance/resolve/main/Muse-Glimmer-1.5-30B-IQ8R.rad
- Variante IQ4R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance
- Variante IQ4R sin censura: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- GGUF INT4 QAT de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Commit de llama.cpp usado en la comparativa: https://github.com/ggml-org/llama.cpp/commit/e922afc6eaafefa3aafe1ef5a806643171b46841
