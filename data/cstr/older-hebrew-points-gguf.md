# cstr/older-hebrew-points-GGUF

## Resumen

`cstr/older-hebrew-points-GGUF` es un modelo de etiquetado de tokens (token classification) especializado en puntuar texto hebreo bíblico y rabínico con niqqud (los signos vocálicos), siguiendo el estilo de la Biblia y la Mishná. Lo desarrolla el usuario `cstr` dentro del ecosistema CrispEmbed y se distribuye en formato GGUF cuantizado q8_0 (12,2 MB), pensado para ejecutarse localmente con la herramienta CrispEmbed sobre ggml mediante la orden `crispembed --diacritize`.

El modelo no es un LLM generativo: es una red bidireccional LSTM de caracteres con 4,9 millones de pesos que añade únicamente los puntos vocálicos y preserva las letras existentes. Su relevancia radica en que resuelve un problema concreto y poco cubierto, la diacritización automática de hebreo antiguo, con una precisión notablemente superior a la alternativa genérica de hebreo moderno (Nakdimon 2.0.0), y con un tamaño tan reducido que cabe en cualquier máquina.

Las cifras publicadas indican aproximadamente un 70,5 % de palabras perfectamente puntuadas en el corpus bíblico de prueba y un 80,7 % en la Mishná, lo que lo hace útil como ayuda editorial, pero no exento de errores que requieren revisión humana antes de publicar o imprimir texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos capas de LSTM bidireccional sobre caracteres (disposicion de Nakdimon 2) |
| Parametros totales | 4,9 millones de pesos |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de etiquetado de tokens por caracteres) |
| Tipos de cuantizacion | GGUF q8_0 |
| Idiomas soportados | hebreo biblico (hbo), hebreo (he) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se compone de dos capas de LSTM bidireccional que operan sobre caracteres y producen etiquetas de puntuación vocálica. Mantiene el layout de Nakdimon 2, pero se entrenó desde cero durante 16 épocas con el script `tools/diacritics/train/hebrew.py` del repositorio CrispEmbed, sin partir de pesos preentrenados.

Los datos de entrenamiento proceden íntegramente de fuentes de dominio público: el Westminster Leningrad Codex (excluyendo nueve libros reservados para ajuste y prueba) y la Mishná según el manuscrito de Kaufmann en la edición de Dan Be'eri, distribuida por Sefaria (excluyendo los tratados de ajuste y prueba). El modelo no modifica las letras del texto de entrada y conserva los puntos que ya estuvieran presentes; no añade acentos (cantilación) ni meteg. La versión q8_0 mantiene la proporción de palabras correctas de los pesos sin reducir con una diferencia de 0,01 puntos.

## Capacidades

- Diacritización automática de texto hebreo bíblico y rabínico (estilo Biblia y Mishná) con signos de niqqud.
- Etiquetado de tokens a nivel de carácter, lo que permite alinear la salida con el texto original sin alterar las consonantes.
- Preservación idempotente: los puntos ya presentes en la entrada se mantienen y las letras nunca cambian.
- Ejecución local en CPU mediante CrispEmbed sobre ggml con el archivo GGUF q8_0.
- Integración con CrispFolio para combinar las predicciones del modelo con textos ya puntuados de alta confianza.
- No dispone de capacidades de generación de texto libre, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Edición crítica de textos bíblicos: reconstruir la vocalización de pasajes sin niqqud en manuscritos o transcripciones de trabajo, usando el modelo como primera pasada y revisando manualmente el 30 % aproximado de palabras que se espera que contenga algún error.
- Digitalización de la Mishná: puntuar transcripciones de texto rabínico según el estilo de la Mishná, donde el modelo alcanza un 80,7 % de palabras perfectas en tratados no vistos.
- Enriquecimiento de corpus de estudio: añadir niqqud a materiales lexicográficos, concordancias o fichas de estudio antes de publicarlos, de forma reproducible y local sin enviar texto a servicios externos.
- Preprocesado para NLP hebreo: mejorar la calidad de corpus sin puntos antes de alimentar modelos de traducción o análisis morfológico, ya que el niqqud desambigua lecturas y facilita la tokenización.
- Herramientas de lectura asistida: integrar el modelo en interfaces de estudio que muestren el texto hebreo con puntuación generada y resalten las palabras susceptibles de revisión.
- Verificación de vocalizaciones existentes: ejecutar el modelo sobre texto ya puntuado y detectar discrepancias entre la vocalización esperada y la de la edición, útil en control de calidad editorial.

