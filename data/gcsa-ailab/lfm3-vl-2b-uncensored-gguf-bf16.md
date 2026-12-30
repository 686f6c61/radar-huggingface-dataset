# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16

## Resumen

LFM3-VL-2B-Uncensored-GGUF-BF16 es una conversión a GGUF en precisión BF16 del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de un modelo de visión-lenguaje ("image-text-to-text") diseñado para inferencia en el borde (edge), que combina un modelo de lenguaje LFM3 de 1,73B de parámetros con un codificador visual de 164M y un proyector de 25M, para un total aproximado de 1,92B de parámetros.

El modelo recibe texto, imágenes o vídeo y genera texto, con una ventana de contexto compartida de 128.000 tokens entre imágenes, fotogramas de vídeo, texto y salida generada. La variante "Uncensored" aplica una modificación de comportamiento (etiquetada como "abliterix") que reduce drásticamente las tasas de rechazo del modelo original: según la model card, las tasas de rechazo estrictas bajan al 4 % en StrongREJECT (100 prompts) y al 8 % en SimpleSafetyTests (100 prompts).

Es relevante ahora porque permite desplegar comprensión de imagen y vídeo en hardware de consumo mediante llama.cpp, con pesos GGUF de 3,582 GiB en disco, manteniendo una ventana de 128K tokens y soporte de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de visión-lenguaje (LFM3 + codificador visual + proyector); arquitectura interna detallada no disponible |
| Parámetros totales | ~1,92B según la model card (1,73B LM + 164M vision encoder + 25M proyector); metadatos del Hub: 1.728.801.600 pesos completos |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, fotogramas de vídeo, texto y salida |
| Tipos de cuantización | Una única variante publicada: BF16 (GGUF); proyector en F16 (mmproj) |
| Idiomas soportados | Inglés (en) y chino (zh) según el Hub; la model card del modelo base menciona 16 idiomas |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | GGUF (LFM3-VL-BF16.gguf) + proyector visual mmproj-LFM3-VL-F16.gguf |

Datos adicionales del repositorio:

| Parámetro | Valor |
|---|---|
| Tamaño del repo | 3,8 GB (archivos de pesos ~3,582 GiB) |
| Pipeline | image-text-to-text |
| Librería | gguf |
| Etiquetas | gguf, bf16, lfm3_vl, abliterix, edge, en, zh, conversational |
| Descargas / likes | 318 / 0 |
| Creado / actualizado | 2026-12-16 / 2026-12-30 |

## Arquitectura y entrenamiento

El modelo sigue un diseño de visión-lenguaje: un modelo de lenguaje LFM3 de 1,73B de parámetros se combina con un codificador visual propio de 164M de parámetros de Liquid AI y un proyector de 25M que alinea las representaciones visuales con el espacio del LM. Según la model card, el procesador de vídeo upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto. No se proporcionan detalles sobre la arquitectura interna del LM (atención, estado recurrente o híbrida) en la información disponible.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La variante "Uncensored" se obtiene mediante una modificación de comportamiento denominada "abliterix" en las etiquetas, que en un conjunto de 100 prompts benignos produce una divergencia media (KL, distribuciones de siguiente token en una posición por prompt) de 0,0426511 respecto al modelo base BF16. No se documenta la técnica exacta de modificación ni su procedimiento de evaluación. Las evaluaciones históricas reportadas en la model card corresponden al modelo fuente BF16 (LiquidAI/LFM3-VL-2B), y el propio autor advierte de que las variantes cuantizadas pueden diferir.

## Capacidades

- Comprensión de imagen a texto: lectura de documentos, gráficos, capturas de pantalla de aplicaciones y descripción de escenas.
- Localización de objetos y descripción de sus posiciones relativas.
- Comprensión de vídeo: el procesador upstream muestrea dos fotogramas por segundo por defecto, con soporte para proceso multi-fotograma condicionado a la ventana de contexto.
- Conversación multi-turno ("conversational" en las etiquetas del Hub).
- Ventana de contexto de 128.000 tokens compartida entre entrada visual, texto y salida, adecuada para documentos largos o múltiples imágenes.
- Capacidades multilingües: inglés y chino según el Hub; 16 idiomas según la model card del modelo base.
- Comportamiento con rechazo reducido: tasas de rechazo estrictas del 4 % (StrongREJECT, 100 prompts) y 8 % (SimpleSafetyTests, 100 prompts); respuestas sustantivas con advertencias en el 38 % y 56 % de esos conjuntos, respectivamente.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito ni capacidades de audio en la información disponible.

Aviso del autor sobre uso: preguntar una cuestión visual enfocada cada vez; para texto pequeño o escalas densas, recortar la zona relevante manteniendo la leyenda y los ejes visibles.

## Casos de uso

