# eigami/kokoro-82m-onnx-w8

## Resumen

Kokoro-82M ONNX W8 es una versión cuantizada a 8 bits del modelo de síntesis de voz Kokoro-82M v1.0 de hexgrad, exportada a ONNX por eigami para su uso en el editor de vídeo Eigami. El modelo original es un sistema text-to-speech (TTS) de 82 millones de parámetros con licencia Apache-2.0, y esta variante mantiene exactamente las mismas entradas, salidas y voces que el original, pero reduce el tamaño de los pesos a la cuarta parte (87 MB frente a los aproximadamente 327 MB del modelo original en fp32).

La cuantización se aplica únicamente a los pesos: cada grupo de 32 valores se almacena en 8 bits con una escala de 16 bits, y ONNX Runtime reconstruye los valores en punto flotante de 32 bits una sola vez durante la carga. Toda la inferencia se ejecuta después en 32 bits, por lo que la velocidad es equivalente a la del modelo original sin pérdida de calidad atribuible a la cuantización. La exportación base de onnx-community incluye timestamps por cada sonido, lo que permite alinear la duración de cada fragmento de audio.

Este modelo es relevante porque demuestra que es posible desplegar TTS de calidad en entornos con recursos muy limitados (87 MB de pesos) manteniendo la fidelidad del modelo original, lo que facilita su integración en aplicaciones de escritorio, editores de vídeo o pipelines locales sin GPU dedicada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en el original Kokoro-82M; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 82 millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits con escala de 16 bits por cada grupo de 32 valores; inferencia en 32 bits |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo.onnx, revision dd4401a9add81ac692d20e240d22ec9dda82cc29) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo original Kokoro-82M en la información proporcionada. Lo que sí se indica es que esta variante es una exportación ONNX del modelo Kokoro-82M v1.0 de hexgrad, realizada por onnx-community con soporte de timestamps (duración de cada sonido), y posteriormente cuantizada a 8 bits por eigami.

El entrenamiento no fue modificado: el autor indica explícitamente que "nada fue entrenado de nuevo" y que las entradas y salidas son las del original. La única transformación es la cuantización de pesos: cada grupo de 32 pesos se almacena en 8 bits con una escala de 16 bits, y la primera operación del modelo los convierte de nuevo a 32 bits al cargarse, ejecutándose toda la inferencia en 32 bits. El modelo original fue entrenado con audio bajo licencia Creative Commons Attribution, incluyendo Koniwa (CC BY 3.0) y SIWIS (CC BY 4.0), según la atribución que pide la model card original.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Generación de timestamps por cada sonido, lo que permite conocer la duración de cada fragmento de audio.
- Voces originales de Kokoro-82M v1.0 (las mismas que en eigami/Kokoro-82M-ONNX).
- Ejecución en ONNX Runtime con carga única de la cuantización y cómputo en 32 bits.
- Verificación de integridad del archivo mediante SHA-256 en el editor Eigami (comprobación previa al uso).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; el modelo es exclusivamente TTS.

## Casos de uso

- Edición de vídeo con narración automática: el modelo se integra en el editor Eigami, que verifica el SHA-256 del archivo antes de usarlo y genera pistas de voz a partir de guiones de texto, con timestamps para sincronizar cada fragmento con la línea de tiempo.
- Locución de contenido en local sin GPU: con 87 MB de pesos y ejecución en ONNX Runtime, puede ejecutarse en CPU en equipos de escritorio o portátiles modestos, útil para generar audiolibros o narraciones de forma offline.
- Accesibilidad web y aplicaciones de lectura: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad, aprovechando el tamaño reducido para incluirlo en aplicaciones de escritorio.
- Generación de voz para prototipos y demos: al mantener las voces y salidas del modelo original, sirve para validar productos de voz sin necesidad de desplegar el modelo completo en fp32.
- Pipelines de contenido automatizado: integración en scripts que generan audio para vídeos cortos, pódcast o publicaciones, donde el bajo tamaño del modelo reduce el coste de almacenamiento y distribución.
- Sistemas embebidos o de borde: el formato ONNX y el tamaño de 87 MB permiten desplegar TTS en dispositivos con memoria limitada, siempre que exista un runtime de ONNX Runtime disponible.
- Generación de audio con control de duración: los timestamps por sonido permiten ajustar la sincronización de la locución con subtítulos o animaciones en aplicaciones de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa 87 MB en disco y se ejecuta en 32 bits tras la carga, por lo que la memoria necesaria es reducida y compatible con CPU.
- GPU recomendadas: no se especifican; al ser un modelo de 82M de parámetros en ONNX Runtime, es viable en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (87 MB de pesos), aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput estimados: el autor afirma que la velocidad es "la del original" ("at the original's speed"), sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M ONNX W8 (este) | 82M | no disponible | mismo que el original segun el autor | Apache-2.0 | Hugging Face (eigami/kokoro-82m-onnx-w8) |
| Kokoro-82M v1.0 (hexgrad) | 82M | no disponible | referencia original | Apache-2.0 | Hugging Face (hexgrad/Kokoro-82M) |
| Kokoro-82M v1.0 ONNX timestamped (onnx-community) | 82M | no disponible | exportación ONNX sin cuantizar | Apache-2.0 (segun el modelo base) | Hugging Face (onnx-community/Kokoro-82M-v1.0-ONNX-timestamped) |
| Kokoro-82M ONNX (eigami) | 82M | no disponible | version con las voces originales | Apache-2.0 | Hugging Face (eigami/Kokoro-82M-ONNX) |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes; la única diferencia documentada es el tamaño (87 MB en la versión W8 frente al modelo original en fp32) y la cuantización de pesos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo TTS, puede heredar sesgos de los datos de audio de entrenamiento del modelo original.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la síntesis de voz puede producir pronunciaciones incorrectas o artefactos en textos fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles en la información; no se especifica la longitud máxima de texto de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card original exige atribución a los datos con licencia CC BY (Koniwa, CC BY 3.0; SIWIS, CC BY 4.0), por lo que conviene conservar esas atribuciones en productos derivados.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes y fue creado recientemente (17 de diciembre de 2026); no hay evidencia de uso en producción ni de validación independiente de la calidad de la cuantización.
- La cuantización se aplica solo a los pesos y la inferencia se hace en 32 bits, por lo que no se espera degradación de calidad, pero no se aportan métricas objetivas (MOS, WER) que lo confirmen.
- El modelo está pensado para el editor Eigami y verifica el SHA-256 del archivo; otros usos deben gestionar esa verificación por su cuenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eigami/kokoro-82m-onnx-w8
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación ONNX con timestamps: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped
- Versión ONNX con voces originales de eigami: https://huggingface.co/eigami/Kokoro-82M-ONNX
- Koniwa (datos de audio, CC BY 3.0): https://github.com/koniwa/koniwa
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- SIWIS (datos de audio, CC BY 4.0): https://datashare.ed.ac.uk/handle/10283/2353
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