## Benchmarks y rendimiento

Proporción de palabras con todos los puntos y diacríticos correctos en textos no vistos:

| Modelo | Biblia (22.779 palabras) | Mishná (14.085 palabras) |
|---|---:|---:|
| Este modelo | 70,5 % | 80,7 % |
| Nakdimon 2.0.0 | 58,1 % | 67,9 % |
| Lista de palabras de los otros libros | 65,3 % | 73,9 % |

Libros bíblicos evaluados: Ruth, Jonás, Malaquías, Eclesiastés e Isaías. Los tratados de la Mishná evaluados se detallan en la documentación de mediciones del repositorio CrispEmbed. Combinado con CrispFolio (textos ya puntuados como fuente de confianza), se reporta un 76,0 % en los mismos libros bíblicos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con la única cuantización disponible (GGUF q8_0 de 12,2 MB) más las estructuras de la librería de inferencia.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta el modelo en milisegundos por frase.
- Cabe en cualquier GPU de consumo, integrada o en CPU sola.
- Opciones de despliegue: CrispEmbed (versión posterior a 0.17.22) con soporte ggml/GGUF; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM generativo.
- Latencia y throughput: no disponibles de forma explícita en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cstr/older-hebrew-points-GGUF` | LSTM bidireccional de caracteres | 4,9 M | No disponible | 70,5 % Biblia / 80,7 % Mishná | MIT | GGUF q8_0 |
| Nakdimon 2.0.0 (`cstr/nakdimon-GGUF`) | LSTM bidireccional de caracteres | No disponible | No disponible | 58,1 % Biblia / 67,9 % Mishná | No disponible | GGUF |
| Lista de palabras de los otros libros (baseline del autor) | Tabla léxica | No aplica | No disponible | 65,3 % Biblia / 73,9 % Mishná | No disponible | No disponible |

Nakdimon está orientado a hebreo moderno y figura en el repositorio como la alternativa sugerida para ese caso; este modelo se especializa en hebreo bíblico y rabínico.

## Limitaciones y advertencias

- Aproximadamente tres de cada diez palabras de la Biblia salen mal puntuadas; el autor recomienda encarecidamente revisar antes de usar o imprimir el texto.
- No añade acentos de cantilación ni meteg, solo niqqud.
- El rendimiento evaluado cubre cinco libros bíblicos y tratados concretos de la Mishná; otros tipos de texto, como prosa medieval o poesía, no se han medido.
- Sesgos sistemáticos: el estilo aprendido corresponde a la tradición de la Biblia (Westminster Leningrad Codex) y la Mishná según Kaufmann; puede no ajustarse a otras tradiciones de vocalización.
- No es un modelo generativo ni admite contexto arbitrario: adecuado solo para etiquetado de caracteres.
- Riesgo de sobreconfianza en palabras raras o ausentes del dominio de entrenamiento.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones específicas más allá de conservar el aviso de licencia.
- Caveat para producción: el rendimiento se midió como palabras perfectamente puntuadas, no como exactitud por carácter, por lo que además del 30 % de palabras incorrectas existen palabras correctas con matices que pueden no ajustarse a la edición deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/older-hebrew-points-GGUF
- Repositorio CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Documentación de mediciones de diacríticos: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Alternativa para hebreo moderno (Nakdimon GGUF): https://huggingface.co/cstr/nakdimon-GGUF
