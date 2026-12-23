# cstr/lfm3-omni-2b-GGUF

## Resumen

`cstr/lfm3-omni-2b-GGUF` es una conversión a formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario cstr para su uso con el runtime CrispASR (backend `lfm3-audio`). El modelo original lo desarrolla Liquid AI y combina un codificador de audio, un proyector de audio y un modelo de lenguaje LFM3 de 24 capas, con un total de 1.977.574.160 parámetros. Esta conversión está orientada exclusivamente al reconocimiento automático del habla (ASR): transcripción de audio a texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR multilingüe de casi 2.000 millones de parámetros en local mediante GGUF, con dos niveles de cuantización disponibles (F16 y Q8_0) y validación de paridad frente a la implementación original en `transformers`. No obstante, la conversión elimina la torre de visión y no implementa salida de voz, por lo que sus capacidades quedan restringidas a voz a texto en 18 idiomas.

La licencia LFM Open License v1.0 permite uso no comercial e investigación sin coste, y uso comercial solo a entidades con ingresos anuales inferiores a 10 millones de dólares, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal LFM3 (codificador de audio + proyector de audio + backbone de lenguaje de 24 capas) |
| Parametros totales | 1.977.574.160 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q8_0 (no se publica Q4_K) |
| Idiomas soportados | ar, da, de, el, en, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh (18 idiomas) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (ggml), compatible con CrispASR; no intercambiable con los GGUF de llama.cpp de Liquid |

## Arquitectura y entrenamiento

La arquitectura del modelo original LFM3-Omni-2B integra un codificador de audio de 17 capas, un proyector de audio y un backbone de lenguaje LFM3 de 24 capas. En esta conversión GGUF se conservan el codificador de voz, el proyector de audio y el modelo de lenguaje, además de tensores del decodificador de profundidad para salida de voz que no se utilizan. Las normas, sesgos, kernels de convolución, el downsampler convolucional, las compuertas de atención por cabeza y el proyector de audio permanecen en F16/F32 en todos los ficheros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión no documenta detalles de entrenamiento; remite a la model card original de LiquidAI/LFM3-Omni-2B para uso previsto, evaluación y limitaciones. La validación realizada por el autor es una comprobación de paridad numérica frente a la implementación original en `transformers` (float32, `Lfm3OmniForConditionalGeneration` + `Lfm3OmniProcessor`), no un benchmark de precisión.

## Capacidades

- Reconocimiento automático del habla (ASR) de audio a texto en 18 idiomas: árabe, danés, alemán, griego, inglés, finés, francés, hebreo, italiano, japonés, coreano, neerlandés, polaco, portugués, español, sueco, turco y chino.
- Prompt de transcripción documentado: `Perform ASR in <language>.`; la interfaz CrispASR requiere el parámetro `-l` para indicar el idioma.
- Uso de etiquetas think en el formato de prompt del modelo Omni (la respuesta se abre con etiquetas think vacías).
- Envoltorio del audio con los tokens `<|vision_start|>` y `<|vision_end|>` en el layout de prompt propio de Omni.
- No soporta visión: la torre de visión no está incluida, por lo que las entradas de imagen y vídeo no funcionan.
- No soporta salida de voz: TTS y voz a voz no están implementados.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en esta conversión.

## Casos de uso

- Transcripción de reuniones y actas: el modelo convierte audio de reuniones en texto en cualquiera de los 18 idiomas soportados, ejecutándose en local mediante CrispASR con el fichero Q8_0 de 2,12 GB.
- Subtitulado de contenido audiovisual: generación de transcripciones para vídeo y podcast en múltiples idiomas, con la ventaja de no requerir servicios en la nube ni conexión a internet.
- Dictado por voz en aplicaciones de escritorio: integración del backend `lfm3-audio` en herramientas de productividad para convertir voz en texto en tiempo real con latencia reducida al ejecutarse en hardware local.
- Atención al cliente con transcripción de llamadas: conversión de grabaciones de llamadas a texto para su posterior análisis, clasificación o archivado, aprovechando el soporte multilingüe para entornos con clientes de distintos idiomas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos de audio y vídeo, con despliegue local que evita el envío de datos sensibles a terceros.
- Investigación en ASR: uso como modelo de referencia para experimentos de reconocimiento del habla en 18 idiomas, con la ventaja de disponer de una versión F16 de precisión de referencia (3,96 GB) validada frente a la implementación original.
- Procesamiento de archivos de audio en lote: transcripción masiva de grabaciones (entrevistas, notas de voz, archivos históricos) mediante scripts que invocan `crispasr` con el backend `lfm3-audio`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La validación documentada por el autor es una comprobación de paridad frente al modelo original en tres clips (`jfk.wav` en inglés, `ko-369.wav` en coreano y un clip FLEURS en alemán), con transcripciones idénticas en F16 y Q8_0, pero no constituye una evaluación de precisión (WER u otras métricas).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para el fichero F16 (3,96 GB) y unos 2,2 GB para el fichero Q8_0 (2,12 GB), más el overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPUs de consumo con 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM para Q8_0 (por ejemplo, RTX 3050, RTX 3060, RTX 4060) y 6 GB para F16.
- Opciones de despliegue: CrispASR con el backend `lfm3-audio` (único runtime documentado). Los ficheros no son intercambiables con los GGUF de llama.cpp de Liquid.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base LiquidAI/LFM3-Omni-2B es la alternativa directa en formato nativo (no GGUF), con soporte completo de visión y salida de voz, a diferencia de esta conversión.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cstr/lfm3-omni-2b-GGUF | 1.977.574.160 | no disponible | LFM Open License v1.0 | GGUF (CrispASR) | Solo ASR; sin visión ni TTS |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | LFM Open License v1.0 | pesos originales | Modelo base completo (visión, voz) |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Solo soporta voz a texto: la torre de visión está eliminada y la salida de voz (TTS, voz a voz) no está implementada.
- Los ficheros no son intercambiables con los GGUF de llama.cpp de Liquid; están diseñados para el runtime CrispASR.
- No se publica cuantización Q4_K: el autor documenta que cambia una partícula en coreano (`내일 오전의 회의 자료를 보내 주세요.` frente a `내일 오전에 …`) en el clip ko-369.
- Es obligatorio pasar `-l` en CrispASR: sin ese parámetro se envía el prompt `Perform ASR.`, documentado para LFM3-Audio-2B y no para LFM3-Omni-2B.
- Riesgo de alucinación: no se documenta en la información disponible, pero es un riesgo inherente a los modelos generativos de ASR; no hay evaluación de WER publicada.
- Sesgos conocidos: no se documentan en la información disponible.
- Restricciones de licencia: LFM Open License v1.0 permite uso no comercial e investigación; el uso comercial solo se licencia a entidades con ingresos anuales inferiores a 10 millones de dólares (las organizaciones sin ánimo de lucro cualificadas están exentas para uso no comercial).
- Los pesos son una versión modificada (convertida de formato, sin torre de visión y cuantizada) de los pesos originales de Liquid AI.
- La validación de paridad se limita a tres clips; no hay evaluación exhaustiva de precisión ni de rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/lfm3-omni-2b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
