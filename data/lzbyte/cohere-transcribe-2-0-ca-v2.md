# LzByte/cohere-transcribe-2.0-ca-v2

## Resumen

Cohere Transcribe 2.0 CA v2 es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, desarrollado por el usuario independiente LzByte. El modelo base no soporta catalan, por lo que este fine-tune anade esa capacidad y ademas maneja grabaciones en las que se alternan catalan y castellano en una misma locucion (code-switching). Se distribuye con licencia Apache 2.0 y esta pensado para transcripcion con puntuacion, mayusculas y marcas de tiempo a nivel de palabra.

El modelo mantiene exactamente la arquitectura, el tamano y el coste de inferencia del modelo base: 2.147 millones de parametros (2,15B) en un encoder de 48 capas y un decoder de 8 capas. El ajuste se realizo mediante un adaptador LoRA de rango 32 (70 millones de parametros, el 3,3% del total) que posteriormente se fusiono en los pesos, de modo que el modelo publicado no anade parametros respecto al original. Se entreno con unas 2.040 horas de audio en la mezcla final (1.770 horas de catalan y 270 de castellano), procesando unas 5.400 horas en total a lo largo de 54.226 pasos en cuatro etapas.

Es relevante para quien necesite ASR de calidad en catalan, un idioma historicamente mal cubierto por los sistemas generalistas. Segun los resultados publicados por el autor, supera a Whisper large-v3 y a dos fine-tunes catalanes de Whisper (AINA y BSC) en habla leida y parlamentaria, y mejora sustancialmente al modelo base en todos los conjuntos catalanes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Cohere Transcribe 2.0): 48 capas de encoder y 8 de decoder |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 34 segundos) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Catalan (central, valenciano, balear, noroccidental y septentrional) y castellano, incluido code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Cohere Transcribe 2.0: un transformer encoder-decoder para secuencias audio-texto, con 48 capas en el encoder y 8 en el decoder, y 2,15B de parametros. El ajuste se hizo con LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atencion y feed-forward de las 48 capas del encoder y las 8 del decoder, lo que supuso 70,0 millones de parametros entrenables (65,0M en el encoder y 5,0M en el decoder), el 3,3% del modelo base. Tambien se entrenaron los embeddings de dos tokens de prompt (etiquetas de idioma catalan y de ausencia de puntuacion). El adaptador se fusiono en los pesos finales, por lo que el modelo publicado tiene exactamente el mismo numero de parametros que el base.

Los datos de entrenamiento suman unas 2.040 horas en la mezcla final: aproximadamente 1.770 horas de catalan y 270 de castellano, este ultimo incluido para preservar la precision del modelo base en castellano. Se procesaron unas 5.400 horas de audio porque los clips se muestrean mas de una vez. El entrenamiento consto de 54.226 pasos en cuatro etapas, con unas 26 horas de computo en una unica RTX 5080. Se aplico aumentacion de datos simulando degradacion de telefono, videollamada y reverberacion de sala en parte de las muestras. Los segmentos de audio tienen una duracion maxima de 34 segundos. Ademas, se anadio el codigo de idioma `ca` a la lista de idiomas de la plantilla de prompt (`chat_template.jinja`).

## Capacidades

- Transcripcion de voz a texto en catalan (cinco variedades dialectales) y en castellano, con deteccion automatica del idioma.
- Manejo de code-switching: grabaciones en las que catalan y castellano se alternan dentro de la misma locucion.
- Salida con puntuacion y mayusculas, y numeros escritos como digitos.
- Marcas de tiempo a nivel de palabra.
- Robustez ante degradacion acustica (telefono, videollamada, reverberacion) gracias a la aumentacion durante el entrenamiento.
- Mismo coste de inferencia y mismo codigo de carga que el modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de medios audiovisuales en catalan: programas de television, radio y pódcasts, con salida puntuada y marcas de tiempo por palabra que facilitan la generacion de subtitulos sincronizados.
- Subtitulado de video para plataformas: el modelo produce texto con mayusculas y puntuacion, y las marcas de tiempo permiten alinear los subtitulos con el audio sin post-procesado manual intensivo.
- Actas y transcripcion de sesiones parlamentarias o reuniones institucionales: en el conjunto de habla parlamentaria el modelo obtiene un WER del 9,5%, muy por debajo de Whisper large-v3 (30,5%) y de los fine-tunes catalanes de Whisper (15,5% y 27,7%).
- Atencion al cliente y centros de contacto en Cataluna: transcripcion de llamadas telefonicas con degradacion acustica simulada durante el entrenamiento, util para analitica de conversaciones y control de calidad.
- Documentacion clinica o legal dictada: la salida con puntuacion, mayusculas y digitos reduce el trabajo de revision posterior en entornos donde se dicta texto.
- Investigacion en linguistica y corpus orales: la deteccion automatica de idioma y el soporte de code-switching permiten procesar entrevistas y grabaciones de campo con hablantes bilingues.
- Accesibilidad: generacion de transcripciones en directo o diferidas de clases, conferencias y eventos en catalan y castellano.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %), menor es mejor. Todos los sistemas se evaluan de la misma forma sobre las mismas grabaciones, ignorando mayusculas y puntuacion y normalizando numeros a digitos.

