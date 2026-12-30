# APLUX-Pandora/Qwen3-VL-2B

## Resumen

APLUX-Pandora/Qwen3-VL-2B es un paquete de modelo cifrado en formato propietario `.pnpu` que redistribuye el modelo vision-language Qwen3-VL-2B-Instruct de Qwen (Alibaba) para su ejecución sobre NPU de Qualcomm mediante la pila de software Aidlux LMS. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión y empaquetado orientado a inferencia en hardware con NPU limitada, con el modelo de lenguaje cuantizado a Q4_K_M y el proyector visual a Q8_0.

El paquete resuelve un problema operativo concreto: llevar un modelo multimodal de 2B parámetros a dispositivos Qualcomm (QCS8550, QCS9075/IQ9, QCS8625 y QCS8275/IQ8) con un único fichero compartido entre SoCs soportados. Incluye soporte declarado para texto, imagen y vídeo, caché KV multiturno, tool calling, salida JSON estructurada e inferencia concurrente.

Su relevancia actual reside en la popularización de la inferencia multimodal en el borde (edge AI) sobre NPUs de gama Qualcomm y en la aparición de formatos y SDK de terceros, no oficiales, para modelos Qwen3-VL. Es un artefacto relativamente reciente (creado el 11 de diciembre de 2026, actualizado el 29 de diciembre de 2026) y con ninguna descarga ni marca de favoritos registrada en Hugging Face en el momento de la consulta, lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (modelo base Qwen/Qwen3-VL-2B-Instruct); detalles de arquitectura interna no disponibles en la informacion proporcionada |
| Parametros totales | 2B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y Q8_0 (proyector multimodal); formato `.pnpu` cifrado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los pesos upstream; terminos adicionales del paquete en Pandora-Model-SDK.en.txt y NOTICE |
| Formato de pesos | `.pnpu` cifrado (no safetensors ni GGUF estandar) |
| SoCs soportados | QCS8550, QCS9075 (IQ9), QCS8625, QCS8275 (IQ8); no soportado en QCS6490 |
| Tamano del repositorio | 10.9 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion / actualizacion | 2026-12-11 / 2026-12-29 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, un modelo multimodal de la familia Qwen3-VL que acepta texto e imágenes como entrada y produce texto como salida. El paquete de APLUX-Pandora descompone el sistema en dos ficheros: un fichero de modelo de lenguaje cuantizado en Q4_K_M (`Qwen3-VL-2B-Instruct-Q4_K_M.pnpu`) y un proyector multimodal cuantizado en Q8_0 (`mmproj-Qwen3-VL-2B-Instruct-Q8_0.pnpu`). El formato `.pnpu` es propietario y cifrado, y se carga a través del SDK proporcionado en el repositorio de demostración.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o refuerzo tras el ajuste instructivo. Tampoco se describe en la model card ninguna innovación técnica propia de esta conversión más allá de la cuantización y el empaquetado cifrado para NPU.

## Capacidades

- Comprensión de imágenes y generación de texto a partir de ellas (pipeline image-text-to-text).
- Comprensión de vídeo, según la descripción del autor.
- Caché KV multiturno para conversaciones con varios turnos.
- Tool calling (llamada a herramientas).
- Salida JSON estructurada.
- Inferencia concurrente.
- No se detallan en la información proporcionada capacidades específicas de razonamiento matemático, generación de código, audio o modo de pensamiento explícito.

## Casos de uso

