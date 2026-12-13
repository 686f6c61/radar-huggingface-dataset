# ashwinhegde19/clean-4b-v1

## Resumen

Clean-4B V1 es un modelo de lenguaje causal afinado a partir de Qwen3.5-4B, desarrollado por el usuario ashwinhegde19 y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es convertir documentos de negocio en ingles —correos de pedido, facturas con GST, extractos bancarios, transcripciones de llamadas y notas de reunion— en objetos JSON que cumplan un esquema proporcionado por el usuario. El modelo parte de la premisa de que el texto de origen ya ha sido extraido (mediante OCR o ASR) y se le entrega junto con una pregunta y un JSON Schema.

Arquitectura transformer causal estandar, sin adaptadores ni codigo personalizado: es un checkpoint fusionado en BF16 de aproximadamente 4.205.751.296 parametros. El modelo conserva la torre de texto de Qwen3.5-4B pero omite el codificador de vision y la cabeza de prediccion multi-token, y por defecto genera en modo sin razonamiento (etiquetas think desactivadas). La configuracion declara 262.144 posiciones de contexto, aunque el autor advierte que no ha validado precision ni latencia a esa longitud.

Es relevante porque aborda una tarea muy concreta —extraccion estructurada con esquema— con un modelo pequeno que cabe en una sola GPU profesional, ofrece un endpoint compatible con OpenAI mediante vLLM y publica mediciones locales de exactitud y latencia. No obstante, se trata de un modelo con cero descargas y sin validacion independiente, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen3.5-4B, sin vision ni cabeza MTP) |
| Parametros totales | 4.205.751.296 (~4,21 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones declaradas en la configuracion; evaluado a 40.000 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 8,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 4,21 B de parametros obtenido por fusion de actualizaciones LoRA supervisadas sobre Qwen3.5-4B. La receta concreta: una pasada de entrenamiento con 3.743 registros (~11,1 millones de tokens), rango 64, alpha 128, learning rate 0,00005 y 214 pasos de optimizador. La mezcla de datos combino 2.683 documentos de negocio generados por Kimi, 1.020 ejemplos generados localmente y 40 ejemplos del dataset LiquidAI structured-extraction. El resultado es un checkpoint fusionado en BF16 que se ejecuta como un modelo causal estandar, sin adaptador ni calculadora externa.

El autor declara que no se seleccionaron registros del Structured Output Benchmark para el ajuste fino y que se aplicaron comprobaciones de exclusion (identificadores coincidentes, contextos normalizados, lineas largas y secuencias de palabras muestreadas) sobre este dataset de ajuste. Esas comprobaciones no pueden garantizar la independencia semantica respecto al preentrenamiento upstream. El modelo conserva la torre de texto de Qwen3.5-4B, elimina el codificador de vision y la cabeza de prediccion multi-token, y por defecto opera sin razonamiento explicito.

## Capacidades

- Generacion de JSON conforme a un esquema proporcionado (JSON Schema) mediante `response_format` en vLLM.
- Extraccion de informacion de documentos de negocio en ingles: correos de pedido, facturas con GST, extractos bancarios, transcripciones de llamadas y notas de reunion.
- Conversacion multi-turno mediante el endpoint compatible con OpenAI (`chat/completions`).
- Decodificacion greedy con temperatura 0 para resultados deterministas.
- Modo sin razonamiento por defecto (`enable_thinking: False`); las etiquetas think del modelo base pueden activarse, pero no se documenta su comportamiento en esta tarea.
- No dispone de vision: el autor indica explicitamente que hay que convertir escaneos y grabaciones a texto antes de usarlo.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Extraccion de pedidos desde correos: se entrega el cuerpo del correo como contexto, una pregunta sobre referencia y cantidad, y un esquema con los campos requeridos; el modelo devuelve un JSON como `{"reference":"PX-308","units":24}`. Adecuado porque el autor lo entreno especificamente con correos de pedido en ingles.
- Procesamiento de facturas con GST: extraer numero de factura, importes, tipos impositivos y datos del emisor a partir del texto obtenido por OCR. Encaja en pipelines de contabilidad donde se necesita salida estructurada y validable contra esquema.
- Conciliacion de extractos bancarios: convertir lineas de movimientos en un array JSON de transacciones con fecha, concepto e importe, usando el contexto de 262.144 posiciones para extractos largos (aunque la precision a esa longitud no esta validada).
- Analisis de transcripciones de llamadas: extraer motivos de contacto, compromisos y datos del cliente de transcripciones ASR. El autor advierte de riesgos de atribucion de hablantes y truncamiento en reuniones largas, por lo que requiere revision.
- Resumen estructurado de notas de reunion: generar listas de acciones y asistentes en JSON. Es el caso mas fragil segun las mediciones del propio autor (respuestas que alcanzan el limite de tokens y superan los cinco segundos).
- Integracion en pipelines de CI/CD o back-office: desplegar `vllm serve ashwinhegde19/clean-4b-v1` como servicio interno compatible con OpenAI y consumirlo desde aplicaciones existentes sin cambiar el cliente.
- Preprocesado para sistemas downstream: usar la salida JSON como entrada de bases de datos, ERPs o motores de reglas, validando siempre el esquema antes de persistir.

## Benchmarks y rendimiento

Mediciones locales publicadas por el autor (vLLM 0.34.0, una RTX PRO 6000, decodificacion greedy con esquema, thinking desactivado, contexto de 40.000 tokens y hasta 2.048 tokens de salida):

| Conjunto de evaluacion | Documentos | Exactitud con pesos fijos | Exactitud con mezcla real |
|---|---:|---:|---:|
| Interfaze practice | 130 | 86,19% | 64,34% |
| Holdout sintetico Kimi | 310 | 89,73% | 86,37% |

Datos adicionales de la evaluacion:

| Metrica | Valor |
|---|---|
| Predicciones por lotes validas contra esquema | 438 de 440 |
| Latencia mediana (pasada secuencial en caliente) | 0,895 s |
| Latencia percentil 90 | 1,470 s |
| Respuestas de reunion que superaron 5 s | 3 (la mas larga, 15,56 s) |
| Comprobacion HTTP con `vllm serve` | 64 de 66 respuestas validas contra esquema |
| Latencia HTTP mediana | 1,052 s |
| Latencia HTTP maxima | 15,666 s |

Los pesos fijos asignan aproximadamente el 93% de la puntuacion a la categoria de texto. El holdout sintetico no contiene reuniones. El autor subraya que son mediciones locales y no una validacion independiente ni una puntuacion de competicion privada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, mas cache KV; en la practica conviene reservar 16-24 GB para contexto largo y lotes pequenos.
- El autor midio el rendimiento en una RTX PRO 6000 (GPU profesional de 96 GB); no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo con 24 GB o mas (RTX 3090, RTX 4090) en BF16 con contexto moderado; en cuantizaciones de 8 o 4 bits cabria en tarjetas de 12-16 GB, aunque el autor no publica variantes cuantizadas.
- Despliegue recomendado: vLLM (`vllm serve ashwinhegde19/clean-4b-v1`), que expone un endpoint compatible con OpenAI y soporta `response_format` con JSON Schema.
- Alternativas de despliegue (llama.cpp, Ollama, TGI): no documentadas por el autor; al ser un modelo transformers estandar en safetensors, deberian ser viables previa conversion.
- Latencia observada: mediana de ~0,9-1,05 s y percentil 90 de ~1,47 s en la GPU de referencia, excluyendo red y arranque; las respuestas de reunion pueden superar los 15 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clean-4B V1 | ~4,21 B | 262.144 declarados | Extraccion JSON con esquema, solo ingles | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | ~4 B | no disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Modelos de extraccion estructurada de LiquidAI | no disponible | no disponible | Extraccion estructurada | no disponible | Hugging Face (dataset referenciado) |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparacion con Qwen3.5-4B es estructural (es su modelo base), no de rendimiento.

## Limitaciones y advertencias

- Aritmetica multilinea exacta no fiable: el modelo fallo los 27 totales de pedido solicitados en el conjunto de practica. Hay que recalcular totales, descuentos y sumas filtradas de forma independiente.
- Reuniones largas: pueden producirse entradas repetidas, errores de atribucion de hablantes y JSON truncado. Conviene comprobar la completitud de listas, el motivo de finalizacion y la validez del esquema.
- Un JSON valido puede contener valores incorrectos: se recomienda revision humana para decisiones con consecuencias y controles de privacidad para documentos sensibles.
- La configuracion admite 262.144 posiciones, pero los resultados publicados no demuestran precision ni latencia a esa longitud.
- Solo soporta ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el autor no lo cuantifica, pero advierte explicitamente de valores incorrectos dentro de JSON validos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene revisar las condiciones del modelo base.
- Modelo sin validacion independiente, con cero descargas y publicado por un autor individual; tratar como experimental.
- Verificar la integridad del checkpoint con `sha256sum -c SHA256SUMS` sobre los seis archivos de runtime congelados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/clean-4b-v1
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset Interfaze practice: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset LiquidAI structured-extraction: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Licencia Apache 2.0: https://huggingface.co/ashwinhegde19/clean-4b-v1/blob/main/LICENSE
- Archivo de checksums SHA256SUMS: https://huggingface.co/ashwinhegde19/clean-4b-v1/blob/main/SHA256SUMS
