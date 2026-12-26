# MoMarzouk/FaseehLM-Tokenizer-64K-V0.2

## Resumen

FaseehLM-Tokenizer-64K-V0.2 es un tokenizador Byte-level BPE entrenado desde cero por el autor MoMarzouk para el modelo FaseehLM-600M V0.2. No es un modelo generativo, sino el componente de tokenización del proyecto: un vocabulario de 65.536 entradas almacenadas en `uint16` nativo, con 64 tokens especiales reservados (IDs 0-63) para chat, razonamiento, llamada a herramientas, búsqueda/citas y FIM de código.

Su interés radica en el sesgo deliberado hacia el árabe: el 63,42% del vocabulario (41.562 tokens) es árabe, frente al 32,72% latino/código (21.442 tokens), entrenado sobre un corpus compuesto por 70% árabe y 30% no árabe (código, inglés STEM/educativo y FineMath). El autor publica una auditoría de fertilidad por dominio (tokens por palabra y bytes por token) y certifica round-trip sin pérdidas, lo que permite evaluar de forma objetiva la eficiencia de compresión antes de integrarlo en un pipeline de entrenamiento o inferencia.

La versión V0.2 elimina por completo los tokens de tatweel (0 tokens, eliminados determinísticamente del corpus) y se publica el 2026-12-25 bajo licencia Apache 2.0. El repositorio no tiene descargas ni likes en el momento de la consulta y no declara pipeline asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (vocabulario de 65.536 entradas) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo consuma) |
| Tipos de cuantizacion | No aplica; representacion nativa en `uint16` |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de tokenizer; se espera `tokenizer.json`/`tokenizer_config.json`, no confirmado en la informacion) |

## Arquitectura y entrenamiento

Se trata de un tokenizador Byte-level BPE lossless de 65.536 tokens (`uint16` nativo) entrenado desde cero, específicamente para el modelo FaseehLM-600M V0.2. El vocabulario se reparte en 41.562 tokens árabes (63,42%) y 21.442 tokens latinos/código (32,72%), una proporción muy superior a la habitual en tokenizadores multilingües generalistas, orientada a reducir el número de tokens necesarios para texto árabe.

El corpus de entrenamiento combina un 70% de árabe y un 30% de contenido no árabe (código, inglés STEM/educativo y FineMath). Los tokens de tatweel fueron eliminados de forma determinística en todo el corpus V0.2, de modo que el vocabulario no incluye ninguno. El tokenizador reserva 64 tokens especiales nativos en los IDs 0-63, con asignaciones verificadas para chat y razonamiento, llamada a herramientas (`<|tool_call|>` en el ID 13), fin de turno (`<|end_turn|>` en el ID 7) y citas (`<|cite|>` en el ID 19), además de FIM de código y búsqueda. La propiedad de round-trip sin pérdidas está verificada (`True`) en todos los dominios auditados.

La auditoría de fertilidad por dominio publicada por el autor es la siguiente:

| Dominio | Tokens / palabra | Bytes / token | Lossless |
|---|---:|---:|:---:|
| `classical_diacritized` | 2,045 | 8,067 | True |
| `modern_arabic` | 1,4 | 8,26 | True |
| `arabic_poetry` | 2,381 | 6,94 | True |
| `arabic_math_mawarith` | 2,25 | 4,347 | True |
| `english_and_code` | 3,462 | 2,967 | True |

## Capacidades

- Tokenización Byte-level BPE sin pérdidas (round-trip verificado) sobre texto árabe e inglés y código fuente.
- Vocabulario de 65.536 entradas en `uint16`: almacenamiento compacto y compatible con tablas de embeddings de índice de 16 bits.
- Compresión eficiente en árabe moderno (1,4 tokens por palabra; 8,26 bytes por token) y en árabe clásico diacritizado (2,045 tokens por palabra; 8,067 bytes por token).
- 64 tokens especiales nativos en IDs 0-63 con roles definidos: chat, razonamiento, llamada a herramientas (`<|tool_call|>` ID 13), fin de turno (`<|end_turn|>` ID 7), citas/búsqueda (`<|cite|>` ID 19) y FIM para código.
- Eliminación determinista de tatweel, lo que evita fragmentar palabras árabes por caracteres de alargamiento estilístico.
- Soporte para tokenización de código y contenido STEM en inglés sin degradar la asignación de tokens árabes.
- No es un modelo generativo: no realiza generación de texto, razonamiento autónomo, visión ni audio por sí mismo.

## Casos de uso

