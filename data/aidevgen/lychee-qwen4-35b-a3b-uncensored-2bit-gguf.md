# aidevgen/Lychee-Qwen4-35B-A3B-Uncensored-2bit-GGUF

## Resumen
Lychee es una distribucion cuantizada a 2 bits (expertos enrutados) de un modelo MoE de 35B de parametros totales y 3B activos de la familia Qwen4, publicada por aidevgen el 1 de enero de 2027. Deriva de los pesos abliterated de mradermacher (`Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF`) y esta pensada para ejecucion local sobre CPU con el motor `aidevgen engine v1.2.7` (binario `llama-server`).

El modelo conserva sin cambios los expertos enrutados del original y almacena los pesos de lectura siempre activa a los niveles de la variante Mango, de modo que cada token lee menos bytes que en el fichero fuente. Forma parte de una familia de tres variantes (Papaya 4-bit, Guava 3-bit y Lychee 2-bit) generadas a partir de los mismos pesos, diferenciandose unicamente en la precision de los expertos.

Es relevante porque permite ejecutar un MoE de 35B con 3B activos en equipos sin GPU, en unos 14,6 GB de memoria tras una sesion corta, con decodificacion especulativa mediante cabecera MTP y una perplexidad de 5,22 sobre el texto de prueba del autor. El modelo es uncensored (abliterated), es decir, sin alineamiento de seguridad integrado, y se distribuye bajo la licencia comunitaria propia `aidevgen-community-license-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos) con cabecera MTP para decodificacion especulativa |
| Parametros totales | 1.875.743.488 (metadatos del Hub); la nomenclatura del modelo indica 35B totales |
| Parametros activos | 3B (segun el nombre del modelo: 35B-A3B) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia; ampliable a 16384, 32768, etc. a costa de memoria |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados en IQ2_S (3 de 120 tensores en IQ3_S); pesos siempre activos a niveles tipo Mango; exactamente la tabla del autor indica 2-bit para Lychee frente a 3-bit IQ3_S (Guava) y 4-bit Q4_K con 20 de 120 tensores en Q6_K (Papaya). KV cache con `-ctk q4_0 -ctv q4_0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF, dividido en dos partes (`Lychee-Qwen4-35B-A3B-00001-of-00002.gguf` y `00002-of-00002`), acompa\~nado de `draft_vocab_65536.txt` y `mtphead-Qwen4-35B-A3B-Q5_K.gguf` |

## Arquitectura y entrenamiento
Lychee es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con pesos ruteados del original sin modificar y pesos de lectura siempre activa re-cuantizados a los niveles de la variante Mango. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni la posible aplicacion de RLHF o DPO; no es un modelo propio, sino una reempaquetado cuantizado de los pesos abliterated de mradermacher.

La innovacion practica de esta release esta en la combinacion de precisiones: los 120 tensores de expertos ruteados se almacenan en IQ2_S (tres de ellos en IQ3_S), lo que reduce tanto el tamano en disco (24,26 GB en ambos ficheros) como los bytes leidos por token (1,77 GB, una cifra de lectura, no de velocidad). Ademas incorpora una cabecera MTP (multi-token prediction) en Q5_K y un vocabulario reducido de decodificacion especulativa (`draft_vocab_65536.txt`), con parametros de spec decoding (`--spec-type draft-mtp`, `--spec-draft-n-max 3`, `--spec-draft-p-min 0.75`).

## Capacidades
- Generacion de texto conversacional en ingles, con pipeline `text-generation` y etiqueta `conversational`.
- Inferencia local en CPU mediante `llama.cpp`/`llama-server` con `-ngl 0`, es decir, sin offload a GPU.
- Decodificacion especulativa con borrador MTP nativo y vocabulario de borrador de 65536 tokens.
- Cache RAM de 8192 MB (`--cache-ram 8192`) y gestion de contexto con perfil de calidad `balanced`.
- Modo sin rechazos (abliterated): el autor indica que se han eliminado las negativas incorporadas del modelo original.
- Soporte de contexto configurable (8192 por defecto, ampliable).
- Atencion Flash (`-fa on`) habilitada en el arranque.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio o razonamiento multi-paso; no disponibles.

