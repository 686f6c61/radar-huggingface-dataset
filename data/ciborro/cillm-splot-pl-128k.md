# ciborro/CILLM-Splot-PL-128K

## Resumen

CILLM-Splot-PL-128K es un tokenizador de byte-level BPE entrenado desde cero para polaco, publicado por el usuario ciborro bajo licencia Apache-2.0. No es un modelo de lenguaje: el repositorio contiene unicamente los artefactos del tokenizador (`tokenizer.json`), sin pesos de red neuronal ni pipeline de inferencia. Su interes radica en que se ha construido sin partir de SentencePiece, del entrenador de Hugging Face ni de ningun tokenizador preentrenado, implementando el algoritmo en C++20 con soporte de ICU para categorias Unicode.

El vocabulario tiene 131.072 entradas (256 bytes crudos, 129.712 piezas aprendidas, 100 pares decimales, 1.000 triples y cuatro IDs reservados). La innovacion principal es un esquema de fusion en dos fases: aprende BPE convencional hasta cubrir el 90% del vocabulario textual y despues habilita fusiones sobre grupos de hasta cuatro palabras, lo que reduce el numero de tokens en textos polacos. Ademas, los digitos ASCII se agrupan de tres en tres desde la derecha, preservando ceros iniciales.

Es relevante para quien necesite un tokenizador especializado en polaco con mejor compresion que los tokenizadores multilingues de referencia (cl100k_base, o200k_base) en ese idioma, aunque el propio autor advierte que la compresion no equivale a calidad de modelo. El checkpoint publicado es anterior a una auditoria de SlayerLab y presenta solapamientos conocidos con datos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE con fusiones sobre grupos de hasta cuatro palabras (implementacion nativa en C++20) |
| Parametros totales | no disponible (no es un modelo de lenguaje; es un tokenizador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre "128K" hace referencia al tamano del vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no aplica (artefacto de tokenizacion) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria Hugging Face Tokenizers); artefacto nativo adicional `SuperNumeric.tok` |

## Arquitectura y entrenamiento

El tokenizador se entreno desde cero en C++20 con OpenMP e ICU para el tratamiento de categorias Unicode, sin normalizacion ni tokens especiales automaticos. El vocabulario final reserva cuatro IDs que no se insertan ni se emparejan automaticamente como texto literal del usuario. La segmentacion en la exportacion a Hugging Face usa expresiones regulares y no aplica el limite nativo de segmento de 128 bytes, lo que puede producir IDs distintos en secuencias muy largas sin espacios.

El entrenamiento uso exclusivamente el split de entrenamiento de Polish DynaWord (semilla 42): una muestra barajada de documentos completos distribuida en 80 shards y 11 dominios, con 96.903 documentos y 500.000.000 bytes en el fichero de entrenamiento (SHA-256 `ddc6a7b507e956da9cab00978a6e06906542fe73c72851f985dde63015910e97`). Los textos fuente no se redistribuyen y sus licencias no constituyen una concesion para este paquete. No se aplico RLHF ni DPO, ya que no se trata de un modelo generativo.

## Capacidades

- Tokenizacion byte-level reversible: los 1.118 documentos de evaluacion (997 frases FLORES dev y 121 documentos DynaWord retenidos) hacen round-trip exacto.
- Compresion mejorada en polaco: 1,3607 tokens por palabra y 5,1888 caracteres por token, frente a 1,4920 y 4,7320 del tokenizador "Classic PL 128K".
- Agrupacion numerica: los digitos ASCII se dividen en grupos de tres desde la derecha, preservando ceros iniciales (por ejemplo, `0001234`).
- Fusiones multipalabra: tras cubrir el 90% del vocabulario textual, habilita merges sobre grupos de hasta cuatro palabras.
- Reentrenamiento sobre corpus propio: el binario nativo permite entrenar variantes R2 y R3 con el mismo algoritmo sobre cualquier corpus UTF-8.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Preprocesado de corpus polacos para entrenamiento de modelos: el tokenizador reduce el numero de tokens por palabra (1,3607) frente a alternativas multilingues, lo que disminuye la longitud efectiva de las secuencias y el coste computacional en el preentrenamiento.
- Investigacion sobre diseno de tokenizadores: sirve como referencia reproducible de un BPE con fusiones multipalabra y agrupacion numerica implementado en C++20, con scripts de verificacion (`splot_check.py`) y exportacion (`splot_export.py`).
- Evaluacion comparativa de compresion: util para medir bytes UTF-8 por token sobre dominios ponderados y contrastar con cl100k_base u o200k_base en tareas polacas.
- Procesamiento de documentos administrativos o legales en polaco: la preservacion de ceros iniciales en numeros facilita el tratamiento de identificadores, codigos postales y numeros de expediente sin perdida de informacion.
- Pipelines de NLP en produccion con Hugging Face Tokenizers: al cargarse desde `tokenizer.json` sin codigo remoto, se integra en flujos existentes que ya usan la libreria `tokenizers`.
- Reproduccion de experimentos: el hash del fichero de entrenamiento y la revision `v1` permiten reconstruir exactamente los pesos del tokenizador para auditorias.

