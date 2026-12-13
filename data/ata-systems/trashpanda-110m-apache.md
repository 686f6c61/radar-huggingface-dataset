# ata-systems/trashpanda-110m-apache

## Resumen

trashpanda-110m-apache es un modelo de lenguaje base de 109,5 millones de parámetros entrenado desde cero por ata-systems mediante su propio framework de entrenamiento trashpanda. Se trata de un modelo especializado exclusivamente en código fuente: fue entrenado únicamente con código de 300 repositorios de la organización Apache Software Foundation en GitHub (270 para entrenamiento, 30 reservados para evaluación), con un total aproximado de 201 millones de tokens de entrenamiento, mayoritariamente Java. El objetivo declarado por el autor es servir como prueba de hasta dónde llega un modelo pequeño y completamente trazable en un dominio estrecho.

El modelo es un transformer tipo Llama (según los tags del repositorio) que continúa texto; no está ajustado para instrucciones ni para conversación, y no dispone de alineación mediante RLHF o DPO. Su utilidad se limita a completar código, generar cuerpos de métodos a partir de comentarios Javadoc y firmas, y puntuar fragmentos de código. En tareas de inglés general rinde mal porque apenas ha visto ese idioma fuera de los comentarios de código.

Su relevancia actual es la de un caso de estudio reproducible: licencia Apache 2.0, datos de entrenamiento auditables con enlaces a cada repositorio y su NOTICE, y entrenamiento realizado en unas 15 horas sobre una única estación de trabajo con GPUs Titan X (Pascal). No compite con modelos de propósito general, sino que demuestra el rendimiento alcanzable con recursos mínimos en un dominio acotado y con trazabilidad completa del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del repositorio; detalles de capas y dimensiones no disponibles) |
| Parametros totales | 109.529.856 (109,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible; el entrenamiento es casi exclusivamente código (mayoritariamente Java), con inglés solo en comentarios |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, con 109,5 millones de parámetros totales y pesos en safetensors compatibles con la librería transformers. No se han publicado en la información disponible detalles sobre número de capas, dimensión oculta, cabezas de atención ni longitud de contexto, ni innovaciones técnicas como atención lineal o decodificación especulativa. Es un modelo denso, no una mezcla de expertos.

El entrenamiento se realizó desde cero con el framework trashpanda sobre código fuente de la organización apache en GitHub: 300 repositorios muestreados, de los cuales 270 se usaron para entrenamiento y una décima parte (30) se reservó por repositorio para evaluación. El corpus suma aproximadamente 201 millones de tokens, con predominio de Java. Todo el código está bajo licencia Apache 2.0 y la model card lista cada repositorio con el commit utilizado y enlace a su NOTICE cuando existe. El entrenamiento completo llevó unas 15 horas en una estación de trabajo con GPUs Titan X (Pascal). No se documenta ninguna fase de ajuste por instrucciones, RLHF o DPO.

## Capacidades

- Continuación de código: completa fragmentos de archivos fuente, especialmente Java, a partir de un prefijo.
- Generación de cuerpos de método a partir de un comentario Javadoc y la firma del método.
- Puntuación de código: compara dos versiones de un fragmento y determina cuál parece correcta.
- Detección de errores de un token: en el test interno de pares de código (24 tipos de bug, Java y Python) elige entre un fragmento correcto y la misma versión con un bug de un solo token.
- Capacidad multilingüe limitada: el inglés solo aparece en comentarios de código; no es fiable para texto general.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Sin modo thinking, visión ni audio.
- No es un modelo de chat ni de instrucciones: no responde a peticiones en lenguaje natural.

## Casos de uso

- Autocompletado de código Java en el editor: el modelo continúa el archivo a partir del contexto previo, adecuado para entornos donde el código sigue convenciones de proyectos Apache y se busca una sugerencia local sin depender de la nube.
- Generación de cuerpos de método desde Javadoc: dada una firma con su comentario de documentación, produce una implementación candidata que el desarrollador revisa; encaja en herramientas de andamiaje de clases.
- Puntuación automática de parches en revisión de código: dado un fragmento original y una versión modificada, el modelo asigna mayor probabilidad a la variante correcta, lo que permite priorizar parches sospechosos en pipelines de integración continua.
- Detección de bugs de un token en tests de mutación: sirve como oráculo ligero para validar si una mutación introducida en Java o Python rompe la plausibilidad del código, integrándose en herramientas de quality assurance.
- Filtrado y clasificación de código generado: al puntuar fragmentos, puede descartar salidas de modelos mayores que no parezcan código Java idiomático antes de pasarlas a revisión humana.
- Investigación sobre modelos pequeños y trazabilidad de datos: al ser reproducible, con dataset y commits documentados, sirve como línea base en estudios sobre entrenamiento de dominio estrecho y eficiencia energética.
- Prototipado educativo: permite experimentar con entrenamiento e inferencia de un modelo de código en hardware de gama antigua (Titan X), útil en docencia y talleres.

## Benchmarks y rendimiento

| Benchmark | trashpanda-110m-apache | Referencia |
|---|---|---|
| Bits por byte en repositorios Apache reservados | 0,735 | 0,858 para el modelo de 40M entrenado de la misma forma |
| Test de pares de código con bug de un token (24 tipos, Java y Python) | Supera a GPT-2 y Pythia-160M; no supera a SmolLM2-135M | GPT-2, Pythia-160M, SmolLM2-135M |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos anteriores son los únicos reportados por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 109,5 millones de parámetros en fp32, los pesos ocupan unos 0,44 GB; en fp16, unos 0,22 GB. La VRAM total depende de la longitud de contexto, que no está documentada, pero en cualquier caso cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el propio autor entrenó con Titan X (Pascal). Funciona en RTX 4090, RTX 3060 y GPUs integradas modestas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se genera una conversión GGUF, aunque no se documenta ninguna.
- Latencia y throughput: no disponibles. Por el tamaño, se espera latencia de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| trashpanda-110m-apache | 109,5 M | No disponible | Código Apache (mayormente Java) | Apache 2.0 | 0,735 bits/byte en repos reservados; supera a GPT-2 y Pythia-160M en pares con bug, por debajo de SmolLM2-135M |
| GPT-2 | 124 M (versión small) | 1024 tokens | Texto general | MIT | Superado por trashpanda en el test de pares de código según el autor |
| Pythia-160M | 160 M | 2048 tokens | Texto general | Apache 2.0 | Superado por trashpanda en el test de pares de código según el autor |
| SmolLM2-135M | 135 M | No disponible en esta ficha | Texto y código general | Apache 2.0 | Supera a trashpanda en el test de pares de código según el autor |

La comparación se basa únicamente en las afirmaciones de la model card; no se dispone de una evaluación independiente ni de cifras detalladas por benchmark para el resto de modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni chat, y no responde a preguntas en lenguaje natural.
- Alucinación de hechos: el autor advierte explícitamente que inventa datos; no debe usarse como fuente de información.
- Rendimiento pobre en inglés general: solo ha visto ese idioma dentro de comentarios de código.
- Dominio muy estrecho: entrenado solo con código de proyectos Apache, mayoritariamente Java; su generalización a otros lenguajes o estilos es limitada.
- Sesgos: no se documentan análisis de sesgo; el corpus refleja únicamente las prácticas de los proyectos Apache incluidos.
- Longitud de contexto no documentada: no se puede planificar su uso en archivos largos sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución de los proyectos de origen recogidos en los NOTICE enlazados en la model card.
- Sin datos de benchmarks estándar ni evaluación independiente: las cifras de rendimiento provienen solo del autor.
- Sin versiones cuantizadas publicadas ni soporte documentado en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ata-systems/trashpanda-110m-apache
- Framework de entrenamiento trashpanda: https://github.com/AtA-Systems/trashpanda
- Organización Apache en GitHub (origen de los datos): https://github.com/apache
