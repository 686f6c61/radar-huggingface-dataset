# Denniscp8222/CP8-FullBuild-v0.1

## Resumen

CP8-FullBuild-v0.1 es un checkpoint de un transformer causal de clase GPT-2 entrenado desde cero (sin pesos preentrenados) por Dennis M. Christie dentro del proyecto ASIN-HHC / CP8. El modelo implementa la especificación congelada E0 (ASIN-HHC-CP8-Architecture-E0, del 11 de julio de 2026) y se ha entrenado sobre el corpus verificado ASIN-HHC usando un tokenizador propio de glifos de 1.024 tokens, construido específicamente para este artefacto. No es una recuperación del supuesto modelo histórico CP8 de 2025, cuyos pesos nunca se localizaron: es una reimplementación desde cero del diseño documentado.

Arquitectónicamente es un transformer causal convencional de 12 capas, 12 cabezas de atención, dimensión de embedding de 768 y contexto de 512 tokens, con activación GELU (gelu_new) y embeddings de entrada/salida atados. El recuento real de parámetros medido en safetensors es de 86.235.648, inferior a los aproximadamente 124M que sugería el README original de E0, porque el vocabulario de 1.024 tokens reduce drásticamente la matriz de embeddings frente a los 50.257 tokens de GPT-2.

El interés del modelo es fundamentalmente metodológico y de reproducibilidad: documenta de forma explícita el corpus, el tokenizador, la semilla, la configuración de entrenamiento, los hashes de los artefactos y un límite de capacidades declarado con honestidad. Tras una sola época, el autor reconoce que las generaciones muestran ecos de glifos, ritmo del corpus y proto-palabras, sin llegar a lenguaje fluido. Es, por tanto, un checkpoint de fase E1 (pesos entrenados reales con recibos verificables), no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (12 capas, 12 cabezas, 768 dim, GELU gelu_new, embeddings atados) |
| Parametros totales | 86.235.648 (medido en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés, segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); el repo incluye además un zip de 320.107.825 bytes |

## Arquitectura y entrenamiento

El modelo sigue la configuración congelada E0: un transformer causal de 12 capas con 12 cabezas de atención, dimensión de embedding de 768, contexto de 512 tokens y activación GELU en su variante gelu_new, con embeddings de entrada y salida atados. El vocabulario es de 1.024 tokens, correspondiente al tokenizador canónico de glifos CP8. Este tokenizador no se recuperó de un artefacto histórico, sino que se construyó el 9 de diciembre de 2026 conforme a la especificación TOKENIZER_SPEC.md de E0: BPE a nivel de byte entrenado sobre el corpus, con los ids 0–3 reservados para BOS/EOS/PAD/UNK, ids 4–259 para bytes individuales y 764 merges aprendidos, normalización Unicode NFC y fallback de byte para round-trip exacto. El hash sha256 del vocabulario es 3619d48af1cc51c324200b2cf0fa20d74d60591d94c595f972220216b3b6f2cc y la puerta de round-trip pasó todas las pruebas.

El entrenamiento se ejecutó el 9 de diciembre de 2026 en Google Colab sobre una Tesla T4, con inicialización aleatoria y semilla 428. Los datos fueron el corpus verificado ASIN-HHC: 30.634.391 caracteres que se convirtieron en 27.976.512 tokens a través del tokenizador CP8. La configuración fue bloque de 512, batch de 8 con acumulación de 2, AdamW con lr 3e-4 y scheduler coseno (warmup de 100), weight decay 0.1, precisión fp16 y una sola época, totalizando 3.415 pasos de optimizador en 40 minutos. La pérdida evolucionó de 2,7461 en el paso 1.025 a 2,2016 en el 2.000, 2,0598 en el 3.000 y 2,0337 en el 3.400 (último registrado). Se sincronizaron checkpoints intermedios en los pasos 1.000, 2.000 y 3.000 al Drive del propietario. El artefacto zip tiene sha256 51f9a51996aa4d030197f913793cde6f9b6ab719520d8a9fd4f233a790153f4b y model.safetensors tiene sha256 15d62f2a3f44d67845db3a78da1b209582643c77fff939ad343df9ab64054405.

## Capacidades

- Generación de texto autoregresiva básica: puede continuar secuencias y producir texto con estructura de nivel de carácter, ritmo del corpus y proto-palabras, según declara el propio autor.
- Modelado de secuencias cortas: contexto de 512 tokens, adecuado para fragmentos breves pero no para documentos largos.
- Tokenización byte-level con fallback: garantiza round-trip exacto de cualquier entrada, incluidas secuencias de glifos Unicode como la secuencia semilla documentada.
- Capacidad multilingüe: limitada al inglés según la model card; no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible.
- Modo thinking, visión o audio: no disponible en esta versión (el autor sitúa la multimodalidad en un futuro CP9 Stage 1).
- Razonamiento geométrico: el autor indica explícitamente que este checkpoint no es una demostración de razonamiento geométrico, pese al nombre del proyecto.

## Casos de uso