- Asistente visual en dispositivos de borde (edge AI) con NPU Qualcomm: el modelo se ejecuta en SoCs como QCS8550 o QCS8625 embebidos en cámaras, terminales industriales o paneles inteligentes, permitiendo describir y responder preguntas sobre imágenes capturadas localmente sin enviar datos a la nube.
- Inspección visual de calidad en producción industrial: integrando el SDK en un sistema que captura frames de cámara y usa el modelo para describir anomalías o responder preguntas guiadas sobre la imagen, aprovechando su modo de inferencia concurrente para atender varias cámaras o consultas.
- Análisis de vídeo en tiempo real en dispositivos de vigilancia o monitorización: la capacidad declarada de comprensión de vídeo y la caché KV multiturno permiten extraer descripciones y responder preguntas sobre secuencias.
- Asistente de documentación con salida JSON estructurada: usar la salida JSON estructurada para extraer campos concretos (etiquetas, categorías, resúmenes) de imágenes de billetes, etiquetas o documentos en aplicaciones embebidas, sin postprocesado complejo.
- Integración con agentes y herramientas locales: el soporte de tool calling permite conectar el modelo a funciones del dispositivo (sensor, cámara, base de datos local) dentro de flujos multimodales en el borde.
- Punto de entrada portátil para probar Qwen3-VL-2B en hardware Qualcomm: el paquete y su demo permiten a un equipo evaluar un modelo vision-language de 2B sobre NPU sin construir desde cero el pipeline de conversión, algo útil para prototipado antes de decidir si desplegar en NPU o migrar a GPU/servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible como cifra directa. El paquete está orientado a NPU Qualcomm, no a GPUs NVIDIA. A modo de referencia del repositorio, el tamaño total es de 10.9 GB, aunque el fichero Q4_K_M del modelo de lenguaje y el proyector Q8_0 son los que se descargan para inferencia (los tamaños individuales no están indicados en la información disponible).
- GPU recomendadas: no aplican; el formato `.pnpu` cifrado depende de la NPU y del SDK de Qualcomm.
- Incompatibilidad con GPU de consumidor en su formato actual: el fichero `.pnpu` no es safetensors ni GGUF estándar, por lo que no se puede cargar directamente en RTX 4090, A100 o H100 mediante vLLM o llama.cpp. Para usar el modelo base Qwen3-VL-2B-Instruct en GPU habría que obtener el modelo original de Qwen, no este empaquetado.
- Opciones de despliegue: SDK y demo oficiales en el repositorio `APLUX-Pandora/qwen3-vl-2b-demo`, ejecutando en dispositivo con Aidlux LMS activo (`sudo lms check` devuelve `true`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-VL-2B | 2B | no disponible | `.pnpu` cifrado | Apache-2.0 (upstream) + terminos del SDK | Hugging Face (este paquete) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en la informacion proporcionada | safetensors (formato habitual del ecosistema, no confirmado en la fuente) | Apache-2.0 | Hugging Face |
| Otros VLM de ~2B (p. ej. familias Gemma, PaliGemma, SmolVLM) | ~0.25B-3B | no disponible en la informacion proporcionada para estos modelos | safetensors, GGUF | variadas | Hugging Face |

La comparación detallada con modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al tratarse de un empaquetado de Qwen3-VL-2B-Instruct, los sesgos heredados del modelo base no están analizados en esta ficha.
- Riesgo de alucinación: no cuantificado; como todo modelo vision-language de 2B parámetros, conviene validar salidas en producción, especialmente en tareas de descripción fina de imágenes o extracción de datos.
- Limitaciones de contexto: la longitud máxima de contexto no está indicada, lo que impide planificar conversaciones o documentos largos con seguridad.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: los pesos upstream son Apache-2.0, pero el paquete cifrado se rige además por los términos `Pandora-Model-SDK.en.txt` y el `NOTICE`. Hay que revisarlos antes de un uso comercial o de redistribución del `.pnpu`.
- Dependencia de hardware y software: solo se ejecuta en los SoCs Qualcomm listados y requiere Aidlux LMS y el SDK específico; no es portable a GPU ni a otros entornos.
- No soportado en QCS6490, según la model card.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face, con creación el 11 de diciembre de 2026, lo que sugiere un artefacto reciente y sin validación de la comunidad.
- Formato propietario cifrado: impide inspeccionar los pesos, verificar su integridad más allá del SDK y aplicar herramientas estándar del ecosistema (llama.cpp, vLLM, transformers).
- Cualquier cuantización adicional que ofrezca el upstream Qwen3-VL-2B-Instruct (por ejemplo GGUF K-quants para llama.cpp) no está incluida en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-vl-2b-demo
