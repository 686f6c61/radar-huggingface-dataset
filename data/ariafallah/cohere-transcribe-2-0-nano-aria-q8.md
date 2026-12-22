# ariafallah/cohere-transcribe-2.0-nano-aria-q8

## Resumen

`ariafallah/cohere-transcribe-2.0-nano-aria-q8` es una conversión comunitaria a 8 bits del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario ariafallah. El modelo está empaquetado en el formato propietario ASTT v1 (extensión `.astt`) para el motor de voz de Aria y la aplicación Prompt para macOS, y permite transcripción de voz completamente offline en local. El repositorio ocupa 0,5 GB e incluye el tokenizador y las cabezas de alineación necesarias para generar marcas de tiempo a nivel de palabra.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un reentrenamiento, sino una cuantización simétrica de 8 bits por fila de las matrices de pesos del checkpoint original, con las capas de normalización por lotes plegadas en las convoluciones depthwise y las sumas de fila almacenadas para la inferencia. El modelo no recibió entrenamiento adicional, por lo que sus capacidades y su rendimiento deben considerarse equivalentes a los del modelo base, con la degradación propia de la cuantización.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial siempre que se respeten los términos de la licencia del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla del checkpoint CohereLabs/cohere-transcribe-2.0-nano; incluye convoluciones depthwise) |
| Parametros totales | no disponible (el repositorio pesa 0,5 GB; el archivo `.astt` ocupa 468 MB en int8) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio; no se especifica ventana de audio máxima) |
| Tipos de cuantizacion | int8 simétrico por fila (per-row) en matrices de pesos; normalización por lotes plegada en convoluciones depthwise |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ASTT v1 (`.astt`), formato propietario del motor de voz de Aria; incluye tokenizador y cabezas de alineación |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada: la model card de esta conversión remite a la del modelo base `CohereLabs/cohere-transcribe-2.0-nano` para la descripción de arquitectura, evaluación y limitaciones. Lo único documentado es que el checkpoint original contiene convoluciones depthwise con normalización por lotes, que en esta conversión se pliega dentro de dichas convoluciones para simplificar la inferencia.

El proceso de conversión consistió en cuantización simétrica de 8 bits por fila de las matrices de pesos, almacenamiento de las sumas de fila para acelerar la inferencia y empaquetado en ASTT v1 junto con el tokenizador y las cabezas de alineación para marcas de tiempo por palabra. El modelo no recibió entrenamiento adicional ni ajuste fino; no se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra mediante las cabezas de alineación incluidas en el paquete.
- Inferencia completamente offline en local a través del motor de voz de Aria y la aplicación Prompt para macOS.
- Ejecución en formato cuantizado int8, con menor huella de memoria que el checkpoint original.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la propia tarea ASR, ni modo de razonamiento extendido.
- No se documenta detección de idioma automática ni diarización de hablantes.

## Casos de uso

- Transcripción offline en macOS: el modelo se carga en Prompt desde `~/Library/Application Support/Prompt/models/` y permite dictar o transcribir audio sin conexión, lo que resulta adecuado para entornos con requisitos de privacidad o sin acceso a red.
- Subtitulado y edición de vídeo: las marcas de tiempo por palabra permiten alinear subtítulos con el audio en flujos de postproducción, usando las cabezas de alineación incluidas en el paquete.
- Actas y notas de reuniones: la transcripción multilingüe en 14 idiomas cubre reuniones con participantes de distintos países, siempre que el audio se procese localmente con el motor de Aria.
- Búsqueda y indexación de archivos de audio: las transcripciones con timestamps por palabra facilitan la creación de índices buscables sobre grabaciones largas, ya que cada segmento puede referenciarse a un instante concreto.
- Accesibilidad: generación de texto a partir de voz para personas con dificultades auditivas o para convertir notas de voz en texto editable, con la ventaja de que el modelo funciona sin conexión.
- Dictado en aplicaciones de escritorio: integración en Prompt para Mac como motor de dictado en los 14 idiomas soportados, con un archivo de 468 MB que se carga en el formato ASTT v1.
- Verificación de integridad en despliegues: el repositorio incluye `SHA256SUMS`, de modo que un pipeline de distribución puede comprobar la integridad del archivo `.astt` con `shasum -a 256 -c SHA256SUMS` antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación del modelo original están en la model card de `CohereLabs/cohere-transcribe-2.0-nano` y que dichos resultados describen al modelo original, no a esta conversión cuantizada. No se han medido ni publicado métricas de la versión int8 (por ejemplo, WER por idioma o latencia).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo `.astt` ocupa 468 MB en int8 y el repositorio completo 0,5 GB, por lo que la huella de memoria del modelo es del orden de cientos de megabytes, a la que hay que sumar el estado del motor de inferencia y los búferes de audio.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en local en macOS a través de Prompt, sin que se documenten GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si el motor de Aria usa CPU, GPU o Neural Engine.
- Opciones de despliegue: motor de voz de Aria con la aplicación Prompt para macOS (formato ASTT v1). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con formatos GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ariafallah/cohere-transcribe-2.0-nano-aria-q8 | no disponible (468 MB en int8) | no disponible | sin benchmarks publicados para esta conversión | Apache 2.0 | Hugging Face, formato ASTT v1 |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | resultados en su model card (no incluidos aquí) | Apache 2.0 | Hugging Face, checkpoint original |
| Otras alternativas ASR multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el checkpoint original del que deriva: misma licencia, mismos 14 idiomas y mismas capacidades, con cuantización int8 y empaquetado propietario como diferencias. No se dispone de datos para comparar con otros sistemas ASR.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: no está publicada por Cohere ni por Cohere Labs, y el autor no ofrece garantías de soporte.
- La cuantización int8 puede degradar la precisión de la transcripción respecto al checkpoint original; no se han publicado mediciones de esa degradación.
- Los benchmarks y límites documentados en la model card original describen al modelo base, no a esta versión cuantizada.
- El formato ASTT v1 es propietario del motor de Aria: no es directamente cargable en frameworks estándar como transformers, vLLM o llama.cpp sin una conversión adicional.
- El despliegue documentado está restringido a macOS a través de Prompt; no se documentan otros sistemas operativos ni servidores.
- Riesgo de alucinación en ASR: no se documentan tasas de error por idioma ni comportamiento ante audio ruidoso, con acentos marcados o con cambios de idioma dentro de una misma grabación.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la conversión.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y el archivo `LICENSE` del repositorio; el modelo base también es Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ariafallah/cohere-transcribe-2.0-nano-aria-q8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Checkpoint original referenciado: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Aplicación Prompt para Mac: https://arialang.fly.dev/
- Archivo del modelo: https://huggingface.co/ariafallah/cohere-transcribe-2.0-nano-aria-q8/blob/main/cohere-transcribe-2-nano.q8.astt
- Sumas de verificación: https://huggingface.co/ariafallah/cohere-transcribe-2.0-nano-aria-q8/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/ariafallah/cohere-transcribe-2.0-nano-aria-q8/blob/main/LICENSE
