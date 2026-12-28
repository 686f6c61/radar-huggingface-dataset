# mikwiseman/openramble-second-ear-russian

## Resumen

OpenRamble Russian es una cuantización GGUF del modelo de reconocimiento de voz GigaAM Multilingual v2 (desarrollado por Giga / ai-sage), adaptada por mikwiseman para el motor OpenRamble. Su función concreta es actuar como "segunda escucha" en un flujo de dictado en ruso: relee la transcripción inicial y corrige las palabras que el primer modelo no reconoce con seguridad. También incorpora una capacidad de ASR dirigido a un hablante concreto (target-speaker ASR) en entornos ruidosos.

El modelo cuenta con 778.633.639 parámetros y se distribuye en formato GGUF cuantizado a 8 bits (`Q8_0`), con un tamaño de repositorio de 0,9 GB. Está pensado para ejecutarse localmente en Apple silicon con al menos 16 GB de memoria dentro de la aplicación Ramble para Mac, de modo que ningún audio abandona el dispositivo.

Es relevante ahora porque demuestra un patrón de reutilización práctica de un modelo ASR abierto multilingüe, reducido y encapsulado para una aplicación de escritorio con requisitos de privacidad, aunque su uso queda muy restringido al ecosistema propio de OpenRamble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento de voz; arquitectura concreta no indicada en la información disponible) |
| Parametros totales | 778.633.639 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (pesos grandes redondeados a 8 bits) |
| Idiomas soportados | Ruso (ru); el modelo original soporta más idiomas, pero esta adaptación se usa solo para ruso |
| Licencia | MIT |
| Formato de pesos | GGUF (`second-ear-Q8_0.gguf`); fichero adicional propio `lesson.orearlk` para la selección de voz |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna en la información proporcionada. Se sabe que deriva de GigaAM Multilingual v2 (ai-sage) y que la adaptación consiste en reducir el tamaño del modelo y convertirlo al formato del motor OpenRamble; según el autor, los pesos no se entrenaron adicionalmente (no hubo fine-tuning sobre los pesos principales).

La capability de seguimiento de voz se añade mediante el fichero `lesson.orearlk`, un formato propietario de OpenRamble. El autor indica que los datos usados para entrenar esta adición incluyen colecciones de voz (YODAS-Granary, LibriSpeech, AMI, Mozilla Common Voice 22) y datos de ruido y reverberación (RealMAN, BUT ReverbDB, SONYC-UST, CHiME-3, FSD50K, MUSAN, OpenSLR 28). No se indica número de tokens ni detalles de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso.
- Revisión y corrección de transcripciones: relee una transcripción inicial y corrige palabras con baja confianza.
- ASR dirigido a un hablante concreto (target-speaker ASR) mediante el fichero `lesson.orearlk`, útil en salas ruidosas para seguir una única voz.
- Ejecución local sin envío de audio a la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a ruso en esta adaptación.

## Casos de uso

- Dictado en ruso en Mac: el modelo actúa como segunda pasada sobre la transcripción de Ramble para corregir errores, aprovechando su función específica de revisión de palabras dudosas.
- Reuniones o entrevistas en salas ruidosas: con `lesson.orearlk` se puede aislar y transcribir la voz de un único participante en lugar de mezclar a todos los hablantes.
- Aplicaciones de privacidad estricta: al ejecutarse en local en Apple silicon, permite transcribir audio sensible sin salir del dispositivo.
- Accesibilidad: dictado por voz en ruso para usuarios con dificultades de escritura, con una capa de corrección que mejora la precisión final.
- Integración en pipelines de transcripción de escritorio: como etapa de post-procesado ASR dentro del motor OpenRamble.
- Prototipado de ASR dirigido a hablante: base para experimentos de separación y seguimiento de voz en entornos con múltiples speakers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: el autor indica que requiere Apple silicon y al menos 16 GB de memoria.
- VRAM estimada: no disponible de forma explícita; el fichero GGUF Q8_0 ocupa 854.955.648 bytes (unos 855 MB), por lo que la huella de inferencia debe ser del orden de ese peso más el overhead del motor.
- GPU recomendadas: no disponible; orientado a Apple silicon.
- ¿Cabe en GPU de consumo? No hay datos suficientes; por tamaño de pesos (≈0,85 GB en Q8_0) es plausible en GPUs de consumo, pero no está confirmado en la información.
- Opciones de despliegue: motor propio de OpenRamble (repositorio en GitHub); compatible con el formato GGUF, aunque el fichero `lesson.orearlk` es propietario y no lo leen otros programas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRamble Russian (este modelo) | 778.633.639 | no disponible | sin benchmarks publicados | MIT | GGUF en Hugging Face |
| GigaAM Multilingual v2 (base) | no disponible | no disponible | no disponible en la información | MIT (según el modelo derivado) | Hugging Face (`ai-sage/GigaAM-Multilingual-v2`) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se usa para ruso en Ramble, aunque el modelo original conozca más idiomas.
- Sin voz a seguir, transcribe a todos los hablantes que oye, no solo a uno.
- El fichero `lesson.orearlk` tiene formato propietario: otras aplicaciones no pueden usarlo.
- No se han publicado benchmarks; el rendimiento real no está verificado de forma independiente.
- Riesgo de alucinación y sesgos: no disponible de forma específica; como todo ASR, puede producir transcripciones erróneas en audio ruidoso o con acentos.
- Restricciones de licencia: MIT, uso comercial permitido con atribución (Copyright (c) 2026 Giga; cambios de WaiWai, LLC, 2026).
- Dependencia de la aplicación Ramble 0.72 o superior y de Apple silicon con 16 GB de memoria para el flujo previsto.

## Enlaces

- Hugging Face: https://huggingface.co/mikwiseman/openramble-second-ear-russian
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Motor OpenRamble (GitHub): https://github.com/mikwiseman/openramble/tree/main/engine
- Aplicación Ramble: https://ramble.is
