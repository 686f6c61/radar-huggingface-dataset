# htzhu/SmartDoc

## Resumen

SmartDoc es una plataforma de inteligencia documental de código abierto orientada a la respuesta con trazabilidad y ejecución local. La desarrolla el equipo SmartDoc (repositorio de HaotianXuer) y el artefacto publicado en Hugging Face bajo el identificador htzhu/SmartDoc actúa como punto de entrada a un ecosistema de tres niveles de modelos: SmartDoc-4B (INT4 AWQ), SmartDoc-35B-A3B (INT8, MoE con unos 3B de parámetros activos) y SmartDoc-27B (BF16).

El problema que aborda es la necesidad de responder preguntas, redactar informes y construir grafos de conocimiento sobre documentos largos (artículos científicos, libros de texto, informes financieros y documentos legales) sin renunciar a la privacidad ni a la verificabilidad. Cada afirmación debe llevar una cita a nivel de página y cinco capas de verificación se ejecutan antes de mostrar una respuesta; si la respuesta no está en el documento, el sistema lo declara en lugar de inventar cifras.

Es relevante ahora porque combina un pipeline de agente (parseo, recuperación híbrida BM25 + embeddings con fusión por rango recíproco, lectura de evidencia, cálculo sobre tablas y verificación con NLI) con aceleración de inferencia (caché KV en FP8, prefix caching, MTP y decodificación especulativa) y soporte declarado de hasta 2M tokens de contexto en una única GPU de 80 GB. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB, por lo que los pesos no parecen estar alojados directamente en ese repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita; los modelos se describen como LLM multimodales (el nivel Turbo es MoE) integrados en un pipeline de agente con herramientas MCP |
| Parametros totales | Tres niveles: SmartDoc-4B (~4B), SmartDoc-35B-A3B (~35B totales) y SmartDoc-27B (~27B) |
| Parametros activos | ~3B en SmartDoc-35B-A3B (MoE) |
| Longitud de contexto | Hasta 2M tokens en una única GPU de 80 GB (dato declarado por el autor; no se detalla por nivel de modelo) |
| Tipos de cuantizacion | INT4 AWQ (Lite), INT8 (Turbo), BF16 (Pro); también NVFP4 reportado en benchmarks para SmartDoc-27B |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos Lite de 4.06 GB, Turbo de 38.38 GB y Pro de 55.59 GB; el repo de HF indica 0.0 GB) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna de los modelos base ni el proceso de entrenamiento (dataset, número de tokens, RLHF/DPO). Lo que sí se documenta es la arquitectura del sistema completo: un arnés de agente responsable de la intención, la planificación, el despacho de herramientas y la gestión de contexto, que se apoya en herramientas MCP encadenadas: Parse (PaperWeave, MinerU y PaddleOCR-VL convierten un PDF en secciones, tablas, figuras y fórmulas con coordenadas de página), Retrieve (búsqueda BM25 y por embeddings con fusión por rango recíproco), Read (extracción de evidencia como frases originales con identificadores de bloque y páginas), Compute (consultas de solo lectura parametrizadas sobre tablas parseadas con DuckDB y aritmética Decimal) y Verify.

La capa de verificación combina cinco controles: precomprobación por reglas, NLI ligero (MiniCheck / mDeBERTa), recálculo numérico independiente, revisión por modelo de la evidencia dudosa y búsqueda de la cita. El nivel Turbo es un modelo MoE con unos 3B de parámetros activos. En cuanto a aceleración de inferencia, el autor declara cuantización, lectura de documentos bajo demanda, compactación de contexto con una reducción del 93,3% de tokens, caché KV en FP8, prefix caching, MTP y decodificación especulativa.

## Capacidades

