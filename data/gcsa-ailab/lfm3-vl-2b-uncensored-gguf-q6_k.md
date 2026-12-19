# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q6_K es una cuantización Q6_K en formato GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo base combina un modelo de lenguaje de 1,73B parámetros con un codificador de visión de 164M y un proyector de 25M, sumando aproximadamente 1,92B parámetros totales. Está diseñado para comprensión de imagen y vídeo en dispositivos locales (edge), con una ventana de contexto de 128.000 tokens compartida entre texto, imágenes, fotogramas de vídeo y salida generada.

La variante publicada aplica una modificación de comportamiento de rechazo (etiquetada como "uncensored" y asociada al ecosistema abliterix) sobre el modelo BF16 original, y se distribuye junto con su proyector de visión en F16. Es relevante para desarrolladores que necesitan un modelo visión-lenguaje pequeño, ejecutable en hardware de consumo, con menos rechazos en consultas legítimas, aunque con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje: LM de 1,73B + codificador de visión de 164M + proyector de 25M (arquitectura interna no detallada en la información disponible) |
| Parametros totales | ~1,92B (1,73B LM + 164M visión + 25M proyector); pesos completos reportados por el Hub: 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, vídeo, texto y salida |
| Tipos de cuantizacion | Q6_K (única variante en este repo); proyector de visión en F16 |
| Idiomas soportados | en, zh (el modelo original declara 16 idiomas; esta ficha solo confirma en y zh en los metadatos) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (LFM3-VL-Q6_K.gguf + mmproj-LFM3-VL-F16.gguf) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal compuesto: un modelo de lenguaje LFM3 de 1,73B parámetros acoplado a un codificador de visión propio de 164M y un proyector de 25M que alinea representaciones visuales con el espacio del LM. El procesador de vídeo del modelo original muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La variante publicada por GCSA-AiLab es una modificación del comportamiento de rechazo sobre el modelo BF16 fuente. Según la model card, en una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y el 8% respectivamente, con respuestas sustantivas con advertencias en el 38% y el 56% de los casos. La divergencia medida (KL media de 0,0426511 sobre 100 prompts benignos, comparando distribuciones de siguiente token a una posición por prompt) es la única métrica de fidelidad reportada.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text): descripción de escenas, lectura de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de posiciones relativas entre ellos.
- Comprensión de vídeo mediante muestreo de fotogramas (2 fps por defecto en el procesador original), requiriendo un runtime compatible.
- Conversación multi-turno con ventana de contexto de 128.000 tokens compartida entre modalidades.
- Capacidades multilingües limitadas según metadatos a inglés y chino (el modelo original declara 16 idiomas).
- Modo conversacional (tag conversational) y compatibilidad con endpoints.
- Comportamiento de rechazo reducido respecto al modelo original (variante "uncensored").
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Lectura de gráficos y documentos en local: el modelo puede responder preguntas sobre gráficos de barras, tablas o capturas de pantalla manteniendo las unidades y ejes; la model card recomienda recortar la región relevante para texto pequeño o escalas densas.
- Asistente de accesibilidad en dispositivo: descripción de escenas y localización de objetos para aplicaciones de ayuda a personas con discapacidad visual, aprovechando el tamaño de ~1,9B parámetros para ejecución en hardware de consumo.
- Análisis de capturas de aplicaciones móviles: extracción de información de pantallas de apps (formularios, listas, diálogos) en flujos de automatización de QA o soporte.
- Procesamiento de vídeo de baja frecuencia: resumen de clips mediante muestreo a 2 fps, adecuado para vigilancia ligera o revisión de grabaciones cortas con contexto largo.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta imágenes (facturas, productos dañados) gracias a la ventana de 128.000 tokens.
- Prototipado de pipelines visión-lenguaje en edge: integración en llama.cpp para pruebas de concepto de clasificación y descripción de imágenes sin depender de API en la nube.
- Filtrado de contenido y moderación con menor tasa de rechazo: útil en entornos donde los rechazos excesivos del modelo alineado interrumpen flujos legítimos, siempre con revisión de seguridad propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la evaluación de rechazos y divergencia KL descrita en la sección de arquitectura, que no constituye un benchmark de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa ~1,683 GiB en disco (modelo Q6_K + proyector F16); el consumo en memoria depende del runtime y de la longitud de contexto, pero debería situarse en el rango de 2-4 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM efectiva; el modelo está orientado a edge y hardware de consumo.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060 o superiores; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (build que soporte LFM3-VL y el proyector F16), compatible con endpoints; no se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q6_K (este) | ~1,92B totales (1,73B LM + 164M visión + 25M proyector) | 128.000 tokens | lfm1.0 | GGUF Q6_K + mmproj F16 | Variante con rechazos reducidos; en/zh en metadatos |
| LiquidAI/LFM3-VL-2B (original) | ~1,92B totales | 128.000 tokens | lfm1.0 | BF16 (fuente) | Modelo base alineado; 16 idiomas declarados |
| Otros modelos visión-lenguaje de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La modificación del comportamiento de rechazo puede debilitar las salvaguardas del modelo original; la model card recomienda revisar calidad y seguridad de salida para cada tarea.
- Las tasas de rechazo reportadas no miden la precisión ni la completitud de las respuestas.
- Los resultados de evaluación aplican solo al modelo BF16 fuente; las variantes cuantizadas pueden diferir.
- El modelo está orientado a preguntas visuales focalizadas: para texto pequeño o escalas densas se recomienda recortar la región relevante manteniendo leyenda y ejes visibles.
- Idiomas confirmados en metadatos: inglés y chino; el resto de idiomas del modelo original no está verificado en esta variante.
- La licencia lfm1.0 impone condiciones de uso; es necesario revisar los términos upstream y conservar avisos de licencia, copyright y atribución al redistribuir.
- El soporte de vídeo requiere un procesador y runtime compatibles; no está garantizado en todas las builds de llama.cpp.
- Riesgo de alucinación inherente a modelos de ~2B parámetros; no se han publicado benchmarks que cuantifiquen su fiabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
- Documentación en inglés de la variante: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/docs/en.md
- Tablas de evaluación del BF16 fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original archivada: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Ficheros fuente archivados: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971
