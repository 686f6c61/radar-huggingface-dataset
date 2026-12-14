# anusoft/konjac-nano-full-4-coreml

## Resumen

Konjac Nano full-4 for Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario anusoft. El modelo está pensado para ejecutarse de forma local en dispositivos Apple (iPhone, iPad, Mac) mediante el framework Core ML, sin necesidad de conexión a servicios en la nube. La variante "full" conserva el vocabulario original del modelo base, a diferencia de otras variantes especializadas por sistema de escritura.

La conversión aplica una cuantización mixta: el codificador denso usa INT4, las convoluciones usan INT8 y el decodificador usa INT4, con un vocabulario de 16384 tokens. El repositorio ocupa aproximadamente 0,3 GB, lo que lo hace manejable para despliegue en dispositivos con recursos limitados. El modelo base es de Cohere Labs, aunque no se dispone de detalles sobre su arquitectura interna en la información proporcionada.

Es relevante para desarrolladores que necesitan transcripción de voz en inglés y chino completamente en el dispositivo, con requisitos de privacidad estrictos o sin conectividad, y que trabajan dentro del ecosistema Apple. No se ha realizado entrenamiento adicional; se trata exclusivamente de una conversión y cuantización del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla; codificador denso con convoluciones y decodificador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 16384 tokens) |
| Tipos de cuantizacion | INT4 en codificador denso, INT8 en convoluciones, INT4 en decodificador |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes compilables en dispositivo Apple) |

## Arquitectura y entrenamiento

El modelo deriva de CohereLabs/cohere-transcribe-2.0-nano, un modelo de reconocimiento automático del habla. La conversión de anusoft se basa en la versión Q8 publicada por FluidInference y aplica una cuantización mixta: INT4 para el codificador denso y el decodificador, e INT8 para las convoluciones. El modelo emplea un frontend mel de 16 kHz monoheredado del modelo original y un decodificador greedy con caché, con prompt local, ancho de logits e identificadores de token definidos en los ficheros routing.json y vocab.json.

No se ha realizado entrenamiento adicional ni ajuste fino: la model card indica explícitamente "No additional training". Por tanto, las capacidades y el comportamiento lingüístico dependen enteramente del modelo base de Cohere Labs, sobre el que no se proporcionan detalles de composición del dataset, número de tokens de entrenamiento ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción) en inglés y chino mandarín.
- Procesamiento de audio de 16 kHz mono, usando el frontend mel del modelo original.
- Decodificación greedy con caché para transcripción de clips completos.
- Ejecución local en dispositivos Apple mediante Core ML, sin dependencia de red.
- La variante "full" conserva el vocabulario original completo (16384 tokens), a diferencia de variantes especializadas por escritura que pueden seguir emitiendo otros idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede convertir audio de reuniones en inglés o chino a texto directamente en un Mac, sin enviar datos a servidores externos, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Subtitulado de contenido audiovisual: con un RTF de 0,0756 en inglés y 0,0838 en chino, la transcripción es más rápida que el tiempo real, lo que permite generar subtítulos de forma ágil en flujos de postproducción.
- Notas de voz en aplicaciones iOS: integrado en una app mediante Core ML, permite dictar y transcribir notas en el propio iPhone, con una huella máxima de aproximadamente 669 MB de memoria.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con dificultades auditivas, ejecutándose en el dispositivo sin latencia de red.
- Procesamiento por lotes en Mac: transcripción masiva de archivos de audio usando el modelo compilado en el dispositivo, adecuado para archivos de entrevistas o podcasts en inglés y chino.
- Asistentes de voz offline: integración como componente de reconocimiento en asistentes que deban funcionar sin conectividad, aprovechando que el modelo no requiere servicios externos.
- Investigación en reconocimiento del habla: evaluación de un modelo cuantizado en INT4/INT8 frente al original para estudiar el impacto de la cuantización en la precisión, con métricas de WER y CER publicadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de prueba "Konjac Mac", 40 enunciados por idioma, medidos el 14 de diciembre de 2026. Los tiempos miden la transcripción de un clip ya completado; iPhone e iPad no se midieron.

| Metrica | Error | Mediana (ms) | p95 (ms) | RTF | Huella maxima (bytes) |
|---|---:|---:|---:|---:|---:|
| WER ingles | 4,79 % | 591,7 | 2131,3 | 0,0756 | 669190808 |
| CER mandarin | 8,8 % | 883,5 | 1790,3 | 0,0838 | 669190808 |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Ejecución exclusiva en dispositivos Apple con soporte Core ML (Mac, iPhone, iPad); no se contempla despliegue en GPU NVIDIA ni en otros entornos.
- Huella máxima de memoria medida: aproximadamente 669 MB (669190808 bytes) durante la inferencia en Mac.
- Tamaño del repositorio: aproximadamente 0,3 GB, lo que facilita el almacenamiento en dispositivos móviles.
- Ambos paquetes deben compilarse en el dispositivo Apple de destino antes de su uso.
- No se dispone de datos de latencia ni throughput para iPhone e iPad.
- Opciones de despliegue: Core ML en el dispositivo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es específico de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Konjac Nano full-4 (este modelo) | no disponible | no disponible | en, zh | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| FluidInference/cohere-transcribe-2.0-nano-coreml (Q8) | no disponible | no disponible | no disponible | no disponible | Core ML |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino mandarín; no se documentan otros idiomas.
- El modelo está restringido al ecosistema Apple: no puede ejecutarse en GPU NVIDIA, Linux ni entornos de servidor convencionales.
- Requiere compilar ambos paquetes en el dispositivo de destino; no se deben mezclar paquetes ("Do not mix packs").
- La cuantización INT4/INT8 puede degradar la precisión respecto al modelo original; el WER en inglés (4,79 %) y el CER en chino (8,8 %) son los únicos datos publicados.
- Las mediciones se realizaron únicamente en Mac; no hay datos de rendimiento en iPhone ni iPad.
- No se han publicado detalles sobre sesgos, riesgo de alucinación o comportamiento en dominios específicos del modelo base.
- Aunque la licencia es Apache 2.0, conviene revisar NOTICE.txt y LICENSE.txt del repositorio para confirmar las condiciones de uso comercial.
- El modelo no ha recibido entrenamiento adicional, por lo que hereda cualquier limitación del modelo base de Cohere Labs.

## Enlaces

- Hugging Face: https://huggingface.co/anusoft/konjac-nano-full-4-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión de referencia Q8: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/79acae34e5ca9a7f6c21615788db8fd67305423e/q8
