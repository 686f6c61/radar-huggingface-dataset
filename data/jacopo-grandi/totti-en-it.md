# jacopo-grandi/totti-en-it

## Resumen

ToTTI v1 (Tool To Translate in Italian) es un modelo de traduccion automatica ingles-italiano desarrollado por Jacopo Grandi como motor de traduccion de P.A.R.O.L.A., una aplicacion local de transcripcion para Macs con Apple Silicon. El modelo traduce la salida del reconocimiento de voz en ingles a italiano, frase a frase, para ofrecer una vista en italiano de llamadas en ingles y subtitulos en directo. Su diseno prioriza la eficiencia: funciona en CPU a unas 40 frases por segundo, de modo que el reconocedor de voz conserva la GPU.

Tecnicamente es un transformer Marian de 78 millones de parametros, derivado de Helsinki-NLP/opus-mt-en-it mediante fine-tuning con datos de destilacion generados por google/madlad400-3b-mt sobre transcripciones de reuniones (AMI e ICSI), anclados con pares humanos de Tatoeba y Europarl. El resultado se interpola con el modelo base para preservar el registro general. Se distribuye en formato CTranslate2 con pesos int8 (91 MB) y licencia CC BY 4.0.

Su relevancia radica en el equilibrio conseguido: mejora en +2.1 chrF al modelo base en el dominio de habla transcrita (54.3 frente a 52.2) manteniendo practicamente intacto el rendimiento en registros generales (FLORES-200: 57.5 frente a 57.6), todo ello con un modelo pequeno que cabe en CPU y permite ejecucion local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian |
| Parametros totales | 78M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de una frase por vez) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles (en), italiano (it) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 int8, con modelos SentencePiece de origen y destino |

## Arquitectura y entrenamiento

El modelo parte de Helsinki-NLP/opus-mt-en-it, un transformer Marian de 78M de parametros, y se somete a fine-tuning supervisado. Los datos de entrenamiento constan de 72.522 pares de destilacion generados por MADLAD-400-3B-MT a partir de transcripciones de reuniones en ingles (corpus AMI e ICSI), con filtros declarados sobre la salida del profesor (ratio de longitud fuera de [0.4, 1.6], fuente sin traducir) y una revision manual de 50 pares que dejo 72.522 pares, divididos por series de reunion para evitar solapamiento de hablantes entre entrenamiento y desarrollo. Se anadieron 15.000 pares de Tatoeba y 10.000 de Europarl (26% de la mezcla) como ancla humana para conservar el italiano general.

El fine-tuning se realizo durante 6 epocas seleccionando el mejor checkpoint por chrF en desarrollo. Posteriormente se interpolo con el modelo base con theta = 0.5 (0.5 estudiante + 0.5 base), elegido mediante un barrido de alfa: el estudiante completamente entrenado gana en habla pero pierde registro general, y el punto medio conserva ambos. Segun el autor, los fine-tunes completos sin ancla perdieron entre 3 y 6 chrF en FLORES-200; la interpolacion y el ancla mantienen el registro general a 0.1 del base.

## Capacidades

- Traduccion automatica ingles a italiano, optimizada para habla transcrita (reuniones, llamadas, subtitulos).
- Traduccion frase a frase con beam search (la aplicacion usa beam 2).
- Manejo de muletillas, truncamientos y reinicios propios del habla espontanea en la entrada.
- Salida de estilo subtitulo: el profesor elimina muletillas y repeticiones, por lo que el modelo traduce lo que se quiso decir, no cada vacilacion.
- Ejecucion en CPU con SentencePiece para tokenizacion de origen y destino.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Subtitulos en directo para llamadas en ingles: el modelo traduce cada frase reconocida por el ASR a italiano a ~40 frases por segundo en CPU, permitiendo subtitulos casi en tiempo real sin competir por la GPU con el reconocedor de voz.
- Vista en italiano de reuniones en ingles: integrado en P.A.R.O.L.A., genera una transcripcion traducida de reuniones tipo AMI o ICSI, dominio para el que fue entrenado con datos de destilacion especificos.
- Traduccion local en Macs con Apple Silicon: el formato CTranslate2 int8 (91 MB) y la ejecucion en CPU lo hacen adecuado para aplicaciones de escritorio sin GPU dedicada.
- Transcripcion de videos de YouTube: el modelo se evaluo con reuniones publicas de YouTube (reunion de equipo de GitLab y pleno municipal), por lo que encaja en pipelines de subtitulado de contenido hablado.
- Procesamiento por lotes de transcripciones: su velocidad (40 frases/s en CPU) permite traducir grandes volumenes de transcripciones de reuniones en segundo plano.
- Traduccion de notas de voz o dictado: al tolerar muletillas y reinicios en la entrada, es adecuado para texto procedente de dictado automatico en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (chrF con sacrebleu 2.6.0, CTranslate2 int8, beam 2). El conjunto de dominio son 406 segmentos de habla transcrita traducidos a mano por un traductor; no es publico.

