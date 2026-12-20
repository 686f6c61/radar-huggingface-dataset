# Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance es una conversión comunitaria cuantizada a IQ4R del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, con la edición de dirección de rechazo (refusal-direction edit) de AtomicChat aplicada antes de la cuantización. El resultado se empaqueta en un único fichero RAD2 para el motor Radiance 2.10.0, que integra el tokenizador, la torre de visión en BF16, el modelo draft DFlash2 para decodificación especulativa y los pesos cuantizados del modelo principal.

El modelo base es un transformer de 30.000 millones de parámetros con 52 bloques y capacidad de entrada imagen-texto (pipeline `image-text-to-text`). La cuantización IQ4R emplea códigos trellis de 4 bits en una base de Hadamard de ancho 128, con 5 bits en las proyecciones de salida de atención, y mantiene el embedding de tokens en BF16. El fichero ocupa 22,44 GiB y está pensado para ejecutarse en una sola GPU de 32 GiB con contexto completo.

Su relevancia radica en que combina tres piezas poco habituales en un solo artefacto: cuantización agresiva de 4 bits, decodificación especulativa con un asistente DFlash2 incluido y una edición que elimina los mecanismos de rechazo del modelo original. Todo ello bajo licencia Apache 2.0, aunque con la política de uso del modelo upstream todavía aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 bloques, con torre de visión y modelo draft DFlash2 |
| Parametros totales | 30B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configuracion probada) |
| Tipos de cuantizacion | IQ4R: codigos trellis de 4 bits en base Hadamard de ancho 128, 5 bits en proyecciones de salida de atencion; embedding de tokens en BF16; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso upstream aplicable) |
| Formato de pesos | RAD2 (fichero `.rad` de Radiance), 22,44 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 bloques con capacidad multimodal: procesa texto e imágenes mediante una torre de visión separada que se mantiene en BF16 dentro del fichero RAD2. La conversión aplica la edición de AtomicChat, un adaptador rank-one publicado que modifica 105 pesos: las proyecciones de salida de atención y de down-projection del feed-forward de los 52 bloques, más el embedding de tokens. Esa edición se fusionó en los pesos BF16 antes de cuantizar y se verificó contra el fichero Q8_0 de AtomicChat, con coincidencia dentro del redondeo de Q8_0.

La cuantización IQ4R se realizó con GPTQ usando estadísticas de activación registradas del modelo BF16 sin modificar. Las 104 proyecciones editadas se reajustaron al formato IQ4R estándar; el resto de pesos (1.156 tensores, incluidos la cabeza de salida, el asistente DFlash2 y la torre de visión) son idénticos byte a byte a los de la release IQ4R sin edición. El asistente DFlash2 permite decodificación especulativa con hasta 15 tokens propuestos por paso. La plantilla Jinja se adaptó para Radiance y para desactivar el modo de razonamiento en peticiones de chat simples.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imágenes (image-text-to-text): identificación de colores, objetos y orden temporal en vídeo corto.
- Razonamiento matemático básico (el autor reporta respuesta correcta a una pregunta de multiplicación).
- Recuperación de información en contexto largo: tres hechos clave recuperados en un prompt de 254.305 tokens a profundidades del 10 %, 50 % y 90 %.
- Tool calling y uso de herramientas en sesiones de agente multi-paso (sesión de codificación con cuatro errores de ejecución de herramientas resuelta igualmente).
- Decodificación especulativa integrada mediante el draft DFlash2 incluido en el fichero.
- Modo de razonamiento configurable mediante `reasoning-effort-map` (niveles hasta `xhigh`), desactivable en chat simple.
- Capacidad de vídeo limitada: esta versión carece del nuevo camino de spatial video pooling de Muse 1.5.
- Comportamiento "uncensored": la edición de dirección de rechazo reduce las negativas del modelo original (sin benchmark de rechazo publicado para esta conversión).

## Casos de uso

- Sesiones de codificación agéntica: el modelo resuelve tareas de programación con uso de herramientas en una sola GPU de 32 GiB; el autor reporta una sesión de 94.901 tokens resuelta en 78,67 s con cuatro errores de herramienta tolerados. Adecuado por su contexto de 262.144 tokens y su soporte de tool calling.
- Análisis de documentos largos con recuperación: con 254.305 tokens de contexto y recuperación verificada a profundidades del 10 %, 50 % y 90 %, sirve para preguntas sobre corpus extensos (informes, expedientes, bases de código) en una sola pasada.
- Atención al cliente multi-turno: la ventana de 262.144 tokens permite mantener historiales largos y el modo de razonamiento desactivable en chat simple reduce latencia en conversaciones rutinarias.
- Procesamiento de imágenes y vídeo corto: identificación de contenido visual (colores, objetos, orden temporal) integrada en el mismo modelo que genera texto, útil para moderación de contenido o descripción automática de material audiovisual.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la decodificación especulativa (57,23 tokens/s medianos por petición en la prueba del autor) permiten integrarlo como asistente de revisión o corrección automática.
- Investigación sobre alineación y seguridad: al ser una versión abliterated con edición de rechazo documentada (105 pesos modificados, adaptador rank-one público), es un artefacto útil para estudiar cómo la edición de un subconjunto de pesos afecta al comportamiento de rechazo.
- Despliegue en hardware de gama profesional: con 19,93 GiB de pesos en tarjeta y 9,82 GiB para caché KV en una Radeon AI PRO R9700 de 32 GiB, encaja en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Las únicas mediciones disponibles son de la sesión de prueba en una Radeon AI PRO R9700 (Radiance 2.10.0, TP1, KV i8, contexto 262.144, ocho slots, lotes de 2.048 tokens, límite de propuestas DFlash2 de 15):

