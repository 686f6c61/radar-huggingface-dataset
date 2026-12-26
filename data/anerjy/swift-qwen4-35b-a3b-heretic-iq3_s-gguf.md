# anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF es una cuantizacion GGUF de 3 bits (tipo IQ3_S, con tabla n-gram en IQ4_NL) del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicada por el usuario anerjy. El modelo base es una derivacion de Qwen4-35B-A3B de Alibaba Cloud, con arquitectura MoE (mezcla de expertos) y vision integrada, ya que la pipeline declarada es image-text-to-text. El paquete esta pensado para ejecutarse en un Mac con Apple Silicon M1 o M2 y 16 GB de memoria, mediante un esquema de expertos parcialmente en disco.

La relevancia practica de esta publicacion es que demuestra un despliegue local de un MoE de 35.000 millones de parametros con capacidad de imagen y texto en hardware de consumo Apple Silicon, combinando cuantizacion de 3 bits, carga selectiva de expertos desde disco, modelo borrador para decodificacion especulativa y una pagina web local compatible con la API de OpenAI. El repo ocupa 28,1 GB y los metadatos del Hub registran 56.376.690.560 parametros con pesos completos.

La edicion "Heretic" sustituye 44 matrices del checkpoint original por versiones modificadas del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, con el objetivo declarado de eliminar restricciones de contenido. El resto de tensores se conserva byte a byte respecto al GGUF de ukisai. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision, segun tags `qwen4_moe` y pipeline `image-text-to-text` |
| Parametros totales | 56.376.690.560 (metadatos Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible de forma explicita (la nomenclatura A3B sugiere ~3 mil millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3 bits) para las matrices principales; IQ4_NL para la tabla n-gram; cuantizacion con imatrix |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta publicacion) |

Otros datos del repo: tamano 28,1 GB, 0 descargas, 0 likes, creado y actualizado el 2026-12-26, compatible con endpoints, region US.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, esto es, un transformer de mezcla de expertos en el que solo una fraccion de los parametros se activa por token, lo que permite mantener decenas de miles de millones de parametros totales con un coste de inferencia cercano al de un modelo mucho menor. La pipeline image-text-to-text indica que el check multimedia incluye un modulo de vision que acepta imagenes como entrada junto al texto. Los 56.376.690.560 parametros de los metadatos del Hub corresponden al checkpoint completo; los 35B-A3B de la nomenclatura no coinciden exactamente con ese recuento y el autor no documenta el desglose ni el numero de capas, cabezas o dimension de contexto.

La publicacion no entrena un modelo nuevo: parte del GGUF `Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S.gguf` de ukisai/Swift-Qwen4-35B-A3B-GGUF (revision 660ec6cb) y le superpone las 44 matrices modificadas del checkpoint OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (revision 957ef262), requantizadas con el codigo propio de ggml al tipo que tenian en el archivo y escritas sobre las originales. El resto de tensores se mantiene identico byte a byte, y la tabla n-gram IQ4_NL proviene sin cambios del mismo repositorio. No se documentan datos de entrenamiento, tokens, composicion del dataset ni procesos de RLHF o DPO; la edicion Heretic, segun la nomenclatura del autor, busca reducir la censura del modelo base.

Tecnicas de inferencia documentadas en la model card: decodificacion especulativa con el modelo borrador RadixArk/Qwen4-35B-A3B-Dflash2, carga parcial de expertos con aproximadamente un tercio residente en memoria y el resto leido de disco bajo demanda, uso de un script de arranque que ejecuta el motor en un entorno aislado de red y sistemas de archivos, y un servidor HTTP local con interfaz web en el puerto 18190 y endpoint `/v1` compatible con OpenAI. El motor citado es qwen4m1 2.0.0 con la pagina Splash for M1 1.8.0, y se exige macOS 26.4 o superior y 37 GB de disco libre.

## Capacidades

- Generacion de texto conversacional de multiples turnos.
- Razonamiento con modo "thinking" conmutable (etiquetas think activables o desactivables desde la interfaz).
- Entrada de imagen y texto (image-text-to-text): lectura de recibos, tablas, letra pequena y campos estructurados.
- Cuantizacion GGUF cargable por motores compatibles con el formato y el arquitectura `qwen4_moe`.
- Servidor HTTP local con API estilo OpenAI en `/v1`, lo que permite su uso como endpoint compatible con clientes existentes.
- Decodificacion especulativa mediante modelo borrador Qwen4-35B-A3B-Dflash2 cuando se usa el script de arranque del autor.
- Idioma de la documentacion: ingles; idiomas reales soportados no especificados en la informacion disponible.
- No se documentan capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Extraccion de campos de recibos y facturas: la model card reporta 312 de 312 campos correctos en pruebas sobre recibos, tablas y letra pequena; el modelo combina vision y salida estructurada en una sola pasada.
- Asistente personal local en un Mac M1 o M2 con 16 GB: el consumo de 10,4 GB en ejecucion permite mantener el modelo residente junto al navegador y aplicaciones ligeras, sin enviar datos a la nube.
- Analisis de documentos con imagenes en entornos sin conexion: el script de arranque aisla el motor a nivel de red, por lo que es adecuado para equipos con requisitos de confidencialidad.
- Integracion con clientes compatibles con OpenAI: el endpoint `/v1` en 127.0.0.1:18190 permite conectar herramientas de desarrollo, notebook y scripts existentes sin adaptar el cliente.
- Prototipado de razonamiento matematico de nivel escolar y universitario: la evaluacion declarada con GSM8K (145/150) y fisica MMLU (144/150) es coherente con aplicaciones de resolucion de problemas con explicacion paso a paso.
- Pruebas de modelos MoE en Apple Silicon: el paquete sirve como referencia reproducible para medir latencia y throughput con carga parcial de expertos, con un rendimiento estimado de unos 15 tokens/s y 0,13 GB leidos de disco por palabra generada.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K | 145 / 150 | Evaluacion del autor con 300 preguntas en total |
| MMLU fisica | 144 / 150 | Misma evaluacion; el build de 4 bits del autor obtiene 290-292 sobre 300 |
| Total 300 preguntas | 289 / 300 correctas | Agregado declarado por el autor |
| Lectura de imagenes | 312 / 312 campos correctos | Recibos, tablas y letra pequena sinteticos |
| Memoria en uso | 10,4 GB | Medido segun el autor |
| E/S de disco | ~0,13 GB leidos por palabra generada | Con carga parcial de expertos |
| Throughput esperado | ~15 tokens/s | Estimacion del autor a partir de mediciones con un archivo de 2 bits (25-30 tokens/s), no verificado en un M1 real |

