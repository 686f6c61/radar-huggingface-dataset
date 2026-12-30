# Flo976/malagasy-kenlm-4gram-v3

## Resumen

Malagasy KenLM 4-gram v3 es un modelo de lenguaje estadístico de nivel de palabra para malgache, publicado por el usuario Flo976, pensado como componente de decodificación por haz (beam search) en sistemas de reconocimiento automático del habla (ASR). No es una red neuronal: es un modelo n-grama de orden 4 entrenado con KenLM sobre aproximadamente 1.104.479 formas léxicas extraídas de unos 130 millones de palabras. Su función es puntuar hipótesis de texto CTC en combinación con el modelo acústico Flo976/w2v-bert-malagasy (versión 4) mediante `pyctcdecode`.

La relevancia de esta versión (v3) radica en que es la primera de la serie entrenada con transcripciones de diez variedades regionales del malgache y con el corpus de lectura MAIDI, además de eliminar unos 8 millones de palabras de páginas web con condiciones restrictivas (jw.org) y plegar acentos en lugar de eliminarlos. El resultado son reducciones de la tasa de error de palabra (WER) de 12,67 % a 8,48 % en habla leída y de 50,67 % a 48,55 % en variedades regionales.

El repositorio ocupa 0,4 GB y el binario KenLM 417 MB, por lo que es un componente ligero que cabe en cualquier máquina con CPU, aunque su utilidad está condicionada al uso conjunto con el modelo acústico CTC correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje n-grama (4-grama) estimado con KenLM, empaquetado como binario trie con cuantización de 8 bits |
| Parametros totales | No aplica (no es una red neuronal); vocabulario de 1.104.479 formas de palabra, 130 millones de palabras de entrenamiento |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (los n-gramas de orden 4 consideran como máximo 3 palabras de historia) |
| Tipos de cuantizacion | Binario KenLM cuantizado a 8 bits (`build_binary -q 8 -b 7 -a 256 trie`); método de construcción `lmplz -o 4 --prune 0 0 1 1 --discount_fallback` |
| Idiomas soportados | Malgache (`mg`), incluidas diez variedades regionales |
| Licencia | `other` con nombre `mixed-sources` (`LICENSE_NOTES.md` en el repositorio detalla las fuentes y sus licencias) |
| Formato de pesos | Binario KenLM (`mg_v3_4gram.bin`), más `unigrams.txt` (1.104.479 formas) y `params.json` |

## Arquitectura y entrenamiento

El modelo es un 4-grama de palabras estimado con `lmplz` y compilado con `build_binary` en formato trie cuantizado a 8 bits, con parámetros `--prune 0 0 1 1 --discount_fallback`, `-q 8 -b 7 -a 256 trie`. Se emplea como puntuador de lenguaje en decodificación CTC con haz (`beam_width=100`) y los coeficientes **α = 0,6 y β = 0,5**, idénticos para todas las longitudes de audio. El binario ocupa 417 MB en disco; cargar el decodificador lleva aproximadamente 12 segundos, por lo que conviene construirlo una vez y reutilizarlo.

Las fuentes de texto de entrenamiento son HPLT v2 cleaned, CC-100, la Wikipedia en malgache, `Lo-Renz-O/malagasy-sentence` y las transcripciones de entrenamiento de `badrex/malagasy-speech-full` (procedentes del corpus AfriVoice de Digital Umuganda). Respecto a la versión v2, se añadieron las transcripciones de MAIDI y las diez variedades regionales de `facebook/omnilingual-asr-corpus` (ambas CC-BY-4.0), repitiendo las regionales cinco veces para equilibrar su peso frente a los 130 millones de palabras de malgache oficial. Se eliminaron unos 8 millones de palabras de páginas web de jw.org por sus términos restrictivos, mediante filtrado por marcadores y secuencias de palabras compartidas (pueden quedar restos). Los acentos se pliegan en lugar de cortarse, de modo que «tanàna» pasa a ser una única forma, «tanana». Además, se eliminó toda línea que compartiera una secuencia de 8 palabras con una transcripción de validación o de test.

## Capacidades

