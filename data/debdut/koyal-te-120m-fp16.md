# debdut/koyal-te-120m-fp16

## Resumen

koyal-te-120m-fp16 es un modelo de reconocimiento automático del habla (ASR) para telugu, convertido y cuantizado a fp16 a partir de `adalat-ai/koyal-te-120m-1.0` por el usuario debdut. No es un modelo de lenguaje generativo: su tarea es transcribir audio de 16 kHz mono a texto en escritura telugu, con soporte de puntuación y numerales.

La arquitectura es un Conformer híbrido con decodificación TDT (Token-and-Duration Transducer) y CTC, de 17 capas, dimensión de modelo 512, 80 canales mel y stride x4. El checkpoint contiene aproximadamente 119,8 millones de parámetros y ocupa unos 240 MB en disco en fp16, lo que lo sitúa en la gama de modelos ASR compactos desplegables en hardware modesto.

Su relevancia práctica reside en el rendimiento declarado por el autor: un RTFx de 113,3x (muy por encima de tiempo real), un WER del 12,17% y un CER del 2,96% sobre el conjunto de evaluación IndicFlexBench para telugu, con un pico de memoria de 594,9 MB y un tiempo de carga de 0,10 s. Es, por tanto, un candidato para transcripción offline de bajo coste en un idioma con relativamente pocos modelos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido TDT-CTC (17 capas, d_model=512, 80 mels, stride x4, duraciones 0-4) |
| Parametros totales | 119.809.670 (~120 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (checkpoint convertido y cuantizado desde el original) |
| Idiomas soportados | Telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer híbrida con cabezales TDT (Token-and-Duration Transducer) y CTC. El Conformer combina bloques de auto-atención y convolución, lo que le permite capturar tanto dependencias locales en la señal de audio como dependencias de mayor alcance. En este caso se emplean 17 capas con dimensión de modelo 512, extracción de características con 80 bancos de filtros mel y un factor de reducción temporal (stride) de x4. El decodificador TDT predice conjuntamente tokens y duraciones en el rango 0-4, lo que reduce el número de pasos de decodificación frente a un transducer clásico y mejora el throughput.

El checkpoint publicado es una conversión a fp16 del modelo original `adalat-ai/koyal-te-120m-1.0`; no se documenta en la información disponible el dataset de entrenamiento, el número de horas de audio, ni si hubo etapas de ajuste fino o regularización específicas. La decodificación recomendada es TDT greedy, orientada a inferencia offline sobre audio de 16 kHz mono.

## Capacidades

- Reconocimiento automático del habla offline para telugu, con salida en escritura telugu.
- Preservación de ortografía rica: puntuación y numerales en la transcripción.
- Decodificación TDT greedy, con duraciones 0-4 para acelerar la inferencia.
- Entrada de audio de 16 kHz mono; no se documenta soporte de otros formatos o frecuencias de muestreo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.
- No se documenta capacidad multilingüe: el modelo está orientado exclusivamente al telugu.

## Casos de uso

- Transcripción de llamadas de atención al cliente en telugu: el modelo puede procesar grabaciones de 16 kHz mono en modo offline con un RTFx de 113,3x, lo que permite transcribir horas de audio en minutos y alimentar sistemas de análisis de calidad o búsqueda sobre las transcripciones.
- Subtitulado y archivado de contenido audiovisual en telugu: al preservar puntuación y numerales, las transcripciones son directamente utilizables para subtítulos o índices de búsqueda sin post-procesado pesado.
- Sistemas de voz a texto en dispositivos con recursos limitados: con 240 MB en disco y un pico de memoria de 594,9 MB, cabe en entornos de borde o en servidores modestos sin GPU de gama alta.
- Generación de datos de entrenamiento para otros modelos de lenguaje en telugu: transcripciones de audio real con WER del 12,17% y CER del 2,96% pueden servir como corpus supervisado o como pseudo-etiquetas para ajuste fino.
- Accesibilidad para personas con discapacidad auditiva: transcripción de reuniones o clases en telugu en tiempo casi real gracias al RTFx elevado y al tiempo de carga de 0,10 s.
- Análisis de medios y monitorización de emisiones: procesamiento por lotes de audio de radio o televisión en telugu para detección de temas, palabras clave o cumplimiento normativo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 12,17% |
| CER global | 2,96% |
| RTFx | 113,3x |
| Tamano en disco | 240,0 MB |
| Tiempo de carga | 0,10 s |
| Pico de memoria | 594,9 MB |

Los datos proceden de la model card del autor y corresponden a la evaluación con IndicFlexBench/KoyalBench sobre el idioma telugu (`--lang te`). No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de memoria declarado es de 594,9 MB, por lo que el modelo cabe en cualquier GPU consumer con más de 1 GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente. También es viable en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: el autor documenta `hf download` y el binario `KoyalBench` (Swift, IndicFlexBench). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTFx de 113,3x sobre el conjunto de evaluación; tiempo de carga de 0,10 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de ASR compacto para telugu (Conformer TDT-CTC, ~120 M de parámetros), pero no se han publicado en la información disponible datos de alternativas como Whisper, IndicWhisper o modelos ASR de AI4Bharat para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial es imprescindible contactar con el autor o consultar la licencia del modelo original `adalat-ai/koyal-te-120m-1.0`.
- El modelo está especializado exclusivamente en telugu; no se documenta soporte de otros idiomas ni de cambio de idioma.
- La entrada debe ser audio de 16 kHz mono; no se documenta manejo de otras frecuencias de muestreo ni de audio multicanal.
- El WER del 12,17% implica un margen de error apreciable en condiciones de ruido, acentos o habla espontánea; para producción conviene validar con datos propios.
- No se documenta el dataset de entrenamiento ni posibles sesgos derivados de la composición del corpus (dialectos, género, dominio).
- Es un checkpoint convertido y cuantizado por un tercero (debdut) a partir del modelo original; no hay garantía de equivalencia numérica exacta con el original.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no debe emplearse para tareas de lenguaje generativo.
- Riesgo de alucinación en transcripciones de audio con ruido o silencios largos, propio de los modelos ASR transducer.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-te-120m-fp16
- Modelo original: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
