# cstr/ancient-greek-accents-GGUF

## Resumen

Ancient Greek accents (GGUF) es un modelo de etiquetado de tokens (token-classification) desarrollado por el usuario cstr que reconstruye diacríticos en griego antiguo: acentos, espíritus, iota suscrita y diéresis. El modelo parte de texto griego escrito sin marcas y devuelve el mismo texto con las marcas diacríticas añadidas, sin alterar las letras ni eliminar las marcas ya presentes. Se distribuye en formato GGUF cuantizado en q8_0 y se ejecuta con CrispEmbed (librería `crispembed`), una herramienta basada en ggml.

La arquitectura es una red recurrente: dos capas de LSTM bidireccionales sobre caracteres, con 4,9 millones de parámetros, entrenada desde cero durante 14 épocas con textos del corpus canonical-greekLit de la Perseus Digital Library. El modelo es relevante para proyectos de filología clásica, edición digital y corpus de griego antiguo que necesitan restaurar la acentuación de textos normalizados, donde las herramientas de NLP modernas no cubren bien el griego clásico.

La calidad reportada es del 92,7 % de palabras con todas las marcas correctas sobre 752.317 palabras de doce autores no vistos en entrenamiento, y hasta el 98 % en la Anábasis de Jenofonte cuando se combina con textos ya acentuados. La licencia es CC BY-SA 4.0, heredada de las fuentes de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LSTM bidireccional de 2 capas sobre caracteres |
| Parámetros totales | 4.903.314 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8_0 (fichero GGUF de 12,3 MB) |
| Idiomas soportados | griego antiguo (grc) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo es una red de dos capas LSTM bidireccionales que operan sobre caracteres, con 4,9 millones de pesos. Se entrenó desde cero durante 14 épocas mediante el script `tools/diacritics/train/greek.py` del proyecto CrispEmbed. Los datos de entrenamiento son las obras griegas del corpus canonical-greekLit de la Perseus Digital Library (CC BY-SA 4.0), excluyendo los autores reservados para ajuste y test. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

La tarea es de etiquetado a nivel de carácter: el modelo predice qué marcas diacríticas corresponden a cada posición sin modificar las letras existentes ni eliminar marcas previas. El autor señala una limitación de diseño concreta: todos los acentos en la última sílaba se escriben como agudo, incluso donde la impresión usa grave (por ejemplo, θεὸς ἦν); decidir entre agudo y grave depende del contexto siguiente y debe resolverlo la aplicación que integra el modelo (CrispFolio lo hace). La versión q8_0 reporta la misma proporción de palabras correctas que los pesos sin cuantizar.

## Capacidades

- Restauración de acentos, espíritus, iota suscrita y diéresis en texto griego antiguo sin diacríticos.
- Conservación de las letras y de las marcas ya presentes en el texto de entrada.
- Etiquetado a nivel de carácter mediante LSTM bidireccional.
- Ejecución local con CrispEmbed sobre ggml, sin dependencias de GPU mencionadas.
- Interfaz de línea de comandos: `crispembed --diacritize <modelo.gguf> '<texto>'`.
- No se documenta soporte de tool calling, agentes, multimodalidad ni otros idiomas distintos del griego antiguo.

## Casos de uso

- Edición digital de textos clásicos: piping de transcripciones griegas sin acentos a través de `crispembed --diacritize` para generar versiones acentuadas de trabajo antes de la revisión filológica humana.
- Normalización de corpus de investigación: aplicar el modelo a colecciones de textos griegos de la Perseus Digital Library o de proyectos similares para uniformar la acentuación antes de búsquedas o análisis léxicos.
- Enseñanza de griego antiguo: generar ejercicios de texto sin acentos y sus soluciones acentuadas, o verificar las respuestas de estudiantes comparando contra la salida del modelo (con revisión humana dado el ~7,3 % de error por palabra).
- Preservación de inscripciones y papiros digitalizados: como paso preliminar de diacritización en flujos de trabajo que transcriben material epigráfico, teniendo en cuenta que el autor no midió rendimiento en inscripciones, papiros ni textos bizantinos.
- Integración en CrispFolio: combinación del modelo con listas léxicas y textos ya acentuados para alcanzar hasta el 96,9 % de palabras correctas en obras de autores concretos.
- Etiquetado de tokens en pipelines de NLP clásico: uso del modelo como componente de clasificación de caracteres dentro de herramientas basadas en ggml/CrispEmbed para análisis morfológico o lematización posteriores.

## Benchmarks y rendimiento

Porcentaje de palabras con todas las marcas correctas sobre 752.317 palabras de doce autores no vistos en entrenamiento (ignorando mayúsculas y tratando grave como agudo):

| Método | Palabras correctas |
|---|---:|
| Este modelo solo | 92,7 % |
| Lista de palabras de todos los demás autores (9,2 millones de palabras) | 90,4 % |
| La misma lista, con la palabra anterior como contexto | 91,4 % |
| La misma lista y este modelo para palabras fuera de la lista | 94,4 % |

Resultados adicionales con CrispFolio (que exige además que el grave sea correcto): 96,9 % en obras de cuatro de los doce autores, 98 % en la *Anábasis* de Jenofonte y 89 % en una tragedia de Eurípides.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con el fichero q8_0 de 12,3 MB, dado el tamaño de 4,9 millones de parámetros.
- GPU recomendadas: no disponible; la model card no menciona requisitos de GPU y la ejecución se documenta con CrispEmbed sobre ggml, apto para CPU.
- Cabe en cualquier GPU consumer por tamaño de pesos; no se especifican modelos concretos.
- Opciones de despliegue: CrispEmbed 0.17.22 o posterior con backend ggml. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La información disponible no incluye datos de otros modelos de diacritización de griego antiguo. El autor compara el modelo consigo mismo en distintas configuraciones (solo, con lista léxica, con texto ya acentuado) en la tabla de calidad anterior, pero no con otras herramientas o modelos externos. Modelos comparables: no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cstr/ancient-greek-accents-GGUF | 4,9 M | no disponible | CC BY-SA 4.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Aproximadamente una palabra de cada catorce aparece mal acentuada cuando el modelo se usa solo (92,7 % de palabras correctas).
- Todos los acentos en última sílaba se emiten como agudo; distinguir agudo de grave según el contexto siguiente es responsabilidad de la aplicación integradora.
- Solo cubre griego antiguo (grc); no se documentan otros idiomas.
- El entrenamiento procede de un único corpus (canonical-greekLit de la Perseus Digital Library), por lo que puede degradarse en géneros, épocas o autores poco representados.
- El autor no midió el rendimiento en inscripciones, papiros ni textos bizantinos.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartición bajo la misma licencia en obras derivadas; conviene revisarla antes de uso comercial.
- El repositorio lleva la etiqueta `crispembed`, una librería poco extendida; la integración exige CrispEmbed 0.17.22 o posterior y no hay soporte documentado en los runtimes habituales (llama.cpp, vLLM, TGI).
- No hay datos publicados de latencia, throughput ni requisitos de GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/ancient-greek-accents-GGUF
- Repositorio CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Mediciones y autores evaluados: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Corpus de entrenamiento canonical-greekLit (Perseus Digital Library): https://github.com/PerseusDL/canonical-greekLit