- Puntuación de hipótesis de texto para decodificación CTC por haz con `pyctcdecode`, en combinación con el modelo acústico Flo976/w2v-bert-malagasy v4.
- Cobertura de malgache oficial y de diez variedades regionales, por lo que un mismo decodificador sirve para ambos registros.
- Mejora del reconocimiento en condiciones degradadas: ruido a 5 dB SNR y eco de sala.
- Normalización de uniones entre palabras mediante expresiones regulares (por ejemplo, «amin' ny» a «amin'ny»).
- Modelo puramente estadístico: no ofrece generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.
- No está pensado para traducción automática ni para texto independiente de un modelo acústico; únicamente suministra puntuaciones de probabilidad de secuencias de palabras.

## Casos de uso

- Transcripción de audio en malgache oficial con un modelo acústico CTC: se construye un decodificador `pyctcdecode` con `mg_v3_4gram.bin` y `unigrams.txt`, y se pasan log-probabilidades por fotograma con `alpha=0,6`, `beta=0,5` y `beam_width=100`, lo que reduce el WER de 12,67 % a 8,48 % en habla leída.
- Reconocimiento de diez variedades regionales del malgache: al incluir transcripciones de hablantes regionales repetidas cinco veces en el entrenamiento, permite atender habla regional con un WER de 48,55 % frente al 50,67 % sin modelo de lenguaje.
- Transcribir lectura en voz alta de documentos de MAIDI: el corpus de lectura MAIDI se añadió al entrenamiento y el modelo baja el error de 12,67 % a 8,48 % en ese dominio.
- Audio con ruido o eco: aporta mejoras de WER de 16,59 % a 14,60 % con ruido a 5 dB SNR y de 14,99 % a 13,33 % con eco de sala, útil en grabaciones de campo y móviles.
- Frases cortas (2-8 segundos), como órdenes o consultas breves: obtiene un WER de 11,61 % frente al 12,22 % sin modelo de lenguaje, con los mismos parámetros para cualquier longitud de audio.
- Corrección ortográfica determinista de salidas CTC: el modelo impone uniones como «amin'ny» o «tanana», que la normalización de acentos unifica; es utilizable en pipelines de postprocesado de ASR sin costo de GPU.
- Evaluación comparativa de sistemas ASR en malgache: sirve como referencia de puntuación de lenguaje y como comparación frente a la combinación del modelo acústico v3 con `malagasy-kenlm-4gram-v2`.
- Demostración interactiva en navegador: disponible en el Space `Flo976/malagasy-asr-demo`, útil para validar rápidamente la calidad antes de integrarla en un producto.

## Benchmarks y rendimiento

Modelo acústico: w2v-bert-malagasy v4 (diciembre de 2026), con hablantes nunca vistos en entrenamiento. WER tras la normalización habitual (minúsculas, acentos plegados, puntuación eliminada). Ajustes seleccionados solo en validación.

| Conjunto de test | Sin modelo de lenguaje | Con este modelo |
|---|---|---|
| Malgache oficial, frases cortas 2-8 s (11.603) | 12,22 % | 11,61 % |
| Malgache oficial, clips completos (3.101) | 10,67 % | 8,93 % |
| Habla leída, MAIDI (4.331) | 12,67 % | 8,48 % |
| Diez variedades regionales (2.180) | 50,67 % | 48,55 % |
| Frases cortas, ruido a 5 dB SNR | 16,59 % | 14,60 % |
| Frases cortas, eco de sala | 14,99 % | 13,33 % |

Hallazgo adicional del autor: en frases cortas oficiales, la combinación del modelo acústico v3 con `malagasy-kenlm-4gram-v2` sigue siendo ligeramente mejor; usar esta versión con el modelo acústico v4 empeora la tasa de error en +0,17 puntos [0,05; 0,29]. La recomendación es usar la combinación actual para habla leída, habla regional o uso mixto.

## Requisitos de hardware

