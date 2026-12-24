# agbalu/Mammeri-Tok

## Resumen

Mammeri-Tok es un conjunto de diez vocabularios SentencePiece Unigram para cabileño (taqbaylit, código `kab`, escritura latina), desarrollado por el usuario agbalu dentro del proyecto AƔBALU. No es un modelo generativo: es un artefacto de tokenización pensado para lenguas bereberes de bajos recursos, donde los tokenizadores entrenados en corpus multilingües dominantes fragmentan el texto de forma ineficiente.

El paquete cubre cinco tamaños de vocabulario (8k, 12k, 16k, 24k y 32k) y dos estrategias de inicialización (`base` y `seeded`), entrenados sobre 2.000.000 de frases muestreadas de AƔBALU-Text v1 (3.041.989 frases deduplicadas de 42 fuentes con procedencia trazada). La configuración `base-16k` es la utilizada por los modelos de la familia Masinissa (31M y 73M) y por modelos posteriores.

La relevancia práctica está en la evaluación empírica publicada: fertilidad de 1,9355 subpalabras por palabra en `base-16k`, reconstrucción en decodificación del 0 %, y evidencia de que el sembrado con léxico (395.834 entradas) apenas reduce la longitud tokenizada un 0,17 %, mientras que 0 de 15 pares de estado anexado comparten raíz. Es decir, publica tanto las métricas favorables como los resultados negativos de la técnica probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentencePiece Unigram (tokenizador subléxico, sin red neuronal) |
| Parametros totales | No aplica (vocabulario; tabla de embeddings de 3.072.000 a 12.288.000 parámetros según tamaño y dimensión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No disponible (archivos de vocabulario; no procede cuantización) |
| Idiomas soportados | Cabileño (`kab`, taqbaylit), escritura latina |
| Licencia | AƔBALU Community Model License 1.0 (`agbalu-community-model-1.0`) |
| Formato de pesos | No disponible en la información proporcionada |

## Arquitectura y entrenamiento

Arquitectura de tokenización: SentencePiece Unigram con `byte_fallback=True`, cobertura de caracteres de 0,9995, regla de normalización `identity` (el corpus se normaliza aguas arriba), muestra de entrada de 2.000.000 de frases y semilla aleatoria 20260807. Versión de normalizador 1.3.0+rules1.0.0 y versión de tokenizador 1.0.0. La regla `identity` se eligió porque la normalización NMT por defecto de SentencePiece pliega caracteres distintos del cabileño (por ejemplo, asigna `ţ` a `ṭ`); `required_chars` se define explícitamente sobre el alfabeto cabileño más `-` y `'` para que los símbolos de otras escrituras no consuman entradas del vocabulario.

El corpus de entrenamiento es una muestra de 2.000.000 de frases de AƔBALU-Text v1 (3.041.989 frases deduplicadas, 42 fuentes con procedencia registrada), preprocesado con el normalizador de referencia. Ese normalizador corrige errores de homoglifos frecuentes en texto web (por ejemplo, épsilon griega U+03B5 por ɛ latina U+025B, o `γ` por `ɣ`), presentes en el 2,6–3,2 % de las líneas del texto bruto, y preserva las consonantes espirantizadas y enfáticas contrastivas (`ɣ`, `ɛ`, `ḥ`, `ḍ`, `ṣ`, `ṭ`, `ẓ`, `ṛ`, `č`, `ǧ`, `ţ`). Según la model card, sin normalización las inconsistencias de homoglifos fragmentan las subpalabras y aumentan la secuencia tokenizada entre un 17,8 % y un 21,3 %. La rama `seeded` inicializa el conjunto candidato de Unigram con un léxico cabileño de 395.834 entradas (258.221 formas flexionadas de 32.914 lemas, ampliado con reglas de estado anexado y afijos de Hunspell). No se menciona RLHF, DPO ni entrenamiento por refuerzo por tratarse de un tokenizador.

## Capacidades

- Segmentación subléxica de texto cabileño normalizado en escritura latina para cuatro tamaños de vocabulario operativos (8k, 12k, 16k, 24k, 32k) en dos ramas de inicialización.
- Reconstrucción exacta en decodificación: error de reconstrucción del 0 % en todas las configuraciones evaluadas.
- Byte fallback para caracteres fuera del vocabulario: las piezas de respaldo de bytes representan entre el 0,65 % y el 0,74 % de las ocurrencias en el conjunto de evaluación.
- Compresión controlada: fertilidad (subpalabras por palabra) de 2,0915 en base-8k hasta 1,8163 en base-32k; base-16k = 1,9355 y 0,3288 tokens por carácter.
- Preservación de clíticos: 72 de 72 formas de diagnóstico conservadas como piezas atómicas en todas las tallas y ramas.
- Tokenización de formas en estado anexado: las 15 parejas de diagnóstico se representan como unidades memorizadas completas, sin factorizar la raíz.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento: es un componente de preprocesado.
- Capacidades multilingües: únicamente cabileño; sin cobertura de otras lenguas bereberes documentada.

## Casos de uso

- Preprocesado de corpus cabileños para entrenar modelos tipo encoder: usar `base-16k` como tokenizador canónico de la familia Masinissa (31M y 73M), lo que garantiza compatibilidad con los embeddings ya entrenados para esa tabla.
- Normalización y tokenización en pipelines de TTS o ASR en cabileño: la regla `identity` la hace adecuada solo cuando el texto de entrada ya pasó por el normalizador 1.3.0+rules1.0.0, que unifica homoglifos griegos y latinos que de otro modo fragmentan las subpalabras.
- Ajuste fino de clasificadores de texto de bajos recursos: un vocabulario de 8k con 3.072.000 parámetros de embedding a dimensión 384 reduce el coste de la matriz de embeddings cuando el corpus etiquetado es pequeño.
- Evaluación comparativa de tokenizadores: publicar resultados por tanza y rama permite reproducir decisiones de diseño, por ejemplo comprobar que duplicar de 16k a 32k solo reduce un 6,2 % los tokens frente al 7,5 % de pasar de 8k a 16k, con un aumento del 100 % en la tabla de embeddings.
- Búsqueda y recuperación léxica sobre texto cabileño: el 57,8 % de piezas son palabras completas en base-16k y el 60,7 % en base-32k, de modo que el filtrado o la desduplicación por subcadenas de token es viable sin recurrir a segmentadores externos.
- Integración en herramientas de traducción automática: el tokenizador sirve como preprocesador de modelos NMT que operen con vocabulario de 16k, con un coste de 0,3288 tokens por carácter.
- Auditoría de morfología bereber: los `seeded` permiten comparar si el sembrado léxico extrae raíces frente a memorizar alternaciones de estado anexado; los resultados publicados (0 de 15 parejas comparten raíz) ayudan a justificar investigación adicional.

## Benchmarks y rendimiento

Evaluación sobre 30.000 frases reservadas (344.648 palabras, 2.028.636 caracteres). `Fertility` es el promedio de subpalabras por palabra (menor indica mayor compresión).

| Vocabulario | Fertilidad | Tokens/carácter | Piezas de palabra completa | Estado anexado | Clíticos | Embeddings @ 384 |
|---|---:|---:|---:|:---:|:---:|---:|
| base-8k | 2,0915 | 0,3553 | 53,0 % | 0/15 | 72/72 | 3.072.000 |
| base-12k | 1,9949 | 0,3389 | 55,8 % | 0/15 | 72/72 | 4.608.000 |
| base-16k | 1,9355 | 0,3288 | 57,8 % | 0/15 | 72/72 | 6.144.000 |
| base-24k | 1,8621 | 0,3163 | 59,8 % | 0/15 | 72/72 | 9.216.000 |
| base-32k | 1,8163 | 0,3086 | 60,7 % | 0/15 | 72/72 | 12.288.000 |
| seeded-8k | 2,0895 | 0,3550 | 52,9 % | 0/15 | 72/72 | 3.072.000 |
| seeded-12k | 1,9925 | 0,3385 | 55,9 % | 0/15 | 72/72 | 4.608.000 |
| seeded-16k | 1,9322 | 0,3283 | 57,9 % | 0/15 | 72/72 | 6.144.000 |
| seeded-24k | 1,8602 | 0,3160 | 59,9 % | 0/15 | 72/72 | 9.216.000 |
| seeded-32k | 1,8146 | 0,3083 | 60,8 % | 0/15 | 72/72 | 12.288.000 |

Datos adicionales de la model card: el sembrado con léxico reduce la longitud tokenizada solo un 0,17 % en 16k (665.935 tokens frente a 667.068 sobre 344.648 palabras); el Viterbi prefiere piezas de palabra completa por unos 9 nats; y el error de reconstrucción es del 0 %. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) porque el artefacto no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM para inferencia: no se requieren GPUs en el uso previo al entrenamiento; la tokenización en CPU de decenas de millones de palabras es viable en un portátil. La tabla de embeddings que determina el coste de entrenamiento del modelo consumidor va de 3.072.000 parámetros (8k, `dim=384`) a 12.288.000 (32k, `dim=384`), es decir, de 6,14 M a 12,29 M en base-16k y base-32k respectivamente.
- GPU recomendadas: cualquiera para esta ficha, porque solo se procesa vocabulario y rolling de tokens; en el entrenamiento del modelo aguas abajo, la familia Masinissa de 31M y 73M es de tamaño pequeño, pero la información proporcionada no especifica hardware.
- Uso en GPU de consumo: sí en cualquier GPU o CPU para la tokenización; para entrenar modelos consumidores a dimensión 384, el impacto de la tabla de embeddings es del 19,7 % del total de parámetros en 16k frente al 33,0 % en 32k.
- Opciones de despliegue: no hay conversión a GGUF o formato de inferencia; el despliegue es la biblioteca `sentencepiece` de Python o con un envoltorio compatible con Hugging Face `tokenizers`. No procede
- offerings de vLLM, llama.cpp, Ollama o TGI
- Tratamiento de pares de tokens y normalización propios en Python
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Mammeri-Tok (este) | SentencePiece Unigram, byte fallback | 8k–32k (10 variantes) | Cabileño (`kab`) | AƔBALU Community Model License 1.0 (solo no comercial sin acuerdo) | Hugging Face, 0 descargas y 0 likes en la ficha |
| Tokenizadores SentencePiece generales tipo Llama/Mistral | BPE/Unigram entrenados en corpus multilingüe | 32k–128k | Multilingüe, sin foco bereber | Apache 2.0 o licencias similares | Amplia disponibilidad |
| Tokenizadores Canadá/Google para lenguas sin escritura coreana (p. ej. TITUS o corpus lingüísticos de lenguas bereberes) | Byte-level BPE | 8k–16k | Según fuente | Variadas | No disponibles en la información proporcionada |

