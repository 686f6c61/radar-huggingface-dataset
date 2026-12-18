# debdut/koyal-ml-120m-gguf-q8

## Resumen

koyal-ml-120m-gguf-q8 es una conversión a GGUF con cuantización Q8 del modelo adalat-ai/koyal-ml-120m-1.0, un sistema de reconocimiento automático del habla (ASR) de 119,8 millones de parámetros especializado en malabar (escritura malabar). Lo publica el usuario debdut en Hugging Face y está pensado para ejecutarse con runtimes GGUF que soporten la arquitectura "parakeet", como transcribe-cpp.

El modelo emplea una arquitectura híbrida Conformer con decodificación TDT-CTC (Token-and-Duration Transducer combinada con CTC), con 17 capas, dimensión de modelo 512, 80 bancos de filtros mel, stride x4 y duraciones de 0 a 4. Trabaja con audio offline de 16 kHz mono y preserva ortografía enriquecida (puntuación y numerales malabares).

Su relevancia actual es acotada pero clara: ofrece una alternativa ligera (148,5 MB en disco) para transcripción de voz en malabar ejecutable en local, sin necesidad de GPUs de gran memoria, aunque con soporte limitado a un único idioma y a runtimes específicos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, stride x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR offline; ventana de audio no especificada) |
| Tipos de cuantizacion | Q8 (GGUF) |
| Idiomas soportados | Malabar (escritura malabar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura "parakeet" en metadatos GGUF) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR híbrido Conformer con decodificación TDT-CTC. La arquitectura Conformer combina bloques de atención y convolución para capturar dependencias locales y globales en la señal de audio; la cabeza TDT (Token-and-Duration Transducer) predice conjuntamente tokens y duraciones (0 a 4), y se combina con CTC. El front-end usa 80 bancos de filtros mel con stride x4, y la red tiene 17 capas con dimensión de modelo 512.

El modelo original es adalat-ai/koyal-ml-120m-1.0; esta variante es una conversión y cuantización Q8 realizada por debdut. No se dispone de información sobre el número de tokens de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá del esquema TDT-CTC y la decodificación TDT greedy mencionada en la model card.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en malabar, con audio de 16 kHz mono.
- Decodificación TDT greedy con predicción de duraciones (0-4).
- Preservación de ortografía enriquecida: puntuación y numerales malabares.
- Salida de transcripción en escritura malabar.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo malabar según la model card).

## Casos de uso

- Transcripción de reuniones y entrevistas en malabar: el modelo convierte audio de 16 kHz mono en texto con puntuación, adecuado para actas y subtítulos en entornos sin conexión.
- Subtitulado de vídeo en malabar: al ejecutarse offline y ocupar 148,5 MB, puede integrarse en pipelines de postproducción local para generar subtítulos en escritura malabar.
- Archivado y búsqueda de contenido hablado: transcripción de grabaciones históricas en malabar para indexación y búsqueda textual posterior.
- Asistentes de voz locales para malabar: integración en aplicaciones de escritorio o móvil con runtime GGUF (transcribe-cpp) que no requieran conexión a la nube.
- Accesibilidad: generación de transcripciones para personas con dificultades auditivas en contenido en malabar, ejecutándose en hardware modesto.
- Procesamiento por lotes en servidores pequeños: al ser un modelo de 120M parámetros en Q8, permite transcribir grandes volúmenes de audio en CPU o GPU de gama baja sin infraestructura pesada.
- Investigación lingüística: corpus de transcripciones malabares para estudios de fonética o evaluación de sistemas ASR de bajo recurso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8 ocupa 148,5 MB en disco; la memoria en ejecución será del orden de unos cientos de MB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Por tamaño, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo (120M parámetros en Q8).
- Opciones de despliegue: transcribe-cpp o cualquier runtime GGUF que soporte la arquitectura "parakeet". No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, se trata de un modelo ASR especializado en malabar de 120M parámetros en GGUF Q8, una categoría distinta de los modelos de lenguaje generalistas; no se identifican alternativas concretas documentadas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; en ASR, errores de transcripción en audio ruidoso o con acentos no representados en el entrenamiento son plausibles, pero no se documentan tasas de error (WER/CER).
- Limitaciones de contexto o idioma: solo soporta malabar (escritura malabar); no hay soporte multilingüe documentado. El audio debe ser 16 kHz mono.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo original adalat-ai/koyal-ml-120m-1.0 antes de desplegarlo en producción.
- Caveats para producción: depende de runtimes que soporten la arquitectura "parakeet" en GGUF (como transcribe-cpp); el soporte es limitado y no se documenta en los runtimes más habituales. La cuantización Q8 puede introducir pequeñas degradaciones frente al modelo original en fp32/fp16, no cuantificadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-gguf-q8
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
