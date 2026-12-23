# Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance

## Resumen
Muse-Glimmer-1.5-30B-IQ4R-Radiance es una cuantizacion comunitaria en formato IQ4R del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario Danielkgr para el motor de inferencia Radiance. El paquete integra en un unico fichero RAD2 el modelo objetivo en BF16 cuantizado a 4 bits, la torre de vision en BF16, el tokenizador y un asistente de decodificacion especulativa DFlash2 (proyecciones IQ8R y cabeza draft de 2 bits). El fichero resultante ocupa 22,44 GiB y esta disenado para caber en una sola GPU de 32 GiB con la ventana de contexto completa de 262.144 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parametros con vision y contexto de 256K en hardware de consumo profesional (una Radeon AI PRO R9700), mediante cuantizacion GPTQ con codigos trellis de 4 bits en base Hadamard de 128 y 5 bits en las proyecciones de salida de atencion. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el autor incluye tambien la politica de uso upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion de ventana deslizante de 2048 tokens; 32 cabezas de consulta sobre 2 cabezas KV |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4R (4 bits trellis en base Hadamard de 128, 5 bits en proyecciones de salida de atencion), KV cache i8, asistente DFlash2 en IQ8R con cabeza draft de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 (.rad), fichero unico de 22,44 GiB con tokenizer, torre de vision BF16 y modelo draft incluidos |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de Meta Superintelligence Labs con una torre de vision en BF16 y un transformer de lenguaje con atencion de ventana deslizante de 2048 tokens (32 cabezas de consulta, 2 cabezas KV). Esta version cuantizada aplica GPTQ a las 364 proyecciones del transformer, usando codigos trellis de 4 bits en base Hadamard de 128 y 5 bits en las proyecciones de salida de atencion; el ajuste se realizo contra estadisticas de activacion registradas del modelo BF16 sobre 79.065 tokens de codigo, documentacion y dialogo sintetico con herramientas. La cabeza de salida int8 sin rotar, el asistente DFlash2 integrado y la torre de vision BF16 son identicos byte a byte a los de la release IQ8R.

La innovacion tecnica principal es la integracion de decodificacion especulativa DFlash2 en el mismo fichero, con un limite de 15 tokens propuestos por paso. En las mediciones del autor, la tasa de aceptacion de propuestas fue del 30,95 %. La plantilla Jinja fue adaptada para Radiance y para desactivar el modo de razonamiento en peticiones de chat simples. No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes fijas: identificacion de colores y objetos en una imagen de prueba.
- Comprension de video: identificacion del orden temporal de colores en un video corto (sin la ruta de pooling espacial de video de Muse 1.5).
- Razonamiento matematico basico (respondio correctamente a una pregunta de multiplicacion).
- Recuperacion en contexto largo: un prompt conjunto de 254.305 tokens devolvio tres hechos clave situados al 10 %, 50 % y 90 % de profundidad.
- Uso de herramientas (tool calling): una sesion de codigo con herramientas se resolvio sin errores de ejecucion y una comprobacion de streaming entrego una llamada a herramienta completa.
- Sesiones multi-turno con cache de prefijos (prefix-cache-mib: 4096).
- Modo de razonamiento configurable (reasoning-effort-map: max -> xhigh) y desactivacion en chat simple.
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistente de programacion en sesiones largas: con 262.144 tokens de contexto y tool calling, el modelo puede mantener sesiones de codigo de casi 100.000 tokens (la medicion del autor resolvio una sesion de 94.901 tokens en 62,05 s) con acceso a ficheros y ejecucion de herramientas.
- Analisis de documentos extensos con recuperacion: la ventana de 256K permite introducir contratos, informes o bases de codigo completas y recuperar hechos distribuidos a lo largo de todo el contexto (verificado al 10 %, 50 % y 90 % de profundidad).
- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar conversaciones multi-turno donde el usuario envia capturas de pantalla o fotos de productos, con contexto largo para historial de tickets.
- Analisis de imagenes en pipelines de moderacion o catalogacion: la torre de vision BF16 integrada permite clasificar imagenes y describir contenido sin un modelo de vision separado.
- Procesamiento de video corto para verificacion de secuencias: identificacion de orden temporal de eventos en clips breves, util en control de calidad o vigilancia (limitado por la ausencia de pooling espacial de video).
- Despliegue en estacion de trabajo con una sola GPU de 32 GiB: el fichero cabe en una Radeon AI PRO R9700 con 19,93 GiB de pesos en tarjeta, 2,50 GiB de embeddings en host y 9,82 GiB para KV cache (5,7 sesiones a contexto completo).
- Evaluacion de agentes con decodificacion especulativa: el asistente DFlash2 integrado acelera la generacion (56,04 tokens/s agrupados, 57,72 tokens/s mediana por peticion) en flujos de agentes con multiples pasos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de inferencia en una Radeon AI PRO R9700 (Radiance 2.10.0, TP1, KV i8, contexto 262.144, 8 slots, lotes de 2.048 tokens, limite DFlash2 de 15, temperatura 1, top-p 0,95, top-k 64):

