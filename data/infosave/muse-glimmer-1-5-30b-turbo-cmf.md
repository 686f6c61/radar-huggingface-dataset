# infosave/Muse-Glimmer-1.5-30B-Turbo-cmf

## Resumen

Muse Glimmer 1.5 30B Turbo CMF es una cuantización en formato CMF del modelo denso Muse-Glimmer-1.5-30B (Meta), publicada por el usuario infosave. El archivo está pensado para el motor de inferencia `cortiq`, escrito en Rust y sin dependencia de Python, y habilita atención de coste lineal (O(1)) a partir de los 32 768 tokens mediante una cabecera específica en el propio archivo de pesos. Incluye además un borrador de decodificación especulativa (`dflash`) que se carga automáticamente si se sitúa junto al modelo.

El objetivo de esta variante "Turbo" es mantener el rendimiento con textos muy largos sobre GPUs NVIDIA, donde el modelo base sufre una caída progresiva de velocidad al crecer el contexto. Según la model card, con 124 286 tokens y cuantización 4-bit en una A100 el archivo Turbo genera 39,3 tok/s frente a 31,4 tok/s del archivo plano. El modelo soporta entradas de imagen y texto (pipeline `image-text-to-text`) y razonamiento previo a la respuesta mediante el parámetro `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).

La relevancia actual radica en la combinación de tres factores: cuantizaciones agresivas (q4tp, q2tp, q8_2f), soporte de razonamiento y visión, y un mecanismo de atención optimizada para contextos de más de 100 000 tokens en una sola GPU A100 de 40 GB, con huella de memoria de tarjeta entre 18,1 y 21,8 GB en q4tp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención lineal (linear-attention) a partir de 32 768 tokens; decodificación especulativa dflash |
| Parametros totales | 30B (según nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | El contexto nativo del modelo base (no limitado a 32 768 tokens); se han probado textos de hasta ~124 000 tokens |
| Tipos de cuantizacion | q4tp, q2tp, q8_2f (dentro del formato CMF) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (un único archivo `.cmf` más un archivo drafter `.dflash.cmf`) |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un modelo entrenado desde cero: los pesos proceden de `Muse-Glimmer-1.5-30B-cmf` (a su vez derivado de `meta-models/Muse-Glimmer-1.5-30B`). La innovación técnica de la variante Turbo reside en la cabecera del archivo CMF, que activa una atención de complejidad constante a partir de 32 768 tokens, reduciendo el coste de lectura de conversaciones largas en cada turno. Adicionalmente, se acompaña de un borrador dflash para decodificación especulativa, con una tasa de acierto de borradores del 36–49 % en las pruebas publicadas.

No se dispone de información sobre el corpus de entrenamiento del modelo base, el número de tokens empleados, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento explícito previo a la respuesta, controlable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de textos muy largos (más de 100 000 tokens) con degradación de velocidad reducida gracias a la atención lineal y la decodificación especulativa.
- Preguntas de varios saltos con información separada por decenas de miles de tokens (8 de 8 aciertos en las pruebas de la model card con q4tp).
- Localización de hechos concretos en textos extensos (16 de 16 en dos textos de 118 000 tokens por archivo Turbo).
- Soporte de API compatible con OpenAI: chat completions, completions y Responses API para agentes y funciones.
- Capacidades multilingües en inglés, chino y ruso.
- No se documenta soporte explícito de audio ni de tool calling en la model card más allá de la API de funciones del servidor Responses.

## Casos de uso

- Análisis de libros y documentos extensos: el modelo puede responder preguntas sobre un texto de más de 100 000 tokens cargado en el prompt, manteniendo velocidad merced a la atención lineal activada desde 32 768 tokens. Por ejemplo, recuperar quién firmó un contrato y en qué fecha dentro de un informe largo.
- Revisión de registros (logs) de sistemas: identificación de eventos, trazas y correlaciones entre entradas muy separadas en un fichero de log masivo, donde las preguntas de dos saltos son habituales y el rendimiento se degrada menos que con el archivo plano.
- Exploración de bases de código completas: sedimentación del código fuente en el contexto y consultas sobre funciones, dependencias y contratos entre módulos, aprovechando la estabilidad de latencia en contextos largos.
- Resúmenes y extracción de metadatos de documentos: generación de resúmenes de 300 tokens tras textos de 50 000 a 124 000 tokens, con la advertencia de la propia model card de que cifras concretas de tablas pueden ser incorrectas.
- Procesamiento de documentos escaneados o capturas con texto: al tratarse de un modelo image-text-to-text, puede recibir imágenes y texto junto al prompt, útil para informes con tablas o diagramas.
- Despliegue local con API compatible OpenAI: el servidor `cortiq serve` expone `/v1/chat/completions` y `/v1/responses`, lo que permite sustituir llamadas a APIs comerciales en un entorno local con 18–22 GB de VRAM en q4tp.
- Asistentes de agente con múltiples pasos: la Responses API con funciones permite construir flujos de agente que combinan razonamiento y llamadas a herramientas sobre contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí proporciona mediciones de velocidad y de aciertos en tareas de recuperación de hechos:

| Texto (tokens) | Primer token, s (plano) | Primer token, s (Turbo) | tok/s (plano) | tok/s (Turbo) |
|---:|---:|---:|---:|---:|
| 10 092 | 10,1 | 10,2 | 58,8 | 58,6 |
| 29 201 | 21,0 | 21,1 | 54,8 | 54,2 |
| 66 544 | 50,9 | 52,6 | 40,8 | 46,6 |
| 124 286 | 118,8 | 121,8 | 31,4 | 39,3 |

Datos anteriores para cuantización `q4tp` en NVIDIA A100 (40 GB), cortiq 0.9.79, greedy, con drafter. Otras cuantizaciones y resultados:

| Cuantizacion | tok/s (plano) a 124 286 | tok/s (Turbo) a 124 286 | Memoria pico con Turbo (GB) |
|---|---:|---:|---|
| q4tp | 31,4 | 39,3 | 18,1–21,8 |
| q2tp | 31,3 | 43,3 | 14,7–18,4 |
| q8_2f | 27,9 | 37,7 | 30,3–34,1 |

En la prueba de precisión: 16 hechos ocultos en dos textos de 118 000 tokens (400 000 caracteres) fueron encontrados por los tres archivos Turbo; preguntas de dos pasos con mitades muy separadas: 8 de 8 con q4tp.

## Requisitos de hardware

- VRAM estimada (memoria de tarjeta en el pico, con Turbo, textos de 10 092 a 124 286 tokens): q4tp 18,1–21,8 GB; q2tp 14,7–18,4 GB; q8_2f 30,3–34,1 GB.
- GPU recomendadas: NVIDIA A100 (40 GB) es la plataforma usada en las mediciones oficiales; no se publican resultados para H100, RTX 4090 u otras.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el requisito de memoria del archivo Turbo en q4tp supera los 24 GB típicos de una RTX 4090, aunque q2tp (14,7 GB en el rango bajo) podría caber en tarjetas de 16 GB o superiores, sin datos verificados.
- Opciones de despliegue: el único runtime documentado es `cortiq` (Rust, CUDA). En plataformas sin CUDA (Vulkan, DirectX 12, Metal o CPU) el archivo Turbo funciona como el archivo plano, es decir, sin aceleración de atención lineal.
- Latencias y throughput: medidos arriba; el primer token incluye la carga del modelo en las cifras publicadas. La decodificación especulativa depende de la tasa de acierto de borradores (36–49 % en las pruebas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Turbo-cmf (este) | 30B denso | Contexto nativo, probado hasta ~124k | 39,3 tok/s en A100 a 124k con q4tp | Apache 2.0 | Hugging Face (infosave) |
| Muse-Glimmer-1.5-30B-cmf (plano) | 30B denso | Contexto nativo | 31,4 tok/s en A100 a 124k con q4tp | Apache 2.0 | Hugging Face (infosave) |
| Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | No disponible en la información | No disponible | Hugging Face (meta-models) |
| No disponibles otras alternativas | — | — | — | — | — |

## Limitaciones y advertencias

- La model card advierte de que un resumen de todo el texto cubre el contenido completo, pero una cifra extraída de una tabla puede ser incorrecta.
- Con Turbo y textos que superan los 32 768 tokens, cada turno relee la conversación desde su inicio; en contextos inferiores a 32 768 tokens no hay ganancia de velocidad.
- En hardware sin CUDA (Vulkan, DX12, Metal, CPU), el archivo funciona como el plano, perdiendo la ventaja de velocidad.
- Solo se han documentado tres idiomas (inglés, chino, ruso); no se recomienda su uso en otros idiomas sin validación previa.
- La tasa de acierto del drafter (36–49 %) es variable y el rendimiento real puede oscilar respecto a las cifras publicadas, que son de una sola respuesta por punto.
- No se detallan sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación en tareas de resumen y extracción de datos, especialmente cifras concretas.
- Licencia Apache 2.0, permisiva para uso comercial, pero condicionada al cumplimiento de los términos del modelo base si estos añaden restricciones no recogidas aquí.
- Dependencia exclusiva de `cortiq` (versión 0.9.79 o superior) para la aceleración CUDA; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-Turbo-cmf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización CMF plana: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-cmf
- Repositorio del formato CMF y motor cortiq: https://github.com/infosave2007/cmf
- Documentación del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Paquete cortiq-core en crates.io: https://crates.io/crates/cortiq-core