- Entrenamiento y evaluación de modelos árabes de 600M parámetros: el tokenizador está diseñado para FaseehLM-600M V0.2 y su ratio de 1,4 tokens por palabra en árabe moderno reduce la longitud de secuencia frente a tokenizadores generalistas, permitiendo más documentos dentro de una misma ventana de contexto.
- Preprocesado de corpus clásicos diacritizados y poesía árabe: la auditoría publicada (2,045 y 2,381 tokens por palabra) permite presupuestar de antemano el coste de tokenización de datasets especializados.
- Sistemas RAG y motores de búsqueda sobre documentación árabe: los 8,067-8,26 bytes por token en árabe moderno y clásico indican una densidad favorable para indexar y citar pasajes, con soporte nativo de los tokens de búsqueda/cita.
- Asistentes conversacionales con uso de herramientas: los tokens `<|tool_call|>`, `<|end_turn|>` y los de chat en IDs 0-63 permiten estructurar diálogos y llamadas a funciones sin tokens añadidos fuera de vocabulario.
- Generación asistida de código con relleno intermedio (FIM): los tokens FIM nativos facilitan pipelines de autocompletado en editores, complementados con el 32,72% del vocabulario orientado a código y latín.
- Investigación sobre fertilidad y eficiencia léxica: la tabla por dominio permite comparar tokenizadores alternativos con métricas objetivas (tokens/palabra, bytes/token) antes de adoptar uno en producción.
- Ajuste y evaluación de modelos de matemáticas árabes (herencia, `arabic_math_mawarith`): el dominio está auditado explícitamente con 2,25 tokens por palabra y 4,347 bytes por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (se trata de un tokenizador, no de un modelo de lenguaje). Las únicas métricas objetivas publicadas son las de fertilidad por dominio incluidas en la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- No requiere GPU: la tokenización es una operación de CPU con coste O(longitud de texto).
- Memoria estimada: la tabla de vocabulario de 65.536 entradas en `uint16` ocupa del orden de cientos de KB, más las estructuras auxiliares de merges; no se dispone de cifra exacta en la documentación.
- Compatible con cualquier GPU consumer o incluso despliegue exclusivamente en CPU; el tokenizador no condiciona el requisito de VRAM, que vendrá determinado por el modelo que lo use (FaseehLM-600M en el caso previsto).
- Opciones de despliegue: cualquier librería capaz de cargar tokenizadores BPE (por ejemplo, las del ecosistema Hugging Face `tokenizers`/`transformers`); no se especifican integraciones concretas en la información disponible.
- Latencia y throughput: no disponibles. Dependen del backend y de la longitud de entrada; con este tamaño de vocabulario se espera un coste por token bajo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| FaseehLM-Tokenizer-64K-V0.2 | 65.536 (`uint16`) | ar, en | Apache 2.0 | Hugging Face (0 descargas en la consulta) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables sobre tokenizadores comparables (por ejemplo, otros tokenizadores árabes de vocabulario similar) para establecer una comparación cuantitativa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas por sí mismo; su utilidad depende del modelo al que se asocie (FaseehLM-600M V0.2).
- Cobertura idiomática limitada a árabe e inglés; otros idiomas (castellano, francés, etc.) no están declarados y su fertilidad sería previsiblemente peor.
- La proporción 63,42% árabe / 32,72% latino-código implica que el rendimiento en inglés o código puede ser inferior al de tokenizadores generalistas (en `english_and_code` se observan 3,462 tokens por palabra y 2,967 bytes por token).
- Eliminación total de tatweel: aunque es intencional y determinista, cualquier corpus que dependa de distinguir variantes con tatweel perderá esa información tras la tokenización.
- Los tokens especiales ocupan IDs 0-63 del vocabulario; integrar este tokenizador con modelos o utilidades que asuman otra numeración de tokens especiales requerirá remapeo.
- Repositorio muy reciente (creado el 2026-12-25) y sin adopción observada (0 descargas, 0 likes): no hay evidencia pública de uso en producción ni de auditoría independiente.
- Licencia Apache 2.0 permite uso comercial con atribución y sin restricciones adicionales relevantes, pero el modelo asociado (FaseehLM-600M V0.2) no está documentado en esta ficha y su licencia debe verificarse por separado.
- Riesgo de alucinación y sesgos: no aplican directamente al tokenizador, pero sí al modelo que lo utilice; la información disponible no incluye evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/MoMarzouk/FaseehLM-Tokenizer-64K-V0.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
