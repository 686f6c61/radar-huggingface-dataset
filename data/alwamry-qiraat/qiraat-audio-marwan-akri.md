# alwamry-qiraat/qiraat-audio-marwan-akri

## Resumen

`qiraat-audio-marwan-akri` es un repositorio de datos de audio publicado por el usuario `alwamry-qiraat` en Hugging Face, no un modelo de lenguaje o de aprendizaje automatico en el sentido estricto. Contiene 6182 ficheros MP3 correspondientes a los 6182 versiculos (ayat) de las 114 suras del Coran, organizados con la ruta `ayat/<sura3><aya3>.mp3` y acompanados de un manifiesto `ayat/manifest.json` con duraciones por versiculo, hashes SHA-256 y pruebas de origen y de limites de corte.

La version 2 del conjunto aplica un criterio de segmentacion basado en el punto medio del silencio medido en el audio, alineando los cortes con los limites de palabra; el manifiesto registra 2356 cortes con silencios inferiores a 120 ms. El repositorio ocupa 3,7 GB y no incluye pesos de modelo, arquitectura, tokenizador ni licencia declarada.

Su relevancia practica es la de un corpus de audio etiquetado a nivel de versiculo, util para construir sistemas de reconocimiento de voz, alineamiento forzado o recuperacion por audio sobre recitaciones coranicas. Al no ser un modelo, las secciones de arquitectura, capacidades y benchmarks de esta ficha se limitan a lo que la informacion disponible permite afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos de audio, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible; contenido en MP3 (6182 ficheros) y manifiesto JSON |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Identificador | `alwamry-qiraat/qiraat-audio-marwan-akri` |
| Autor | `alwamry-qiraat` |
| Tamano del repositorio | 3,7 GB |
| Numero de ficheros de audio | 6182 MP3 |
| Cobertura | 114 suras, 6182 ayat |
| Estructura de rutas | `ayat/<sura3><aya3>.mp3` |
| Manifiesto | `ayat/manifest.json` (duracion por aya, SHA-256, prueba de limites y origen) |
| Version de corte | `cut_version=2-silence-mid` |
| Cortes con silencio inferior a 120 ms | 2356 |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni codigo de entrenamiento. Lo que describe la model card es un procedimiento de segmentacion de audio, no una arquitectura neuronal. La version 2 emplea un criterio de corte en el punto medio del silencio medido sobre la senal (`2-silence-mid`), con el objetivo de que los limites de cada fichero coincidan con los limites de palabra de la recitacion. El manifiesto documenta, por cada versiculo, la duracion, el hash SHA-256 y la evidencia del limite y de la fuente empleada.

El unico parametro tecnico cuantificado en la documentacion es el numero de cortes con silencio corto: 2356 limites con silencios inferiores a 120 ms quedan registrados en el manifiesto. No se indica la fuente original del audio, el recitador, la tasa de muestreo, el bitrate de los MP3 ni el proceso de alineamiento utilizado para derivar los limites de palabra.

## Capacidades

- Almacenamiento y distribucion de 6182 recitaciones en MP3, una por versiculo, con nomenclatura determinista `ayat/<sura3><aya3>.mp3`.
- Segmentacion a nivel de versiculo con cortes situados en el punto medio del silencio medido.
- Trazabilidad por fichero mediante duraciones, hashes SHA-256 y evidencia de limites en `ayat/manifest.json`.
- No es un modelo: no genera texto, no transcribe, no traduce y no expone tool calling, modo de razonamiento ni capacidades multimodales propias. Cualquier capacidad de ASR, alineamiento o recuperacion debe aportarla un modelo externo que consuma este corpus.

## Casos de uso

- Entrenamiento y evaluacion de sistemas de reconocimiento de voz en arabe coranico: los 6182 ficheros etiquetados por versiculo permiten construir pares audio-transcripcion usando el texto canonico del Coran como referencia, sin necesidad de transcripcion manual.
- Alineamiento forzado (forced alignment) a nivel de palabra: los limites de corte documentados en el manifiesto sirven como puntos de anclaje para validar o inicializar alineadores sobre recitacion.
- Recuperacion por audio (audio search): indexar los ficheros por embedding y localizar la sura y aya correspondiente a un fragmento de recitacion consultado.
- Segmentacion de grabaciones largas: usar los limites y duraciones del manifiesto como referencia para dividir recitaciones completas en versiculos con criterio reproducible.
- Deteccion de silencios y control de calidad de audio: los 2356 cortes con silencio inferior a 120 ms permiten auditar casos limite donde la separacion entre versiculos es debil.
- Verificacion de integridad de un corpus distribuido: los SHA-256 del manifiesto permiten comprobar que los ficheros descargados coinciden con la version publicada.
- Construccion de demos de recitacion sincronizada: reproducir audio por versiculo junto al texto para interfaces de lectura o estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: no aplica, el repositorio no contiene pesos de modelo.
- Almacenamiento: 3,7 GB para el repositorio completo; el manifiesto JSON ocupa una fraccion minima del total.
- Procesamiento: la decodificacion de los 6182 MP3 es viable en CPU; no se requiere GPU para consumir el corpus.
- GPU: solo necesaria si se usa el corpus para entrenar o ejecutar modelos de ASR o de embeddings de audio, en cuyo caso los requisitos dependen del modelo consumidor, no de este repositorio.
- Despliegue: distribucion como dataset de Hugging Face; no hay servidor de inferencia, cuantizacion ni formatos GGUF o safetensors asociados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros repositorios de audio coranico ni datasets comparables con los que contrastar cobertura, numero de ficheros, criterio de segmentacion o licencia.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni desplegarse como tal; las expectativas de generacion de texto, codigo o razonamiento no aplican.
- Licencia no declarada: sin licencia explicita no hay autorizacion clara para uso comercial ni para redistribucion derivada; conviene contactar con el autor antes de cualquier uso en produccion.
- Idioma y contenido: el corpus es exclusivamente arabe coranico; no cubre otros idiomas, acentos ni dominios.
- Procedencia del audio no documentada en la informacion disponible: no se indica recitador, cadena de grabacion ni derechos sobre la grabacion original.
- Calidad de segmentacion heterogenea: 2356 de los cortes tienen silencios inferiores a 120 ms, lo que implica limites menos robustos y mayor riesgo de solapamiento o corte abrupto en esos versiculos.
- Sin metadatos de audio: no se documentan tasa de muestreo, bitrate ni canales de los MP3.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o validacion por parte de la comunidad.
- Riesgo de alucinacion: no aplica al repositorio en si, pero cualquier sistema construido sobre el debe validar las transcripciones contra el texto canonico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-marwan-akri
- Manifiesto del corpus (ruta dentro del repositorio): `ayat/manifest.json`
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este conjunto de datos.
