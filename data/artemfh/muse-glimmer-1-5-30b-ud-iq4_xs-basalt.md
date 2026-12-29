# ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt

## Resumen

Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt es un pack de pesos cuantizados en formato `.basalt` derivado del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, con licencia Apache-2.0. Lo publica el usuario ArtemFH como copia personal para el runtime Basalt, y su interés radica en ofrecer una version comprimida (IQ4_XS con imatrix) de un modelo base de 30.000 millones de parametros con capacidad de vision y tarea `image-text-to-text`, es decir, entrada conjunta de imagen y texto.

El pack no contiene ningun entrenamiento nuevo: los pesos originales en BF16 se cuantizaron a GGUF UD-IQ4_XS por Unsloth y, posteriormente, se convirtieron a `.basalt` mediante `tools/convert/convert.py` de Basalt v0.11.0 sin modificar los tipos de bloque. El repositorio ocupa 21,4 GB e incluye el fichero principal, un borrador de decodificacion especulativa y un proyector multimodal `mmproj`.

Es relevante para desarrolladores que despliegan modelos de vision-lenguaje de ~30B en hardware con VRAM limitada, porque la cuantizacion IQ4_XS reduce el peso en disco respecto a BF16 a costa de precision en los pesos, y el formato Basalt permite usar \_kv int8\_ y decodificacion especulativa de forma nativa. El modelo acumula 79 descargas y 2 likes en el momento de la elaboracion de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (UD-IQ4_XS con imatrix); borrador y proyector en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (convertido desde GGUF); SHA-256 del pack: 3e07448d26682619c1b6e7cdba2070c2696143a223bfa997365778844c32d6ab |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base Muse-Glimmer-1.5-30B: la model card solo indica que es un modelo multimodal de tipo `image-text-to-text` con vision. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Lo que si esta documentado es el proceso de generacion de este pack, en tres pasos: primero, los pesos originales BF16 de meta-models/Muse-Glimmer-1.5-30B (Apache-2.0); segundo, la cuantizacion GGUF UD-IQ4_XS realizada por Unsloth con una imatrix; y tercero, la conversion GGUF a `.basalt` con Basalt v0.11.0, conservando los tipos de bloque tal como estaban almacenados. No hay reentrenamiento ni ajuste fino en ninguna etapa. Se incluye un borrador `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` para decodificacion especulativa (la orden de ejecucion usa `--spec 16`) y un proyector `mmproj-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` para la entrada de imagenes.

## Capacidades

- Generacion de texto e interaccion con imagenes (pipeline `image-text-to-text`).
- Vision: el pack incluye proyector `mmproj`, y la orden de Basalt admite `--vision dynamic`.
- Decodificacion especulativa mediante borrador `dflash` en Q4_K_M, con parametro `--spec 16`.
- Cuantizacion de cache KV a int8 (`--kv int8`) soportada por el runtime Basalt.
- Capacidades multilingues: no disponible.
- Tool calling, uso de agentes, razonamiento matemático o codigo: no disponible en la informacion.

## Casos de uso

- Analisis documental con imagenes: el modelo recibe imagenes y texto y puede usarse para extraer informacion de capturas, fotos de documentos o graficos; la arquitectura multimodal lo hace adecuado para pipelines OCR asistido donde no se requiere reentrenamiento.
- Moderacion de contenido visual: clasificar imagenes acompanadas de una consigna de texto en flujos de revision, aprovechando la modalidad imagen-texto y el despliegue local en Basalt.
- Asistentes de accesibilidad: describir imagenes o responder preguntas sobre ellas en una interfaz de escritorio, gracias a la cuantizacion IQ4_XS que reduce el peso del modelo a 21,4 GB de repositorio.
- Prototipado de agentes visuales en investigación: usar el proyector `mmproj` para experimentar con razonamiento multi-paso sobre imagenes sin necesidad de licencia propietaria (Apache-2.0).
- Generacion asistida de codigo a partir de capturas de pantalla: reproduccion de fragmentos de codigo o interfaces visibles, si el modelo base lo soporta.
- Inferencia de bajo coste en servidores con GPU de gama media: el formato `.basalt` permite activar cache KV int8 y decodificacion especulativa con `--spec 16` para mejorar throughput frente a la cuantizacion simple.
- Evaluacion de cuantizaciones: comparar la calidad de IQ4_XS frente a BF16 del modelo base para decidir el formato de despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares, y el autor no documenta perdida de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos IQ4_XS de un modelo de 30B ocupan aproximadamente 16-18 GB; el repositorio completo pesa 21,4 GB. Con cache KV int8 (`--kv int8`) y el borrador especulativo Q4_K_M se deben presupuestar unos 18-24 GB de VRAM, aunque el dato exacto no esta documentado.
- GPU recomendadas: una RTX 4090 (24 GB) o A100 40 GB es el punto de partida razonable por la estimacion de pesos; el autor no indica modelos concretos.
- Cabe en GPU de consumo: si cabe en una RTX 4090 de 24 GB con la cuantizacion IQ4_XS, aunque no hay confirmacion documentada.
- Opciones de despliegue: el runtime Basalt v0.11.0 (`bin/basalt serve ...`). No se indican versiones de llama.cpp, Ollama, vLLM ni TGI; el pack es `.basalt`, no GGUF, por lo que no se puede cargar directamente en runtimes GGUF sin reconvertir.
- Latencia y throughput: no disponibles. La orden sugerida (`--kv int8 --spec 16 --vision dynamic`) indica que el autor prioriza velocidad de generacion y vision dinamica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt (este pack) | 30B | no disponible | `.basalt` (desde GGUF IQ4_XS) | Apache-2.0 | HF, 79 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 | Apache-2.0 | HF |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | GGUF (UD-IQ4_XS) | Apache-2.0 | HF |

La comparativa con otros modelos de ~30B multimodales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card solo documenta conversiones de formato; no hay evaluacion de calidad ni de perdida por la cuantizacion IQ4_XS.
- No se especifican idiomas soportados; no se debe asumir buen rendimiento en castellano ni en otros idiomas sin validacion.
- No hay datos de sesgos, tasa de alucinacion ni longitud de contexto; en produccion conviene validar con muestras propias.
- El pack esta pensado para el runtime Basalt; su uso en llama.cpp, Ollama o vLLM requiere reconvertir a GGUF.
- Solo existe una cuantizacion (IQ4_XS); para entornos con requisitos de precision alta no hay alternativa en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el pack incluye derivados con atribuciones a meta-models y Unsloth (carpetas `LICENSE` y `NOTICE`); conviene conservar esos avisos.
- El repositorio es una copia personal del autor con 79 descargas; no hay garantias de mantenimiento ni de actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia: https://huggingface.co/ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt/blob/main/LICENSE
- Avisos de atribucion: https://huggingface.co/ArtemFH/Muse-Glimmer-1.5-30B-UD-IQ4_XS-Basalt/blob/main/NOTICE
