# abdell1999/neutts-mini-1-simpletts

## Resumen

NeuTTS Mini 1 (copia para Simple TTS) es una réplica no modificada del modelo de síntesis de voz neuphonic/neutts-mini-1, publicada por el usuario abdell1999 para que la extensión de navegador Simple TTS pueda descargar sus pesos cuantizados en formato GGUF. El repositorio contiene dos ficheros (backbone y decoder) en cuantización q8_0, con un total de 37.043.409 parámetros y un tamaño aproximado de 0,1 GB, lo que lo convierte en un TTS ligero apto para ejecución local en cliente.

El modelo original está desarrollado por Neuphonic y se distribuye bajo la NeuTTS Open License 1.1, que permite uso comercial solo por debajo de un millón de dólares de ingresos anuales. Esta copia declara soporte únicamente para español (`es`) y no aporta cambios respecto a la revisión 63e0677cc343cc022d7ed74c61530c768868de39 del repositorio original. Es relevante ahora porque facilita el despliegue en navegador de voces neuronales de baja latencia sin depender de APIs en la nube, aunque cualquier uso serio debería apuntar al repositorio oficial de Neuphonic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone + decoder; el autor no detalla la arquitectura interna, aunque la licencia indica partes procedentes de Qwen3-TTS) |
| Parametros totales | 37.043.409 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | es |
| Licencia | neutts-open-license-1.1 (NeuTTS Open License 1.1, Neuphonic Limited) |
| Formato de pesos | GGUF (dos ficheros: neutts-backbone-q8_0.gguf y neutts-decoder-q8_0.gguf) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo original. Lo único documentado es que se trata de un sistema de text-to-speech dividido en dos componentes (backbone y decoder) y que partes de los ficheros provienen de Qwen3-TTS bajo licencia Apache 2.0, según se indica en NOTICE.md. El modelo base es neuphonic/neutts-mini-1 y esta copia corresponde a la revisión 63e0677cc343cc022d7ed74c61530c768868de39 sin modificaciones.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas. Para obtener esa información habría que consultar el repositorio oficial de Neuphonic.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto plano, con salida de audio.
- Soporte de idioma español (`es`) declarado en los metadatos.
- Modelo dividido en backbone y decoder, con pesos cuantizados q8_0 en GGUF para inferencia local.
- Integración prevista con la extensión de navegador Simple TTS (voces opcionales NeuTTS).
- Tool calling y function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible (el modelo es exclusivamente TTS).
- Capacidades multilingües: no; solo se declara español.
- Modo pensamiento o etiquetas think: no disponible.
- Visión o audio de entrada: no disponible.

## Casos de uso

- Lectura de artículos en el navegador: la extensión Simple TTS descarga estos GGUF y sintetiza en cliente el texto de la página, evitando latencia de red y dependencia de APIs externas.
- Accesibilidad web: conversión de contenido textual (noticias, documentación) a audio para usuarios con discapacidad visual, ejecutándose localmente en el equipo del usuario.
- Asistentes de voz offline en aplicaciones de escritorio: el tamaño de 0,1 GB en q8_0 permite embeber el modelo en aplicaciones de escritorio en español con requisitos modestos de memoria.
- Prototipado de interfaces conversacionales en español: pruebas de lectura de notificaciones, confirmaciones y mensajes del sistema en un entorno de desarrollo sin coste de API.
- Sistemas de lectura de documentos internos: aplicaciones corporativas que leen informes o correos en español en entornos con requisitos de privacidad, ya que la síntesis ocurre en local.
- Integración en pipelines de generación de audio para contenido educativo: narración de lecciones o guiones breves en español donde el coste por carácter de servicios en la nube no es viable.
- Evaluación de cuantización GGUF para TTS: comparar la calidad q8_0 frente a los pesos originales del repositorio de Neuphonic antes de adoptar una solución en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 37 millones de parámetros en q8_0 y un tamaño de repo de 0,1 GB, la inferencia cabe holgadamente en menos de 1 GB de memoria; la cifra exacta de VRAM no está documentada.
- GPU recomendadas: no disponible; por tamaño, el modelo no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, y también en CPU mediante llama.cpp o backends GGUF compatibles.
- Opciones de despliegue: el formato GGUF sugiere llama.cpp; la documentación no detalla soporte explícito de vLLM, Ollama o TGI para este TTS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| abdell1999/neutts-mini-1-simpletts (este) | 37.043.409 | no disponible | NeuTTS Open License 1.1 | Hugging Face, copia no oficial | Copia sin modificar de neuphonic/neutts-mini-1, solo GGUF q8_0, solo español |
| neuphonic/neutts-mini-1 | 37.043.409 (metadatos de la copia) | no disponible | NeuTTS Open License 1.1 | Hugging Face, repositorio oficial | Repositorio de referencia; no se detallan aquí sus formatos de pesos |
| Qwen3-TTS (componente parcial) | no disponible | no disponible | Apache 2.0 | no disponible | Partes de los ficheros proceden de este modelo según NOTICE.md |

No se identifican en la información disponible otros modelos comparables en la misma categoría (TTS ligero en español) con datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Esta copia no es oficial de Neuphonic; el autor indica explícitamente que para cualquier uso distinto de la extensión Simple TTS debe acudirse al repositorio original.
- Licencia NeuTTS Open License 1.1: el uso comercial está limitado a ingresos anuales inferiores a un millón de dólares estadounidenses; por encima de ese umbral se requiere licencia adicional.
- Partes de los ficheros provienen de Qwen3-TTS bajo Apache 2.0, por lo que aplican también las obligaciones de atribución descritas en NOTICE.md.
- Solo se declara soporte de español; no se documentan otros idiomas.
- Cero descargas y cero likes en el repositorio en el momento de la ficha: no hay evidencia pública de uso ni de validación por terceros.
- No se documentan sesgos, calidad de voz, naturalidad prosódica ni riesgo de alucinación (en TTS, artefactos o pronunciaciones incorrectas).
- Al ser una réplica de dos ficheros GGUF concretos, cualquier actualización del modelo original no se refleja automáticamente en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/abdell1999/neutts-mini-1-simpletts
- Modelo base oficial: https://huggingface.co/neuphonic/neutts-mini-1
- Extensión Simple TTS: https://simpletts.abdell.dev/
- Licencia NeuTTS Open License 1.1: https://huggingface.co/abdell1999/neutts-mini-1-simpletts/blob/main/LICENSE
- Aviso de atribución Qwen3-TTS (Apache 2.0): https://huggingface.co/abdell1999/neutts-mini-1-simpletts/blob/main/NOTICE.md
- Revisión original de referencia: 63e0677cc343cc022d7ed74c61530c768868de39 (repositorio neuphonic/neutts-mini-1)
