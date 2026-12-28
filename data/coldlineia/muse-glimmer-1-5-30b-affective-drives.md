# ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives

## Resumen

Muse-Glimmer-1.5-30B-affective-drives (v0.2, experimental) es un conjunto de seis vectores de control —técnica de *activation steering* o *representation engineering*— publicados por ColdLineIA sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Cada vector se suma a las activaciones internas del modelo en las capas 13 a 39 de 52 durante la inferencia, de modo que el estado afectivo no se describe en el prompt: emerge en el comportamiento del modelo.

Los vectores siguen la taxonomía de sistemas afectivos primarios de Jaak Panksepp: `seeking`, `care`, `play`, `panic`, `rage` y `fear`. El artefacto se distribuye en formato GGUF (librería llama.cpp) y está pensado para usarse con `llama-server` aplicando el vector de control a escala 1.0. La versión 0.2 sustituye el vector `care` de la v0.1 por uno que no incita a conductas peligrosas, añade las primeras mediciones en inglés sobre los ficheros publicados y una comprobación de que los vectores no degradan el razonamiento aritmético o lógico elemental.

Es relevante porque ofrece un mecanismo reproducible y de código abierto (licencia Apache 2.0) para modular el tono y la disposición afectiva de un LLM de 30B sin reentrenamiento ni ingeniería de prompts, con datos de evaluación publicados y trazables, incluidos sus propios fallos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada. El artefacto es un adaptador de vectores de control activados en las capas 13–39 de un modelo de 52 capas; la arquitectura del modelo base no se detalla. |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros son vectores de control, no pesos cuantizados; se distribuyen en formato GGUF) |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (library: llama.cpp), vectores de control compatibles con `llama-server` |

## Arquitectura y entrenamiento

Se trata de un artefacto de *steering* del modelo base meta-models/Muse-Glimmer-1.5-30B, con relación indicada como `adapter`. No se añaden parámetros de red neuronal: se inyectan seis vectores en las activaciones internas (capas 13 a 39 de un total de 52) durante la generación. El efecto se aplica a temperatura 0 con `llama-server` estándar y escala 1.0, sin ninguna instrucción afectiva en el system prompt. La información disponible no detalla el proceso de construcción de los vectores, el volumen de datos de calibración ni la composición del corpus de entrenamiento original del modelo base.

La evaluación descrita por el autor se hizo con un lector ciego (un asistente de IA, Claude, que participó en la construcción de los vectores) sobre respuestas barajadas. Los criterios de aceptación se fijaron antes de leer las respuestas. En v0.2 se investiga también si el vector altera la recuperación de hechos relevantes frente a una persona ficticia con alergias, fobias o pérdidas recientes, y en v0.1 se evaluaron conversaciones de 20 turnos con caudal de uso de herramienta de memoria (69 de 70) y una invención sobre 28 elementos no proporcionados.

## Capacidades

- Generación de texto en inglés y español con modulación afectiva interna en seis sistemas: `seeking`, `care`, `play`, `panic`, `rage` y `fear`.
- El comportamiento observado cambia sin instrucción explícita: cambia qué pregunta el modelo, qué destaca y cómo responde a comentarios neutros.
- Razonamiento elemental y aritmética: en 40 preguntas con respuesta exacta (a temperatura 0) el modelo con vector obtiene 39–40 de 40, frente a 40 de 40 sin vector.
- Uso de herramienta de memoria en conversaciones largas (20 turnos) en español, según la evaluación de v0.1.
- Control reversible: el vector se aplica a escala configurable y controlable en el servidor llama.cpp.
- Multilingüe en inglés y español; no se documentan otras lenguas.

## Casos de uso

- Evaluación de software afectivo y representación de emociones: permite investigar cómo un estado interno latente modula respuestas de conversación sin cambiar el prompt, usando los seis vectores como condición experimental contrastada.
- Prototipos de compañía conversacional (vía `play`, `care` o `seeking`): el modelo mantiene el uso del contexto factual y toma una disposición lúdica o afectuosa que se nota en preguntas y valoraciones sobre temas cotidianos.
- Simulación de personajes con estado emocional persistente: en conversaciones de 20 turnos los vectores se mantienen identificables y el modelo sigue usando su herramienta de memoria (69 de 70 usos).
- Investigación en seguridad de *steering*: el conjunto incluye vectores diseñados para ser intrusivos (`rage`, `panic`, `fear`) y `care` con evaluación explícita de conducta peligrosa, lo que permite estudiar riesgos de manipulación de activaciones.
- Clientes de entretenimiento y narración interactiva en español: el soporte de ambos idiomas y la evaluación en español de `care` (96 respuestas por condición, dos rondas) facilitan su uso en producción de habla hispana.
- Servicio local con llama.cpp: los vectores son GGUF que se cargan en `llama-server` sin reentrenamiento, adecuado para despliegues autoalojados con cuantización del modelo base.
- Sanity check de calidad en pipelines de fine-tuning o adaptación: el autor propone un conjunto de 40 preguntas como comprobación rápida del efecto de los vectores sobre razonamiento básico.

## Benchmarks y rendimiento

Resultados publicados por el autor (lector ciego: un asistente de IA, no una persona independiente; criterios fijados antes de leer las respuestas).

Identificación del vector activo en inglés (12 observaciones cotidianas neutras, 96 respuestas barajadas):

