# debdut/koyal-kn-120m-gguf-mixed_3_4

## Resumen

koyal-kn-120m-gguf-mixed_3_4 es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) adalat-ai/koyal-kn-120m-1.0, publicada por el usuario debdut. Se trata de un modelo especializado en transcripción de audio en kannada (escritura kannada), con arquitectura híbrida Conformer TDT-CTC de 17 capas, dimensión de modelo 512 y 119.807.110 parámetros totales. El archivo GGUF ocupa 87,6 MB, lo que corresponde a una cuantización mixta etiquetada como mixed_3_4.

El modelo está pensado para inferencia offline sobre audio mono de 16 kHz, con decodificación TDT greedy y preservación de ortografía enriquecida (puntuación y numerales). Su relevancia radica en que ofrece una alternativa ligera y portable para transcripción en kannada, un idioma con menos recursos que el inglés, ejecutable mediante runtimes compatibles con la arquitectura parakeet de GGUF (transcribe-cpp).

La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face: no hay datos publicados sobre licencia, benchmarks, composición del dataset de entrenamiento ni requisitos de hardware específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR offline sobre audio de 16 kHz mono) |
| Tipos de cuantizacion | mixed_3_4 (cuantización mixta; no se detalla el esquema exacto) |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura parakeet) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer Hybrid TDT-CTC, un diseño que combina bloques Conformer (convolución + autoatención) con dos cabezales de decodificación: TDT (Token-and-Duration Transducer) y CTC. La configuración indicada incluye 17 capas, dimensión de modelo de 512, extracción de 80 características mel, factor de reducción temporal de x4 y un rango de duraciones de 0 a 4. El modelo opera sobre audio mono a 16 kHz en modo offline.

La model card no proporciona información sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones adicionales más allá de la propia arquitectura híbrida TDT-CTC y la preservación de puntuación y numerales en la salida.

## Capacidades

- Transcripción automática de voz (ASR) en kannada, en modo offline.
- Decodificación TDT greedy, que permite emitir tokens y duraciones de forma conjunta.
- Preservación de ortografía enriquecida: puntuación y numerales en escritura kannada.
- Procesamiento de audio mono a 16 kHz.
- No se indica soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se indica soporte multilingüe más allá del kannada.
- No se indican capacidades de visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Transcripción de reuniones y entrevistas en kannada: el modelo puede convertir grabaciones mono de 16 kHz en texto con puntuación y numerales, adecuado para documentación posterior gracias a su tamaño reducido (87,6 MB en GGUF).
- Subtitulado de vídeo en kannada: al ejecutarse offline con runtimes ligeros, puede integrarse en pipelines de generación de subtítulos sin depender de servicios en la nube.
- Procesamiento de audio en dispositivos con recursos limitados: su huella de disco de 87,6 MB y sus 119,8 M de parámetros permiten despliegue en entornos embebidos o CPU.
- Archivado y búsqueda de contenido hablado: transcripción de grabaciones históricas en kannada para indexación y recuperación de información.
- Investigación lingüística sobre kannada: generación de corpus transcritos con puntuación y numerales preservados para estudios de ortografía y fonética.
- Integración en aplicaciones de accesibilidad: conversión de voz a texto en kannada para personas con discapacidad auditiva, ejecutándose localmente sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF ocupa 87,6 MB, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo buffers de runtime).
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: transcribe-cpp u otro runtime GGUF que soporte la arquitectura parakeet.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (parámetros, contexto, rendimiento o licencia de modelos comparables). No disponible.

## Limitaciones y advertencias

- Solo soporta kannada; no se indica cobertura de otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- No hay benchmarks publicados que permitan evaluar la calidad de la transcripción.
- El formato GGUF requiere un runtime que soporte la arquitectura parakeet (transcribe-cpp); no es compatible con runtimes GGUF genéricos que no implementen dicha arquitectura.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, acentos no vistos o vocabulario fuera de dominio; no se han publicado tasas de error (WER/CER).
- No se detalla la composición del dataset de entrenamiento, por lo que se desconocen sesgos potenciales.
- La cuantización mixed_3_4 puede introducir pérdida de precisión respecto al modelo original adalat-ai/koyal-kn-120m-1.0; no se han publicado métricas comparativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-gguf-mixed_3_4
- Modelo original: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
