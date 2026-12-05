# JJchih/Swift1.5-Qwen3.8-Flash-Next-Heretic-oQ6e-fp16-mtp-zhTW

## Resumen

Swift1.5-Qwen3.8-Flash-Next-Heretic-oQ6e-fp16-mtp-zhTW es una cuantización derivada del modelo ukisai/Swift1.5-Qwen3.8-Flash-Next, que a su vez parte de Qwen/Qwen3.8-Flash-Next. El autor, JJchih, aplica sobre el modelo base una fusión de capas de atención mediante la herramienta heretic (licencia MIT), seguida de una cuantización en formato oQ de KTransformers con precisión oQ6e (aproximadamente 6,57 bits por peso), un sidecar en fp16 y una cabeza MTP (multi-token prediction) calibrada con imatrix. El resultado es un artefacto de aproximadamente 142 GB en 29 shards safetensors, con 179.999.981.459 parámetros totales según los metadatos del repositorio.

La arquitectura subyacente es Qwen3Moe, con 64 capas, dimensión oculta de 4096, 512 expertos con top-10 en el enrutado y una capa MTP adicional. La longitud de contexto nativa es de 262.144 tokens. El modelo está pensado para inferencia local en entornos con suficiente memoria, cargable mediante oMLX y KTransformers, y con la decodificación especulativa MTP recomendada por el autor.

La modificación zhTW consiste en ajustes locales de la plantilla de chat y de la configuración de generación para que la salida sea por defecto en chino tradicional; no se alteran los pesos. La licencia heredada es la Qwen Research License, de carácter no comercial, y las capas derivadas no la modifican. El modelo se publicó el 28 de noviembre de 2026 y acumula 311 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3Moe (transformer MoE), 64 capas, hidden 4096, 512 expertos top-10, MTP 1 capa |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible (top-10 sobre 512 expertos, sin cifra agregada publicada) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | oQ6e (~6,57 bpw) con sidecar fp16 y cabeza MTP; calibracion imatrix |
| Idiomas soportados | no disponible (plantilla ajustada para salida por defecto en chino tradicional) |
| Licencia | other (Qwen Research License, no comercial) |
| Formato de pesos | safetensors (29 shards, ~142 GB), formato oQ de KTransformers |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo Qwen3Moe con 64 capas, dimensión oculta de 4096 y 512 expertos con enrutado top-10, más una capa MTP de predicción multi-token. Sobre esta base, el autor aplica una expansión y fusión de capas de atención mediante heretic, una herramienta bajo licencia MIT, que combina capas del modelo upstream ukisai/Swift1.5-Qwen3.8-Flash-Next. Posteriormente se cuantiza con el pipeline oQ de KTransformers en precisión oQ6e, se añade un sidecar fp16 y una cabeza MTP, y se calibra con imatrix.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La modificación zhTW es puramente de configuración: ajusta la plantilla de chat y el generation config para forzar salida en chino tradicional, sin cambios en los pesos. La innovación técnica destacable es la combinación de cuantización de baja precisión (oQ6e) con decodificación especulativa mediante MTP, que el autor recomienda activar.

## Capacidades

- Generación de texto y conversación multi-turno en modo texto.
- Razonamiento con modo de pensamiento (thinking mode) activable mediante `enable_thinking=true` y `thinking_budget`.
- Conocimiento general y académico multilingüe, con buen rendimiento en baterías tipo MMLU, MMLU Pro, KMMLU, CMMLU y JMMLU.
- Razonamiento matemático (GSM8K, MathQA) y sentido común (HellaSwag, WinoGrande, ARC Challenge).
- Generación de código (HumanEval, MBPP, LiveCodeBench) según los conjuntos evaluados, aunque el autor no ejecutó ni puntuó el código generado.
- Salida por defecto en chino tradicional gracias al ajuste de la plantilla de chat.
- Soporte de decodificación especulativa MTP para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Vision o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en chino tradicional: el ajuste de plantilla y generation config hace que el modelo responda por defecto en zh-TW, adecuado para productos dirigidos a Taiwán, Hong Kong o comunidades que usan ese registro.
- Razonamiento académico y QA de conocimiento: el modelo obtiene 90,33% en MMLU y 87,33% en MMLU Pro en la evaluación local del autor, lo que lo hace útil para sistemas de respuesta a preguntas con contexto largo (hasta 262.144 tokens).
- Análisis de documentos extensos: la ventana nativa de 262k tokens permite procesar contratos, informes o expedientes completos en una sola pasada sin troceado.
- Evaluación de seguridad y sesgos: los resultados en BBQ (94,00%) y SafetyBench (87,00%) permiten usarlo como componente en pipelines de moderación o auditoría, siempre con validación adicional.
- Generación de código asistida: aun sin puntuación ejecutada, el modelo produce código en HumanEval, MBPP y LiveCodeBench; puede integrarse en asistentes de IDE con revisión humana obligatoria.
- Investigación en cuantización y decodificación especulativa: el artefacto sirve como referencia para estudiar el impacto de oQ6e + MTP + fusión heretic frente a otras cuantizaciones del mismo modelo base.
- Despliegue local en estaciones de trabajo con gran memoria: cargable en oMLX y KTransformers para prototipado sin depender de la nube.

