# lm-kit/lmkit-doc-parser-1-lmk

## Resumen

LM-Kit Doc Parser 1 es un modelo empaquetado para el análisis de documentos (document parsing) distribuido por lm-kit como un único archivo de 2,30 GiB con extensión `.lmk`. No es un modelo conversacional ni un generador de texto: su única capacidad es `DocumentParsing`. Convierte PDFs, escaneos e imágenes en páginas de elementos posicionados y tipados (títulos, texto, tablas, fórmulas, figuras, gráficos con sus datos) en orden de lectura, y los renderiza como Markdown, JSON, HTML o DocLang. Todo el procesamiento ocurre en local, sobre el hardware del usuario.

El paquete integra tres componentes de código abierto bajo licencia Apache-2.0: Infinity-Parser2 Flash (2B parámetros, cuantizado Q4_K_M, con proyector de visión) como lector principal de cada página; PaddleOCR-VL 1.6 (0,9B, Q4_K_M, con proyector de visión) como segunda lectura para figuras, gráficos, bloques de texto y tablas cuando la primera es dudosa; y Docling Layout Heron (detector RT-DETRv2 con 17 clases) para localizar las regiones de cada página. LM-Kit añade el empaquetado y la orquestación de la pipeline, no pesos nuevos.

Su relevancia actual radica en el resultado declarado en ParseBench: con `ParsingEffort.High` alcanza una puntuación global de 0,8499, el mejor resultado del benchmark según el autor. El mismo archivo sirve para los tres niveles de esfuerzo (Low, Medium, High), de modo que el usuario elige el equilibrio entre fidelidad y velocidad por carga de trabajo sin cambiar de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrida: lector principal VLM (Infinity-Parser2 Flash), lector secundario VLM (PaddleOCR-VL 1.6) y detector de layout RT-DETRv2 (Docling Layout Heron) |
| Parámetros totales | 2B (lector principal) + 0,9B (lector secundario) + detector de layout de 168 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M para los lectores; precisión completa para el detector de layout |
| Idiomas soportados | multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF empaquetado en archivo `.lmk` (archivo tipo `document-parser`, entradas sin comprimir); el detector de layout se desempaqueta una vez en disco |

## Arquitectura y entrenamiento

El modelo no es una red única sino una pipeline de tres etapas empaquetada en un solo archivo. El detector de layout (RT-DETRv2, 17 clases) segmenta cada página en regiones: texto, títulos, cabeceras de sección, tablas, imágenes, fórmulas, pies de figura, listas y elementos de página. El lector principal, Infinity-Parser2 Flash (2B, cuantizado Q4_K_M con proyector de visión), lee cada página y produce elementos posicionados y tipados. Cuando la primera lectura es dudosa, PaddleOCR-VL 1.6 (0,9B, Q4_K_M, también con proyector de visión) realiza una segunda lectura de figuras, gráficos, bloques de texto y tablas.

El empaquetado lo realiza LM-Kit: los pesos son los de los proyectos upstream y el bundle añade el contenedor y la lógica de orquestación de LM-Kit.NET. El archivo tiene 2.466.955.517 bytes (2,30 GiB) y SHA-256 `b589f9f74e3a5f1ee2892c5c9083a41dce17020800d68447634a4f898a5b1448`. El lector de página se sitúa en el nivel superior del archivo y carga como un `LM` ordinario; el segundo lector se lee en streaming desde sus bytes dentro del mismo archivo, sin extraerse a disco ni copiarse a memoria. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en los componentes upstream.

## Capacidades

- Análisis de documentos PDF, escaneos e imágenes con salida en Markdown, JSON, HTML o DocLang.
- Detección y reconocimiento de tablas, con puntuación de 0,9013 en la dimensión Tables de ParseBench en modo High.
- Reconocimiento de gráficos y extracción de sus datos, con 0,7542 en la dimensión Charts.
- Detección de layout con 17 clases de región: texto, títulos, cabeceras de sección, tablas, imágenes, fórmulas, pies de figura, listas y elementos de página.
- Reconocimiento de fórmulas matemáticas como elementos tipados.
- Preservación del orden de lectura y del formato semántico (puntuación SF de 0,8234 en modo High).
- Grounding visual de los elementos extraídos (puntuación VG de 0,8727 en modo High).
- Soporte multilingüe declarado a nivel de modelo.
- Tres niveles de esfuerzo configurables (`Low`, `Medium`, `High`) sobre el mismo archivo.
- No soporta tool calling, agentes, conversación ni generación de texto libre: su única capacidad es `DocumentParsing`.

## Casos de uso

