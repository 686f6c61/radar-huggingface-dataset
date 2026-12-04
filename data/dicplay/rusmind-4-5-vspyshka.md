# DICPlay/RusMind-4.5-Vspyshka

## Resumen

RusMind 4.5 · Vspyshka es un ajuste fino (finetune) del modelo google/gemma-4-E4B-it desarrollado por DICPlay, orientado a tareas conversacionales en ruso e ingles y disenado para ejecutarse en dispositivo (on-device) sin conexion a internet. Se distribuye en formato GGUF para su uso con llama.cpp, LM Studio, Ollama y PocketPal, y su principal propuesta de valor es un conocimiento profundo de la historia, cultura, leyes y regiones de Rusia, junto con una mejora en la correccion ortografica y de puntuacion en ruso.

El modelo cuenta con aproximadamente 7.518 millones de parametros y se publica como version preliminar de la generacion 4.5, que el propio autor recomienda sustituir por la version 4.7. Segun la model card, la version 4.7 obtiene un 0,191 en el benchmark independiente MERA v2, lo que la situa como segunda mejor modelo de menos de 10.000 millones de parametros por detras de RusMind Sokol 4.7. Es relevante para desarrolladores que necesiten un asistente local en ruso con requisitos de hardware moderados y funcionamiento offline.

La licencia es propietaria (rusmind-license), lo que condiciona el uso comercial y requiere contacto con el autor para licencias de organizacion. El repositorio ocupa 15,1 GB e incluye unicamente el archivo en precision completa BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (finetune de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico archivo publicado); compatible con cuantizacion adicional via llama.cpp |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (propietaria, etiquetada como "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E4B-it ni del proceso de ajuste fino aplicado por DICPlay. Se trata de un finetune sobre un modelo base de Google, por lo que hereda la arquitectura transformer de dicho modelo, aunque no se especifican en la documentacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones declaradas por el autor se centran en el conocimiento cultural e idiomatico: comprension de refranes y dichos, humor, juegos de palabras, caracteres y particularidades regionales de Rusia, ademas de una mejora en la puntuacion y correccion ortografica. Tambien se menciona un mejor desempeno con documentos largos e instrucciones de multiples pasos, aunque sin cifras concretas sobre la ventana de contexto.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento y explicaciones paso a paso para tareas educativas.
- Asistencia en programacion y generacion de codigo.
- Correccion ortografica y de puntuacion en ruso (0,719 en la metrica de ortografia y puntuacion de MERA v2 segun la model card de la version 4.7).
- Comprension de cultura, historia, leyes, regiones y pueblos de Rusia.
- Seguimiento de instrucciones complejas y de multiples pasos.
- Llamada a herramientas (tool calling), segun la model card.
- Funcionamiento offline y on-device, sin conexion a internet.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente educativo offline: el modelo puede explicar conceptos de historia, literatura o cultura rusa a estudiantes sin conexion, gracias a su entrenamiento orientado a contenidos regionales y a su ejecucion local.
- Correccion y edicion de textos en ruso: util para revisar ortografia, puntuacion y estilo en documentos, aprovechando la mejora declarada en esta area.
- Atencion al cliente en ruso: puede gestionar conversaciones multi-turno en entornos con requisitos de privacidad, ya que se ejecuta en dispositivo sin enviar datos a la nube.
- Asistencia a la programacion en local: generacion y explicacion de codigo en un entorno de desarrollo sin conexion, integrable mediante llama.cpp o LM Studio.
- Herramientas de escritorio y moviles con privacidad estricta: aplicaciones que necesitan un asistente integrado en el dispositivo en telefonos de gama alta o portatiles, sin dependencia de API externas.
- Procesamiento de documentos largos e instrucciones multi-paso: el autor declara mejoras en el manejo de documentos extensos y tareas encadenadas, adecuado para resumenes y extraccion de informacion en ruso.
- Automatizacion con llamada a herramientas: integracion en flujos que requieren function calling en un modelo local, por ejemplo asistentes que consultan datos locales.

## Benchmarks y rendimiento

La model card de esta version (4.5) no publica resultados de benchmarks propios. Los datos que aparecen corresponden a la version posterior 4.7 y se recogen a continuacion como referencia, no como resultados de este modelo.

| Benchmark MERA v2 (referencia version 4.7) | RusMind Vspyshka 4.7 (7,5 mM) | Qwen3.5-9B (9 mM) | Gemma 4 E4B (8 mM) | RuadaptQwen3-32B (32 mM) | Zero-Mistral (24 mM) | T-lite (8 mM) |
|---|---|---|---|---|---|---|
| Puntuacion global | 0,191 | 0,186 | 0,170 | 0,163 | 0,160 | 0,130 |

No se han publicado resultados de benchmarks especificos de la version 4.5 en la informacion disponible.

## Requisitos de hardware

- El unico archivo publicado es BF16 de 15,1 GB, por lo que la inferencia en precision completa requiere al menos unos 16 GB de VRAM o memoria unificada.
- GPU recomendadas para BF16: A100, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB); tambien es viable en equipos Apple Silicon con memoria unificada de 16 GB o mas.
- Cabe en GPU de consumo si se cuantiza a 8 o 4 bits mediante llama.cpp, aunque el autor no publica esos archivos directamente; el modelo base de 7,5 mM sugiere que las versiones Q4 cabrian en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, PocketPal y el entorno web rusmind.ru.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5 Vspyshka | 7,5 mM | no disponible | no disponible (4.7: 0,191) | rusmind-license (propietaria) | GGUF en Hugging Face |
| Qwen3.5-9B | 9 mM | no disponible | 0,186 | no disponible | no disponible en la informacion |
| Gemma 4 E4B | 8 mM | no disponible | 0,170 | no disponible | no disponible en la informacion |
| T-lite (T-Bank) | 8 mM | no disponible | 0,130 | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Version preliminar: el propio autor recomienda migrar a RusMind 4.7 Vspyshka, por lo que esta version puede quedar obsoleta y sin soporte.
- Licencia propietaria rusmind-license: el uso comercial requiere licencia de organizacion y contacto directo con el autor; no es una licencia open source.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en datos historicos, legales o regionales donde el modelo puede generar afirmaciones incorrectas con seguridad.
- Cobertura idiomatica limitada a ruso e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no especificada, lo que impide garantizar el manejo de documentos muy largos pese a la mejora declarada.
- Sesgos potenciales derivados del enfasis del entrenamiento en historia, cultura y valores tradicionales de Rusia, que pueden afectar la neutralidad en temas sensibles.
- Solo se distribuye el archivo BF16; no hay cuantizaciones oficiales, lo que incrementa los requisitos de memoria para su uso directo.
- Sin datos de benchmarks propios de la version 4.5 ni de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5-Vspyshka
- Version recomendada 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Repositorio de todas las versiones: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo web: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Archivo BF16: https://huggingface.co/DICPlay/RusMind-4.5-Vspyshka/blob/main/RusMind-Vspyshka-4.5-BF16.gguf
