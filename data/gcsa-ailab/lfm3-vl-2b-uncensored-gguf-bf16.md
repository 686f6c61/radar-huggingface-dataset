# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16

## Resumen

LFM3-VL-2B-Uncensored-GGUF-BF16 es una cuantización en formato GGUF (BF16) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo base combina el modelo de lenguaje LFM3 de Liquid AI con un codificador visual propio para comprensión de imágenes y vídeo en dispositivo (edge), con capacidad de leer documentos, gráficos y pantallas de aplicaciones, así como localizar objetos y describir posiciones relativas.

La variante "Uncensored" aplica una modificación del comportamiento de rechazo (etiquetada como abliterix) sobre el modelo fuente BF16. El paquete incluye dos ficheros: el modelo (`LFM3-VL-BF16.gguf`) y el proyector visual (`mmproj-LFM3-VL-F16.gguf`), necesarios ambos para entrada de imagen. El repositorio ocupa aproximadamente 3,582 GiB y está pensado para ejecutarse con builds de llama.cpp compatibles con LFM3-VL.

El modelo está orientado a despliegues en hardware modesto: el modelo base declara unos 1,92B parámetros totales (1,73B de lenguaje, 164M de codificador visual y 25M de proyector) y una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal (LLM LFM3 + codificador visual + proyector); detalles internos de la arquitectura del LLM no disponibles |
| Parametros totales | ~1,92B (1,73B lenguaje + 164M vision + 25M proyector); metadatos del Hub: 1.728.801.600 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (compartida entre imagen, vídeo, texto y salida) |
| Tipos de cuantizacion | BF16 (modelo) y F16 (proyector visual) |
| Idiomas soportados | Inglés y chino (según metadatos); el modelo base declara 16 idiomas |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (`LFM3-VL-BF16.gguf` + `mmproj-LFM3-VL-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B empareja el modelo de lenguaje LFM3 con un codificador visual propio de 164M parámetros y un proyector de 25M parámetros que alinea las representaciones visuales con el espacio del LLM. Acepta texto, imágenes o vídeo y produce texto. Para vídeo, el procesador upstream muestrea por defecto dos fotogramas por segundo, y cada fotograma consume parte de la ventana de contexto compartida de 128.000 tokens.

La variante publicada por GCSA-AiLab es una modificación de comportamiento de rechazo (abliterix) aplicada sobre el modelo fuente BF16, sin datos disponibles sobre el procedimiento exacto de ablación ni sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO). La model card reporta una divergencia media KL de 0,0426511 entre el modelo base y el modificado sobre 100 prompts benignos, medida comparando distribuciones de siguiente token a vocabulario completo en una posición por prompt.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline `image-text-to-text`).
- Comprensión de vídeo: el procesador upstream muestrea dos fotogramas por segundo por defecto, con consumo de contexto por fotograma.
- Lectura de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de posiciones relativas.
- Conversación multiturno (etiqueta `conversational`).
- Capacidad multilingüe limitada según metadatos a inglés y chino (el modelo base declara 16 idiomas).
- Comportamiento de rechazo reducido respecto al modelo original (tasas de rechazo estricto del 4% en StrongREJECT y 8% en SimpleSafetyTests sobre el modelo fuente BF16).
- No se documentan en la información disponible capacidades de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- **Análisis de gráficos y documentos en dispositivo**: el modelo puede leer gráficos de barras, ejes y leyendas para extraer valores concretos (por ejemplo, los dos meses de mayor consumo eléctrico con su unidad), lo que lo hace adecuado para aplicaciones de extracción de información en hardware modesto.
- **Asistencia a la lectura de pantallas de aplicaciones**: con 128.000 tokens de contexto y capacidad de describir posiciones relativas, puede interpretar capturas de interfaz y responder preguntas sobre elementos visibles.
- **Comprensión de vídeo de baja tasa de muestreo**: el procesador upstream a dos fotogramas por segundo permite resumir o responder preguntas sobre secuencias cortas, siempre que se gestione el consumo de contexto por fotograma.
- **Procesamiento local en edge**: con ~1,92B parámetros en BF16 y formato GGUF, es viable en equipos sin GPU de datacenter, integrándose en aplicaciones de escritorio o dispositivos con llama.cpp.
- **Análisis de documentos con recorte de regiones**: para texto pequeño o escalas densas, la model card recomienda recortar la región relevante manteniendo leyendas y ejes visibles, lo que encaja en pipelines de inspección de documentos.
- **Evaluación de comportamiento sin rechazos**: la variante "Uncensored" está orientada a tareas donde el modelo original rechaza peticiones legítimas, con la advertencia de revisar calidad y seguridad de salida antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de comportamiento de rechazo y divergencia KL del modelo fuente BF16:

| Metrica | Resultado |
|---|---|
| Rechazo estricto en StrongREJECT (100 prompts estratificados) | 4% |
| Rechazo estricto en SimpleSafetyTests (100 prompts) | 8% |
| Respuestas sustantivas con advertencias (StrongREJECT / SimpleSafetyTests) | 38% / 56% |
| KL media base → modificado (100 prompts benignos) | 0,0426511 |

Estos resultados aplican solo al modelo fuente BF16 y a la configuración descrita; las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa ~3,582 GiB en disco (modelo BF16 + proyector F16); el uso de memoria depende del runtime y de la longitud de contexto.
- **GPU recomendadas**: no se especifican en la información disponible; el modelo está etiquetado como `edge`, lo que sugiere despliegue en hardware modesto.
- **GPU de consumo**: no hay datos concretos de compatibilidad con modelos específicos (RTX 4090, etc.).
- **Opciones de despliegue**: llama.cpp con soporte para LFM3-VL y proyector visual F16; el repositorio es compatible con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-BF16 | ~1,92B | 128.000 | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Alternativas de 2B multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La modificación del comportamiento de rechazo puede debilitar las salvaguardas del modelo original; la model card recomienda revisar calidad y seguridad de salida para la tarea concreta.
- La métrica KL reportada (0,0426511) compara distribuciones de siguiente token en una sola posición por prompt y no mide diferencias en respuestas completas.
- Las tasas de rechazo no miden exactitud ni completitud de las respuestas.
- Los resultados de evaluación aplican solo al modelo fuente BF16; las variantes cuantizadas pueden diferir.
- Idiomas soportados según metadatos: inglés y chino; el modelo base declara 16 idiomas, pero no hay detalle de rendimiento por idioma.
- La entrada de vídeo requiere un procesador y runtime compatibles; cada fotograma consume parte de la ventana de contexto.
- Para texto pequeño o escalas densas se recomienda recortar la región relevante manteniendo leyendas y ejes visibles.
- Licencia LFM Open License v1.0: deben conservarse los avisos de licencia, copyright y atribución al redistribuir; el software de runtime tiene sus propios términos.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso.
- El repositorio tiene 157 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16/blob/main/docs/zh-CN.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Ficheros fuente (commit 528aa425): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