- Digitalización masiva de archivos PDF corporativos: el parser procesa documentos página a página y devuelve Markdown estructurado, adecuado para ingerir contratos, informes y expedientes en un pipeline de búsqueda o RAG. El modo `Low` ofrece 43,6 páginas por minuto para volúmenes altos.
- Extracción de tablas financieras: con una puntuación de 0,9013 en la dimensión Tables, es adecuado para convertir balances, estados de resultados y tablas de datos en formatos estructurados (JSON, Markdown) que alimenten hojas de cálculo o bases de datos.
- Procesamiento de documentación científica: el reconocimiento de fórmulas y figuras permite convertir papers con ecuaciones y gráficos en Markdown con elementos tipados, preservando el orden de lectura y los pies de figura.
- Automatización de facturación y contabilidad: la detección de layout y el reconocimiento de tablas permiten extraer líneas de detalle, importes y datos de cabecera de facturas escaneadas en un flujo local sin envío de datos a la nube.
- Análisis de informes con gráficos: la dimensión Charts (0,7542) y la segunda lectura con PaddleOCR-VL permiten recuperar los datos subyacentes de gráficos de barras, líneas y sectores en informes anuales o memorias.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre Windows x64, Linux x64/ARM64 o macOS, con aceleración por CUDA, Vulkan o Metal, es apto para sectores regulados que no pueden enviar documentos a servicios externos.
- Preparación de corpus para entrenamiento: la salida DocLang y la preservación del formato semántico facilitan la construcción de datasets de documentos estructurados a partir de fuentes heterogéneas.

## Benchmarks y rendimiento

Resultados declarados por el autor en ParseBench (escala 0 a 1, mayor es mejor):

| Esfuerzo | Global | Tables | Charts | CF | SF | VG | s/página | Páginas/min |
|---|---|---|---|---|---|---|---|---|
| High | 0,8499 | 0,9013 | 0,7542 | 0,8979 | 0,8234 | 0,8727 | 3,05 | 19,7 |
| Medium | 0,8404 | 0,8875 | 0,7576 | 0,8891 | 0,8073 | 0,8604 | 2,05 | 29,3 |
| Low | 0,7929 | 0,8332 | 0,7138 | 0,8456 | 0,7632 | 0,8084 | 1,38 | 43,6 |

Según el autor, `Medium` conserva el 99% de la puntuación de `High` en 0,68 veces el tiempo, y `Low` se ejecuta en 0,46 veces el tiempo de `High`. No se han publicado en la información disponible resultados comparativos con otros parsers en las métricas habituales (MMLU, HumanEval, GSM8K), que por otra parte no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo completo ocupa 2,30 GiB y los lectores están cuantizados a 4 bits, por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más.
- El detector de layout (168 MB) se desempaqueta una vez en disco junto a los demás modelos almacenados.
- Aceleración por GPU mediante CUDA, Vulkan o Metal; también funciona en CPU.
- Sistemas operativos soportados: Windows x64, Linux x64, Linux ARM64 y macOS.
- Opciones de despliegue: exclusivamente mediante LM-Kit.NET (clase `DocumentParser`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el constructor rechaza cualquier otro modelo con `InvalidModelException`.
- Throughput declarado: 19,7 páginas/min en `High`, 29,3 en `Medium` y 43,6 en `Low`. La latencia por página es de 3,05 s, 2,05 s y 1,38 s respectivamente. No se especifica el hardware de referencia de estas cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LM-Kit Doc Parser 1 | 2B + 0,9B + detector 168 MB | no disponible | Pipeline de parsing empaquetada en `.lmk` | Apache-2.0 | Hugging Face, uso vía LM-Kit.NET |
| PaddleOCR-VL 1.6 | 0,9B | no disponible | VLM de OCR y parsing | Apache-2.0 | Hugging Face, uso directo |
| Infinity-Parser2 Flash | 2B | no disponible | VLM de parsing de documentos | Apache-2.0 | Hugging Face, uso directo |
| Docling Layout Heron | detector RT-DETRv2 | no aplica | Detección de layout (17 clases) | Apache-2.0 | Hugging Face, uso directo |

Los tres últimos son componentes upstream del propio bundle y pueden usarse por separado; LM-Kit Doc Parser 1 añade el empaquetado y la orquestación, pero restringe el uso a LM-Kit.NET. No se dispone de datos comparativos de rendimiento frente a otros parsers en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional ni generativo: no admite prompts de texto libre ni imágenes directas; solo sirve para `DocumentParsing`.
- Uso atado a LM-Kit.NET: el constructor de `DocumentParser` acepta este modelo y ningún otro, lo que limita la portabilidad a otras pilas de inferencia.
- Los resultados de ParseBench son los declarados por el autor; no se han verificado de forma independiente en la información disponible.
- El rendimiento en gráficos (0,7542 en modo High) es la dimensión más débil y puede requerir revisión manual en documentos con visualizaciones complejas.
- No se detalla el conjunto de idiomas cubiertos más allá de la etiqueta "multilingual", ni se documentan sesgos conocidos ni tasas de alucinación en la extracción.
- El detector de layout se desempaqueta en disco, lo que introduce una dependencia del sistema de archivos en el primer uso.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los avisos de los repositorios upstream de cada componente.
- El archivo lleva versión en el nombre: una versión posterior se publicará como `lmkit-doc-parser-2.lmk`, por lo que conviene fijar la versión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lm-kit/lmkit-doc-parser-1-lmk
- Documentación de LM-Kit.NET: https://docs.lm-kit.com/lm-kit-net/
- Modelo base Infinity-Parser2 Flash: https://huggingface.co/infly/Infinity-Parser2-Flash
- Modelo base PaddleOCR-VL 1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Modelo base Docling Layout Heron: https://huggingface.co/docling-project/docling-layout-heron
