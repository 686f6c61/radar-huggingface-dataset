# flintStoneflintStone/lean-beacon-oss-v1

## Resumen

Lean-Beacon-OSS-v1 es un modelo de embeddings de texto especializado en recuperación de premisas (*premise selection*) para demostraciones formales en Lean 4. Lo desarrolla el usuario de Hugging Face `flintStoneflintStone` y parte de `google/embeddinggemma-2`, al que se le han eliminado las torres de visión y audio para dejar únicamente la parte textual. Con 271.002.648 parámetros y un peso en BF16 de unos 517 MiB, su objetivo es servir como componente de recuperación (*sidecar*) en pipelines de verificación formal: dado un objetivo de demostración, devuelve los lemas y premisas relevantes del proyecto local y de bibliotecas públicas como `Init`, `Std`, `Batteries`, `Mathlib` y `Verity`.

El modelo resuelve un cuello de botella concreto del ecosistema Lean 4: cuando un LLM o un demostrador automático intenta cerrar un objetivo, necesita localizar entre decenas de miles de declaraciones aquellas que son potencialmente aplicables. Lean-Beacon-OSS-v1 está ajustado exclusivamente con teoremas verificados por el kernel de Lean 4 con licencias MIT y Apache-2.0, lo que evita problemas de procedencia de datos. Según el autor, la inferencia ronda los 110 ms en CPU y menos de 10 ms en GPU, y el índice Matryoshka de 25.000 teoremas públicos en dimensión 256 ocupa unos 13 MiB en FP16.

Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva para ejecutar recuperación de premisas en local, sin depender de servicios en la nube, y porque publica una evaluación en particiones retenidas sin fuga de datos, incluyendo un conjunto externo de 1.258 teoremas de repositorios DeFi no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings de texto derivado de `google/embeddinggemma-2` (torres de visión y audio eliminadas) |
| Parametros totales | 271.002.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados, ~517 MiB); índice Matryoshka FP16 en 256 dimensiones; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un codificador de texto para extracción de características (*feature-extraction*) que hereda la arquitectura de `google/embeddinggemma-2`, sin las torres multimodales de visión y audio. Los vectores generados son compatibles con Matryoshka, de modo que pueden recortarse a 128, 256, 512 o 768 dimensiones según el equilibrio entre calidad de recuperación y coste de almacenamiento y búsqueda.

El ajuste fino se realizó sobre 4.075 teoremas deduplicados y reproducidos con el kernel de Lean 4, procedentes íntegramente de repositorios de código abierto con licencia MIT o Apache-2.0, sin código propietario, sin código sin licencia y, según el autor, sin fuga de datos de los conjuntos de evaluación. El procedimiento de entrenamiento combina GradCache con pérdida InfoNCE aplicada en múltiples dimensiones Matryoshka (128d, 256d, 512d y 768d), enmascaramiento de falsos negativos y minería de negativos duros mediante BM25 vectorizado. El repositorio incluye además un índice FP16 listo para usar (`index_lean431_d256/`) con 25.000 declaraciones públicas de Lean 4.31 de `Init`, `Std`, `Batteries`, `Mathlib` y `Verity`.

## Capacidades

- Generación de representaciones vectoriales (embeddings) de textos de Lean 4, tanto objetivos de teorema como nombres y firmas de lemas.
- Selección de premisas: recuperación de declaraciones candidatamente aplicables para un objetivo dado.
- Búsqueda híbrida: el paquete de uso combina búsqueda densa con BM25 y fusión RRF.
- Embeddings Matryoshka con dimensiones seleccionables (128, 256, 512 y 768).
- Indexación de repositorios locales de Lean 4 junto con el catálogo público de bibliotecas estándar.
- Ejecución local en CPU con latencias del orden de 110 ms por consulta.
- No dispone de visión, audio ni generación de texto: es un modelo exclusivamente de embeddings textuales.
- No se documenta soporte de tool calling ni de razonamiento multi-paso propio; su función es servir de componente de recuperación a otros sistemas.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Recuperación de premisas en proyectos Lean 4 locales: indexar un repositorio con `lean-beacon index` y consultar con `lean-beacon search` para obtener los lemas del propio proyecto y de `Mathlib` más próximos al objetivo de demostración, reduciendo el espacio de búsqueda antes de invocar a un demostrador.
- Asistente de demostración para LLMs en la nube: usar el modelo como paso previo que selecciona las 10 o 20 premisas más relevantes y pasarlas al LLM, de modo que este no tenga que conocer de memoria las declaraciones de una biblioteca de decenas de miles de teoremas.
- Autocompletado de tácticas y sugerencias en entornos de edición: consultar el índice cada vez que el usuario escribe un objetivo parcialmente definido, con latencias de ~110 ms en CPU que son compatibles con un editor interactivo.
- Automatización de CI en proyectos formales: ejecutar la indexación y la recuperación dentro de un pipeline para generar conjuntos de premisas candidatas y evaluar demostraciones de forma reproducible sin conexión a servicios externos.
- Búsqueda semántica sobre corpus matemáticos formales: construir un buscador de teoremas que acepte una consulta en notación Lean y devuelva declaraciones relacionadas, útil para explorar bibliotecas grandes.
- Evaluación de métodos de premise selection en investigación: usar el modelo como línea base ajustada al dominio con su índice de 25.000 declaraciones y sus particiones retenidas, para comparar contra BM25 u otros recuperadores.
- Despliegue embebido en entornos con restricciones de red o de privacidad: al ser un modelo de 271M parámetros con pesos de ~517 MiB y una licencia Apache-2.0, puede ejecutarse en local sin enviar código ni teoremas a terceros.