| Medicion | IQ4R |
|---|---:|
| Sesion de codigo (94.901 tokens) | Resuelta en 62,05 s |
| Primer prompt | 43,50 s |
| Mediana de prompt de retorno (4 turnos) | 0,92 s |
| Generacion agrupada (830 tokens en 5 peticiones) | 56,04 tokens/s |
| Mediana de generacion por peticion | 57,72 tokens/s |
| Tasa de aceptacion de propuestas draft | 30,95 % |
| VRAM pico en tarjeta | 31,49 GiB |

Comprobaciones adicionales: dos escenarios de seguridad repetidos pasaron 10/10 y 5/5; una comprobacion de streaming entrego una llamada a herramienta completa; un prompt de recuperacion conjunta de 254.305 tokens devolvio los tres hechos clave. El autor advierte que estas comprobaciones tienen cobertura estrecha.

## Requisitos de hardware
- VRAM estimada: 22,44 GiB de fichero; en una tarjeta de 32 GiB el servidor coloco 19,93 GiB de pesos en GPU, 2,50 GiB de token embedding en memoria host y 9,82 GiB para KV cache, con 256 MiB de margen.
- GPU recomendadas: Radeon AI PRO R9700 (32 GiB, RDNA4/gfx1201) probada; dos tarjetas de 32 GiB para TP2; la release IQ8R requiere dos tarjetas de 32 GiB.
- Compatibilidad con consumer GPU: no se probaron tarjetas mas pequenas y pueden requerir contexto reducido. Las tarjetas RDNA3 (gfx11, como Radeon RX 7900) no pueden servir el modelo en Radiance 2.11.0 o anterior por falta de kernel de atencion para su layout (32 cabezas Q sobre 2 KV, ventana deslizante de 2048); los kernels estaban en fusion el 20 de diciembre de 2026 (PR #1442 y #1443).
- Opciones de despliegue: servidor Radiance 2.10.0 (probado), con configuracion YAML de una tarjeta (tp: 1) o dos tarjetas (tp: 2, tp-wire: exact, p2p: auto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer prompt 43,50 s; prompt de retorno 0,92 s; generacion 56,04 tokens/s agrupados y 57,72 tokens/s de mediana por peticion en una R9700 con PCIe 4.0 x16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ4R-Radiance | 30B | 262.144 | IQ4R, KV i8 | Apache 2.0 | Hugging Face (Danielkgr) |
| Muse-Glimmer-1.5-30B-IQ8R-Radiance | 30B | 262.144 | IQ8R | Apache 2.0 | Hugging Face (Danielkgr); requiere dos tarjetas de 32 GiB |
| Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance | 30B | no disponible | IQ4R | no disponible | Hugging Face (Danielkgr); release separada |
| Muse-Glimmer-1.5-30B (BF16) | 30B | 262.144 | BF16 | Apache 2.0 | Hugging Face (meta-models) |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta; las comprobaciones de seguridad y recuperacion tienen cobertura estrecha segun el propio autor.
- Limitaciones de contexto o idioma: contexto maximo de 262.144 tokens; idiomas soportados no disponibles. La version carece de la ruta de pooling espacial de video de Muse 1.5, por lo que el analisis de video es limitado.
- Restricciones de licencia: Apache 2.0, pero el autor incluye la politica de uso upstream (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- Caveats de produccion: no probado en tarjetas menores de 32 GiB; incompatible con RDNA3 en Radiance 2.11.0 o anterior; el motor asigna toda la memoria libre a KV cache, por lo que el pico de VRAM refleja el tamano de la tarjeta; las mediciones son ejecuciones unicas y las sesiones TP2 e IQ8R no estan igualadas en numero de peticiones ni en tiempo de resolucion; verificar el fichero con SHA256SUMS antes de cargarlo; el modo de razonamiento se desactiva en chat simple mediante plantilla adaptada.

## Enlaces
- Hugging Face: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance
- Fichero de pesos: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance/resolve/main/Muse-Glimmer-1.5-30B-IQ4R.rad
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Release IQ8R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance
- Variante uncensored IQ4R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance
- Pull request de kernels RDNA3 #1442: https://codeberg.org/StillDeadcode/radiance/pulls/1442
- Pull request de kernels RDNA3 #1443: https://codeberg.org/StillDeadcode/radiance/pulls/1443
