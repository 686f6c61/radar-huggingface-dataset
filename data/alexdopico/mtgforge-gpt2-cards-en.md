# AlexDopico/mtgforge-gpt2-cards-en

## Resumen

MTG Nameforge GPT-2 card generator (English) es un ajuste fino de GPT-2 small, el modelo de lenguaje de 124 millones de parámetros publicado por OpenAI en 2019, orientado a la generación de cartas completas de *Magic: The Gathering*. Lo desarrolla AlexDopico como proyecto personal, y toma como base el texto Oracle de Scryfall para producir cartas con nombre, coste de maná, línea de tipo, texto de reglas, fuerza/resistencia y rareza en un único flujo serializado mediante marcadores de campo.

El modelo resuelve un problema muy acotado: generar cartas de Magic sintácticamente coherentes y con estructura de campos consistente, no razonar ni conversar. Su relevancia es la de un artefacto de investigación reproducible y ligero (124,4 millones de parámetros, 0,2 GB en el repositorio, pesos en float16), útil para experimentar con generación condicionada por plantilla, evaluación de modelos pequeños en dominios cerrados y prototipado rápido en entornos sin GPU.

Arquitectura transformer decoder-only de GPT-2, contexto nativo de 1024 tokens (no ampliado en la información disponible), licencia MIT sobre pesos y código, y únicamente inglés. Es un modelo de nicho, sin descargas ni valoraciones en el momento de la ficha, y no compite con modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), ajuste fino supervisado |
| Parametros totales | 124.447.488 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2; no se documenta ampliación) |
| Tipos de cuantizacion | pesos almacenados en float16; no se documentan cuantizaciones GGUF/AWQ/GPTQ publicadas |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (pesos y código; no cubre el contenido de Wizards of the Coast) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 small estándar: transformer decoder-only con atención causal completa, 12 capas, dimensión oculta de 768 y 12 cabezas de atención (arquitectura canónica de GPT-2 small, coherente con los 124,4 millones de parámetros reportados). No incorpora innovaciones arquitectónicas: no hay mezcla de expertos, atención lineal, decodificación especulativa ni modos de razonamiento. El ajuste fino se realizó sobre 28.382 cartas de una sola cara (una por Oracle ID) extraídas de Scryfall, serializadas con marcadores de campo (`<START>`, `<NAME>`, `<COST>`, `<TYPE>`, `<TEXT>`, `<RARITY>`, `<END>`) y con `~` como marcador del nombre propio de la carta.

No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las cartas de Scryfall, ni si hubo RLHF, DPO o cualquier etapa de alineación; todo apunta a un ajuste fino supervisado por máxima verosimilitud. La pérdida de validación reportada es 0,8881 (media por token sobre el split de validación). La versión es v1, fechada el 12 de diciembre de 2026, con código identificado como `c920225`.

## Capacidades

- Generación de cartas de Magic completas con estructura de campos fija: nombre, coste de maná, línea de tipo, texto de reglas, fuerza/resistencia y rareza.
- Generación condicionada por prefijo: el prompt puede fijar el inicio de la carta (por ejemplo, nombre y coste) y el modelo continúa desde ahí.
- Uso del marcador `~` para referirse al nombre de la propia carta dentro del texto de reglas.
- Generación con muestreo estocástico (temperatura, top-p) y parada por token `<END>`.
- Capacidad lingüística limitada al inglés, tanto en nombres como en texto de reglas.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. No se documentan etiquetas think.
- No es un modelo de instrucciones ni de chat: no se ha ajustado para seguir instrucciones en lenguaje natural.

## Casos de uso

- Prototipado de cartas para diseño de juego: generar lotes de cartas candidatas a partir de un prefijo de nombre y coste, para que un diseñador filtre manualmente las que tengan estructura y texto de reglas plausibles.
- Generación de datasets sintéticos de cartas: usar el modelo para producir ejemplos etiquetados por campo que alimenten clasificadores o sistemas de extracción de información en dominios de juego.
- Pruebas de pipelines de serialización y parseo: el formato con marcadores `<START>`, `<NAME>`, `<COST>` y similares sirve para validar parsers y validadores de esquema con datos generados.
- Experimentación académica con modelos pequeños en dominios cerrados: estudiar cómo un GPT-2 de 124 millones de parámetros se ajusta a un vocabulario y una gramática de campos muy restringidos, con pérdida de validación de 0,8881 como referencia.
- Demos educativas de ajuste fino: mostrar de extremo a extremo el flujo de preparación de datos, entrenamiento y generación con `transformers` en un caso concreto y de bajo coste computacional.
- Generación de nombres de cartas temáticos: usar únicamente el tramo `<NAME>` como generador de nombres con sabor a Magic para herramientas de brainstorming.
- Inferencia en entornos sin GPU: al ocupar aproximadamente 0,25 GB en float16, cabe en CPU y en GPUs de consumo muy modestas para pruebas puntuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de evaluación es la pérdida de validación de 0,8881 (media por token), reportada por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB solo para pesos en float16, más activaciones y caché KV; en la práctica, menos de 1 GB para contextos de 1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida suficiente.
- CPU: viable para inferencia interactiva con lotes pequeños, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` (vía documentada por el autor), `text-generation-inference` (etiqueta del repositorio) y endpoints compatibles; llama.cpp y Ollama no están documentados para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTG Nameforge GPT-2 cards-en | 124,4 M | 1024 | Cartas de Magic (inglés) | MIT | Hugging Face |
| openai-community/gpt2 | 124,4 M | 1024 | Texto general (inglés) | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | Texto general (inglés) | MIT | Hugging Face |
| Modelos especializados en Magic | no disponible | no disponible | Cartas de Magic | no disponible | no disponible |

La comparación relevante es con el modelo base: mismo tamaño y contexto, pero el ajuste fino restringe la distribución de salida al formato de carta de Magic, lo que mejora la coherencia estructural en ese dominio a costa de perder generalidad. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo solo genera en inglés y está entrenado exclusivamente con texto Oracle de cartas de Magic; fuera de ese dominio su comportamiento no está caracterizado.
- Riesgo alto de alucinación en el contenido de reglas: puede producir textos con sintaxis plausible pero semánticamente incorrectos o no jugables según las reglas oficiales de Magic.
- No es un modelo de instrucciones: no responde a peticiones en lenguaje natural ni mantiene conversaciones.
- Contexto limitado a 1024 tokens, suficiente para una carta pero no para documentos largos.
- Sesgos: no se han documentado evaluaciones de sesgo; el corpus de origen (Scryfall) condiciona el vocabulario y los temas hacia el universo de Magic.
- Licencia: la MIT cubre los pesos y el código, pero no el contenido de Wizards of the Coast; el uso comercial de cartas generadas puede infringir derechos de propiedad intelectual de terceros.
- Proyecto no oficial, no afiliado ni respaldado por Wizards of the Coast.
- Sin descargas ni validación comunitaria en el momento de la ficha; la calidad en producción no está contrastada.
- No se documentan cuantizaciones publicadas ni soporte en llama.cpp u Ollama, lo que limita las opciones de despliegue fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexDopico/mtgforge-gpt2-cards-en
- Modelo base: https://huggingface.co/openai-community/gpt2
- Código del proyecto: https://github.com/AlejandroDopico2/magic-card-name-generator
- Datos de cartas (Scryfall): https://scryfall.com
