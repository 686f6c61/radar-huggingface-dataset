# mimshavandi/erzala-singing

## Resumen

Erzala-singing es una conversión para dispositivos locales (on-device) del modelo SoulX-Singer de Soul AI Lab, orientada a la síntesis de voz cantada (singing voice synthesis). El autor, mimshavandi, publica los pesos convertidos a Core ML y ONNX para que la aplicación Erzala (iOS) pueda hacer cantar canciones al iPhone con la voz del propio usuario sin conexión a la nube. La arquitectura subyacente es un modelo generativo de síntesis de audio basado en flow matching, con un estimador acústico, un frontend de notas y fonemas y un vocoder Vocos.

El repositorio no aporta pesos nuevos ni reentrenamiento: se trata exclusivamente de una conversión de formatos. El estimador acústico se ha compilado a Core ML en fp16 con formas fijas (1.100 frames, batch 2 para classifier-free guidance), mientras que el frontend y el vocoder se han exportado a ONNX con cuantización int8. El repositorio ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo original.

Su relevancia radica en que demuestra un flujo real de despliegue de un modelo de síntesis vocal generativa en hardware móvil, con cuantización agresiva y troceado de pesos para descarga progresiva. Es, por tanto, más interesante como referencia de ingeniería de despliegue que como modelo base para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador acustico de flow matching (SoulX-Singer) + frontend de notas/fonemas + vocoder Vocos |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 1.100 frames en el estimador Core ML |
| Tipos de cuantizacion | fp16 (estimador Core ML), int8 (frontend y vocoder ONNX) |
| Idiomas soportados | Ingles (pronunciacion via CMU Pronouncing Dictionary); no se indica soporte de otros idiomas |
| Licencia | Apache 2.0 (SoulX-Singer); CMU Pronouncing Dictionary bajo licencia BSD-style |
| Formato de pesos | Core ML (`estimator.mlmodelc`, `weight.bin` troceado en partes de 64 MB), ONNX (`frontend.int8.onnx`, `vocoder.int8.onnx`, `melspec.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente, SoulX-Singer de Soul AI Lab, es un sistema de síntesis de voz cantada que combina un frontend de procesamiento de notas y fonemas con un estimador acústico entrenado mediante flow matching, seguido de un vocoder Vocos que convierte la representación mel en audio. El frontend recibe texto y estructura musical (notas, duraciones) y produce las condiciones para el estimador; este genera la representación acústica que el vocoder transforma en forma de onda.

En esta conversión no hay entrenamiento ni ajuste fino: los pesos son los originales de Soul AI Lab y solo se han cambiado los formatos. El estimador se ha compilado a Core ML con precisión fp16 y formas de entrada fijas (1.100 frames, batch 2 para classifier-free guidance), lo que implica que la longitud de generación está acotada por diseño. El frontend y el vocoder se han exportado a ONNX con pesos cuantizados a int8 para reducir el tamaño y acelerar la inferencia en el dispositivo. El fichero `weight.bin` del estimador se distribuye partido en bloques de 64 MB que la aplicación une tras la descarga. La pronunciación en inglés se resuelve mediante el diccionario CMU.

## Capacidades

- Síntesis de voz cantada (singing voice synthesis) a partir de texto y estructura musical.
- Conversión de voz: el sistema está pensado para que la app Erzala haga cantar canciones con la voz del usuario, usando una muestra de voz como referencia (extractor de mel-espectrograma incluido).
- Generación de audio en formato texto-a-audio (pipeline `text-to-audio`).
- Ejecución completamente local en el dispositivo (on-device), sin dependencia de servidores.
- Soporte de pronunciación en inglés mediante CMU Pronouncing Dictionary.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Aplicaciones móviles de karaoke o covers con la voz del usuario: la app Erzala integra el estimador Core ML y el vocoder ONNX para generar la pista cantada en el propio iPhone, sin subir la voz a la nube, lo que reduce latencia y evita problemas de privacidad.
- Privacidad y cumplimiento normativo: al ejecutarse on-device con pesos cuantizados, el modelo permite procesar muestras de voz biométrica sin salir del dispositivo, útil en aplicaciones sujetas a RGPD o normativas similares.
- Prototipado de pipelines de síntesis vocal generativa: los ficheros ONNX (frontend, vocoder y extractor de mel) permiten experimentar con la parte no-Core ML en entornos de escritorio o servidor antes de portar a móvil.
- Referencia de conversión y cuantización: el repositorio sirve como ejemplo práctico de cómo llevar un modelo de flow matching a Core ML fp16 con formas fijas y a ONNX int8, incluyendo el troceado de pesos para descarga progresiva.
- Generación de contenido musical en apps de creación: integrado en herramientas de edición de audio móvil para producir voces cantadas de referencia o demos rápidas.
- Evaluación de calidad de vocoder Vocos en int8: útil para medir la degradación perceptual introducida por la cuantización int8 en un vocoder neuronal antes de adoptarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 1,2 GB; el estimador Core ML en fp16 y los ONNX int8 están diseñados para caber en memoria de un iPhone moderno, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible para servidor; el formato Core ML está orientado a la Neural Engine y GPU de Apple (iPhone, iPad, Mac con chip Apple Silicon).
- Cabe en GPU consumer: sí, en el ecosistema Apple; para GPUs NVIDIA/AMD habría que usar los ONNX o partir del modelo original SoulX-Singer.
- Opciones de despliegue: Core ML (estimador), ONNX Runtime (frontend, vocoder, melspec), y el repositorio original SoulX-Singer para otros entornos.
- Latencia y throughput: no disponibles; el diseño con formas fijas de 1.100 frames sugiere una latencia acotada y predecible, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Erzala-singing (esta ficha) | No disponible | 1.100 frames fijos | Apache 2.0 | Hugging Face, Core ML + ONNX | Conversion on-device de SoulX-Singer |
| SoulX-Singer (original) | No disponible | No disponible | Apache 2.0 | Hugging Face (Soul-AILab) | Modelo base; recomendado para uso fuera de la app Erzala |
| Otros sistemas de singing voice synthesis | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo original, ya que no se han proporcionado datos de benchmarks ni de otros sistemas de síntesis vocal cantada en la información disponible.

## Limitaciones y advertencias

- Es una conversión de formatos, no un modelo nuevo: cualquier limitación de SoulX-Singer se hereda íntegramente.
- El estimador Core ML tiene formas de entrada fijas (1.100 frames, batch 2), lo que restringe la duración máxima de audio generable y complica su reutilización fuera de la app Erzala.
- El repositorio está diseñado para el formato de entrada fijo de la app Erzala; el propio autor recomienda partir del repositorio original de SoulX-Singer para otros usos.
- Soporte de idiomas limitado al inglés (CMU Pronouncing Dictionary); no se documenta síntesis en castellano ni en otros idiomas.
- La cuantización int8 del frontend y del vocoder puede introducir degradación perceptual en la calidad del audio; no se publican métricas al respecto.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluaciones de fidelidad de la voz clonada.
- Licencia Apache 2.0 permite uso comercial, pero el diccionario CMU tiene licencia BSD-style con sus propias condiciones de atribución.
- No se especifican requisitos mínimos de dispositivo (modelo de iPhone, versión de iOS) para ejecutar el estimador Core ML.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mimshavandi/erzala-singing
- Modelo base SoulX-Singer: https://huggingface.co/Soul-AILab/SoulX-Singer
- CMU Pronouncing Dictionary: no se proporciona enlace en la información disponible.
