# mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-GGUF

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator es un modelo de lenguaje de aproximadamente 26.900 millones de parámetros derivado de la familia Qwen3, especializado en traducción japonés-inglés y modificado mediante técnicas de "abliteration" (eliminación de rechazos de seguridad) para funcionar como modelo "uncensored" o "decensored". El modelo original fue publicado por el usuario llmfan46 en Hugging Face y esta versión concreta es una republicación en formato GGUF realizada por mradermacher, un conocido cuantizador de la comunidad open source.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantización, no de un modelo nuevo: mradermacher toma los pesos del modelo base y los convierte a GGUF en múltiples niveles de precisión (desde Q2_K hasta Q8_0) para facilitar su ejecución en llama.cpp, Ollama y otros runtimes de inferencia local. El repositorio incluye además ficheros mmproj, lo que indica que el modelo base es multimodal (acepta entrada de imagen), aunque la model card no detalla la arquitectura de visión.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés y japonés. Su propósito declarado es la traducción de japonés a inglés, pero al haber sido "abliterado" y etiquetado como "heretic", presenta un perfil de seguridad reducido que lo hace inadecuado para despliegues de producción sin filtros adicionales. No se han publicado benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); safetensors en el modelo base |
| Tamano del repo | 189,4 GB |
| Cuantizacion mas pequena | Q2_K, 11,2 GB |
| Cuantizacion recomendada | Q4_K_M, 16,8 GB |
| Cuantizacion de maxima calidad | Q8_0, 28,7 GB |
| Modalidad | Texto e imagen (ficheros mmproj incluidos) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y el tamaño (26,9 B de parámetros) se infiere que deriva de la familia Qwen3, que emplea transformers decoder-only con atención completa y, en algunas variantes, mecanismos de atención lineal o híbrida; sin embargo, la model card no confirma qué variante concreta se ha utilizado. La presencia de ficheros mmproj sugiere que el modelo incorpora un codificador visual para entrada de imágenes, aunque no se especifica su arquitectura ni el número de tokens de visión.

Respecto al entrenamiento, la información disponible no incluye el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Lo que sí se documenta es el proceso de modificación: el modelo ha sido "abliterado" (eliminación de direcciones de activación asociadas al rechazo) y etiquetado como "heretic" y "decensored", lo que implica que se han suprimido los mecanismos de seguridad del modelo original. Esta modificación es la innovación técnica destacable del artefacto, junto con la cuantización estática realizada por mradermacher con la herramienta de conversión a GGUF (convert_type: hf, quantize_version: 2).

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Traducción japonés-inglés, propósito declarado del modelo base.
- Procesamiento de imágenes como entrada (soporte multimodal vía mmproj), aunque sin detalles sobre resolución o tipos de imagen admitidos.
- Razonamiento multi-turno en formato conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integración en servicios de inferencia.
- Ejecución local mediante llama.cpp y runtimes compatibles con GGUF.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Traducción de documentación técnica japonés-inglés: el modelo puede procesar textos largos y mantener terminología consistente en conversaciones multi-turno, lo que resulta útil para localizar manuales o fichas de producto.
- Traducción de subtítulos y guiones: al ser un modelo conversacional bilingüe, permite traducir diálogos manteniendo el registro y adaptar el tono según el contexto de la escena.
- Análisis de imágenes con texto en japonés: gracias a los ficheros mmproj, se puede enviar una captura o fotografía y solicitar la traducción del texto visible al inglés, útil en atención al cliente o soporte internacional.
- Prototipado de asistentes conversacionales en local: al estar disponible en GGUF y con cuantizaciones desde 11 GB, se puede desplegar en estaciones de trabajo sin GPU de datacenter para pruebas de concepto.
- Investigación sobre alineación y seguridad: al ser un modelo "abliterado", sirve como caso de estudio para analizar cómo la eliminación de rechazos afecta a la calidad y a los sesgos en tareas de traducción.
- Generación de datasets paralelos japonés-inglés: se puede usar para crear corpus sintéticos de traducción que luego se filtren y revisen manualmente, acelerando la creación de recursos lingüísticos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp u Ollama, permite traducir documentos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12 GB (Q2_K, 11,2 GB de pesos) y 30 GB (Q8_0, 28,7 GB de pesos), más overhead de contexto y caché KV. Para Q4_K_M se recomiendan al menos 18-20 GB de VRAM.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para las cuantizaciones Q5-Q8; RTX 3090 24 GB o RTX 4080 16 GB para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB conviene bajar a Q3_K_M o IQ4_XS y limitar el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para los ficheros mmproj se requiere un runtime con soporte multimodal (por ejemplo, llama.cpp con llava).
- Latencia y throughput estimados: no disponibles. Dependen fuertemente de la GPU, la cuantización y la longitud de contexto; a modo orientativo, un modelo de ~27 B en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no se ha medido en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator (este) | ~26,9 B | no disponible | Apache 2.0 | GGUF, safetensors | Traducción ja-en, abliterado, multimodal |
| Qwen3-32B (original) | 32 B | hasta 128K en algunas variantes | Apache 2.0 | safetensors, GGUF | Modelo generalista con alineación estándar |
| Gemma 2 27B | 27 B | 8K | Gemma license | safetensors, GGUF | Modelo generalista de Google, sin especialización en traducción |
| Llama 3.1 8B Instruct | 8 B | 128K | Llama 3.1 license | safetensors, GGUF | Alternativa más ligera para traducción, menor calidad en pares ja-en |

La comparación es aproximada: no se dispone de datos de benchmarks del modelo evaluado, por lo que no es posible establecer una comparación cuantitativa de rendimiento con las alternativas.

## Limitaciones y advertencias

- Modelo "abliterado" y "uncensored": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es apto para producción sin moderación adicional.
- Riesgo elevado de alucinación en traducciones de textos técnicos o especializados, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- Idiomas limitados a inglés y japonés según la model card; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar el despliegue para documentos largos sin verificación empírica.
- La licencia Apache 2.0 permite uso comercial, pero la modificación "abliterada" puede incumplir políticas de uso aceptable de proveedores cloud o de la propia familia Qwen.
- El repositorio ocupa 189,4 GB, lo que requiere espacio en disco considerable si se descargan todas las cuantizaciones.
- No hay garantías de calidad del proceso de cuantización más allá de las notas del autor; las cuantizaciones IQ (imatrix) están en un repositorio separado.
- El modelo base no ha sido evaluado con benchmarks publicados en esta ficha, por lo que su rendimiento real es desconocido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-i1-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