## Casos de uso
- Chat local en CPU: el modelo esta dise\~nado para ejecutarse en un PC sin GPU con `llama-server`, arrancando con `-c 8192` (unos 6.100 palabras de contexto) y un servidor web local en `http://127.0.0.1:8080`, por lo que es adecuado para asistentes personales sin dependencias de nube.
- Equipos con poca memoria: con 14,6 GB de memoria tras una sesion corta y 24,26 GB de descarga total, permite desplegar un MoE de 35B en estaciones de trabajo que no soportarian las variantes de 4-bit (33,36 GB / 23,7 GB).
- Evaluacion comparativa de cuantizaciones: la familia Papaya/Guava/Lychee comparte pesos siempre activos, cabecera MTP y tabla n-gram, de modo que sirve para medir el impacto de reducir los expertos de 4 a 2 bits sobre perplexidad y acierto en tareas puntuales.
- Experimentos de research sobre abliteration: permite reproducir el efecto de eliminar negativas en un MoE y medir el compromiso entre calidad y censura en un modelo local.
- Generacion de texto en offline o sin red: no requiere conexion para la inferencia una vez descargado, util en entornos aislados o con requisitos de privacidad.
- Prototipos de decodificacion especulativa: el comando de arranque documenta todos los parametros MTP (`--spec-draft-n-min`, `--spec-draft-n-max`, `--spec-draft-p-min`, `--spec-draft-vocab`), por lo que puede usarse como banco de pruebas para ajustar borradores.
- Escenarios en ingles unicamente: al declarar solo `en`, es apto para contenido y conversaciones en ingles, no para produccion multilingue.

## Benchmarks y rendimiento
El autor publica una comparativa interna de las tres variantes sobre su propio texto de prueba (perplexidad, menor es mejor) y una prueba de 20 preguntas; no son benchmarks estandar del tipo MMLU o HumanEval y no consta ninguno de esos.

| Metrica | Papaya (4-bit) | Guava (3-bit) | Lychee (2-bit) |
|---|---|---|---|
| Expertos ruteados | Q4_K (20 de 120 tensores en Q6_K) | IQ3_S | IQ2_S (3 de 120 en IQ3_S) |
| Descarga, ambas partes | 33,36 GB | 27,70 GB | 24,26 GB |
| Memoria tras sesion corta | 23,7 GB | 18,0 GB | 14,6 GB |
| Bytes leidos por token | 2,05 GB | 1,88 GB | 1,77 GB |
| Perplexidad sobre texto de prueba | 3,86 | 4,56 | 5,22 |
| Prueba de 20 preguntas | 20 de 20 | 19 de 20 | 19 de 20 |

Notas del autor sobre la medida: las tres variantes se comprobaron en un mismo PC, solo con procesador; el arranque de Lychee se hizo desde ficheros ya presentes en disco y se le hicieron 2 preguntas. No se detallan velocidades de inferencia (tokens por segundo) ni latencias.

