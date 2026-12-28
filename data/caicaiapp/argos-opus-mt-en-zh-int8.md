# caicaiapp/argos-opus-mt-en-zh-int8

## Resumen

`argos-opus-mt-en-zh-int8` es un paquete de traduccion automatica offline de ingles a chino simplificado, empaquetado en formato CTranslate2 con cuantizacion int8 y orientado a inferencia en CPU de dispositivos moviles (Android y similares). Lo publica el usuario `caicaiapp` en Hugging Face y su contenido procede del paquete de idioma `translate-en_zh` v1.9 de Argos Translate (`argos_version: 1.9.0`), cuyo modelo subyacente deriva del proyecto OPUS-MT de Helsinki-NLP.

El modelo resuelve la traduccion EN-ZH sin conexion en entornos con recursos limitados: el repositorio ocupa 0,1 GB y el archivo principal de pesos, `model.bin`, pesa 82.713.318 bytes. La relevancia actual esta en la distribucion para inferencia local: incluye `config.json` con el token BOS `>>cmn_Hans<<`, un vocabulario compartido de 1.367.577 bytes y `source_pieces.txt` (943.701 bytes) con piezas SentencePiece y sus log-probabilidades para tokenizacion Viterbi en el cliente, porque el runtime C++ de CTranslate2 no incorpora tokenizador.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto oficial ni licencia propia del repositorio, mas alla de la licencia CC-BY 4.0 declarada para el modelo original OPUS-MT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion automatica (derivado de OPUS-MT segun la model card); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato CTranslate2) |
| Idiomas soportados | Ingles (origen) y chino simplificado (destino); token BOS `>>cmn_Hans<<` |
| Licencia | CC-BY 4.0 (segun la model card, heredada de OPUS-MT de Helsinki-NLP) |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `shared_vocabulary.json`) empaquetado como `argos-opus-mt-en-zh-int8.zip` de 69.677.786 bytes |

Archivos del repositorio:

| Archivo | Tamano (bytes) | Proposito |
|---|---|---|
| `argos-opus-mt-en-zh-int8.zip` | 69.677.786 | Los cuatro archivos anteriores empaquetados (descarga recomendada) |
| `model.bin` | 82.713.318 | Pesos CTranslate2 en int8 |
| `config.json` | 216 | Configuracion CTranslate2 (BOS/EOS) |
| `shared_vocabulary.json` | 1.367.577 | Vocabulario compartido |
| `source_pieces.txt` | 943.701 | Piezas SentencePiece con log-probabilidades para tokenizador Viterbi en cliente |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura mas alla de indicar que el modelo procede de OPUS-MT de Helsinki-NLP y que se ha convertido a CTranslate2 en precision int8. La referencia citada es el trabajo "OPUS-MT — Building open translation services for the World" (EAMT 2020, Lisboa), de Jörg Tiedemann y Santhosh Thottingal. No hay informacion sobre numero de capas, dimensiones de los embeddings, cabezas de atencion, datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo ajuste con RLHF o DPO.

La innovacion practica del repositorio no esta en el entrenamiento, sino en el empaquetado para inferencia movil: los pesos FILM se redistribuyen sin modificar desde el paquete de Argos Translate y se anade `source_pieces.txt`, exportado de la vocab SentencePiece del paquete, para que un cliente implemente su propio tokenizador Viterbi sin depender de las dependencias de SentencePiece. El `config.json` indica que el texto fuente debe llevar un prefijo `▁` y que se espera el token BOS `>>cmn_Hans<<`.

## Capacidades

