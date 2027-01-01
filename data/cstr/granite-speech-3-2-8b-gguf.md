# cstr/granite-speech-3.2-8b-GGUF

## Resumen

`cstr/granite-speech-3.2-8b-GGUF` es un repositorio de cuantizaciones en formato GGUF del modelo `ibm-granite/granite-speech-3.2-8b`, publicado por el usuario `cstr` y destinado al motor de reconocimiento automático del habla CrispASR. No se trata de un modelo nuevo: el autor solo ha realizado conversión de formato y cuantización, sin reentrenamiento, fine-tuning ni cambios de arquitectura, vocabulario o capacidades respecto al modelo original de IBM Granite.

El modelo base es un sistema de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) de la familia Granite Speech 3.2 de IBM, con 8.684.862.330 parámetros en total y soporte documentado únicamente para inglés. Su relevancia práctica radica en que permite ejecutar un modelo de ASR de casi 8,7 mil millones de parámetros en entornos locales mediante cuantización de 4, 5 y 8 bits, con tamaños de fichero entre 6,7 GB y 10,1 GB, lo que facilita el despliegue en GPUs de consumo.

El repositorio se distribuye bajo licencia Apache 2.0, la misma del modelo original, y acumula 3463 descargas en Hugging Face. La model card advierte de que las cuantizaciones `q4_k` y `q8_0` publicadas antes del 29 de diciembre de 2026 tenían defectos graves (alucinaciones de palabras en `q4_k` y fallo de carga en `q8_0`), por lo que es imprescindible descargar las versiones actualizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia IBM Granite Speech 3.2; el repositorio solo contiene la conversion a GGUF) |
| Parametros totales | 8.684.862.330 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (8 bits, 10,1 GB), q5_0 (5 bits, 7,0 GB), q4_k (4 bits K-quant, 6,7 GB; 6 bits en `ffn_down` y `attn_v`, 8 bits en el embedding y la salida) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 30,5 GB |
| Motor de inferencia previsto | CrispASR |
| Tarea (pipeline) | automatic-speech-recognition |

## Arquitectura y entrenamiento

No se dispone de informacion en la documentacion proporcionada sobre la arquitectura interna del modelo base `ibm-granite/granite-speech-3.2-8b` (tipo de transformer, composicion del codificador de audio, mecanismo de fusion audio-texto, etc.). El repositorio `cstr/granite-speech-3.2-8b-GGUF` unicamente aplica conversion de formato y cuantizacion a GGUF: no hay entrenamiento, fine-tuning, fusion de modelos ni destilacion, y no se modifica la arquitectura, el vocabulario ni las capacidades. La unica diferencia respecto al original es la representacion numerica de los pesos.

Respecto a los datos de entrenamiento, la model card remite completamente al proveedor original (IBM Granite) y declara explicitamente que este repositorio no ha utilizado, anadido ni seleccionado datos de entrenamiento. Segun la nota sobre el Reglamento (UE) 2024/1689 (Ley de IA), los autores originales siguen siendo los proveedores del modelo y la conversion de formato no convierte a este repositorio en proveedor de un nuevo modelo de proposito general.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles, segun el pipeline declarado `automatic-speech-recognition`.
- Ejecucion local mediante el motor CrispASR con ficheros GGUF cuantizados.
- Generacion de texto no verificada en la documentacion disponible; las capacidades adicionales del modelo base (razonamiento, codigo, tool calling, agentes) no estan documentadas en la informacion proporcionada.
- Soporte multilingue: no disponible; solo consta el idioma ingles.
- No se documentan capacidades de vision, audio adicional, modo de razonamiento extendido ni function calling.

## Casos de uso