## Benchmarks y rendimiento

Datos publicados por el autor en particiones retenidas sin fuga de datos, con dimensión 768 y un grupo de búsqueda de 25.000 declaraciones públicas más el ámbito local del proyecto.

| Modelo | `oss_test` Local R@10 / Hit@20 | `oss_test` Biblioteca pública R@10 | `ood_defi` (1.258 teoremas externos DeFi no vistos) R@20 / Hit@20 | `ood_defi` Local R@10 / Hit@20 | `ood_defi` Biblioteca pública R@10 |
|---|---|---|---|---|---|
| BM25 (`FastBM25`) | 0,6329 / 79,7 % | 0,0479 | 0,4627 / 68,0 % | 0,5489 / 81,7 % | 0,0872 |
| `EmbeddingGemma-2` zero-shot | 0,7183 / 85,4 % | 0,0548 | 0,5123 / 72,8 % | 0,6213 / 90,3 % | 0,0802 |
| `lean-beacon-oss-v1` | 0,7814 / 92,3 % | 0,1253 (2,3× frente a zero-shot) | 0,5448 / 75,1 % | 0,6820 / 94,1 % | 0,1611 (2,0× frente a zero-shot) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible; el modelo es de recuperación y solo se reportan métricas de *recall* y *hit rate* en tareas de premise selection.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 517 MiB en BF16 para los pesos; el índice Matryoshka de 25.000 teoremas en 256 dimensiones ocupa aproximadamente 13 MiB en FP16.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM libre es suficiente; el autor menciona menos de 10 ms por consulta en GPU sin especificar modelos concretos.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, entre otras) y también en aceleradores integrados, dado el reducido tamaño del modelo.
- Opciones de despliegue: librería `transformers`; el flujo documentado usa el repositorio `lean-beacon-compass` (instalación con `pip install -e .` y comandos `lean-beacon index` y `lean-beacon search`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~110 ms por consulta en CPU y <10 ms en GPU según el autor; no se publican cifras de throughput en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Licencia | Resultado destacado |
|---|---|---|---|---|
| `lean-beacon-oss-v1` | 271.002.648 | Lean 4 (embeddings y premise selection) | Apache-2.0 | R@10 local 0,7814 y Hit@20 92,3 % en `oss_test` |
| `google/embeddinggemma-2` (zero-shot) | No disponible en la información | Embeddings generales de texto | No disponible en la información | R@10 local 0,7183 y Hit@20 85,4 % en `oss_test` |
| BM25 (`FastBM25`) | No aplica (recuperador léxico) | Recuperación léxica sobre Lean 4 | No disponible en la información | R@10 local 0,6329 y Hit@20 79,7 % en `oss_test` |

No hay datos sobre otros recuperadores específicos de Lean 4 en la información proporcionada, por lo que la comparativa se limita al modelo base sin ajustar y a la línea base léxica BM25 empleados por el propio autor.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para textos de Lean 4 en dimensión de embeddings; en otros dominios su calidad no está caracterizada.
- Idioma restringido al inglés: la documentación, los teoremas y las consultas se asumen en inglés y notación Lean, sin soporte declarado para otros idiomas.
- Longitud de contexto no disponible: no se documenta el máximo de tokens por consulta, lo que impide estimar el comportamiento con objetivos de teorema o contextos muy extensos.
- Cobertura limitada a 4.075 teoremas de entrenamiento: aunque la evaluación externa cubre 1.258 teoremas DeFi no vistos, el dominio de entrenamiento es estrecho y puede penalizar estilos de formalización muy alejados.
- La recuperación de premisas es una ayuda, no una garantía: el autor advierte explícitamente de que el modelo es un *sidecar* consultivo y que el kernel de Lean 4 sigue siendo el único verificador de las demostraciones; las premisas devueltas pueden ser irrelevantes o incorrectas.
- Riesgo de falsos negativos y de sesgo hacia las convenciones de los repositorios MIT y Apache-2.0 usados en entrenamiento; proyectos con nomenclatura o estilo muy distinto pueden verse penalizados.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar la licencia efectiva del modelo base `google/embeddinggemma-2` en su propia ficha, ya que los metadatos enlazan esa dependencia.
- El modelo tiene 0 descargas y 0 "likes" en el Hub en el momento de la consulta y fue creado el 24 de diciembre de 2026: es un lanzamiento sin validación independiente de la comunidad.
- El repositorio ocupa 0,6 GB, de los cuales buena parte corresponde al índice incluido; si se usa el flujo de `lean-beacon-compass` hay que contar con ese espacio adicional y con el coste de reindexar los repositorios locales.
- Las cifras de rendimiento proceden únicamente de la model card del autor, sin replicación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintStoneflintStone/lean-beacon-oss-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio de herramientas: https://github.com/14si2o/lean-beacon-compass