| Modelo | Dominio (habla) | FLORES-200 devtest | NTREX-128 | Tatoeba test* | Frases/s (CPU) |
|---|---|---|---|---|---|
| opus-mt-en-it (base) | 52.2 | 57.6 | 60.1 | 73.2 | 42 |
| ToTTI v1 | 54.3 | 57.5 | 60.3 | 75.9 | 40 |
| Opus-MT tc-big en-it | 54.7 | 58.9 | 62.1 | 74.4 | 19.6 |
| MADLAD-400-3B-MT (profesor) | 55.8 | 60.4 | no disponible | no disponible | 2.1 |

\* Tatoeba-Challenge test eng-ita sin las 1.888 fuentes que aparecen en el ancla de entrenamiento (27.324 pares).

En FLORES-200 devtest (eng_Latn-ita_Latn) el model-index declara chrF 57.5 y spBLEU 33.6 (no verificados). Segun el autor, ToTTI v1 gana +2.1 chrF al base en el dominio (intervalo de bootstrap emparejado [+1.1, +3.1], por delante en todas las remuestras) y +7.3 en la reunion de habla nativa rapida. Opus-MT tc-big supera a ToTTI v1 en 0.4 en el dominio sin entrenamiento, pero a mitad de velocidad y 2.6 veces el tamano.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 91 MB en disco y funciona en CPU.
- GPU recomendadas: no aplica; el diseno libera la GPU para el reconocedor de voz.
- Cabe en cualquier equipo, incluidos Macs con Apple Silicon y CPUs convencionales.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo) y SentencePiece; no se distribuye en GGUF ni safetensors.
- Latencia y throughput: ~40 frases por segundo en CPU con beam 2 (frente a 42 del base y 19.6 de Opus-MT tc-big).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio (chrF) | FLORES-200 (chrF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ToTTI v1 | 78M | no disponible | 54.3 | 57.5 | CC BY 4.0 | Hugging Face (CTranslate2 int8) |
| opus-mt-en-it | 78M | no disponible | 52.2 | 57.6 | Apache-2.0 / CC BY 4.0 | Hugging Face |
| Opus-MT tc-big en-it | ~203M (2.6x) | no disponible | 54.7 | 58.9 | no disponible | Hugging Face |
| MADLAD-400-3B-MT | 3B | no disponible | 55.8 | 60.4 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Salida de estilo subtitulo: el profesor elimina muletillas y repeticiones, por lo que el modelo no es adecuado para traduccion literal o verbatim.
- Puede suavizar entradas corruptas: una frase en ingles mal reconocida puede producir un italiano fluido que dice otra cosa. En la revision de 50 pares de los datos de entrenamiento se rechazaron 5 traducciones del profesor y se corrigieron 6.
- Evaluacion de dominio limitada: 406 pares, cuatro grabaciones y un solo traductor; el conjunto de dominio no es publico.
- Solo traduce de ingles a italiano.
- Restricciones de licencia: CC BY 4.0 exige atribucion a opus-mt-en-it (Helsinki-NLP), AMI Meeting Corpus, ICSI Meeting Corpus y los demas trabajos derivados.
- Marian fusiona y reordena frases concatenadas: la entrada debe ser una frase por vez.
- No supera a Opus-MT tc-big en calidad absoluta en el dominio; su ventaja es la velocidad y el tamano.

## Enlaces

- Hugging Face: https://huggingface.co/jacopo-grandi/totti-en-it
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-it
- Profesor (datos de destilacion): https://huggingface.co/google/madlad400-3b-mt
- Aplicacion P.A.R.O.L.A.: https://github.com/jacopo-grandi/parola
- Metodo y evaluacion completos: https://github.com/jacopo-grandi/parola/blob/main/TOTTI.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