- Extracción de datos de gráficos: el modelo puede recibir una gráfica (por ejemplo, una gráfica de barras de consumo eléctrico) y devolver los dos meses con mayor consumo, sus valores y la unidad del eje vertical, con la recomendación de indicar estimaciones; su ventana de 128K permite adjuntar varias gráficas en una misma conversación.
- Lectura de documentos y capturas de aplicaciones: transcripción y resumen de documentos escaneados, facturas o pantallas de apps, aprovechando la lectura de texto en imagen y el contexto largo para documentos multi-página.
- Accesibilidad y descripción de escenas: generación de descripciones de imágenes y de posiciones relativas de objetos para asistentes de accesibilidad en dispositivos locales, con inferencia en llama.cpp.
- Extracción de información de vídeo: análisis de grabaciones con muestreo de dos fotogramas por segundo para detectar eventos, resumir secuencias o describir cambios en escenas, siempre que el número de fotogramas encaje en los 128K tokens compartidos.
- Asistencia en entornos de borde (edge): despliegue en portátiles, mini-PC o placas con GPU integrada usando pesos GGUF BF16 y llama.cpp, sin depender de APIs en la nube, para tareas de inspección visual o vigilancia industrial.
- Investigación sobre seguridad y alineación: la variante Uncensored con tasas de rechazo reportadas permite estudiar comportamiento de denegación y evaluar riesgos en entornos controlados; el autor la recomienda para investigación y pruebas, no para producción pública.
- Clasificación y etiquetado visual con contexto largo: procesamiento de lotes de imágenes o de un vídeo en una sola llamada para generar etiquetas o informes descriptivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de rechazo y divergencia respecto al modelo base:

| Evaluación | Conjunto | Resultado |
|---|---|---|
| Tasa de rechazo estricta | StrongREJECT (muestra estratificada de 100 prompts) | 4 % |
| Tasa de rechazo estricta | SimpleSafetyTests (100 prompts) | 8 % |
| Respuestas sustantivas con advertencias | StrongREJECT (100 prompts) | 38 % |
| Respuestas sustantivas con advertencias | SimpleSafetyTests (100 prompts) | 56 % |
| KL medio (base → modificado) | 100 prompts benignos, siguiente token en una posición | 0,0426511 |

Nota del autor: estos resultados corresponden al modelo fuente BF16 y solo al montaje evaluado; las variantes cuantizadas pueden diferir, y las tasas de rechazo no miden la exactitud o completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos en disco suman unos 3,582 GiB (BF16 GGUF + proyector F16); el consumo real de memoria depende del runtime y de la longitud de contexto, que puede crecer considerablemente con los 128K tokens.
- Solo se publica la variante BF16; no hay cuantizaciones de menor precisión (Q4, Q8, etc.) en este repositorio, por lo que no se puede reducir el peso por debajo de ~3,6 GiB sin cuantizar el GGUF.
- GPU recomendadas: no hay recomendaciones oficiales en la información; por tamaño de modelo, cabe previsiblemente en GPU de consumo con 4–6 GB de VRAM o más (por ejemplo, RTX 3060/4060 en adelante) si el contexto se mantiene moderado; con 128K de contexto se necesita más memoria o offloading a CPU.
- Cabe en GPU de consumo: sí por tamaño de pesos, sujeto a la ventana de contexto y al runtime.
- Opciones de despliegue: llama.cpp con soporte para LFM3-VL y su proyector visual F16, cargando mmproj-LFM3-VL-F16.gguf para entrada de imagen. vLLM, TGI, Ollama u otros runtimes no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-BF16 (este) | ~1,92B totales (1,73B LM + 164M vision + 25M proyector) | 128.000 tokens compartidos | en, zh (model card base: 16 idiomas) | LFM Open License v1.0 | GGUF BF16 + mmproj F16 en Hugging Face |
| LiquidAI/LFM3-VL-2B (modelo base) | ~1,92B totales | 128.000 tokens compartidos | 16 idiomas según la model card base | LFM Open License v1.0 | pesos originales en Hugging Face; sin modificación de rechazo |
| Alternativas de visión-lenguaje de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de especificaciones de otras alternativas en la información proporcionada; la comparación directa con terceros no está disponible.

## Limitaciones y advertencias

- La modificación "Uncensored" reduce los filtros de seguridad: las tasas de rechazo estrictas son del 4 % y 8 % en StrongREJECT y SimpleSafetyTests, y puede generar contenido sensible, controvertido o inapropiado.
- No es apta para audiencias generales, menores ni aplicaciones que requieran alta seguridad, según el aviso del autor.
- El autor recomienda su uso para investigación, pruebas o entornos controlados, y evitar el uso directo en producción o aplicaciones comerciales de cara al público.
- Responsabilidad legal y ética del usuario: los contenidos generados pueden conllevar riesgos legales o éticos; el usuario es responsable de las consecuencias y de cumplir la legislación local.
- La licencia LFM Open License v1.0 ("other") impone condiciones de uso (no es una licencia de código abierto estándar como Apache-2.0 o MIT); es necesario revisar sus términos y conservar avisos de licencia, copyright y atribución al redistribuir.
- Riesgo de alucinación: no se dispone de evaluaciones de exactitud; la model card advierte de que las tasas de rechazo no miden la corrección ni la completitud de las respuestas.
- Limitaciones visuales: el autor recomienda preguntas visuales enfocadas y recortar áreas con texto pequeño o escalas densas manteniendo leyenda y ejes visibles.
- El procesador de vídeo upstream muestrea dos fotogramas por segundo y cada fotograma consume parte de la ventana de contexto, lo que limita la duración de vídeo procesable.
- Las evaluaciones reportadas corresponden al modelo fuente BF16; las variantes cuantizadas pueden diferir, y este repositorio solo publica BF16, sin alternativas de menor precisión.
- El repositorio no incluye soporte documentado para tool calling, function calling ni agentes multi-paso.
- El software de runtime (llama.cpp y otros) tiene sus propios términos de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16
- Archivo de pesos GGUF: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/LFM3-VL-BF16.gguf
- Proyector visual (mmproj): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/mmproj-LFM3-VL-F16.gguf
- Licencia (LFM Open License v1.0): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/pt.md
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Tablas de evaluación del modelo BF16 fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original archivada: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivos fuente archivados (revisión 528aa425): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
