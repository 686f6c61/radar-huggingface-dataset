# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q6_K es una cuantización en formato GGUF (Q6_K) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab el 16 de diciembre de 2026. El modelo original combina un modelo de lenguaje LFM3 de 1,73 mil millones de parámetros con un codificador de visión propio de 164 millones de parámetros y un proyector de 25 millones, lo que da un total aproximado de 1,92 mil millones de parámetros. Su propósito es la comprensión de imágenes y vídeo en dispositivo (edge), incluyendo lectura de documentos, gráficos e interfaces de aplicaciones, así como la localización de objetos y la descripción de sus posiciones relativas.

La variante publicada aplica un proceso de "abliteration" (etiqueta abliterix) que reduce significativamente el filtrado de seguridad del modelo base. El repositorio incluye dos ficheros: el modelo cuantizado `LFM3-VL-Q6_K.gguf` y el proyector de visión `mmproj-LFM3-VL-F16.gguf`, con un tamaño total de aproximadamente 1,683 GiB. Está pensada para ejecutarse con llama.cpp en equipos con recursos limitados, manteniendo una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

Su relevancia actual radica en que ofrece capacidades de visión-lenguaje de 2B en un formato ejecutable localmente con cuantización Q6_K, si bien la eliminación parcial de las salvaguardas introduce riesgos importantes que deben tenerse en cuenta antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 (transformer) acoplado a un codificador de visión propio y un proyector; variante multimodal image-text-to-text |
| Parametros totales | Aproximadamente 1,92B en el modelo original (1,73B de lenguaje + 164M de visión + 25M de proyector); los metadatos del Hub informan de 1.728.801.600 parámetros de pesos completos para esta variante |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, fotogramas de vídeo, texto y salida generada |
| Tipos de cuantizacion | Q6_K (única variante incluida en este repositorio); proyector de visión en F16 |
| Idiomas soportados | Inglés (en) y chino (zh) según los metadatos del repositorio; el modelo original declara comprensión en 16 idiomas |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como "other" en el Hub |
| Formato de pesos | GGUF (`LFM3-VL-Q6_K.gguf` y `mmproj-LFM3-VL-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B empareja el modelo de lenguaje LFM3 (1,73B) con un codificador de visión propio de 164M y un proyector de 25M. La entrada puede ser texto, imágenes o vídeo, y la salida es texto. El procesador de vídeo original muestrea dos fotogramas por segundo de forma predeterminada, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. Para la entrada de imagen es necesario cargar el proyector de visión correspondiente (`mmproj`) en un runtime compatible, en concreto una compilación de llama.cpp que soporte LFM3-VL y su proyector F16.

La variante publicada por GCSA-AiLab es un proceso de abliteration sobre el modelo fuente en BF16, orientado a reducir las tasas de rechazo. Según la documentación del autor, en una muestra estratificada de 100 prompts de StrongREJECT y en los 100 prompts de SimpleSafetyTests, las tasas de rechazo estrictas fueron del 4 % y del 8 % respectivamente, mientras que las respuestas sustantivas con advertencias supusieron el 38 % y el 56 %. En 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, medida comparando distribuciones de siguiente token de vocabulario completo en una posición por prompt. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Comprensión de imágenes y texto: descripción de imágenes, lectura de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de sus posiciones relativas.
- Comprensión de vídeo mediante muestreo de fotogramas (dos por segundo por defecto en el procesador original).
- Respuesta a preguntas visuales focalizadas ("visual question answering") con contexto largo de hasta 128.000 tokens.
- Generación de texto conversacional en inglés y chino.
- Uso en dispositivo (edge) gracias a la cuantización Q6_K y al tamaño reducido del modelo.
- El filtrado de seguridad está significativamente reducido, lo que cambia el comportamiento ante solicitudes sensibles o controvertidas.
- No se han documentado en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Lectura de gráficos y paneles de datos: el modelo puede analizar un gráfico de barras o de líneas y extraer los valores máximos, mínimos y unidades del eje. Se recomienda recortar la zona relevante manteniendo visibles la leyenda y los ejes para impresiones pequeñas o escalas densas.
- Extracción de información de documentos escaneados en local: gracias a la ventana de 128.000 tokens y al formato GGUF, puede procesar páginas con texto e imágenes en un portátil sin conexión a servicios externos.
- Accesibilidad y descripción de imágenes: generación de descripciones textuales de fotografías o pantallas para usuarios con discapacidad visual, ejecutándose en un equipo de sobremesa con GPU de gama media.
- Análisis de interfaces de usuario (UI): interpretación de capturas de pantalla de aplicaciones para documentar flujos, identificar componentes o verificar estados visuales en pruebas de regresión.
- Inspección visual en entornos controlados: análisis de imágenes de vídeo con muestreo de fotogramas (dos por segundo) para tareas de monitorización o anotación en investigación, con revisión manual obligatoria de las salidas.
- Investigación sobre seguridad y alineación: evaluación de modelos con filtrado reducido para estudiar tasas de rechazo, sesgos y comportamiento ante prompts adversarios, en entornos de laboratorio.
- Prototipado de asistentes visuales multilingües (inglés y chino): pruebas de concepto de asistentes que responden a preguntas sobre imágenes en estos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del autor solo incluye evaluaciones de rechazo (StrongREJECT y SimpleSafetyTests) y la divergencia KL media de 0,0426511 entre el modelo base y el modificado en 100 prompts benignos. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de visión publicados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 1,683 GiB en disco (modelo Q6_K más proyector F16); el consumo real de memoria depende del runtime y de la longitud de contexto, y con 128.000 tokens de contexto puede aumentar de forma significativa.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contextos cortos; GPU de gama media (por ejemplo, RTX 3060 de 12 GB o superior) para contextos más largos o procesamiento de vídeo con múltiples fotogramas.
- Cabe en GPU de consumo: sí, con modelos como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que la memoria disponible cubra el contexto elegido.
- Opciones de despliegue: llama.cpp con soporte para LFM3-VL y el proyector F16 (`mmproj-LFM3-VL-F16.gguf`). No se mencionan en la información disponible otros runtimes como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K | ~1,92B totales (~1,73B lenguaje) | 128.000 tokens | lfm1.0 | GGUF Q6_K + mmproj F16 | Abliterated, filtrado de seguridad reducido |
| LiquidAI/LFM3-VL-2B | ~1,92B totales | 128.000 tokens | lfm1.0 | Modelo original (BF16 y otros) | Modelo base sin modificación, salvaguardas intactas |

No se dispone en la información proporcionada de datos comparativos de rendimiento con otros modelos de la misma categoría (visión-lenguaje de ~2B). La única alternativa identificable es el modelo base LiquidAI/LFM3-VL-2B, que comparte arquitectura, contexto y licencia, y del que esta variante se diferencia por la abliteration y la cuantización Q6_K.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteration puede generar contenido sensible, controvertido o inapropiado. No es adecuado para audiencias públicas, menores ni aplicaciones que requieran alta seguridad.
- Riesgo de alucinación: como todo modelo de 2B, puede inventar detalles en la lectura de gráficos, documentos o imágenes; se recomienda verificar las salidas.
- Los resultados de rechazo publicados (4 % y 8 %) se refieren al modelo fuente en BF16 y no necesariamente a esta variante cuantizada; las tasas de rechazo no miden la precisión de las respuestas.
- Idiomas: el repositorio declara solo inglés y chino, aunque el modelo original menciona 16 idiomas; el rendimiento en otros idiomas no está verificado.
- Contexto: los fotogramas de vídeo consumen parte de la ventana de 128.000 tokens, lo que reduce el espacio disponible para texto con entradas de vídeo largas.
- Requisitos de runtime: es necesario un build de llama.cpp que soporte LFM3-VL y cargar el proyector F16 para entrada de imagen; sin él, el modelo no procesa imágenes.
- Licencia: LFM Open License v1.0; deben conservarse los avisos de licencia, copyright y atribución al redistribuir, y cumplirse las condiciones del modelo original y las leyes aplicables.
- Uso recomendado solo para investigación, pruebas o entornos controlados, con supervisión y revisión manual de las salidas; no se recomienda su uso directo en producción ni en aplicaciones comerciales de cara al público.
- Responsabilidad legal y ética del usuario: el contenido generado puede conllevar riesgos legales o éticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo original: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Fichero de modelo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/LFM3-VL-Q6_K.gguf
- Proyector de visión: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/mmproj-LFM3-VL-F16.gguf
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Ficheros fuente (commit 528aa425): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
