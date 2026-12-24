# Flo976/malagasy-kenlm-4gram-v2

## Resumen

Malagasy KenLM 4-gram v2 es un modelo de lenguaje estadístico a nivel de palabra (4-grama) para malgache, desarrollado por el usuario Flo976 y distribuido como binario KenLM. No es un modelo neuronal: se utiliza como componente auxiliar de decodificación por haz (beam search) en sistemas de reconocimiento automático del habla (ASR) con salida CTC, concretamente para decodificar el modelo acústico w2v-bert-malagasy con la librería pyctcdecode.

El modelo se entrenó sobre 134 millones de palabras de texto en malgache procedente de fuentes diversas (HPLT v2, CC-100, Wikipedia en malgache, un corpus de frases y transcripciones del split de entrenamiento de un dataset de voz) y sustituye a la versión anterior, entrenada con 17 millones de palabras. La mejora respecto a la versión previa reduce el WER de 12,45 % a 11,78 % en enunciados cortos (2-8 s) y de 9,58 % a 9,18 % en clips completos sobre el split de test de badrex/malagasy-speech-full, evaluado con el modelo acústico v2 y beam 100.

Su relevancia práctica radica en que mejora la precisión de transcripción en malgache, un idioma con pocos recursos, con un coste computacional muy bajo: la decodificación de un enunciado de 5 segundos tarda unos 3,6 ms en un núcleo de CPU, y el binario ocupa 421 MB en disco. La versión actual del repositorio se creó en octubre de 2026 y se actualizó en diciembre de 2026 con referencias y modelo acústico nuevos, sin modificar los ficheros del LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadístico n-grama a nivel de palabra (4-grama, KenLM con trie) |
| Parametros totales | no disponible (modelo n-grama; el binario cuantizado a 8 bits ocupa 421 MB en disco) |
| Parametros activos | no aplica (no es un modelo neuronal) |
| Longitud de contexto | no aplica (ventana de 4 palabras por definición del n-grama) |
| Tipos de cuantizacion | Cuantización de 8 bits integrada en el binario KenLM (trie) |
| Idiomas soportados | Malgache (mg) |
| Licencia | Otra / "mixed-sources" (ver LICENSE_NOTES.md del repositorio) |
| Formato de pesos | Binario KenLM cuantizado a 8 bits (mg_ext_4gram.bin), con unigrams.txt y params.json |

## Arquitectura y entrenamiento

El modelo es un 4-grama a nivel de palabra implementado con KenLM en formato de trie cuantizado a 8 bits. El vocabulario está delimitado por el fichero unigrams.txt, que contiene 1.083.929 formas léxicas vistas al menos dos veces y que pyctcdecode requiere cuando se usa un binario. El repositorio incluye además params.json con la receta de construcción y los parámetros de decodificación (alpha y beta distintos para enunciados de 10 s o menos y para clips más largos).

El texto de entrenamiento suma 134 millones de palabras en malgache normalizadas igual que la salida del ASR y deduplicadas. Las fuentes son: HPLT v2 cleaned (89,5 M palabras, CC0 para el dataset, texto web), CC-100 (19,3 M palabras, condiciones de uso de Common Crawl, texto web), Wikipedia en malgache (16,4 M palabras, CC-BY-SA-3.0), Lo-Renz-O/malagasy-sentence (8,2 M palabras, MIT) y transcripciones del split de entrenamiento de badrex/malagasy-speech-full. Se eliminó toda línea que compartiera una secuencia de 8 palabras con cualquier transcripción de validación o test, de todas las fuentes, para evitar fugas de datos.

## Capacidades

- Modelo de lenguaje de decodificación para ASR: se integra con pyctcdecode para realizar búsqueda por haz sobre las probabilidades logarítmicas de un modelo CTC.
- Mejora de la ortografía y fluidez de las transcripciones en malgache, reduciendo errores de palabra (WER de 11,78 % en enunciados cortos y 9,18 % en clips completos con el modelo acústico v2).
- Parámetros de decodificación calibrados por duración: alpha 0,6 y beta 0,5 para enunciados de 10 s o menos; alpha 0,5 y beta 0,5 para clips más largos; beam 100 en ambos casos.
- Soporte de re-gluado de apóstrofos tras la decodificación ("amin' ny" a "amin'ny") según la receta documentada en la model card.
- No es un modelo generativo: no tiene capacidades de razonamiento, generación de código, tool calling ni agentes.
- Monolingüe (malgache).

## Casos de uso

- Decodificación de ASR en producción con w2v-bert-malagasy: integrar el binario KenLM en pyctcdecode para reducir el WER de transcripciones de voz en malgache con coste de inferencia mínimo (unos 3,6 ms por enunciado de 5 s en un núcleo de CPU).
- Transcripción de audio corto (2-8 s): usar los parámetros de decodificación para enunciados de 10 s o menos, donde la mejora sobre el modelo anterior es mayor (−0,67 puntos de WER con significación estadística).
- Transcripción de grabaciones largas: emplear la configuración de clip largo (alpha 0,5) para programas de radio o entrevistas extensas en malgache, reduciendo el 9,58 % de WER del modelo anterior al 9,18 %.
- Sistemas de subtitulado o accesibilidad en malgache: la decodificación con LM corrige palabras aisladas y errores de segmentación de los modelos CTC sin necesidad de GPU.
- Investigación en ASR de bajos recursos: como componente reproducible (receta de construcción en params.json y fuentes documentadas) para comparar el impacto de un LM 4-grama de 134 M palabras frente a un 17 M palabras.
- Despliegue en entornos con recursos limitados: el modelo cabe en CPU, con un binario de 421 MB en RAM adicional (aproximadamente 0,55 GB más que el modelo anterior), por lo que es adecuado para servidores sin GPU o dispositivos en el borde.
- Filtrado de texto malgache u otras aplicaciones de puntuación de frases: aunque no está anunciado como uso principal, un 4-grama KenLM puede puntuar oraciones malgaches; no obstante, el modelo está calibrado para etiquetas y vocabulario de pyctcdecode, no para texto arbitrario.