No hay en la información proporcionada cifras comparables de fertilidad de otros tokenizadores sobre este mismo conjunto de 30.000 frases, por lo que no se puede afirmar superioridad ni inferioridad frente a ellos. Como dato interno, la model card indica que sin normalización de homoglifos la tokenización se degrada entre un 17,8 % y un 21,3 % sobre texto cabileño limpio.

## Limitaciones y advertencias

- Licencia restrictiva para producción comercial: los usos personales, educativos, de investigación y comunitarios son gratuitos, pero el uso empresarial, los servicios pagados, el trabajo para clientes y las salidas monetizadas exigen un acuerdo comercial de pago. Los términos sobre los datos de origen también se aplican, y los ejemplos de uso no conceden permiso comercial.
- Composición de licencias del corpus de entrenamiento: 1.062.569 frases (34,9 %) son de redistribución "unclear" o no clara, 973.218 (32,0 %) permisivas y el resto de share-alike; la tabla de la model card queda cortada, por lo que no se puede verificar la proporción completa de la detección de licencias antes de usar el tokenizador en un producto.
- Sesgo y cobertura: solo cabileño en escritura latina; no cubre otras kuad语言的 bereberes, ni árabe, ni transcripciones Tifinagh. Las métricas provienen de un único corpus normalizado del propio proyecto, lo que puede sesgar la fertilidad medida sobre ese corpus.
- Dependencia estricta de la normalización aguas arriba: la regla `identity` no corrige homoglifos. Si el texto de entrada no pasa por el normalizador 1.3.0+rules1.0.0, la tokenización se degrada entre un 17,8 % y un 21,3 % y pueden aparecer secuencias de bytes no esperadas.
- Fallo documentado en morfología: las 15 parejas de estado anexado no comparten raíz en ninguna configuración; el vocabulario no modela la alternación inicial de forma productiva. Esto limita la transferencia a formas no vistas en el corpus.
- Fallo de boosting: el sembrado con léxico no aporta mejora práctica (+0,17 % de longitud en 16k y sin mejora en métricas de segmentación morfológica), por lo que no se debe asumir que la rama `seeded` sea preferible.
- Riesgo de alucinación: no aplica, ya que no genera texto; en cambio, hay riesgo de deriva en la reconstrucción si se concatenan piezas sin decodificar con `sentencepiece`, lo que la model card no documenta más allá del 0 % de error en el procedimiento estándar.
- Huella de adopción: 0 descargas y 0 likes en la ficha del modelo; proyecto muy reciente (creado el 2026-08-09, actualizado el 2026-12-18) y sin datos publicados sobre estabilidad a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/agbalu/Mammeri-Tok
- Licencia: https://huggingface.co/agbalu/Mammeri-Tok/blob/main/LICENSE-MODEL
- Modelo consumidor de la familia: https://huggingface.co/agbalu/Masinissa-31M
- Modelo consumidor de la familia: https://huggingface.co/agbalu/Masinissa-73M
- Contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información proporcionada.
