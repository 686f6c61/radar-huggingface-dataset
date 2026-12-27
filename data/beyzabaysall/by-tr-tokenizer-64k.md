# Beyzabaysall/by-tr-tokenizer-64k

## Resumen

BY Türkçe tokenizer 64k es un tokenizador byte-level BPE con un vocabulario de 64.000 tokens, entrenado específicamente para turco por Beyza Baysal (comunidad Magibu) en diciembre de 2026, dentro del marco del "Görev 02" del proyecto. No es un modelo generativo, sino un componente de preprocesado lingüístico: define cómo se segmenta el texto turco en subunidades antes de alimentar cualquier modelo de lenguaje.

El problema que aborda es la ineficiencia de los tokenizadores multilingües genéricos sobre turco, una lengua aglutinante con morfología productiva y sufijos encadenados que los vocabularios multilingües suelen fragmentar en exceso. El autor reporta una ratio de 204,2 tokens por cada 1.000 caracteres en el conjunto de test, lo que reduce la longitud efectiva de las secuencias y el coste computacional frente a tokenizadores no especializados.

Es relevante ahora porque acompaña a un corpus de entrenamiento construido a partir de siete dominios del turco (web, foro, noticias, jurisprudencia, académico, cuentos y subtítulos), lo que permite evaluar la cobertura del vocabulario en registros muy distintos. La licencia es Apache 2.0, lo que facilita su reutilización en proyectos abiertos o comerciales con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (librería `tokenizers` de Hugging Face) |
| Parámetros totales | No disponible (no es un modelo de parámetros; vocabulario de 64.000 tokens) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantización | No disponible (no aplica a tokenizadores) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tokenizador de Hugging Face (`AutoTokenizer`, ficheros `tokenizer.json`/`tokenizer_config.json`); no hay pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE con un vocabulario de 64k entradas, implementado con la librería `tokenizers` de Hugging Face. El preprocesado aplica normalización Unicode NFC y una regla explícita de corte en apóstrofes: el ejemplo indicado en la model card muestra `Türkiye'de` segmentado en `Türkiye` + `'de`, lo que preserva la separación entre lexema y sufijo en casos de nombre propio con sufijo enclítico. Se utiliza `min_frequency=2` como umbral de aparición y se añaden los tokens especiales `<pad>`, `<unk>`, `<s>` y `</s>`.

El corpus de entrenamiento procede de siete dominios que suman 39,8 millones de caracteres, con una partición del 90% para entrenamiento y 10% para test en cada dominio: texto web (BellaTurca y OzenliDerlem), foros (ForumSohbetleri), noticias (TR-News), jurisprudencia (sentencias del Yargıtay), académico (DergiPark), cuentos (masallar) y subtítulos (OpenSubtitles 2024 en turco). No se reporta entrenamiento por RLHF ni ajuste por DPO, al no ser aplicable a un tokenizador.

## Capacidades

- Segmentación subléxica de texto turco en un vocabulario de 64.000 tokens.
- Codificación y decodificación reversible a nivel de bytes (byte-level), con capacidad de representar cualquier secuencia de texto sin fallo por vocabulario cerrado.
- Producción nula de token `<unk>` según la model card, incluso en el conjunto de test.
- Normalización NFC del texto de entrada.
- Corte controlado de apóstrofos en contracciones con sufijos (`Türkiye'de` → `Türkiye` + `'de`).
- Integración directa con la API `AutoTokenizer` de Transformers.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades generativas por sí mismo; esas capacidades dependen del modelo que use este tokenizador.
- Solamente turco: no se declara cobertura de otros idiomas.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: al reducir la ratio a 204,2 tokens por 1.000 caracteres, se acorta la longitud de las secuencias y se ahorra memoria y tiempo de entrenamiento en comparación con tokenizadores multilingües.
- Tokenización de textos jurídicos en turco: el entrenamiento incluye sentencias del Yargıtay, lo que mejora la cobertura de terminología jurídica y nombres propios con sufijos.
- Procesamiento de titulares de prensa y noticias turcas: la inclusión de TR-News en el corpus permite tokenizar titulares y cuerpo de noticias con fragmentación reducida.
- Análisis de texto académico en turco (resúmenes de DergiPark): útil en pipelines de indexación, búsqueda o clasificación de resúmenes académicos.
- Normalización de texto de foros y web: los dominios BellaTurca, OzenliDerlem y ForumSohbetleri cubren texto informal y limpio, adecuados para tareas de moderación, detección de temas o análisis de opinión.
- Preparación de subtítulos para tareas de transcripción o traducción automática: al incluir OpenSubtitles 2024 en turco, el tokenizador cubre el registro oral y coloquial.
- Incorporación como pieza base en un pipeline propio: cualquier proyecto que entrene un modelo turco pequeño (p. ej. modelos encoder o generativos de pocos parámetros) puede usar este tokenizador con licencia Apache 2.0 sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El único dato reportado por el autor es la ratio de compresión: 204,2 tokens por cada 1.000 caracteres sobre la partición de test de los siete dominios. El propio autor advierte que el texto de test procede de las mismas fuentes que el entrenamiento y que los resultados sobre texto no visto se añadirán en el futuro.