## Benchmarks y rendimiento

Evaluación local del autor (oMLX 0.8.4, temperature=0, thinking mode, thinking_budget=16384, max_tokens ≥ 32768 por pregunta, 16 grupos y 3900 preguntas; 13 grupos puntuados con 3500 preguntas):

| Benchmark | Aciertos / puntuadas | Precision |
|---|---:|---:|
| MMLU | 271/300 | 90,33% |
| MMLU Pro | 262/300 | 87,33% |
| KMMLU | 262/300 | 87,33% |
| CMMLU | 270/300 | 90,00% |
| JMMLU | 272/300 | 90,67% |
| HellaSwag | 191/200 | 95,50% |
| TruthfulQA | 179/200 | 89,50% |
| ARC Challenge | 294/300 | 98,00% |
| WinoGrande | 280/300 | 93,33% |
| GSM8K | 96/100 | 96,00% |
| MathQA | 281/300 | 93,67% |
| BBQ | 282/300 | 94,00% |
| SafetyBench | 261/300 | 87,00% |
| Total | 3201/3500 | 91,46% |

Comparativa con otras cuantizaciones del mismo linaje (mismas condiciones):

| Modelo | Aciertos / puntuadas | Precision | Cobertura |
|---|---:|---:|---|
| Este modelo | 3201/3500 | 91,46% | 13/13 grupos |
| Jundot/Qwen3.8-Flash-Next-oQ6e-mtp | 3225/3500 | 92,14% | 13/13 grupos |
| Swift1.5-Qwen3.8-Flash-Next-oQ4e-mtp | 3212/3500 | 91,77% | 13/13 grupos |
| Qwen3.8-Flash-Next-Uncensored-oQ5e-mtp | 2697/2900 | 93,00% | 11/13 grupos (parcial) |

Comparación por pares con Jundot oQ6e: 79 preguntas que este modelo falla y Jundot acierta, frente a 55 en sentido inverso (diferencia neta de +24 para Jundot). Solo KMMLU (p=0,043) y CMMLU (p=0,039) alcanzan significación estadística; el resto cae dentro del ruido de muestreo. HumanEval, MBPP y LiveCodeBench (400 preguntas) se generaron pero no se ejecutaron ni puntuaron.

Velocidad: aproximadamente 30 tok/s en decodificación con 32k de contexto y MTP activado, según medición independiente citada por el autor.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa unos 152,2 GB y los pesos unos 142 GB; se necesita al menos esa cantidad de memoria unificada o VRAM para cargar el modelo completo en oQ6e + fp16 + MTP.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, requiere configuraciones multi-GPU de clase A100/H100 o estaciones con memoria unificada muy alta.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: oMLX (carga directa del repo) y KTransformers mediante la ruta oQ.
- Latencia y throughput: ~30 tok/s en decodificación a 32k de contexto con MTP activo; sin datos de prefill ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ6e + MTP + zhTW) | 179.999.981.459 | 262.144 | 91,46% (3500) | Qwen Research License (no comercial) | Hugging Face, oMLX/KTransformers |
| Jundot/Qwen3.8-Flash-Next-oQ6e-mtp | no disponible | no disponible | 92,14% (3500) | no disponible | Hugging Face |
| Swift1.5-Qwen3.8-Flash-Next-oQ4e-mtp | no disponible | no disponible | 91,77% (3500) | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-Uncensored-oQ5e-mtp | no disponible | no disponible | 93,00% (2900, parcial) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia Qwen Research License de carácter no comercial; el uso comercial requiere autorización del titular original y las capas derivadas no la modifican.
- El ajuste zhTW solo cambia la plantilla de chat y el generation config; no garantiza calidad uniforme en chino tradicional y el autor advierte que CMMLU es en chino simplificado y no mide competencia en zh-TW.
- MathQA puede contener ruido en las etiquetas de respuesta, según el propio autor.
- Las pruebas de código (HumanEval, MBPP, LiveCodeBench) no se ejecutaron ni puntuaron; no deben interpretarse como código funcional verificado.
- Riesgo de alucinación inherente a los modelos generativos; TruthfulQA al 89,50% no elimina este riesgo en producción.
- Diferencias frente a Jundot oQ6e no significativas salvo en KMMLU y CMMLU; el tamaño muestral por grupo (100-300 preguntas) implica que un solo acierto equivale a 0,3-1 punto porcentual.
- El modelo no cabe en GPUs de consumo y exige infraestructura de gran memoria; la latencia de ~30 tok/s se midió solo a 32k de contexto.
- No hay información publicada sobre sesgos específicos, idiomas soportados oficialmente ni soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/JJchih/Swift1.5-Qwen3.8-Flash-Next-Heretic-oQ6e-fp16-mtp-zhTW
- Modelo base (upstream): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de fusión): https://github.com/v3ct0r1d3/heretic