## Benchmarks y rendimiento

Evaluacion de taller del autor sobre 1.118 documentos (997 frases FLORES dev y 121 documentos DynaWord retenidos), con conteo de palabras por `str.split` y caracteres en puntos de codigo Unicode:

| Tokenizador | Tokens | Tokens/palabra | Caracteres/token |
|---|---:|---:|---:|
| CILLM-Splot-PL-128K | 50.059 | 1,3607 | 5,1888 |
| Classic PL 128K | 54.891 | 1,4920 | 4,7320 |
| cl100k_base | 97.930 | 2,6619 | 2,6524 |
| o200k_base | 83.813 | 2,2781 | 3,0991 |

El autor califica la evaluacion de exploratoria, ya que se uso para comparar variantes y no como confirmacion sobre datos no vistos. Las lineas base de OpenAI usan los patrones y ficheros de rangos publicados con una implementacion local, no el runtime de tiktoken, y los tamanos de vocabulario y fuentes de entrenamiento difieren. En la comparacion de SlayerLab (aproximacion local, no ranking oficial) el promedio de bytes UTF-8 por token sobre 11 dominios ponderados es de 3,72767 en bruto y 3,72733 tras exclusiones compartidas.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador no requiere GPU.
- GPU recomendadas: ninguna. El entrenamiento nativo usa OpenMP (`OMP_NUM_THREADS=3` en el ejemplo del autor) y puede ejecutarse en CPU.
- Cabe en cualquier equipo: el repositorio ocupa 0,0 GB y el artefacto principal es un unico `tokenizer.json`.
- Despliegue: libreria Hugging Face Tokenizers (probado con la version 0.23.3), binario nativo compilado con `make tokenizer` (C++20, OpenMP, ICU) o cualquier implementacion compatible con el formato `tokenizer.json`.
- Latencia y throughput: no disponibles; dependen de la implementacion y del hardware, y no se publican mediciones.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Tokens/palabra (PL) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| CILLM-Splot-PL-128K | 131.072 | pl | 1,3607 | Apache-2.0 | Hugging Face |
| Classic PL 128K | 128.000 (aprox.) | pl | 1,4920 | no disponible | no disponible |
| cl100k_base | no disponible | multilingue | 2,6619 | no disponible (terminos de OpenAI) | via tiktoken |
| o200k_base | no disponible | multilingue | 2,2781 | no disponible (terminos de OpenAI) | via tiktoken |

La comparacion se limita a compresion sobre el conjunto de evaluacion del autor; no hay datos de calidad de modelo asociada ni de otros tokenizadores especializados en polaco en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de NLP por si mismo; solo segmenta texto en tokens.
- El checkpoint precede a la auditoria de SlayerLab y se encontraron coincidencias con preguntas y respuestas individuales de KLEJ DYK y fragmentos de Wikipedia PL y DynaWord en el corpus de entrenamiento; la evaluacion filtrada excluye los registros afectados, pero la puntuacion bruta no, y no se pueden descartar otros solapamientos.
- Diferencias entre implementaciones: la version de Hugging Face usa segmentacion por regex sin el limite nativo de 128 bytes, y las diferencias de version Unicode pueden producir IDs distintos; para evaluar debe usarse el JSON suministrado, no una reconstruccion desde el vocabulario.
- El tokenizador multilingue mejora la compresion en codigo y lenguas extranjeras, pero necesita mas tokens en polaco que el modelo solo-polaco; el equilibrio depende del caso de uso.
- La licencia Apache-2.0 cubre el codigo original y los artefactos del tokenizador en la medida de los derechos del autor, pero no los datasets de terceros ni sus terminos; los textos fuente no se redistribuyen.
- Sin normalizacion ni tokens especiales automaticos: los cuatro IDs reservados no se insertan ni se emparejan como texto literal, lo que exige gestion explicita en el pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciborro/CILLM-Splot-PL-128K
- Perfil del autor: https://huggingface.co/ciborro
- Especificacion del ranking de SlayerLab: https://huggingface.co/spaces/SlayerLab/slayer-of-tokenizers-leaderboard/tree/12e2acd7a8e63de4f8f033de9a2d16f4232eb64b
- Patrones y rangos publicados de OpenAI (tiktoken): https://github.com/openai/tiktoken/blob/main/tiktoken_ext/openai_public.py