- Traduccion automatica de texto de ingles a chino simplificado, en modo offline.
- Inferencia en CPU con pesos cuantizados en int8 y runtime CTranslate2.
- Ejecucion en dispositivos moviles, segun la model card (Android y CPU movil).
- Incluye los datos de tokenizacion (`source_pieces.txt`) para implementar el segmentado en el cliente.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de traducion).
- No hay informacion sobre capacidades multilingues adicionales, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de fichas de producto en una aplicacion Android: se invoca el traductor CTranslate2 con `compute_type="int8"` y se traduce el texto de las fichas EN-ZH en el propio dispositivo, con un archivo de pesos de 82 MB y sin conexion.
- Subtitulado y textos de interfaz offline: el modelo permite traducir cadenas cortas de ingles a chino para apps que funcionan sin red, siempre que se implemente el tokenizador con `source_pieces.txt`.
- Traduccion de correos o mensajes en clientes de escritorio en entornos aislados: al no requerir servicios externos, encaja en despliegues con requisitos de soberania de datos o air-gapped.
- Aplicaciones de apoyo al aprendizaje de ingles en China: permite mostrar la version en chino simplificado de frases y textos cortos generados localmente, con coste de inferencia nulo en CPU.
- Pipelines de datos masivos con proteccion de privacidad: el modelo puede tratar lotes de texto en aplicaciones con licencia compatible (CC-BY 4.0) y sin enviar los datos a un servicio en la nube.
- Prototipado rapido de traductores con CTranslate2: sirve como ejemplo reproducible de integracion de un modelo OPUS-MT int8 en Python con `ctranslate2.Translator("<model_dir>", compute_type="int8")`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 0,1 GB; `model.bin` ocupa 82,7 MB en int8, por lo que la huella en memoria es del orden de decenas de megabytes mas las estructuras de vocabulario (1,4 MB de vocabulario y 0,9 MB de piezas).
- Orientado a CPU de dispositivos moviles y CPUs generales; no necesita GPU.
- Deberia caber en cualquier dispositivo consumer, pero no hay datos oficiales de RAM minima ni de latencia.
- Despliegue mediante CTranslate2 (`ctranslate2.Translator` con `compute_type="int8"`), con tokenizacion externa a cargo del cliente (SentencePiece o Viterbi con `source_pieces.txt`).
- No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; estos runtimes no estan citados en la model card y el formato no es GGUF.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `caicaiapp/argos-opus-mt-en-zh-int8` | no disponible | no disponible | CC-BY 4.0 (declarada) | CTranslate2 int8 | Paquete EN-ZH offline para CPU movil |
| OPUS-MT Helsinki-NLP (EN-ZH) | no disponible | no disponible | CC-BY 4.0 | safetensors / Marian | Modelo original; no se detallan en la informacion proporcionada |
| Argos Translate `translate-en_zh` v1.9 | no disponible | no disponible | CC-BY 4.0 | paquete Argos | Paquete de origen del que se extraen los pesos |

No hay datos comparativos de rendimiento, tamano ni contexto de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no declara pipeline ni etiquetas de idioma en la ficha de Hugging Face; la direccion EN-ZH y la licencia CC-BY 4.0 se deducen de la model card.
- La licencia del paquete es CC-BY 4.0 segun el autor; para uso comercial conviene revisar las obligaciones de atribucion (Tiedemann y Thottingal, OPUS-MT, EAMT 2020) y la licencia de los pesos originales.
- No hay datos de benchmarks, contexto maximo ni cobertura para frases largas; el rendimiento en textos fuera de dominio es desconocido.
- El runtime CTranslate2 no incluye tokenizador: un error en la implementacion del Viterbi con `source_pieces.txt` o en el prefijo `▁` degradara la traduccion.
- No hay informacion sobre sesgos, alucinaciones ni tratamiento de terminos tecnicos o nombres propios en chino simplificado.
- La inferencia es solo EN-ZH; no se documenta traduccion inversa ni otros idiomas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-28: no hay evidencia de uso en produccion ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/caicaiapp/argos-opus-mt-en-zh-int8
- Argos Translate: https://www.argosopentech.com/
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia OPUS-MT: Tiedemann y Thottingal, "OPUS-MT — Building open translation services for the World", EAMT 2020, Lisboa (citado en la model card; no se proporciona enlace en la informacion disponible)