## Requisitos de hardware
- Memoria: 14,6 GB tras una sesion corta segun el autor; se recomienda margen para cache RAM de 8192 MB (`--cache-ram 8192`) y la cache KV en `q4_0` para clave y valor.
- Disco: 24,26 GB para los dos ficheros GGUF; el primer arranque descarga Lychee, aproximadamente 26 GB incluyendo la cabecera borradora, por lo que conviene reservar espacio.
- GPU: no requiere GPU; el arranque de referencia usa `-dev none -ngl 0`, es decir, todas las capas en CPU. No se proporcionan recomendaciones de GPU concretas (A100, H100, RTX 4090) ni hilos optimos por modelo de CPU: el parametro `-t 12` corresponde a los nucleos fisicos del PC de prueba y debe ajustarse al equipo.
- Despliegue: `llama-server` del `aidevgen engine v1.2.7` (paquetes `aidevgen-windows-x64.zip` y `aidevgen-linux-x64.tar.gz`), con `-hf aidevgen/Lychee-Qwen4-35B-A3B-Uncensored-2bit-GGUF` y `--hf-file Lychee-Qwen4-35B-A3B-00001-of-00002.gguf`. Al ser GGUF, es compatible con el ecosistema `llama.cpp`; no se documentan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles; el autor aclara que los "bytes leidos por token" son un recuento, no una velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplexidad (autor) | Prueba 20 preguntas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Lychee (2-bit) | 35B-A3B | 8192 | IQ2_S / IQ3_S (expertos) | 5,22 | 19 de 20 | aidevgen-community-license-1.0 | Hugging Face, repo de 25,9 GB |
| Guava (3-bit) | 35B-A3B | 8192 | IQ3_S (expertos) | 4,56 | 19 de 20 | aidevgen-community-license-1.0 | Hugging Face, 27,70 GB |
| Papaya (4-bit) | 35B-A3B | 8192 | Q4_K / Q6_K (expertos) | 3,86 | 20 de 20 | aidevgen-community-license-1.0 | Hugging Face, 33,36 GB |
| Mango (sin abliterar) | 35B-A3B | 8192 | niveles propios | no disponible | no disponible | aidevgen-community-license-1.0 | Hugging Face |
| Modelo base abliterated (mradermacher) | 35B-A3B | no disponible | i1-GGUF | no disponible | no disponible | no disponible | Hugging Face |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos de otros autores.

## Limitaciones y advertencias
- El modelo es uncensored/abliterated: el autor indica que se eliminaron las negativas incorporadas y que no esta alineado con criterios de seguridad. El contenido generado es responsabilidad del usuario.
- La cuantizacion a 2 bits degrada la calidad: la perplexidad sube de 3,86 (Papaya) a 5,22 (Lychee) y la prueba de 20 preguntas baja de 20/20 a 19/20, ademas de implicar riesgos de alucinacion y coherencia superiores a los de las variantes de 3 y 4 bits.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Contexto por defecto de 8192 tokens (unos 6.100 palabras); al ampliarlo se consume mas memoria.
- Licencia comunitaria propia `aidevgen-community-license-1.0`: deben revisarse las condiciones del fichero LICENSE antes de un uso comercial; no es una licencia estandar de codigo abierto.
- Dependencia de motor y herramientas: el autor exige `aidevgen engine v1.2.7` y advierte de que el lanzador de esa version no tiene un nombre `--model` para Lychee, por lo que hay que usar el comando del Quick start.
- Procedencia: es una recuantizacion de pesos de terceros (mradermacher), sin detalle de datos de entrenamiento, RLHF/DPO ni evaluaciones independientes.
- Reputacion y adopcion nulas en el momento de la ficha (0 descargas, 0 likes, creado el 2027-01-01); se recomienda validar la calidad en el propio caso de uso antes de produccion.
- El primer arranque requiere descargar unos 26 GB, por lo que se precisa espacio en disco y conexion.
- Las mediciones de rendimiento publicadas por el autor son internas y no siguen metodologias de benchmark estandar.

## Enlaces
- Hugging Face: https://huggingface.co/aidevgen/Lychee-Qwen4-35B-A3B-Uncensored-2bit-GGUF
- Papaya (4-bit): https://huggingface.co/aidevgen/Papaya-Qwen4-35B-A3B-Uncensored-GGUF
- Guava (3-bit): https://huggingface.co/aidevgen/Guava-Qwen4-35B-A3B-Uncensored-3bit-GGUF
- Mango (modelo estandar): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Motor aidevgen, ultima release: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
