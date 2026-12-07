# ampixa/audio8-nepali-dpo-onnx

## Resumen

audio8-nepali-dpo-onnx es un modelo de síntesis de voz (text-to-speech) en nepalí, publicado por el usuario ampixa como una conversión a ONNX de un ajuste fino del modelo base Audio8/Audio8-TTS-Preview-0.1b. El modelo está orientado a la generación de audio hablado en nepalí y conserva la capacidad de clonación de voz, según las etiquetas declaradas en el repositorio. Su empaquetado en formato ONNX con cuantización int8 lo hace apto para inferencia en entornos con recursos limitados mediante onnxruntime.

El modelo deriva de un checkpoint de aproximadamente 0,1 mil millones de parámetros (según el nombre del modelo base) y ha sido sometido a un proceso de DPO (optimización por preferencias directas) antes de su conversión a ONNX. El repositorio ocupa 0,9 GB, lo que refleja el peso de los artefactos cuantizados y de los ficheros auxiliares necesarios para la inferencia. La licencia es la audio8-community-license-v1.0, una licencia comunitaria propia que conviene revisar antes de cualquier uso comercial.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: TTS en nepalí con clonación de voz y despliegue ligero. No obstante, la documentación pública es mínima y el autor mantiene la documentación completa de forma privada, por lo que muchos detalles técnicos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de TTS Audio8, familia arktts) |
| Parametros totales | aproximadamente 0,1 mil millones (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | nepalí (ne) |
| Licencia | audio8-community-license-v1.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo base Audio8/Audio8-TTS-Preview-0.1b. Las etiquetas del repositorio indican la familia arktts, propia de sistemas de TTS, y la presencia de capacidades de clonación de voz. El nombre del modelo sugiere un tamaño de aproximadamente 0,1 mil millones de parámetros, coherente con un modelo de síntesis de voz compacto orientado a despliegue en producción.

El proceso de entrenamiento declarado incluye una fase de DPO (optimización por preferencias directas) sobre el modelo base, lo que indica un ajuste alineado con preferencias de calidad de audio. Posteriormente, el modelo se convirtió a ONNX y se cuantizó a int8 para reducir el tamaño y acelerar la inferencia. No se dispone de datos sobre el número de tokens de audio, la composición del corpus nepalí ni los detalles del proceso de alineación, ya que el autor mantiene la documentación de forma privada.

## Capacidades

- Síntesis de voz en nepalí a partir de texto.
- Clonación de voz, según las etiquetas declaradas en el repositorio.
- Inferencia mediante onnxruntime con pesos cuantizados a int8.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni de razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del nepalí.
- No se documentan modos especiales como thinking, visión o audio de entrada.

## Casos de uso

- Lectura de contenidos en nepalí: el modelo puede convertir artículos, noticias o documentación a audio para aplicaciones de accesibilidad y consumo de contenido en nepalí, aprovechando su especialización monolingüe.
- Asistentes de voz locales: integración en aplicaciones de escritorio o móviles que necesiten respuestas habladas en nepalí sin depender de servicios en la nube, gracias al formato ONNX int8 y a su tamaño reducido.
- Audiolibros y narración: generación de narraciones en nepalí para catálogos de libros o material educativo, con la posibilidad de clonar voces concretas si se dispone de muestras autorizadas.
- Atención al cliente automatizada: respuestas de voz pregrabadas o dinámicas en nepalí dentro de sistemas de IVR o chatbots telefónicos, donde el despliegue ligero en onnxruntime simplifica la integración.
- Aprendizaje de idiomas: generación de ejemplos de pronunciación en nepalí para aplicaciones de estudio, usando la clonación de voz para ofrecer distintas voces de referencia.
- Localización de productos: doblaje de contenidos de vídeo o audio al nepalí para mercados locales, con revisión humana de la calidad y de los derechos de las voces clonadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos int8 y un modelo de aproximadamente 0,1 mil millones de parámetros, el consumo debería ser bajo, aunque no se aportan cifras verificadas.
- GPU recomendadas: no disponible; por el tamaño del repositorio (0,9 GB) es plausible su ejecución en GPU consumer, pero no se confirma.
- Compatibilidad con GPU consumer: no confirmada oficialmente; el formato ONNX int8 sugiere que podría ejecutarse en hardware modesto.
- Opciones de despliegue: onnxruntime (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son habituales para TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con otros modelos de TTS en nepalí. El modelo base Audio8/Audio8-TTS-Preview-0.1b es la referencia más directa, pero no se han publicado datos comparativos de rendimiento, contexto ni licencia en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| audio8-nepali-dpo-onnx | aprox. 0,1 mil millones | no disponible | audio8-community-license-v1.0 | ONNX int8 | nepalí |
| Audio8/Audio8-TTS-Preview-0.1b | aprox. 0,1 mil millones | no disponible | no disponible | no disponible | no disponible |
| Alternativas de TTS en nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación pública mínima: el autor mantiene la documentación de forma privada, lo que dificulta evaluar el modelo en profundidad.
- Sesgos conocidos: no se documentan, pero un modelo entrenado principalmente con un corpus nepalí puede presentar sesgos de género, dialecto o registro.
- Riesgo de alucinación: en TTS, el riesgo se traduce en pronunciaciones incorrectas, entonación anómala o artefactos de audio, especialmente con texto fuera del dominio de entrenamiento.
- Limitación de idioma: solo se declara nepalí; no se garantiza un comportamiento correcto con texto en otros idiomas o con mezcla de lenguas.
- Clonación de voz: requiere consentimiento explícito de la persona cuya voz se clone y cumplimiento de la normativa aplicable sobre suplantación de identidad y protección de datos.
- Licencia: la audio8-community-license-v1.0 es una licencia comunitaria propia; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Producción: no se aportan métricas de latencia, throughput ni calidad objetiva (MOS), por lo que la validación corre a cargo del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/audio8-nepali-dpo-onnx
- Modelo base: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b
- Licencia (referenciada en el repositorio): LICENSE dentro del repositorio del modelo
- onnxruntime: https://onnxruntime.ai/
