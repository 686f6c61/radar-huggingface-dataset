# militresearch/Patram1.5-7B

## Resumen

Patram 1.5 7B es un modelo fundacional de visión multitarea desarrollado por BharatGen, un consorcio indio de investigación en IA. El modelo está disenado para leer documentos directamente como imágenes —escaneos, formularios, tablas, gráficos y páginas con texto en varios idiomas— sin depender de un paso separado de OCR. Resuelve tareas de comprensión de documentos visuales, respuesta a preguntas sobre imágenes, extracción de pares clave-valor y transcripción bajo demanda.

La versión 1.5 introduce dos capacidades nuevas: OCR 3.0, un OCR controlable mediante prompt que permite especificar qué parte de la página procesar, en qué formato y con qué nivel de detalle, y la abstención, que permite al modelo responder "no lo sé" o marcar información ambigua cuando el documento no contiene la respuesta o el texto no es legible. El modelo tiene 7.760.786.896 parámetros (aproximadamente 7,8B), se distribuye bajo licencia Apache 2.0 y está disponible en formato safetensors para transformers.

El modelo se posiciona como una alternativa eficiente en el segmento de 7-8B para comprensión de documentos visuales, con resultados que, según el autor, igualan a modelos significativamente más grandes en su benchmark propio y en 34 benchmarks públicos. Está orientado principalmente a documentos indios e ingleses, aunque declara soporte multilingüe en la comprensión de páginas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de visión SigLIP2 + modelo de lenguaje); detalles completos no disponibles |
| Parametros totales | 7.760.786.896 (aproximadamente 7,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (declarado); comprensión de documentos con texto en varios idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

La información disponible indica que Patram 1.5 utiliza un encoder de visión basado en `google/siglip2-so400m-patch14-384`, acoplado a un modelo de lenguaje de aproximadamente 7,8B parámetros totales. La arquitectura exacta del componente de lenguaje, el número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica destacable es el enfoque de "leer la página como imagen" en lugar de depender de un pipeline OCR separado, lo que permite al modelo razonar sobre la estructura visual del documento (tablas anidadas, gráficos, fórmulas, diagramas) de forma conjunta con el texto. La versión 1.5 añade OCR 3.0, que hace el proceso de OCR controlable mediante prompt (posición o significado, formato de salida, nivel de detalle, etiquetas), y la capacidad de abstención ante información ausente o ambigua.

## Capacidades

- Análisis de documentos (doc parsing): convierte una página a texto plano, Markdown, HTML o JSON, incluyendo texto manuscrito, texto en escena y texto con mezcla de idiomas (code-mixed).
- Análisis de elementos: procesa tablas (incluidas anidadas y complejas), gráficos, fórmulas y diagramas dentro de una página.
- Preguntas sobre documentos (ask anything): responde preguntas sobre un documento, incluidas preguntas multi-imagen y de varios pasos.
- Extracción de clave-valor: extrae campos como JSON, con esquema proporcionado por el usuario o tal como aparecen impresos, con unidades normalizadas.
- OCR 3.0: OCR controlable por prompt que permite elegir la región de la página (por posición o por significado), el formato, el nivel de detalle (texto, estructura, estilo, maquetación, calidad de imagen), las etiquetas y qué omitir.
- Abstención: indica "no lo sé" o marca lo que no está claro cuando el documento no contiene la respuesta, el texto no se puede leer como se pide, la pregunta es ambigua o la evidencia es contradictoria.
- Conversación multiturno: soporta chat multi-turno sobre documentos.
- Razonamiento encadenado (chain-of-thought): capacidad declarada en las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Digitalización de formularios y extracción estructurada: el modelo puede recibir la imagen de un formulario escaneado y devolver un JSON con los campos clave-valor, con esquema definido por el usuario y unidades normalizadas, lo que lo hace adecuado para pipelines de ingestión de datos administrativos.
- Procesamiento de documentos indios multilingües: dado su entrenamiento orientado a documentos indios y su soporte de texto code-mixed, puede transcribir y comprender páginas con mezcla de inglés y lenguas indias, útil en entornos administrativos y financieros del subcontinente.
- Análisis de tablas complejas: puede parsear tablas anidadas y complejas a Markdown o JSON, lo que permite alimentar bases de datos o hojas de cálculo a partir de informes escaneados.
- Atención al cliente sobre documentación: con sus capacidades de conversación multiturno y preguntas multi-imagen, puede gestionar consultas de usuarios sobre contratos, facturas o manuales, respondiendo con base en el contenido visual de las páginas.
- Verificación documental con abstención: en procesos de compliance o auditoría, la capacidad de abstención permite al modelo señalar cuándo un documento no contiene la información solicitada o cuándo la evidencia es contradictoria, reduciendo falsos positivos.
- Extracción de datos de gráficos e informes: puede interpretar gráficos y diagramas dentro de páginas, útil para automatizar la extracción de series de datos de informes financieros o científicos escaneados.
- OCR selectivo y controlado: con OCR 3.0, un pipeline puede solicitar únicamente la transcripción de una región concreta (por posición o por significado) en un formato específico, reduciendo el coste frente a transcribir la página completa.

## Benchmarks y rendimiento

El autor declara evaluaciones en PatramBench (benchmark propio con 15 tareas) y en 34 benchmarks públicos, comparando con 27 modelos (20 modelos visión-lenguaje y 7 sistemas OCR/parsing). La puntuación global es la media de PatramBench y los resultados públicos, ponderados por igual; los benchmarks públicos usan solo ítems de test en inglés.

| Benchmark | Resultado |
|---|---|
| Puntuación global (media PatramBench + 34 benchmarks públicos) | 83 |
| Posición en el ranking de 21 modelos visión-lenguaje | Primer puesto compartido con DeepSeek-V4.1-Flash y Qwen3.5-397B-A17B (83 puntos) |
| PatramBench (15 tareas) | No disponible el desglose numérico |
| Benchmarks públicos individuales (MMLU, HumanEval, GSM8K, etc.) | No disponible el desglose numérico |

El autor indica que Patram 1.5 establece la frontera de Pareto en precisión frente a tamano del modelo entre los 21 modelos visión-lenguaje evaluados. No se dispone del desglose por benchmark en la información proporcionada; los resultados completos se remiten al blog del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 7,8B en precisión completa (fp16) requiere aproximadamente 15,5 GB solo para los pesos, a los que hay que sumar la memoria del encoder de visión y de las activaciones.
- GPU recomendadas: no disponible. Por tamano, cabría esperar que funcione en GPUs de 24 GB o más en fp16, y en GPUs consumer de 16-24 GB con cuantización, pero el autor no publica requisitos oficiales.
- ¿Cabe en GPU consumer?: no confirmado por el autor; probablemente sí con cuantización en GPUs de 16 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: la model card menciona inferencia mediante transformers (Hugging Face) y vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación global (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patram 1.5 7B | 7,8B | No disponible | 83 | Apache 2.0 | Hugging Face (transformers, vLLM) |
| DeepSeek-V4.1-Flash | No disponible | No disponible | 83 (primer puesto compartido) | No disponible | No disponible |
| Qwen3.5-397B-A17B | 397B totales / 17B activos (MoE) | No disponible | 83 (primer puesto compartido) | No disponible | No disponible |

La comparativa se basa exclusivamente en el ranking publicado por el autor en la model card. No se dispone de datos independientes de parámetros, contexto o licencia de los modelos comparados en la información proporcionada. La relevancia principal es que Patram 1.5 alcanza la misma puntuación global que modelos mucho mayores (397B totales en el caso de Qwen3.5) con solo 7,8B parámetros, según la evaluación del propio autor.

## Limitaciones y advertencias

- Los benchmarks presentados son ejecuciones del propio autor con sus propios ajustes; no se han verificado de forma independiente. La puntuación global combina un benchmark propietario (PatramBench) con benchmarks públicos, lo que puede favorecer al modelo.
- Los benchmarks públicos se evalúan solo con ítems de test en inglés, por lo que el rendimiento en otros idiomas no está cuantificado.
- El modelo declara soporte únicamente de inglés a nivel de idioma, aunque comprende documentos con texto en varios idiomas; el rendimiento fuera del inglés y de documentos indios no está documentado.
- Riesgo de alucinación: aunque incorpora abstención, esta es una capacidad declarada por el autor y no se han publicado métricas independientes de calibración o tasa de falsos positivos.
- Sesgos conocidos: no disponibles en la información proporcionada. Al estar entrenado principalmente con documentos indios, podría tener sesgos hacia ese dominio y peor rendimiento en documentos de otras regiones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo está condicionado a un formulario de acceso (gated) que recoge nombre, organización, país y uso previsto. El autor afirma que el acceso se concede de inmediato.
- La longitud de contexto no está publicada, lo que dificulta planificar el procesamiento de documentos de muchas páginas o conversaciones largas.
- No hay información sobre cuantizaciones oficiales ni sobre latencia/throughput en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/militresearch/Patram1.5-7B
- Blog técnico de Patram 1.5: https://bharatgen.com/blogs/introducing-patram-1-5
- Playground (chat): https://playground.bharatgen.com/vision
- Página de modelos de visión de BharatGen: https://bharatgen.com/models/vision
- Organización BharatGen en Hugging Face: https://huggingface.co/bharatgenai
- Twitter/X de BharatGen: https://x.com/BharatGen_Com
- LinkedIn de BharatGen: https://www.linkedin.com/company/bharatgen/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de privacidad (gestión de datos del formulario de acceso): https://bharatgen.com/privacy-policy/#downloads
- Encoder de visión SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
