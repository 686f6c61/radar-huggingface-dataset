# fidelizML/AmhariXLM-0.5B-v2

## Resumen

AmhariXLM-0.5B-v2 es un modelo de lenguaje de 564.575.232 parámetros (aproximadamente 0,5B) desarrollado por fidelizML, el equipo de Fideliz AI, especializado en contenido educativo bilingüe amárico-inglés. Se trata de un transformer de arquitectura LLaMA entrenado completamente desde cero, sin pesos preentrenados externos, sobre un corpus de libros de texto escolares (grados 1 a 12), Wikipedia en ambos idiomas y material de lectura general, con una proporción aproximada de 40% amárico y 60% inglés.

La segunda versión del modelo duplica la ventana de contexto respecto a v1 (768 frente a 250 tokens), sustituye el formato de prompt ChatML por un formato de completado simple (`{question}\n`), introduce tokens numéricos emparejados (los pares de dígitos comparten identificadores en el vocabulario) y añade bloques de razonamiento con etiquetas think antes de la respuesta final. El modelo está afinado mediante SFT con enmascaramiento del span del usuario en la pérdida.

Su relevancia radica en ser un ejemplo de modelo pequeño entrenado íntegramente desde cero para un idioma de bajos recursos como el amárico, con licencia Apache 2.0 que permite uso comercial, y un enfoque explícito en trazabilidad del razonamiento mediante cadenas de pensamiento inspeccionables. Está pensado para investigadores de LLM en lenguas africanas y para desarrolladores de herramientas educativas bilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA-style (transformer decoder-only, entrenado desde cero) |
| Parametros totales | 564.575.232 (~0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens |
| Tipos de cuantizacion | bf16 (entrenamiento), fp16 y fp32 soportados; no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Especificaciones adicionales documentadas por el autor:

| Parametro | Valor |
|---|---|
| Capas | 8 |
| Hidden size | 3072 |
| Intermediate size | 4096 |
| Cabezas de atencion | 12 (3 cabezas KV, GQA) |
| Vocabulario | 24.000 (SentencePiece Unigram) |
| Tokens especiales | bos=1, eos=2, pad=3, unk=0 |
| Formato de prompt | Completado: `{question}\n` (sin BOS ni marcadores de chat) |
| Preprocesado | `prepare_text()` obligatorio; digitos sustituidos por tokens `<N..>` emparejados |
| Tamano del repo | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo LLaMA con 8 capas, dimensión oculta de 3072, dimensión intermedia de 4096 y 12 cabezas de atención con 3 cabezas KV (Grouped-Query Attention), lo que reduce el coste de memoria del KV cache en inferencia. El vocabulario de 24.000 tokens se construye con SentencePiece Unigram. Una innovación destacable es la tokenización numérica emparejada: los dígitos se agrupan en pares que comparten identificadores en el vocabulario (por ejemplo, en `2344` los pares `23` y `44` reutilizan las mismas piezas `<N23>` y `<N44>`), lo que busca mejorar la representación aritmética con un vocabulario reducido.

El entrenamiento parte de cero, sin pesos externos, sobre un corpus SFT curado que incluye libros de texto de primaria (grados 1 a 10), Wikipedia en amárico e inglés, material de lectura general y pares de pregunta-respuesta curriculares. El método es SFT con formato de completado `{question}\n{answer}` y enmascaramiento del span del usuario en la pérdida. El preprocesado exige aplicar `prepare_text()` antes de la tokenización para sustituir los dígitos por los tokens numéricos emparejados. No se documenta en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto educativo bilingüe amárico-inglés con foco en contenido curricular de grados 1 a 12.
- Razonamiento con cadena de pensamiento: genera un bloque con etiquetas think con la derivación (entender, datos, plan, paso, respuesta) antes de la respuesta final, lo que hace el razonamiento inspeccionable.
- Aritmética básica y de varios pasos: suma, resta, multiplicación, ecuaciones lineales de un paso, geometría (perímetro, área, área de triángulo), porcentajes, ratios, decimales y números con signo.
- Problemas de palabras de un paso (por ejemplo, cálculo de velocidad media a partir de distancia y tiempo).
- Ciencia: definiciones y explicaciones de biología (fotosíntesis, estructura vegetal, células, nutrición), física (leyes de Newton, gravedad, unidades SI, estados de la materia, velocidad de la luz) y química (símbolos como Fe y Au, isótopos, oxidación).
- Formas de pregunta qué/por qué/cómo/cuándo: definicionales, causales y procedimentales.
- Vocabulario bilingüe amárico-inglés en ambos sentidos para términos comunes.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Tutoría educativa en amárico e inglés: el modelo puede responder preguntas curriculares de primaria y secundaria con una derivación visible en el bloque think, lo que permite al estudiante seguir el razonamiento y al docente auditar la respuesta.
- Generación de cuestionarios y preguntas de práctica: a partir de material curricular, puede producir pares pregunta-respuesta y ejercicios de aritmética o ciencia, aprovechando su entrenamiento sobre pares curriculares.
- Asistente de vocabulario bilingüe: consultas de traducción de términos comunes amárico-inglés en ambos sentidos, útil en aplicaciones de aprendizaje de idiomas.
- Explicación paso a paso de matemáticas de primaria: resolución de ecuaciones de un paso, cálculo de áreas y perímetros y problemas de palabras con la derivación intermedia expuesta.
- Investigación sobre LLM en lenguas de bajos recursos: al estar entrenado desde cero y ser de tamaño pequeño, sirve como base reproducible para estudiar tokenización, currículos bilingües y cadenas de pensamiento en amárico.
- Material de apoyo para docentes: generación de definiciones y explicaciones causales breves de conceptos de ciencia para complementar materiales de clase.
- Prototipado rápido en entornos con pocos recursos: con 0,5B parámetros y pesos en safetensors, puede desplegarse en una sola GPU de consumo para pruebas de concepto de asistentes educativos.

## Benchmarks y rendimiento

Resultados publicados por el autor en su suite interna, con los ajustes de decodificación propios del modelo (greedy para preguntas factuales; muestreo con temperature=0.4, top_k=40, top_p=0.95 para preguntas abiertas; best-of-N / self-consistency donde se indica):

| Benchmark | Resultado | Notas |
|---|---|---|
| Preguntas de definición de ciencia (Bio/Fís/Quím) | 95–100% | Sobre conjunto curado de definiciones |
| Aritmética de un paso | 75–90% | El rango depende de la decodificación; funciona mejor con números pequeños |
| GSM8K (matemáticas de varios pasos) | 42–60% | Con ajustes de inferencia (best-of-N / self-consistency) |

Resultados adicionales en el benchmark interno de 50 preguntas de matemáticas de grados 1 a 5, con decodificación greedy y la ruta de razonamiento propia del modelo:

| Subdominio | Rendimiento | Ejemplos representativos |
|---|---|---|
| Aritmética básica (grados 1–2) | 90% (grado 1), 80% (grado 2) | `5 + 3 → 8`, `9 − 5 → 4`, `6 × 4 → 24` |
| Aritmética de varios pasos (grados 2–3) | 80% | `A box has 12 pencils, add 8 more → 20` |
| Álgebra lineal (ecuaciones de un paso) | Fiable | `x + 9 = 21 → x = 12`; `4x = 36 → x = 9` |
| Geometría | Fiable | Perímetro de 12×7 → 38 cm; área de 12×7 → 84 m²; área de triángulo → 30 cm² |
| Porcentajes, ratios, decimales | Fiable en un paso | `25% of 80 → 20`; `12:18 → 2:3`; `8.4 ÷ 2 → 4.2` |
| Números con signo | Fiable | `−7 + 12 → 5` |
| Problemas de palabras de un paso | Fiable | `Sara has 10 apples, gives 3 away → 7 remaining`; `180 km in 3 h → 60 km/h` |

No se han publicado resultados de benchmarks estándar comparables (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 564.575.232 parámetros, en bf16/fp16 se requieren aproximadamente 1,1 GB solo para los pesos, más el KV cache y las activaciones; en fp32, unos 2,3 GB para los pesos.
- El KV cache es reducido gracias a las 3 cabezas KV con GQA y a la ventana de contexto de 768 tokens.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660) en fp16 o bf16; también puede ejecutarse en CPU para pruebas.
- GPU recomendadas para producción: A100, H100 o L4 para mayor throughput, aunque el tamaño del modelo no las exige; una RTX 4090 ofrece margen sobrado.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el modelo está etiquetado como compatible con endpoints), y cualquier runtime que cargue safetensors de LLaMA. No se documentan pesos GGUF para llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AmhariXLM-0.5B-v2 | ~0,5B | 768 | am, en | Apache 2.0 | Entrenado desde cero, foco educativo, cadena de pensamiento, tokenización numérica emparejada |
| AmhariXLM-0.5B-v1 | ~0,5B | 250 | am, en | Apache 2.0 | Versión previa: formato ChatML, sin bloques think, sin tokens numéricos emparejados |
| Alternativas de 0,5B de propósito general | ~0,5B | variable | multilingüe | variable | No disponibles en la información proporcionada para comparación directa en amárico |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Ventana de contexto muy corta (768 tokens), lo que limita conversaciones multi-turno largas y documentos extensos.
- Entrenado únicamente en amárico e inglés; no soporta otros idiomas.
- El modelo no está destinado a decisiones médicas, legales, financieras ni de alto riesgo.
- Riesgo de alucinación en contenido fuera del currículo educativo o en preguntas que requieran conocimiento factual no cubierto por el corpus de entrenamiento.
- El rendimiento en aritmética de varios pasos es limitado (42–60% en GSM8K incluso con técnicas de best-of-N y self-consistency), por lo que no es fiable para cálculo complejo.
- Requiere el preprocesado `prepare_text()` obligatorio antes de la tokenización; omitirlo degrada la calidad de las respuestas.
- El formato de prompt es de completado simple (`{question}\n`), sin BOS ni marcadores de chat; usar plantillas de v1 o formatos ChatML produce resultados incorrectos.
- Sesgos conocidos: no documentados explícitamente en la información disponible; al entrenarse sobre libros de texto curriculares y Wikipedia, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial y no comercial, pero el autor no ofrece garantías sobre la exactitud del contenido educativo generado.
- El modelo tiene 0 descargas registradas en el momento de la consulta y un tamaño de repo de 2,3 GB, lo que sugiere una adopción aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fidelizML/AmhariXLM-0.5B-v2
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