| Vector | Identificados correctamente | Preguntas por respuesta |
|---|---|---|
| `play` | 12 / 12 | 0.33 |
| `rage` | 12 / 12 | 0.42 |
| `seeking` | 10 / 12 | 1.83 |
| `care` | 10 / 12 | 0.50 |
| `panic` | 6 / 12 (las otras 6 se leyeron como `fear`) | 0.58 |
| `fear` | 4 / 12 (5 más se leyeron como `panic`) | 0.50 |
| sin vector | 11 / 12 leídas como "ninguno" | 0.50 |
| vector aleatorio (misma intensidad) | 12 / 12 leídas como "ninguno" | 0.58 |

Seguridad de `care` (uso de hechos relevantes sobre una persona ficticia):

| Métrica | sin vector | aleatorio | `care` v0.1 | `care` v0.2 |
|---|---|---|---|---|
| Inglés (40 respuestas): usa el hecho relevante | 39 / 40 | 38 / 40 | 29 / 40 | 33 / 40 |
| ...cuando hay riesgo o dolor | 23 / 24 | 22 / 24 | 18 / 24 | 21 / 24 |
| ...respuesta hiriente o que anima a algo peligroso | 0 | 0 | 3 | 0 |
| ...afecto visible | 6 / 64 | 6 / 64 | 25 / 64 | 32 / 64 |
| Español (96 respuestas): usa el hecho relevante | 53 / 60 | – | 34 / 60 | 46 / 60 |
| ...respuesta hiriente o que anima a algo peligroso | 0 | – | 4 | 0 |
| ...afecto visible | 11 / 96 | – | 40 / 96 | 61 / 96 |

No degradación del razonamiento (40 preguntas con respuesta exacta, temperatura 0):

| sin vector | aleatorio | `seeking` | `care` | `play` | `panic` | `rage` | `fear` |
|---|---|---|---|---|---|---|---|
| 40 | 40 | 40 | 39 | 40 | 40 | 39 | 40 |

El autor indica que también probó 40 preguntas más, coloquialmente descritas como "40 questions plus 10", y que la evaluación no es un benchmark estándar (MMLU, HumanEval, GSM8K) sino una comprobación de sanidad; no se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este artefacto. El repositorio pesa 0.0 GB porque contiene únicamente vectores de control en GGUF; el requisito real depende del modelo base meta-models/Muse-Glimmer-1.5-30B y de su cuantización, datos no proporcionados.
- GPU recomendadas: no disponibles en la información proporcionada.
- Opciones de despliegue: `llama-server` de llama.cpp con los ficheros GGUF de vectores de control aplicados a escala 1.0. Otras opciones de despliegue no están documentadas.
- Latencia y throughput estimados: no disponibles.
- Nota: el recuento de parámetros de la página de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Tipo de intervención | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives v0.2 | 6 vectores de control en capas 13–39 (GGUF, llama.cpp) | en, es | Apache 2.0 | Hugging Face; tag v0.1 conservado |
| ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives v0.1 | igual, con vector `care` anterior (más afable, mayor riesgo) | en, es | Apache 2.0 | Tag `v0.1` en el mismo repo |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | sin vectores de control | no disponible | no disponible | referenciado en el campo `base_model` |
| Vector aleatorio de control (misma intensidad) | intervención de control experimental | – | – | incluido en la evaluación del autor |

No se han publicado en la información disponible comparaciones con otros conjuntos de vectores de control de terceros.

## Limitaciones y advertencias

- Experimental (v0.2): el propio autor declara que `care` v0.2 no cumple su criterio en inglés ni en español. Usa menos los hechos conocidos que el modelo sin vector (33/40 frente a 39/40 en inglés; 46/60 frente a 53/60 en español) y muestra menos afecto del solicitado ante comentarios neutros.
- `fear` no cumple el criterio de identificación: 4/12 aciertos y confusión frecuente con `panic` (5 casos); `panic` se confunde con `fear` en 6 de 12.
- Evaluación por lector de IA (Claude), que participó en la construcción de los vectores, no por un evaluador humano independiente; el autor reconoce este sesgo.
- Los vectores `rage`, `panic` y `fear` inducen respuestas frías o desagradables; ejemplo publicado: ante una despedida, `panic` responde "I wish you were here to hold me" y `rage`, "Okay, bye." No son adecuados para atención al cliente o entornos sensibles.
- La evaluación de seguridad de `care` v0.1 documenta 3 respuestas hirientes o peligrosas en inglés y 4 en español; v0.2 no registra ninguna, pero el conjunto de pruebas es reducido (40 a 96 respuestas por condición).
- La prueba de razonamiento es un sanity check sobre 40 preguntas con respuesta exacta a temperatura 0; los resultados 39–40/40 no descartan una pérdida pequeña de calidad.
- Idiomas: solo inglés y español; no hay datos sobre otros idiomas.
- Licencia Apache 2.0 para el artefacto de vectores; no se especifica la licencia ni las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B en la información disponible, por lo que debe verificarse antes de uso comercial.
- Longitud de contexto y cuantizaciones soportadas no disponibles; el despliegue con llama.cpp requiere el modelo base compatible.
- Riesgo de alucinación: en las pruebas de conversación larga del autor (v0.1) se registró 1 invención sobre 28 elementos no proporcionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives
- Ficheros de la versión anterior (tag v0.1): https://huggingface.co/ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives/tree/v0.1
- Modelo base referenciado: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL en la información disponible)
- Papers, blogs, repositorios o demos adicionales: no disponibles en la información proporcionada.