## Benchmarks y rendimiento

Los benchmarks se evaluaron sobre el split de test de badrex/malagasy-speech-full, con hablantes no vistos en entrenamiento, el modelo acústico w2v-bert-malagasy v2 (diciembre de 2026), las mismas probabilidades logarítmicas para cada fila, beam 100, re-gluado de apóstrofos y normalización estándar (minúsculas, acentos eliminados, puntuación quitada). Los ajustes se sintonizaron solo en validación y el test se midió una vez.

| Modelo de lenguaje | Enunciados cortos 2-8 s (11.603) | Clips completos (3.101) |
|---|---|---|
| ninguno (greedy) | 12,65 % | 10,96 % |
| 4-grama anterior, 17 M palabras, ajustes publicados | 12,45 % | 9,58 % |
| este modelo | 11,78 % | 9,18 % |

Bootstrap emparejado (2.000 remuestreos), este modelo frente al anterior con sus ajustes publicados: −0,67 puntos [−0,80, −0,54] en enunciados cortos y −0,39 [−0,49, −0,29] en clips completos; ambos siguen siendo significativos al remuestrear hablantes completos. Con la versión 1 del modelo acústico y el modelo anterior reajustado en validación, la ganancia atribuible al texto adicional fue de −0,24 [−0,35, −0,12] y −0,33 [−0,44, −0,23].

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica (el componente KenLM es CPU-only); la GPU solo sería necesaria para el modelo acústico CTC que se decodifica.
- Cabe en consumer GPU: no aplica; funciona en cualquier CPU.
- Opciones de despliegue: pyctcdecode con build_ctcdecoder y kenlm_model_path apuntando al binario; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo n-grama).
- Latencia y throughput estimados: aproximadamente 3,6 ms para decodificar un enunciado de 5 s en un núcleo de CPU (sin cambios respecto al modelo anterior); el binario ocupa 421 MB en disco y consume aproximadamente 0,55 GB más de RAM que el modelo anterior; la carga del decodificador tarda unos 12 s y debe hacerse una sola vez y reutilizarse.

## Comparativa con modelos similares

| Modelo | Tipo | Palabras de entrenamiento | WER corto (2-8 s) | WER clip completo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Flo976/malagasy-kenlm-4gram-v2 | 4-grama KenLM | 134 M | 11,78 % | 9,18 % | mixed-sources | Hugging Face |
| Flo976/malagasy-kenlm-4gram | 4-grama KenLM, versión anterior | 17 M | 12,45 % | 9,58 % | no disponible | Hugging Face |
| Sin LM (greedy) | decodificación directa del modelo acústico | no aplica | 12,65 % | 10,96 % | no aplica | no aplica |

No se dispone en la información proporcionada de otros modelos de lenguaje malgache comparables.

## Limitaciones y advertencias

- Es un 4-grama a nivel de palabra: la ventana de contexto es de solo 4 palabras y no puede capturar dependencias largas ni razonamiento semántico.
- Solo cubre malgache; no está entrenado para otros idiomas.
- La licencia es "mixed-sources" con nombre other: las fuentes incluyen texto web (HPLT, CC-100) con sus propias condiciones de uso, Wikipedia CC-BY-SA-3.0 y el dataset Lo-Renz-O con licencia MIT. Antes de un uso comercial hay que consultar LICENSE_NOTES.md del repositorio, que no está incluido en la información disponible.
- Los parámetros de decodificación (alpha y beta) dependen del modelo acústico y del dominio; están calibrados para w2v-bert-malagasy v2 y pueden requerir reajuste con otros modelos acústicos o dominios.
- El WER reportado corresponde a la normalización empleada (minúsculas, acentos eliminados, puntuación quitada) y al re-gluado de apóstrofos posterior; sin esa normalización los resultados no son directamente comparables.
- El vocabulario cubre solo formas vistas al menos dos veces en el corpus (1.083.929 formas); palabras nuevas o poco frecuentes quedan fuera del LM.
- Riesgo de alucinación: no aplica en sentido generativo, pero el LM puede sesgar la decodificación hacia secuencias más frecuentes en el corpus de entrenamiento, perjudicando nombres propios o términos técnicos poco representados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2
- Licencia y notas de fuentes: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2/blob/main/LICENSE_NOTES.md
- Demo en espacio de Hugging Face: https://huggingface.co/spaces/Flo976/malagasy-asr-demo
- Modelo acústico w2v-bert-malagasy: https://huggingface.co/Flo976/w2v-bert-malagasy
- Versión anterior del LM: https://huggingface.co/Flo976/malagasy-kenlm-4gram
- Dataset de evaluación badrex/malagasy-speech-full: https://huggingface.co/datasets/badrex/malagasy-speech-full
- Dataset HPLT 2.0 cleaned: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- Datos CC-100: https://data.statmt.org/cc-100/
- Dataset Lo-Renz-O/malagasy-sentence: https://huggingface.co/datasets/Lo-Renz-O/malagasy-sentence