- Investigación sobre tokenizadores de vocabulario reducido: sirve para estudiar cómo afecta un vocabulario de 1.024 tokens (frente a los 50.257 de GPT-2) al tamaño del modelo, a la matriz de embeddings y a la dinámica de entrenamiento en corpus pequeños.
- Reproducibilidad de pipelines de entrenamiento: el artefacto documenta semilla, hiperparámetros, hashes y curva de pérdida, por lo que es útil como caso de estudio de entrenamiento verificable de extremo a extremo en una sola GPU T4.
- Experimentos de tokenización a nivel de glifo: permite investigar BPE byte-level con normalización NFC y fallback de byte en dominios con símbolos especiales, midiendo el impacto en la pérdida y en la calidad de la generación.
- Docencia y divulgación: como ejemplo didáctico de un transformer GPT-2 completo entrenado desde cero en 40 minutos, con límites de capacidad declarados de forma honesta.
- Base para continuación de entrenamiento: el autor prevé una v0.2 con una segunda época; este checkpoint puede servir como punto de partida para estudiar la evolución de la pérdida y de la fluidez con más datos.
- Auditoría de artefactos: los hashes publicados permiten verificar la integridad del zip y de los pesos en descargas independientes, útil en flujos de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la curva de pérdida de entrenamiento (2,7461 en el paso 1.025; 2,2016 en el 2.000; 2,0598 en el 3.000; 2,0337 en el 3.400) y una evaluación cualitativa: ecos de glifos, ritmo del corpus y proto-palabras, sin lenguaje fluido.

## Requisitos de hardware

- VRAM estimada para inferencia: con 86,2M de parámetros en fp16, los pesos ocupan aproximadamente 172 MB; en fp32, unos 345 MB. La huella total en inferencia es inferior a 1 GB incluyendo activaciones para contexto de 512.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el propio autor entrenó en una Tesla T4. Una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1650 en adelante, RTX 20/30/40, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos GGUF en el repo.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Estado |
|---|---|---|---|---|---|
| CP8-FullBuild-v0.1 | 86,2M | 512 | 1.024 (glifos CP8) | MIT | Checkpoint E1, sin lenguaje fluido |
| GPT-2 small (OpenAI) | 124M | 1.024 | 50.257 | MIT | Modelo preentrenado y ampliamente validado |
| GPT-2 medium (OpenAI) | 355M | 1.024 | 50.257 | MIT | Modelo preentrenado, mayor capacidad |
| CP8-ACE-Behavioral-v0.1 | no disponible | no disponible | no disponible | no disponible | Capa conductual del mismo proyecto (GPT-2 fine-tuned sobre el mismo corpus) |

La comparación relevante es con GPT-2 small: mismo diseño de 12 capas y 768 dimensiones, pero CP8 reduce el vocabulario a 1.024 tokens, lo que rebaja el recuento a 86,2M y limita el contexto a 512. Frente a GPT-2, que se entrenó con un corpus masivo y produce lenguaje fluido, CP8-FullBuild-v0.1 solo ha visto una época de 28M de tokens del corpus ASIN-HHC y no alcanza fluidez. El modelo conductual del mismo proyecto (CP8-ACE-Behavioral-v0.1) parte de GPT-2 preentrenado y fine-tunea sobre el mismo corpus, por lo que es una alternativa más práctica si el objetivo es generar texto en ese dominio.

## Limitaciones y advertencias

- Calidad de generación muy limitada: tras una sola época, el autor declara que las salidas son ecos de glifos, ritmo del corpus y proto-palabras, sin lenguaje fluido. No es apto para producción.
- Contexto corto: 512 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o recuperación aumentada con muchos fragmentos.
- Idioma: solo se declara inglés; no hay soporte multilingüe verificado.
- Sesgos: no se documenta ninguna evaluación de sesgos; al entrenarse sobre un corpus único y pequeño, puede reflejar los sesgos y peculiaridades de ese corpus.
- Riesgo de alucinación: alto en la práctica, aunque el modelo apenas genera lenguaje coherente, por lo que el riesgo se manifiesta más como salida sin sentido que como afirmaciones falsas plausibles.
- Licencia: MIT permite uso comercial, pero el estado del modelo (E1, sin fluidez) hace inviable su uso comercial real.
- Autenticidad histórica: no es el modelo histórico CP8 de 2025; los pesos originales nunca se recuperaron. Es una reimplementación desde cero del diseño documentado.
- Tokenizador construido, no recuperado: el propio autor lo etiqueta como construido el 9 de diciembre de 2026; no debe tratarse como un artefacto histórico.
- Recuento de parámetros: el README de E0 estimaba aproximadamente 124M, pero el recuento medido es 86,2M; conviene usar el dato medido en safetensors.
- Fecha de creación poco habitual (2026-12-09) y cero descargas y likes: el modelo es muy reciente y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Denniscp8222/CP8-FullBuild-v0.1
- Especificación E0 referenciada (ASIN-HHC-CP8-Architecture-E0): no disponible como enlace público en la información proporcionada
- Modelo conductual relacionado (CP8-ACE-Behavioral-v0.1): no disponible como enlace público en la información proporcionada
- Paper, blog o repositorio del proyecto: no disponible en la información proporcionada