- Transcripcion local de reuniones en ingles: el modelo puede ejecutarse con el fichero `q4_k` (6,7 GB) en una GPU de consumo mediante CrispASR, permitiendo transcribir grabaciones sin enviar audio a servicios en la nube y con un peso de casi 8,7 mil millones de parametros.
- Procesamiento de audio en portatil con GPU de 8 GB: la cuantizacion `q4_k` reduce el modelo a 6,7 GB, de modo que cabe en tarjetas como la RTX 4060 Ti o la RTX 3070 y permite transcribir ficheros `audio.wav` con el comando `crispasr -m granite-speech-3.2-8b-q4_k.gguf -f audio.wav`.
- Archivo y indexacion de contenidos audiovisuales: en entornos con mas VRAM, la cuantizacion `q8_0` (10,1 GB) puede usarse offline para generar transcripciones de calidad cercana al modelo original antes de indexar los textos en un motor de busqueda.
- Prototipado de ASR en el borde del sistema (edge): los ficheros GGUF pueden distribuirse dentro de una imagen de contenedor o en un dispositivo con GPU embebida para transcripcion de comandos de voz o notas dictadas en ingles.
- Evaluacion comparativa de cuantizaciones: un equipo de investigadores puede ejecutar las tres variantes (`q4_k`, `q5_0`, `q8_0`) sobre el mismo conjunto de audio para medir el compromiso entre calidad de transcripcion y memoria consumida.
- Despliegue conforme a requisitos de residencia de datos: al ser Apache 2.0 y ejecutarse localmente con CrispASR, el modelo puede integrarse en entornos cerrados (sanidad, legal, administracion) donde el audio no puede salir de la organizacion ni enviarse a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,7 GB con `q4_k`, 7,0 GB con `q5_0` y 10,1 GB con `q8_0`, mas el margen adicional para el codificador de audio y las activaciones (no cuantificado en la documentacion).
- Cabe en GPU de consumo: si, con `q4_k` en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y con `q5_0` en tarjetas de 8-12 GB; `q8_0` requiere al menos 12-16 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, A100, H100 o L40S permiten `q8_0` con holgura, y las RTX 4080/4090 cubren las tres variantes.
- Opciones de despliegue: CrispASR (motor indicado en la model card, comando `crispasr -m <fichero.gguf> -f audio.wav`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.
- Nota de descarga: la model card advierte de que la libreria de descarga de Hugging Face se corta a los 3,0 GB en el fichero `q5_0`, por lo que conviene bajarlo con el navegador o con `curl -LO` y verificar el tamano del fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| cstr/granite-speech-3.2-8b-GGUF | 8,68 mil millones | no disponible | ingles | Apache 2.0 | GGUF (q4_k, q5_0, q8_0) | sin benchmarks publicados |
| ibm-granite/granite-speech-3.2-8b | 8,68 mil millones (mismos pesos) | no disponible | ingles | Apache 2.0 | safetensors / formato original | no disponible |
| Whisper large-v3 (referencia de ASR abierto) | alrededor de 1,55 mil millones | no disponible | multilingue | MIT | safetensors, GGUF via terceros | no disponible en esta informacion |
| Otros modelos ASR abiertos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de otras cuantizaciones GGUF del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para otros idiomas sin verificar el modelo base.
- Riesgo de alucinacion documentado: la model card indica que las versiones de `q4_k` anteriores al 29 de diciembre de 2026 insertaban palabras que no se habian dicho en 3 de cada 7 grabaciones probadas.
- Defecto de carga documentado: las versiones de `q8_0` anteriores al 29 de diciembre de 2026 no cargaban; descargue siempre las versiones actualizadas.
- El fichero `q5_0` tiene el tamano registrado de forma incorrecta en Hugging Face (la libreria se corta a los 3,0 GB); verifique el tamano tras la descarga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio no otorga ningun derecho que la licencia original no conceda; las cuestiones sobre datos de entrenamiento, copyright o capacidades son responsabilidad del proveedor original (IBM Granite).
- No es un modelo nuevo ni reentrenado: cualquier limitacion o sesgo del modelo base `ibm-granite/granite-speech-3.2-8b` se hereda intacta.
- No hay documentacion en este repositorio sobre longitud de contexto, sesgos especificos, comportamiento en audio ruidoso o soporte de tool calling y agentes.
- La evaluacion de conformidad con la Ley de IA de la UE (Art. 53) recae sobre los autores originales del modelo, no sobre este repositorio de cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/granite-speech-3.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-3.2-8b
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
- Otros enlaces relevantes: no disponible (los resultados de busqueda web obtenidos corresponden a usos homonimos de la sigla CSTR en ingenieria quimica y programacion, no relacionados con este modelo).
