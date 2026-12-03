# Jlfn/gemma-4-26b-a4b-hvq-gguf

## Resumen

Gemma-4 26B A4B hVQ es una cuantización de 13 bits del modelo google/gemma-4-26B-A4B-it, publicada por el usuario Jlfn en Hugging Face. Se distribuye en formato GGUF propietario (no compatible con llama.cpp, Ollama ni Transformers estándar) y está pensada para servirse mediante el runtime ds4 Gemma 4, que el autor incluye como binarios precompilados para dos hosts concretos: una DGX Spark (aarch64, sm_121) y una tarjeta GeForce de 12 GiB (x86-64, sm_89).

El modelo base es un Mixture-of-Experts de Google con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, ventana de contexto nativa de 262.144 tokens y orientación multimodal en su versión instruct original, aunque esta build se declara text-only. La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE de 26B con contexto completo en hardware de consumo, a costa de una compresión con pérdida significativa y sin validación de calidad publicada.

La cuantización emplea una técnica denominada hVQ (segundo momento y codebook) que comprime los expertos enrutados a 13 bits con un codebook E4M3FN de 8.192 palabras, mientras mantiene atención y proyecciones densas en Q4_K y Q8_0. El resultado ocupa 7,29 GiB en disco y, según el autor, alcanza 58,1 tokens/s de decodificación a 131.072 tokens de contexto en una RTX 4070 SUPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, derivada de Gemma 4 |
| Parametros totales | 26B (modelo base); el checkpoint cuantizado reporta 738.197.504 parametros en safetensors |
| Parametros activos | 4B (aproximadamente, segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 en la lane GeForce de 12 GiB |
| Tipos de cuantizacion | hVQ de 13 bits para expertos enrutados (codebook E4M3FN de 8.192 palabras, 12 bits + 1 bit de plano, ganancia f16 por fila); Q4_K para atención y FFN densa; Q8_0 para matrices down densas; BF16 para normas, layer_scalar, router y tabla de tokens |
| Idiomas soportados | Ingles y multilingue (segun tags del modelo base) |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF en directorio con tres partes, gestionado por release.json; requiere el runtime ds4 Gemma 4 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un Mixture-of-Experts de 26B parámetros totales con 4B activos por token, diseñado por Google con una ventana de contexto de 262.144 tokens. Esta build no reentrena el modelo: aplica una cuantización con pérdida sobre los pesos del checkpoint original (revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52). No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni las etapas de RLHF o DPO del modelo base en la información proporcionada.

La innovación técnica reside en el método hVQ: los expertos enrutados se comprimen en una única etapa de 13 bits mediante un codebook E4M3FN de 8.192 palabras, un flujo de 12 bits más un plano de 1 bit y una ganancia f16 por fila, con reconstrucción bf16(gain * C[i]) y sin residual. Los índices del codebook y las ganancias por fila se reajustan a través del segundo momento de entrada de cada experto, lo que constituye una optimización ponderada por activaciones. El resto de componentes mantiene precisiones mayores (Q4_K, Q8_0, BF16) para preservar la estabilidad del enrutamiento y las normas. El runtime ds4 incorpora decodificación especulativa mediante MTP (Multi-Token Prediction) con draft 2, celebrada en el dispositivo, y soporte de KV en disco para la lane de DGX Spark.

## Capacidades

- Generación de texto en inglés y otros idiomas, heredada del modelo base multilingüe.
- Razonamiento y respuesta conversacional multi-turno con ventanas de hasta 262.144 tokens.
- Procesamiento de contextos largos: el autor reporta prefill completo de 262.144 tokens en una DGX Spark.
- Servicio mediante API compatible con OpenAI en los endpoints /v1 de cada lane.
- Decodificación especulativa con MTP draft 2 para acelerar la generación.
- Soporte de KV en disco (checkpoints) en la lane DGX Spark para sesiones de contexto completo.
- Al ser una build text-only, no se garantizan capacidades de visión, audio u otras modalidades del modelo base.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Servicio de chat con contexto largo en una sola GPU de consumo: la lane GeForce de 12 GiB permite atender conversaciones de hasta 131.072 tokens en una RTX 4070 SUPER, adecuada para asistentes que necesitan recordar documentos extensos o historiales prolongados.
- Procesamiento de documentos jurídicos o técnicos: con 262.144 tokens de contexto en la DGX Spark, se puede ingerir un expediente completo o un repositorio de documentación y formular preguntas sobre él en una sola pasada, sin fragmentación.
- Análisis de repositorios de código: la ventana nativa permite cargar múltiples archivos fuente y generar resúmenes, explicaciones o revisiones cruzadas, aprovechando la capacidad multilingüe del modelo base.
- Prototipado de agentes conversacionales en local: el endpoint compatible con OpenAI facilita integrar el modelo en frameworks existentes sin depender de la nube, útil para entornos con requisitos de privacidad.
- Investigación sobre cuantización extrema: el artefacto sirve como caso de estudio para medir el impacto de la compresión hVQ en la calidad de un MoE, comparando reconstrucción de pesos y comportamiento generativo frente al modelo original.
- Despliegue en estaciones de trabajo con DGX Spark: el lane aarch64 con KV en disco permite mantener sesiones persistentes de contexto completo en un equipo de sobremesa con arquitectura ARM y CUDA sm_121.
- Evaluación de runtimes alternativos: útil para equipos que quieran comparar el rendimiento del runtime ds4 frente a llama.cpp u otras soluciones en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que no se ejecutó ninguna puerta de logits, perplejidad o benchmark para este artefacto.

Los únicos datos de rendimiento publicados son métricas de reconstrucción y de serving:

| Metrica | Valor |
|---|---|
| Reconstruccion media relL2 en espacio de pesos | 39,91 % sobre las 60 pilas de expertos enrutados |
| Similitud coseno media | 0,9170 |
| Tamano en disco | 7,29 GiB |
| Decodificacion en RTX 4070 SUPER a 131.072 tokens | 58,1 tokens/s con MTP draft 2 |
| Prefill en DGX Spark a 262.144 tokens | 929,37 tokens/s |
| Memoria de sesion en DGX Spark | 6,41 GiB adicionales a los 7,29 GiB de pesos |
| Tiempo de arranque | 14 a 20 segundos |

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,29 GiB para los pesos; la lane GeForce cabe en tarjetas de 12 GiB y la lane DGX Spark añade 6,41 GiB de sesión para el contexto completo.
- GPU recomendadas: NVIDIA RTX 4070 SUPER (sm_89) para la lane x86-64; DGX Spark con GB10 (sm_121) para la lane aarch64. Cualquier otra GPU requiere compilar el motor desde fuente con la arquitectura correspondiente.
- Cabe en GPU de consumo: sí, en tarjetas GeForce de 12 GiB o superior con compute capability sm_89; no se garantiza en arquitecturas distintas sin recompilación.
- Opciones de despliegue: exclusivamente el runtime ds4 Gemma 4 incluido como binarios precompilados; llama.cpp, Ollama, TGI y Transformers estándar no leen este formato.
- Latencia y throughput: 58,1 tokens/s de decodificación a 131.072 tokens en RTX 4070 SUPER; 929,37 tokens/s de prefill a 262.144 tokens en DGX Spark; arranque de 14 a 20 segundos.
- Ajustes disponibles por variable de entorno: CTX (131072 o 262144), FULL_KV (bf16 o fp8), PORT, KV_DISK_DIR y DRAFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4 26B A4B hVQ (esta ficha) | 26B totales / 4B activos | 262.144 | Apache 2.0 | GGUF propietario + runtime ds4 | Cuantizacion con perdida, sin benchmark de calidad; 7,29 GiB |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | 262.144 | Apache 2.0 | safetensors | Modelo original de Google, precision completa, requiere mucho mas VRAM |
| Otros MoE de tamano similar (por ejemplo, variantes de 20-30B con 3-5B activos) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparación directa con alternativas cuantizadas de la misma categoría no está disponible en la información proporcionada; el propio autor no publica métricas de calidad que permitan situar esta build frente a otras.

## Limitaciones y advertencias

- Cuantización con pérdida: la reconstrucción media relL2 de 39,91 % en los expertos enrutados indica una degradación sustancial de los pesos; no se ha medido el impacto en la calidad generativa.
- Sin puerta de calidad: el autor declara que no se ejecutaron logits, perplejidad ni benchmarks, por lo que no hay garantía de que el modelo mantenga el comportamiento del original.
- Formato no estándar: los cargadores convencionales (llama.cpp, Ollama, Transformers) no pueden leer este GGUF; el despliegue queda atado al runtime ds4 y a sus binarios para dos arquitecturas concretas.
- Dependencia de hardware específico: los binarios solo cubren sm_121 (DGX Spark) y sm_89 (GeForce de 12 GiB); otras GPU requieren compilación manual del motor.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por la compresión, sin evaluación publicada que lo cuantifique.
- Sesgos: no se documentan análisis de sesgo en la información disponible; se heredan los del modelo base de Google.
- Idiomas: aunque se etiqueta como multilingüe, la model card solo declara inglés de forma explícita; el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: aunque se declara Apache 2.0, se enlaza a la licencia Gemma 4 de Google, que puede imponer condiciones adicionales para uso comercial; conviene revisar el texto completo antes de producción.
- Sin soporte documentado de tool calling ni agentes: no se confirma en la información disponible que estas capacidades del modelo base se conserven tras la cuantización.
- Build text-only: no se garantizan las capacidades multimodales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jlfn/gemma-4-26b-a4b-hvq-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
