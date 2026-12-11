# mradermacher/komz-tts-max-v1-GGUF

## Resumen

Komz TTS Max v1 es la versión cuantizada en formato GGUF del modelo Synapsr/komz-tts-max-v0.1, un sistema de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot, especializado en bretón (br) y francés (fr). Lo publica mradermacher, conocido por producir cuantizaciones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo original deriva de la familia Qwen3-TTS, según indican las etiquetas de la model card.

El modelo resuelve un nicho concreto: la síntesis de voz de alta calidad para bretón, una lengua minoritaria con pocos recursos, junto con francés y variantes dialectales (etiqueta "dialects" y "kltg", posible referencia al dialecto de Bretaña). Genera audio a 24 kHz y admite clonación de voz zero-shot, lo que permite sintetizar con una identidad vocal de referencia sin reentrenamiento.

Con 1.733.157.888 parámetros (~1,7 mil millones) y un repo de 16,7 GB, es un modelo compacto que cabe en GPU de consumo en sus cuantizaciones más agresivas. La licencia Apache 2.0 facilita su uso comercial. Es relevante para proyectos de preservación lingüística, accesibilidad y localización hacia lenguas minoritarias europeas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-TTS (text-to-speech); detalles internos no disponibles |
| Parámetros totales | 1.733.157.888 (~1,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, más mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | bretón (br), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en transformers/safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "qwen3-tts", que sugiere que el modelo original se construye sobre la pila de síntesis de voz de Qwen3. Se trata de un sistema text-to-speech con soporte de clonación de voz zero-shot y salida a 24 kHz. La presencia de ficheros mmproj (multi-modal supplement) en el repo GGUF indica componentes multimodales, probablemente relacionados con el codificador de referencia de voz o de audio.

No se dispone de datos sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF/DPO o ajuste fino específico para bretón. El modelo base es Synapsr/komz-tts-max-v0.1, y esta versión v1 es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher. No se han publicado cuantizaciones ponderadas/imatrix por el mismo autor en el momento de la ficha.

## Capacidades

- Síntesis de voz (text-to-speech) en bretón y francés.
- Clonación de voz zero-shot: permite generar habla con una identidad vocal de referencia sin reentrenamiento.
- Salida de audio a 24 kHz.
- Soporte de variantes dialectales (etiquetas "dialects" y "kltg").
- Conversión a GGUF para inferencia con llama.cpp y ecosistema compatible.
- Componentes multimodales (ficheros mmproj) para el procesamiento de referencia de voz/audio.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Preservación y revitalización del bretón: generar locuciones en bretón para materiales educativos, audiolibros o señalización, aprovechando que es una de las pocas opciones TTS open source para esta lengua.
- Localización de contenidos al francés y bretón: doblar o narrar vídeos, cursos y aplicaciones con una única pila de síntesis para ambas lenguas.
- Accesibilidad: convertir texto a voz para lectores de pantalla en francés y bretón, con voces personalizables mediante clonación zero-shot.
- Asistentes de voz regionales: integrar en dispositivos o aplicaciones dirigidas a hablantes de bretón que necesitan interacción por voz en su lengua.
- Generación de voces sintéticas para prototipos: crear demos de personajes o narradores con una muestra de voz de referencia, sin entrenamiento adicional.
- Investigación en lenguas minoritarias: usar el modelo como base para experimentos de TTS de bajos recursos y evaluación de calidad en bretón.
- Despliegue en hardware modesto: servir el modelo en local con cuantizaciones Q4/Q5 para aplicaciones de escritorio o edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantizaciones Q4/Q5 (ficheros de 1,0-1,3 GB), ~2 GB en Q8_0 (1,9 GB) y ~4 GB en f16 (3,6 GB), más overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; en profesional, A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más de VRAM, incluso en iGPU con memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, servidores compatibles con GGUF); el modelo original en transformers puede servirse con frameworks que soporten la arquitectura Qwen3-TTS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Licencia | Formato |
|---|---|---|---|---|---|
| komz-tts-max-v1 (esta ficha) | ~1,7 B | br, fr | Sí | Apache 2.0 | GGUF / transformers |
| Qwen3-TTS (familia base) | no disponible | multilingüe | no disponible | no disponible | transformers |
| Otros TTS open source multilingües | no disponible | varios | variable | variable | variable |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la información proporcionada; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Cobertura lingüística limitada a bretón y francés; no está pensado para castellano ni otras lenguas.
- Riesgo de alucinación acústica y errores de pronunciación en palabras poco frecuentes o nombres propios, especialmente en bretón.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y uso indebido; conviene aplicar controles de consentimiento y marcas de agua si se despliega en producción.
- No se documentan sesgos específicos, pero los modelos TTS suelen heredar sesgos de acento y género de sus datos de entrenamiento.
- Las cuantizaciones agresivas (Q2_K, Q3) pueden degradar la calidad del audio; se recomienda Q4_K_M o superior para producción.
- No hay datos publicados de benchmarks, latencia ni throughput; la evaluación de calidad debe hacerse empíricamente.
- Aunque la licencia es Apache 2.0, deben verificarse las condiciones del modelo base Synapsr/komz-tts-max-v0.1 y de los datos de voz utilizados para la clonación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/komz-tts-max-v1-GGUF
- Modelo base: https://huggingface.co/Synapsr/komz-tts-max-v0.1
- Página de descargas del autor: https://hf.tst.eu/model#komz-tts-max-v1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