| Métrica | Valor |
|---|---|
| Tokens por 1.000 caracteres (test, 7 dominios) | 204,2 |
| Tasa de `<unk>` | 0 (según el autor) |
| MMLU, HumanEval, GSM8K u otros | No disponible (no aplica a tokenizadores) |

## Requisitos de hardware

- No requiere GPU: es un tokenizador y la carga en memoria se limita al vocabulario de 64.000 entradas (ficheros de tokenizer en disco; el consumo en CPU es de decenas de MB).
- No cabría hablar de "cabe en tarjeta gráfica": se ejecuta en CPU sin problemas; el uso de GPU no aporta nada significativo.
- Latencia y throughput: no se reporta ningún dato. A efectos prácticos, la tokenización de miles de documentos por segundo es habitual con la librería `tokenizers` (Rust) en CPU, aunque el autor no publica mediciones.
- Despliegue: carga con `transformers.AutoTokenizer`; puede usarse desde Python, y también en bibliotecas que soporten tokenizadores Hugging Face (vLLM, llama.cpp o TGI cuando el tokenizador vaya asociado a un modelo que lo use).

## Comparativa con modelos similares

| Tokenizador / modelo | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beyzabaysall/by-tr-tokenizer-64k | BPE byte-level | 64.000 | Turco | Apache 2.0 | Hugging Face |
| Alternativas específicas para turco (p. ej. tokenizadores de modelos turcos de investigación) | No disponible en la información proporcionada | No disponible | Turco | No disponible | No disponible |

No conozco en la información proporcionada modelos comparables de forma fiable, por lo que indico "no disponible" para las alternativas. Observación de contexto: en el ecosistema hay tokenizadores turcos con papeles publicados (por ejemplo, de modelos tipo Turkish LLM), pero no dispongo de datos aquí para compararlos sin inventar cifras.

## Limitaciones y advertencias

- El resultado de 204,2 tokens/1.000 caracteres se mide sobre texto de la misma distribución que el entrenamiento, según reconoce el autor; la compresión real sobre texto nuevo o dominio distinto no se ha publicado.
- Solo cubre turco; no está validado para otros idiomas y puede comportarse de forma inadecuada si se le pasa texto en otra lengua.
- Es un tokenizador, no un modelo: no genera texto, no razona y no tiene capacidades de tool calling ni de visión. Cualquier uso de "modelo" en el nombre del repositorio es engañoso.
- No se han publicado cifras de cobertura de vocabulario por dominio, ni de tokens raros, ni un análisis de sesgos lingüísticos.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene conservar el aviso de copyright y la atribución al autor original, como exige la licencia.
- La regla de corte por apóstrofo fija un comportamiento concreto para `Türkiye'de` y similares; si el modelo que lo utiliza fue entrenado con otro tokenizador, las representaciones resultantes no serán compatibles.
- La model card cita al propio tokenizador como "BY Türkçe tokenizer" y etiqueta "magibu"; conviene verificar el contexto del proyecto antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Beyzabaysall/by-tr-tokenizer-64k
- Dataset web: https://huggingface.co/datasets/turkish-nlp-suite/BellaTurca
- Dataset foros: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset noticias: https://huggingface.co/datasets/batubayk/TR-News
- Dataset jurisprudencia: https://huggingface.co/datasets/altaidevorg/yargitay-karar-data-raw
- Dataset académico: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
- Dataset cuentos: https://huggingface.co/datasets/umutphp/masallar
- Dataset subtítulos: https://huggingface.co/datasets/alamios/OpenSubtitles-v2024
- No se han localizado en la información proporcionada enlaces a paper, blog ni repositorio adicionales.