- Inferencia en CPU: el binario pesa 417 MB y el repositorio 0,4 GB; no requiere VRAM, por lo que puede ejecutarse en portátiles convencionales.
- RAM: no se especifica una cifra concreta; es razonable prever varios gigabytes para cargar el binario trie de 417 MB y el vocabulario de 1.104.479 formas.
- GPU: no necesita GPU para este componente; el modelo acústico companion (w2v-bert-malagasy v4) sí se beneficia de GPU, pero no se detalla en la información disponible.
- Capacidad en GPU de consumo: el modelo de lenguaje cabe en cualquier equipo aceptando CPU; para el stack completo no hay datos disponibles.
- Opciones de despliegue: `pyctcdecode` (`build_ctcdecoder` con `kenlm_model_path` y `unigrams`), KenLM nativo; compatibilidad con bibliotecas de ASR CTC que soporten KenLM.
- Latencia: la carga inicial del decodificador tarda aproximadamente 12 segundos; la latencia de decodificación por haz no se especifica en la información proporcionada. El throughput tampoco está publicado.
- Ajustes de decodificación: α = 0,6, β = 0,5, beam 100 (únicos para cualquier longitud de audio).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | WER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malagasy KenLM 4-gram v3 (este modelo) | n-grama 4, KenLM trie 8 bits, 130 M palabras | No disponible (ventana n-grama 4) | 8,48 % habla leída; 11,61 % frases cortas oficiales; 48,55 % regionales | mixed-sources (`other`) | Hugging Face, 417 MB |
| Malagasy KenLM 4-gram v2 (`Flo976/malagasy-kenlm-4gram-v2`) | n-grama 4, KenLM trie 8 bits | No disponible | Mejor en frases cortas oficiales con el modelo acústico v3 (diferencia de +0,17 puntos frente a v3 en esa combinación) | No especificada aparte; misma familia y receta | Hugging Face |
| Modelo acústico w2v-bert-malagasy v4 (companion, no sustituye al LM) | Red neuronal preentrenada con CAB (w2v-BERT), salida CTC | No disponible | Referencia sin LM: 12,67 % en habla leída; 10,67 % clips completos | No disponible en la información proporcionada | Hugging Face |
| w2v-bert-malagasy v3 (companion anterior) | Red neuronal preentrenada con CAB (w2v-BERT), salida CTC | No disponible | Mejor en frases cortas oficiales cuando se combina con kenlm v2 | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Licencia mixta (`mixed-sources`): las fuentes tienen condiciones distintas y se detallan en `LICENSE_NOTES.md`; es obligatorio revisar ese documento antes de un uso comercial.
- Se filtraron unos 8 millones de palabras de páginas web de jw.org por términos restrictivos, pero el filtrado es por marcadores y secuencias de palabras compartidas, por lo que pueden quedar restos.
- El modelo no es una red neuronal: no genera texto libre ni razona; únicamente puntúa secuencias de palabras contra un vocabulario cerrado de 1.104.479 formas.
- Está atado al tokenizador y al vocabulario de `Flo976/w2v-bert-malagasy`; usarlo con otro modelo acústico exige adaptar etiquetas y unigramas.
- Los parámetros de decodificación óptimos α = 0,6 y β = 0,5 están fijados para todas las longitudes; no se ofrecen ajustes específicos por dominio.
- Riesgo de sesgo hacia el malgache oficial (130 millones de palabras) frente a las variedades regionales, que se repitieron cinco veces para compensar; el WER regional sigue siendo alto (48,55 %).
- El plegado de acentos (tanàna pasa a tanana) puede ser indeseado en aplicaciones que requieran ortografía con diacríticos.
- Eliminación de líneas que compartieran una secuencia de 8 palabras con validación o test: reduce la fuga de datos, pero no garantiza una separación absoluta.
- No hay datos de evaluación fuera de los conjuntos mencionados (ruido, eco, lectura, regionales), ni de sesgos demográficos o sociolingüísticos.
- En frases cortas oficiales existe una combinación anterior ligeramente mejor (modelo acústico v3 + kenlm v2), por lo que conviene elegir según el dominio de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v3
- Notas de licencia: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v3/blob/main/LICENSE_NOTES.md
- Versión anterior del modelo de lenguaje: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2
- Modelo acústico companion: https://huggingface.co/Flo976/w2v-bert-malagasy
- Demo en navegador: https://huggingface.co/spaces/Flo976/malagasy-asr-demo
- Corpus MAIDI: https://huggingface.co/assomaidi
- Corpus multilingüe de ASR: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Corpus de habla malgache: https://huggingface.co/datasets/badrex/malagasy-speech-full
- Corpus de frases en malgache: https://huggingface.co/Lo-Renz-O/malagasy-sentence
- Digital Umuganda (origen del corpus AfriVoice): https://huggingface.co/DigitalUmuganda