- Preguntas y respuestas sobre documentos (pipeline `document-question-answering`) con citas a nivel de página.
- Parseo estructurado de PDF a árbol de estructura con coordenadas de página: secciones, tablas, figuras y fórmulas, vía OCR y modelos de visión-documento (PaperWeave, MinerU, PaddleOCR-VL).
- Generación de informes citados y construcción de grafos de conocimiento.
- Recuperación aumentada (RAG) híbrida: BM25 más búsqueda vectorial con fusión por rango recíproco.
- Cálculo sobre tablas con consultas de solo lectura y aritmética decimal (DuckDB, Decimal).
- Comportamiento de agente con planificación, despacho de herramientas y razonamiento multi-paso mediante herramientas MCP.
- Verificación de respuestas con NLI y recálculo numérico independiente.
- Multimodalidad orientada a documentos: entrada de imagen de página completa en la evaluación SciDoc.
- Idiomas: inglés y chino.
- Modo local: la búsqueda web está desactivada por defecto y las peticiones salientes se registran.
- Restricción de abstención: el modelo declara cuando la respuesta no figura en el documento.

## Casos de uso

- Atención interna sobre normativa legal: ingestión de contratos y regulaciones con parseo por coordenadas de página y respuestas con cita exacta de página, lo que permite que un equipo jurídico verifique cada afirmación sin salir del entorno local.
- Análisis de informes financieros: extracción de tablas con MinerU/PaddleOCR-VL y consultas parametrizadas en DuckDB para recalcular márgenes, variaciones interanuales y ratios, con recálculo numérico independiente como control de errores.
- Revisión de literatura científica: carga de artículos, recuperación híbrida BM25 + embeddings sobre secciones y fórmulas, y generación de resúmenes citados para revisiones sistemáticas.
- Generación de borradores de informes técnicos: el agente encadena Parse, Retrieve y Read para redactar secciones con citas de página verificables antes de la publicación.
- Construcción de grafos de conocimiento documentales: extracción de entidades y relaciones de documentos legales o financieros para alimentar un grafo consultable localmente.
- Enrutado y clasificación en disco: SmartDoc-4B en INT4 AWQ (4,06 GB) sirve para clasificar documentos, enrutar consultas y extraer campos simples en dispositivos sin GPU de datacenter.
- Procesamiento de alto volumen: SmartDoc-35B-A3B en INT8 con ~3B de parámetros activos para ingesta masiva de documentos donde el coste por token importa más que la precisión estricta del protocolo de salida.
- Razonamiento entre documentos largos: SmartDoc-27B en BF16 para preguntas que cruzan varios documentos extensos, apoyándose en la ventana de contexto declarada de hasta 2M tokens.

## Benchmarks y rendimiento

Evaluación sobre SciDoc blind 220 (220 preguntas sobre imágenes de página completa con protocolo de salida JSON estricto):

| Modelo | Precisión | Precisión estricta | Precisión filtrada |
|---|---|---:|---:|
| SmartDoc-27B | BF16 | 94,55% | 94,55% |
| SmartDoc-27B | NVFP4 | 91,82% | 92,66% |
| SmartDoc-35B-A3B | INT8 | 10,00% | 91,67% |
| SmartDoc-4B | BF16 | 62,73% | 80,23% |
| SmartDoc-4B | INT4 AWQ | 51,82% | 80,28% |

La precisión estricta usa un denominador fijo de 220 y penaliza los fallos de formato como incorrectos; la precisión filtrada solo evalúa las salidas JSON válidas y es una medida diagnóstica. El autor explica que la puntuación estricta del nivel Turbo está dominada por el cumplimiento del formato de salida bajo el protocolo congelado, mientras que su conocimiento subyacente se mantiene alto (91,67% filtrado).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: SmartDoc-4B INT4 AWQ, 4,06 GB de pesos; SmartDoc-35B-A3B INT8, 38,38 GB; SmartDoc-27B BF16, 55,59 GB. Hay que añadir la memoria de la caché KV en FP8 y el contexto efectivo.
- El autor declara hasta 2M tokens de contexto en una única GPU de 80 GB, lo que sitúa como objetivo mínimo una GPU de esa clase (A100/H100 80 GB) para el nivel Pro con contexto máximo.
- SmartDoc-4B en INT4 AWQ (4,06 GB) cabe en GPU de consumo con 8 GB de VRAM o más (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); en BF16 requiere aproximadamente 8-10 GB, por lo que también es viable en tarjetas de 12-16 GB.
- SmartDoc-35B-A3B INT8 (38,38 GB) y SmartDoc-27B BF16 (55,59 GB) no caben en GPU de consumo estándar; requieren A100/H100 80 GB, H200, o bien cuantización adicional para tarjetas de 48 GB (A6000/L40S) con contexto reducido.
- Opciones de despliegue: no disponibles en la información proporcionada; el sistema se describe como plataforma de despliegue local con herramientas MCP, sin detallar servidores de inferencia concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles. El autor menciona aceleraciones (caché KV en FP8, prefix caching, MTP, decodificación especulativa) y una compactación de contexto del 93,3% en tokens, pero no publica cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos de la competencia. La siguiente tabla recoge únicamente los tres niveles del propio sistema, que son la referencia natural de comparación interna:

| Modelo | Parámetros | Cuantización | Pesos | Contexto | Licencia | Puntuación SciDoc estricta / filtrada |
|---|---|---|---|---:|---|---|
| SmartDoc-4B | ~4B | INT4 AWQ / BF16 | 4,06 GB | no disponible | Apache 2.0 | 51,82% / 80,28% (INT4 AWQ); 62,73% / 80,23% (BF16) |
| SmartDoc-35B-A3B | ~35B totales, ~3B activos (MoE) | INT8 | 38,38 GB | no disponible | Apache 2.0 | 10,00% / 91,67% |
| SmartDoc-27B | ~27B | BF16 / NVFP4 | 55,59 GB | no disponible | Apache 2.0 | 94,55% / 94,55% (BF16); 91,82% / 92,66% (NVFP4) |

Comparación con alternativas externas: no disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay datos en la model card sobre la composición del dataset de entrenamiento, el proceso de alineación (RLHF/DPO) ni los sesgos conocidos de los modelos base. Los sesgos heredados de los datos de entrenamiento no están auditados en la información disponible.
- Riesgo de alucinación mitigado por diseño (verificación en cinco capas, NLI y abstención declarada), pero no eliminado: la capa de verificación depende de NLI ligeros (MiniCheck / mDeBERTa) y de recálculo numérico, que pueden fallar en dominios con jerga muy específica o tablas mal parseadas.
- El nivel Turbo (SmartDoc-35B-A3B) muestra una precisión estricta de solo 10,00% bajo el protocolo JSON congelado, a pesar de un 91,67% filtrado. En producción con salida estructurada y validación estricta, puede provocar muchos rechazos por formato; hay que calibrar el postprocesado o la tolerancia al formato.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en castellano no está evaluado.
- La ventana de hasta 2M tokens requiere una GPU de 80 GB y no se detalla por nivel de modelo; en cuantizaciones menores el contexto efectivo será menor.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio de Hugging Face no contiene pesos (0.0 GB) y los modelos deben obtenerse desde otras fuentes, lo que hay que verificar antes de producción.
- El parseo depende de herramientas externas (PaperWeave, MinerU, PaddleOCR-VL): los errores de OCR o de extracción de tablas se propagan a las respuestas y al recálculo numérico.
- La búsqueda web está desactivada por defecto y las peticiones salientes se registran; cualquier ampliación de capacidades más allá del corpus local requiere configuración explícita.
- Las cifras de benchmark proceden de una única evaluación interna (SciDoc blind 220) con protocolo congelado, no de benchmarks generales independientes.

## Enlaces

- Hugging Face: https://huggingface.co/htzhu/SmartDoc
- GitHub: https://github.com/HaotianXuer/SmartDoc
- Página del proyecto: https://haotianxuer.github.io/SmartDoc/
- Demo en vídeo: https://haotianxuer.github.io/SmartDoc/#demo
- Vídeo demo local: demo.mp4 (referenciado en la model card)
- README en chino: https://github.com/HaotianXuer/SmartDoc/blob/main/README_zh.md
