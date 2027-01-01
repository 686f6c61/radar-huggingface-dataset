# IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6

## Resumen
QuantFirefly Q30S es una cuantización EXL3 de 4,00 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Intrinsic Bits Research (IBR) el 24 de diciembre de 2026. El objetivo es servir un modelo de 30.000 millones de parámetros en una única GPU de consumo de 24 GB, concretamente una RTX 4090, manteniendo un contexto declarado de 128K tokens. La cuantización se generó con ExLlamaV3 1.7.0, aplicando 4,00 bpw al tronco de lenguaje y 6 bpw a `embed_tokens`, `lm_head` y al codificador de visión.

El repositorio ocupa 16,1 GB, de los cuales 13,62 GiB corresponden a los tensores de lenguaje, y los metadatos del Hub declaran 8.038.337.536 parámetros en los pesos del checkpoint. El modelo base pertenece a la familia Muse-Glimmer, orientada a razonamiento, código, contexto largo y uso agéntico, con soporte de decodificación especulativa mediante DFlash-2 y una pipeline de image-text-to-text.

Su relevancia radica en que combina una ventana de 128K tokens con un presupuesto de VRAM de 24 GB, algo poco habitual en modelos de esta escala, y en que publica mediciones de rendimiento concretas en hardware de consumo (RTX 4090, RTX 5090, RTX 4060 Ti y RTX 5060 Ti). No obstante, las evaluaciones publicadas son exclusivamente de texto: la parte multimodal está incluida en el checkpoint pero no ha sido validada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Muse-Glimmer-1.5-30B, con tronco de lenguaje, `embed_tokens`, `lm_head` y codificador de visión; cuantizado en EXL3 |
| Parametros totales | 8.038.337.536 segun los metadatos del Hub (el modelo base se denomina 30B; el autor no publica un desglose de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (se menciona una ventana reservada de 128K y se reutilizan 131.071 tokens de estado KV FP16) |
| Tipos de cuantizacion | EXL3 4,00 bpw en el tronco de lenguaje; 6 bpw en `embed_tokens`, `lm_head` y codificador de visión; KV cache en 4, 8 y FP16 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con EXL3 (ExLlamaV3), etiqueta 4-bit |

## Arquitectura y entrenamiento
El checkpoint es una cuantización, no un modelo entrenado desde cero. Se aplicó ExLlamaV3 1.7.0 sobre `meta-models/Muse-Glimmer-1.5-30B` con un presupuesto de 4,00 bpw para el tronco de lenguaje y 6 bpw para la tabla de embeddings de entrada, la cabeza de salida y el codificador de visión empaquetado. La card menciona que se comprimen 1.345 millones de parámetros de `embed_tokens` desde BF16 (16 bits) hasta el formato de 6 bits, lo que explica que el repositorio ocupe 16,1 GB frente a los tamaños típicos de un modelo de 30B en BF16.

El modelo base incorpora dos mecanismos específicos de inferencia: decodificación especulativa DFlash-2, que se puede activar o desactivar en servidor, y reutilización de prefijo mediante snapshots de estado KV en memoria principal, pensada para reanudar sesiones largas sin reprocesar la entrada. El autor no publica detalles del dataset de entrenamiento del modelo original, ni si hubo RLHF o DPO, ni la composición de los datos; esos datos corresponden al modelo `meta-models/Muse-Glimmer-1.5-30B` y no aparecen en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento: etiquetas de la card orientadas a razonamiento y contexto largo, con evaluación en MMLU-Pro.
- Generación de código y tareas de repositorio: evaluado con LiveCodeBench y con un subconjunto de 50 tareas de SWE-bench Verified.
- Flujos agénticos y multi-paso: la card incluye las etiquetas `agentic` y `speculative-decoding`, y probó 16 solicitudes cortas en lote con ventana de 128K.
- Contexto largo con recuperación de información: acertó en pruebas sintéticas de recuperación de una aguja a 128K tanto en RTX 4060 Ti como en RTX 5060 Ti.
- Soporte multimodal en teoría: la pipeline es `image-text-to-text` y el codificador de visión está incluido a 6 bpw, pero el autor indica explícitamente que no se ha validado.
- Reanudación de sesiones largas: reutilización de prefijos de 128K mediante snapshot KV, con reducción del tiempo hasta el primer token de 32,851 s a 46,25 ms en el caso medido.
- Capacidades multilingües: no disponible; la card es bilingüe inglés-chino en su documentación, no en las capacidades del modelo.

## Casos de uso
- Asistencia de código sobre repositorios: con ventana de 128K tokens puede cargar varios ficheros de un proyecto y responder preguntas sobre ellos; en el subconjunto de SWE-bench Verified obtuvo 36 de 50 frente a 32 de 50 en BF16, lo que respalda su uso como modelo de parcheado local.
- Agentes de edición de código en local: al ejecutarse en una RTX 4090 de 24 GB, sirve para iterar sobre tareas de reparación de código sin depender de una API, apoyándose en la decodificación especulativa DFlash-2 para generar más rápido.
- Chat de larga duración con memoria de sesión: la reutilización de prefijos de hasta 131.071 tokens permite retomar conversaciones de 128K sin reprocesar la entrada, con un tiempo hasta el primer token de 46,25 ms cuando el snapshot está en memoria.
- Recuperación documental extensa: en pruebas sintéticas de una aguja a 128K recuperó un código de seis dígitos con pico de 14,25 GiB usando KV de 4 bits, adecuado para resumir o consultar contratos, informes o documentación técnica larga.
- Servidor de inferencia en hardware de consumo: el runtime QuantAll permite lanzar `quantall serve --model Q30S --preset safe` sobre 24 GB de VRAM, aunque con un límite de 2.048 tokens entre entrada y salida en la vista previa.
- Evaluación de calidad de cuantización: útil para equipos que quieran comparar EXL3 4,00 bpw con el modelo nativo en BF16 sirviendo con vLLM, dado que el autor publica resultados pareados de MMLU-Pro y LiveCodeBench.
- Procesamiento de 16 solicitudes cortas en lote: la referencia del autor registra 38,47 s para 16 peticiones con ventana reservada de 128K y pico de 18,79 GiB en RTX 4090, un perfil adecuado para pruebas de carga ligeras.

## Benchmarks y rendimiento

| Prueba | Native BF16 | Q30S | Q30 | aktor 4.0 |
|---|---:|---:|---:|---:|
| MMLU-Pro (8.192 tokens nuevos) | 1.141/1.400 | 1.140/1.400 | 1.138/1.400 | 1.117/1.400 |
| LiveCodeBench (32.768 tokens nuevos) | 99/182 | 105/182 | 100/182 | 96/182 |
| SWE-bench Verified (subconjunto de 50) | 32/50 | 36/50 | 33/50 | no disponible |

Mediciones de hardware publicadas:
- RTX 4090 24 GB: 16 solicitudes cortas con ventana de 128K y DFlash-2 activo en 38,47 s, con pico de 18,79 GiB.
- RTX 5090 32 GB: reaprovechamiento de 131.071 tokens de estado KV FP16 en sesiones de 128K; tiempo hasta el primer token de 32,851 s reprocesando frente a 46,25 ms con acierto en memoria principal.
- RTX 4060 Ti 16 GB: recuperación de aguja a 128K con pico de 14,250 GiB con KV de 4 bits y 15,421 GiB con KV FP16.
- RTX 5060 Ti 16 GB: aguja a 128K superada con KV de 4 bits (14.378 MiB) y de 8 bits (14.818 MiB); KV FP16 falló por memoria a 128K y pasó a 64K.

Advertencias del autor sobre estas cifras: el modelo nativo se sirvió con vLLM y los EXL3 con ExLlamaV3; el subconjunto de SWE-bench se ejecutó con un intento por tarea incluyendo tiempos de espera; la diferencia en código tiene un intervalo de confianza pareado del 95 % de −0,55 a +10,99 puntos porcentuales; y solo se probaron cinco tareas piloto de aktor.

## Requisitos de hardware
- VRAM de inferencia en RTX 4090 24 GB: pico observado de 18,79 GiB sirviendo 16 peticiones con ventana de 128K y DFlash-2 activo; los tensores de lenguaje ocupan 13,62 GiB.
- GPU de 16 GB: el modelo cabe para contexto largo solo con KV de 4 u 8 bits (picos de 14.250 a 14.818 MiB en RTX 4060 Ti y RTX 5060 Ti); con KV FP16 falla a 128K y se limita a 64K. Requiere mover la tabla de embeddings a memoria principal.
- GPU recomendada por el autor: una RTX 4090 de 24 GB para uso habitual; RTX 5090 de 32 GB para reutilización de prefijos largos; GPUs de 16 GB con cuantización de KV.
- Opciones de despliegue: ExLlamaV3 (motor de referencia para esta cuantización), QuantAll Runtime (vista previa) y el modelo nativo con vLLM. La card no menciona llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: en la vista previa de QuantAll el límite son 2.048 tokens entre prompt y salida; para contexto largo hay que usar la configuración independiente de ExLlamaV3. El lote de 16 peticiones en RTX 4090 tardó 38,47 s y la reanudación de una sesión de 128K cayó a 46,25 ms hasta el primer token con acierto en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | LiveCodeBench | Licencia | Comentario |
|---|---|---|---|---|---|---|
| Q30S (este) | 8,04B declarados en el Hub, base 30B | 128K | 1.140/1.400 | 105/182 | apache-2.0 | EXL3 4,00 bpw, 16,1 GB, orientado a 24 GB |
| Q30 | no disponible | 128K en pruebas | 1.138/1.400 | 100/182 | apache-2.0 (misma familia) | Variante sin la optimización de 16 GB confirmada |
| Muse-Glimmer-1.5-30B (BF16) | 30B nominales | no disponible | 1.141/1.400 | 99/182 | no disponible en la informacion dada | Referencia sin cuantizar, sirve con vLLM |
| aktor 4.0 | no disponible | no disponible | 1.117/1.400 | 96/182 | no disponible | Solo cinco tareas piloto de SWE-bench |

## Limitaciones y advertencias
- Multimodal no validado: el codificador de visión está incluido a 6 bpw y la pipeline es `image-text-to-text`, pero el autor declara que solo hizo evaluaciones de texto.
- Cifras deparametros discrepantes: el nombre del modelo base indica 30B y los metadatos del Hub declaran 8.038.337.536 parametros; cualquier cálculo de presupuesto de memoria basado en el nombre será incorrecto.
- Sesgos: no hay información sobre sesgos ni sobre la composición del dataset de entrenamiento del modelo base.
- Riesgo de alucinación: no evaluado por el autor; el único dato cosechado es de tareas de conocimiento y código, no de generación abierta.
- Idiomas: no disponible; no se puede asumir cobertura fiable del español sin verificación.
- Limitaciones de cuantización: la ejecución en 16 GB exige KV de 4 u 8 bits y embeddings en memoria principal; con KV FP16 a 128K la memoria se agota en RTX 5060 Ti.
- Restricción del runtime: la vista previa de QuantAll limita a 2.048 tokens entre prompt y salida; solo ExLlamaV3 permite las pruebas de 128K.
- Licencia: el checkpoint declara apache-2.0, pero la licencia del modelo base no está detallada en la información proporcionada; conviene comprobarla antes de uso comercial.
- Inferencia comparada con motores distintos (vLLM frente a ExLlamaV3), por lo que las diferencias de rendimiento pueden atribuirse en parte al backend.
- Estabilidad: es una publicación de investigación con 114 descargas y 0 «likes», revisitada el 29 de diciembre de 2026; no hay evidencia de soporte a largo plazo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- QuantAll Runtime (inicio rápido): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- QuantAll Runtime (inicio rápido en chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#quickstart
- Página del proyecto: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/#q30
- Informe bilingüe en PDF: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf?v=20261229
- Pruebas de caché (PDF, S7): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf?v=20261229#page=7
- Página de sesiones: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/#sessions
- Vídeo bilingüe de 60 segundos: https://kelvinfkr.github.io/IntrinsicBitsResearch/?cut=bi#quantall