| Conjuntos de prueba | Cohere base | Whisper large-v3 | AINA Whisper | BSC Whisper | Primera version | Este modelo |
|---|---|---|---|---|---|---|
| Catalan, habla leida (3 conjuntos, 2.634 grabaciones) | 72,8 | 9,2 | 8,2 | 4,6 | 4,4 | **3,6** |
| Catalan, habla espontanea de video online (518 grabaciones) | 75,6 | 14,4 | **5,9** | 9,3 | 8,6 | 8,1 |
| Catalan, habla parlamentaria (2 conjuntos, 2.792 grabaciones) | 72,5 | 30,5 | 27,7 | 15,5 | 15,4 | **9,5** |
| Catalan y castellano en la misma grabacion (2 conjuntos, 575 grabaciones) | 45,5 | 22,9 | 22,9 | 16,7 | 11,7 | **11,0** |
| Castellano (3 conjuntos, 1.758 grabaciones) | **3,9** | 5,7 | 5,9 | 5,6 | 4,4 | 4,5 |

Notas del autor relevantes para interpretar la tabla: ninguna grabacion de prueba se uso para entrenar el modelo, pero los datos de entrenamiento incluyen otras grabaciones de las mismas fuentes que varios de estos conjuntos, lo que favorece a este modelo frente a sistemas que no han visto esas fuentes. Los conjuntos parlamentarios son la version publica con voces anonimizadas; BSC Whisper se entreno con las grabaciones originales y sus autores reportan tasas de error sustancialmente menores en ellas. En el conjunto de video online, las transcripciones de referencia son literales e incluyen muletillas y repeticiones que este modelo omite por diseno; excluyendo muletillas y repeticiones, este modelo obtiene 6,6%, AINA Whisper 4,9% y BSC Whisper 7,8%. En castellano, el adaptador esta fusionado en los pesos y no se puede desactivar; la columna del Cohere base es el resultado sin el.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 2,15B parametros. En bfloat16 requiere aproximadamente 4,3 GB solo para los pesos; con overhead de activaciones y buffers de audio, se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM. El autor entreno el adaptador en una RTX 5080, lo que confirma que la inferencia cabe holgadamente en GPU de consumo.
- GPU de consumo: si, cabe en RTX 4090, RTX 4080, RTX 5080 y en tarjetas de gama media con 8-12 GB. En cuantizaciones de 8 bits o 4 bits cabria en GPUs con 6 GB o menos, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria principal, con una revision de desarrollo fijada en `requirements.txt`). No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo audio-texto, el ecosistema de despliegue es mas limitado que en modelos de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de inferencia es identico al del modelo base Cohere Transcribe 2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER catalan leido | WER parlamentario | WER code-switching | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (Cohere Transcribe 2.0 CA v2) | 2,15B | ca, es | 3,6 | 9,5 | 11,0 | Apache 2.0 |
| Cohere Transcribe 2.0 (base) | 2,15B | es y otros (sin ca) | 72,8 | 72,5 | 45,5 | No disponible en la informacion |
| Whisper large-v3 | 1,55B | Multilingue | 9,2 | 30,5 | 22,9 | MIT |
| AINA Whisper (whisper-large-v3-ca-3catparla) | 1,55B | ca | 8,2 | 27,7 | 22,9 | No disponible en la informacion |
| BSC Whisper (whisper-bsc-large-v3-cat) | 1,55B | ca | 4,6 | 15,5 | 16,7 | No disponible en la informacion |

El modelo destaca en habla leida y parlamentaria, donde supera a todos los sistemas comparados. En habla espontanea de video online, AINA Whisper obtiene mejor WER bruto (5,9 frente a 8,1), aunque al excluir muletillas y repeticiones el resultado se invierte (6,6 frente a 4,9). En castellano, el modelo base Cohere conserva la mejor cifra (3,9 frente a 4,5).

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos por acento, edad o genero. La cobertura dialectal del catalan se limita a las cinco variedades indicadas; otras variantes pueden degradar el WER.
- Alucinacion: como todo sistema ASR, puede producir transcripciones plausibles pero incorrectas en audio con ruido extremo, solapamiento de voces o vocabulario muy especializado. No se documentan tasas de alucinacion.
- Contexto: los segmentos de audio estan limitados a 34 segundos; audios mas largos requieren segmentacion previa.
- Idioma: fuera de catalan y castellano el modelo no esta disenado para transcribir con precision. La deteccion automatica de idioma puede fallar en grabaciones muy cortas o con poco habla.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Cohere Transcribe 2.0 puede tener sus propias condiciones que conviene verificar antes de desplegar en produccion.
- Entrenamiento: requiere una revision de desarrollo de transformers; la version estable puede no cargar el modelo. El adaptador de castellano esta fusionado y no se puede desactivar.
- Evaluacion: parte de los datos de entrenamiento provienen de las mismas fuentes que varios conjuntos de prueba, lo que puede inflar los resultados frente a sistemas que no han visto esas fuentes. Los conjuntos parlamentarios usan voces anonimizadas, lo que penaliza a los modelos entrenados con las grabaciones originales.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un fine-tune independiente no publicado por Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca-v2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Primera version del fine-tune: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca
- AINA Whisper: https://huggingface.co/projecte-aina/whisper-large-v3-ca-3catparla
- BSC Whisper: https://huggingface.co/BSC-LT/whisper-bsc-large-v3-cat