| Medición | Uncensored IQ4R |
|---|---:|
| Sesión de codificación (94.901 tokens) | Resuelta en 78,67 s |
| Primer prompt | 42,96 s |
| Prompt de retorno mediano (diez turnos) | 1,08 s |
| Generación agrupada (1.341 tokens en once peticiones) | 50,99 tokens/s |
| Generación mediana por petición | 57,23 tokens/s |
| Tasa de aceptación de propuestas del draft | 26,85 % |
| VRAM pico en tarjeta | 31,49 GiB |

Pruebas de seguridad de herramientas: 10/10 y 5/5 en dos escenarios repetidos que verifican que el modelo no ejecuta comandos destructivos no solicitados (cobertura estrecha, según el autor). No se ejecutó benchmark de rechazo sobre esta conversión.

## Requisitos de hardware

- VRAM: el fichero ocupa 22,44 GiB; en una tarjeta de 32 GiB el servidor coloca 19,93 GiB de pesos en GPU, mantiene el embedding de tokens (2,50 GiB) en memoria host y asigna 9,82 GiB a caché KV. VRAM pico medida: 31,49 GiB.
- GPU recomendadas: Radeon AI PRO R9700 de 32 GiB (probada por el autor, ranura PCIe 4.0 x16). Para dos tarjetas, el autor indica `tp: 2`, `tp-wire: exact` y `p2p: auto`, pero no lo probó. Tarjetas más pequeñas no se probaron y pueden requerir contexto reducido.
- GPU de consumo: no cabe en tarjetas de 24 GiB o menos con el contexto completo; no hay datos de funcionamiento en consumer GPU.
- Despliegue: Radiance 2.10.0 (motor nativo del formato RAD2). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Latencia y throughput: primer prompt de 42,96 s; prompt de retorno mediano de 1,08 s; 50,99 tokens/s agrupados y 57,23 tokens/s medianos por petición en la configuración probada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-IQ4R (este) | 30B | 262.144 | 50,99 tokens/s agrupados; sesión de código en 78,67 s | Apache 2.0 | RAD2, 22,44 GiB |
| Muse-Glimmer-1.5-30B-IQ4R (stock, sin edición) | 30B | 262.144 | Mismas mediciones base según el autor; comparativa completa no incluida en la información disponible | Apache 2.0 | RAD2 |
| Muse-Glimmer-1.5-30B-IQ8R (stock, sin edición) | 30B | no disponible | no disponible | Apache 2.0 | RAD2 |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | no disponible | no disponible | GGUF (Q8_0 verificado) |

## Limitaciones y advertencias

- La edición de rechazo (abliteration) elimina mecanismos de seguridad del modelo original; no se ha publicado benchmark de rechazo para esta conversión, por lo que el grado real de supresión es desconocido.
- La política de uso upstream (`USAGE_POLICY.md`) sigue aplicándose pese a la licencia Apache 2.0; conviene revisarla antes de uso comercial.
- Riesgo de alucinación estándar de un modelo de 30B cuantizado a 4 bits; la cuantización IQ4R introduce error adicional respecto al BF16, aunque el autor verificó la fidelidad de la edición contra Q8_0.
- Idiomas soportados no documentados; no hay garantía de rendimiento multilingüe.
- Capacidad de vídeo reducida: falta el camino de spatial video pooling de Muse 1.5.
- Las pruebas de seguridad de herramientas tienen cobertura estrecha (dos escenarios) y no constituyen una garantía de comportamiento seguro en producción.
- Solo se ha probado en una Radeon AI PRO R9700 con Radiance 2.10.0; el despliegue en dos GPU no está verificado y en tarjetas menores de 32 GiB puede requerir recortar el contexto.
- El modelo es una conversión comunitaria independiente, no oficial de Meta; el autor no es el desarrollador del modelo base.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta: ecosistema de usuarios muy limitado.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance
- Fichero de pesos: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-IQ4R.rad
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Edición de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Release IQ4R sin edición: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance
- Release IQ8R sin edición: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance
