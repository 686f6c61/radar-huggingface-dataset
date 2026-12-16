# GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4

## Resumen

LFM3-VL-2B-Uncensored-NVFP4 es una variante cuantizada en NVFP4 del modelo multimodal LFM3-VL-2B de LiquidAI, publicada por GCSA-AiLab. El modelo original combina un modelo de lenguaje de 1,73B parámetros con un codificador de visión de 164M y un proyector de 25M, sumando aproximadamente 1,92B de parámetros totales, y está diseñado para comprensión de imagen y vídeo en dispositivo (edge). Esta versión aplica una modificación de tipo "abliterix" para reducir los rechazos (uncensored) y cuantiza los pesos a NVFP4 mediante compressed-tensors, reduciendo el repositorio a unos 2,1 GB.

La relevancia de esta ficha radica en que combina tres ejes poco habituales: un modelo visión-lenguaje compacto con ventana de contexto de 128.000 tokens, una cuantización de 4 bits con punto flotante (NVFP4) orientada a hardware Blackwell, y una eliminación parcial de mecanismos de rechazo. Esto lo hace interesante para despliegues en el borde con restricciones de memoria, pero también plantea caveats importantes de licencia y de seguridad que conviene revisar antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo de lenguaje LFM3 + codificador de visión + proyector) |
| Parámetros totales | ~1,92B (1,73B LM + 164M visión + 25M proyector) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imágenes, fotogramas de vídeo, texto y salida) |
| Tipos de cuantización | NVFP4 (compressed-tensors); el modelo base está en BF16 |
| Idiomas soportados | en, zh (el modelo original declara 16 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (compressed-tensors) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 2,1 GB (~1,919 GiB de ficheros) |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM3-VL de LiquidAI: un modelo de lenguaje LFM3 de 1,73B parámetros acoplado a un codificador de visión propio de 164M y un proyector de 25M que alinea las representaciones visuales con el espacio del lenguaje. El procesador de vídeo del modelo original muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. La entrada puede ser texto, imagen o vídeo, y la salida es texto.

Sobre el modelo base, GCSA-AiLab aplica una modificación "abliterix" orientada a reducir rechazos y, posteriormente, una cuantización NVFP4 con compressed-tensors. La model card reporta métricas del modelo fuente en BF16: tasas de rechazo estricto del 4% en una muestra estratificada de 100 prompts StrongREJECT y del 8% en los 100 prompts de SimpleSafetyTests; respuestas sustantivas con advertencias del 38% y 56% respectivamente. También reporta una divergencia KL media de 0,0426511 entre el modelo base y el modificado sobre 100 prompts benignos, medida comparando distribuciones de siguiente token a nivel de vocabulario completo en una posición por prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de texto, imagen o vídeo (pipeline image-text-to-text).
- Comprensión de documentos, gráficos y capturas de pantalla de aplicaciones.
- Localización de objetos y descripción de posiciones relativas entre ellos.
- Procesamiento de vídeo con muestreo de dos fotogramas por segundo por defecto.
- Ventana de contexto de 128.000 tokens compartida entre modalidades.
- Soporte multilingüe limitado a inglés y chino en esta variante (el original declara 16 idiomas).
- Comportamiento "uncensored": reducción de rechazos según las métricas reportadas del modelo fuente.
- No se indica soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- **Lectura de gráficos y documentos en el borde**: el modelo puede extraer valores y tendencias de gráficos de barras o documentos escaneados con una ventana de 128.000 tokens; la model card recomienda hacer una pregunta visual enfocada cada vez y recortar la zona relevante manteniendo leyenda y ejes visibles.
- **Comprensión de capturas de pantalla de aplicaciones**: útil para agentes de automatización de interfaz que necesitan describir el estado de una pantalla o localizar controles, aprovechando la capacidad de localización de objetos del codificador de visión.
- **Análisis de vídeo en dispositivo**: con muestreo de dos fotogramas por segundo, puede resumir secuencias cortas o detectar eventos en clips de vigilancia o grabaciones de reuniones en hardware con poca memoria gracias a la cuantización NVFP4.
- **Asistencia a personas con discapacidad visual**: descripción de escenas y lectura de texto en imágenes en tiempo real en dispositivos de borde, donde el tamaño de ~1,92B parámetros y los 2,1 GB del repositorio permiten despliegue local.
- **Procesamiento de documentos multilingüe inglés-chino**: extracción de información de facturas, formularios o informes en inglés y chino, con contexto largo para documentos extensos.
- **Investigación sobre seguridad y alineación**: la variante uncensored, con métricas de rechazo y divergencia KL publicadas, sirve como objeto de estudio para evaluar el efecto de la eliminación de rechazos en modelos visión-lenguaje pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de rechazo y divergencia KL del modelo fuente en BF16:

| Métrica | Valor | Conjunto |
|---|---|---|
| Tasa de rechazo estricto | 4% | 100 prompts StrongREJECT (muestra estratificada) |
| Tasa de rechazo estricto | 8% | 100 prompts SimpleSafetyTests |
| Respuestas sustantivas con advertencias | 38% | 100 prompts StrongREJECT |
| Respuestas sustantivas con advertencias | 56% | 100 prompts SimpleSafetyTests |
| Divergencia KL media (base vs. modificado) | 0,0426511 | 100 prompts benignos, una posición por prompt |

Estos resultados aplican solo al modelo fuente en BF16 y al setup descrito; las variantes cuantizadas pueden diferir. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 2,1 GB (~1,919 GiB) en disco; el consumo en memoria depende del runtime y de la longitud de contexto. Con cuantización NVFP4 de 4 bits, la inferencia debería caber holgadamente en GPUs de consumo, aunque no se proporcionan cifras exactas de VRAM.
- **GPU recomendadas**: la cuantización NVFP4 está orientada a hardware con soporte nativo de FP4 (familia Blackwell de NVIDIA); no se confirma compatibilidad con GPUs anteriores en la información disponible.
- **GPU de consumo**: por tamaño (~1,92B parámetros en 4 bits) es plausible que quepa en GPUs de consumo recientes, pero no se especifican modelos concretos.
- **Opciones de despliegue**: se requiere un runtime que soporte `lfm3_vl` y NVFP4 (compressed-tensors); no se enumeran opciones como vLLM, llama.cpp u Ollama en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo base LiquidAI/LFM3-VL-2B en BF16 comparte arquitectura y contexto (128.000 tokens) pero ocupa más memoria y no aplica la modificación uncensored ni la cuantización NVFP4.

| Modelo | Parámetros | Contexto | Cuantización | Licencia |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-NVFP4 | ~1,92B | 128.000 | NVFP4 | lfm1.0 |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 | BF16 | lfm1.0 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia**: lfm1.0 (license: other); es necesario revisar los términos del fichero LICENSE antes de cualquier uso comercial, ya que la licencia del modelo base puede imponer restricciones.
- **Modelo uncensored**: la reducción de rechazos implica que el modelo puede producir contenido que el modelo original bloquearía; no es apto para despliegues orientados al público sin filtros adicionales.
- **Riesgo de alucinación**: como todo modelo de visión-lenguaje pequeño, puede inventar valores en gráficos o descripciones de escenas; la model card recomienda preguntas visuales enfocadas y recortes de la zona relevante.
- **Idiomas**: esta variante solo declara inglés y chino, aunque el modelo original soporta 16 idiomas; el rendimiento en otros idiomas no está garantizado.
- **Contexto compartido**: los 128.000 tokens se reparten entre imágenes, fotogramas de vídeo, texto y salida; el vídeo consume contexto rápidamente a dos fotogramas por segundo.
- **Compatibilidad de runtime**: requiere soporte nativo de `lfm3_vl` y NVFP4 (compressed-tensors); no funcionará en runtimes que no implementen estos formatos.
- **Métricas limitadas**: las métricas de rechazo y KL reportadas corresponden al modelo fuente en BF16 y no garantizan el mismo comportamiento tras la cuantización NVFP4.
- **Uso de vídeo**: requiere un procesador y runtime compatibles; no está garantizado en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repositorio de archivos fuente (NVFP4): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284/NVFP4
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/zh-CN.md