No se han publicado resultados de MMLU completo, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: 37 GB libres segun el script de instalacion; el repo GGUF ocupa 28,1 GB.
- Memoria: 10,4 GB en ejecucion segun el autor; objetivo declarado MAC M1 o M2 con 16 GB de RAM.
- Sistema operativo: macOS 26.4 o superior para el script `setup.sh` y el motor qwen4m1.
- GPU: el flujo documentado es Apple Silicon M1 o M2; no se documentan requisitos para GPU discretas de NVIDIA o AMD.
- Cabe en consumer GPU: si, segun el fabricante, en Mac con M1 o M2 de 16 GB; para el build de 3 bits en GPU dedicada no hay datos disponibles.
- Despliegue: motor qwen4m1 2.0.0 con Splash for M1 1.8.0, script `start.sh` y servidor HTTP en 127.0.0.1:18190. No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque el formato GGUF sugiere compatibilidad parcial con motores GGUF que soporten `qwen4_moe` y la parte de vision; no confirmado.
- Latencia y throughput: estimacion del propio autor de unos 15 tokens/s en M1, condicionada a que un tercio de los expertos quede en RAM y el resto se lea de disco; no medido aun en un M1 real.
- Recomendacion operativa del autor: cerrar otras aplicaciones grandes antes de arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF (este) | 35B-A3B (56,3e9 en metadatos) | no disponible | apache-2.0 | GGUF 3 bits | Edicion Heretic, 44 matrices sustituidas, vision, script para M1/M2 16 GB |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B-A3B | no disponible | apache-2.0 (hereda) | GGUF | Checkpoint de partida; el archivo GSQ-RCO-IQ3_S es el origen de los tensores no sustituidos |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B-A3B | no disponible | apache-2.0 (hereda) | no disponible | Origen de las 44 matrices Heretic; variante sin censura |
| Qwen4-35B-A3B (Alibaba Cloud) | 35B-A3B | no disponible | no disponible en la informacion | no disponible | Modelo original del que derivan las anteriores |

No hay datos de contexto ni de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Alucinacion: como cualquier LLM cuantizado a 3 bits, puede generar contenido facturado pero incorrecto; el ajuste a IQ3_S reduce precision respecto al checkpoint original.
- Censura modificada: las 44 matrices sustituidas eliminan parte de las restricciones de seguridad del modelo base; el comportamiento en temas sensibles puede ser impredecible y no esta caracterizado con evaluaciones de seguridad publicadas.
- Rendimiento no verificado: el throughput de ~15 tokens/s no se ha medido en un M1 real; el propio autor lo indica. La carga de expertos desde disco puede degradar notablemente la latencia segun el almacenamiento.
- Requisitos de red y disco: el script `setup.sh` descarga el modelo, el borrador, la parte de vision y el motor desde GitHub y Hugging Face, verifica huellas de archivos y necesita 37 GB libres. Es una ejecucion de codigo remoto: conviene revisar el script antes de lanzarlo.
- Entorno aislado: el arranque ejecuta el motor sin acceso a la red ni a carpetas personales, lo que limita la integracion con herramientas que requieran red o acceso a ficheros locales fuera de su carpeta.
- Idiomas: no se documentan idiomas soportados, por lo que el comportamiento en castellano no esta verificado.
- Contexto: no se publica longitud de ventana; no debe asumirse un contexto largo sin comprobacion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo deriva de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud) y el autor debe conservarse en avisos; revisar condiciones de los modelos intermedios.
- Reproducibilidad: el repo tiene 0 descargas y fue creado y actualizado el mismo dia (2026-12-26), sin comunidad de validacion ni issues; el mantenimiento del script y del motor dependen de terceros.
- Compatibilidad: el soporte de `qwen4_moe` y de la parte de imagen en motores GGUF genericos no esta garantizado; fuera del flujo documentado puede fallar la carga o degradar la calidad.

## Enlaces

- Repo Hugging Face: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF
- Modelo de partida (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo con las matrices Heretic (OS-Software): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo borrador (Dflash2): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor qwen4m1: https://github.com/semsturgut/qwen4m1
- Pagina Splash for M1: https://github.com/paperniuk/splash
- Script de instalacion: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF/resolve/main/setup.sh
